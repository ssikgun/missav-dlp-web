"""Offline smoke coverage for the bounded Stage12 rollout owner."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path
import hashlib
import json
from types import SimpleNamespace
from tempfile import TemporaryDirectory

from teddy_discovery_asr_source import ASRSourceError
from teddy_discovery_asr_transcriber import (
    FullTitleASRNoSpeechError,
    FullTitleASRValidationError,
)
from teddy_discovery_asr_whisper import ASRWhisperError
from teddy_discovery_asr_audio import (
    ASRAudioUnsafeTimelineError,
    ASRAudioValidationError,
)
from teddy_discovery_stage11_controller import (
    ALIGNMENT_NOT_ATTEMPTED,
    EXTERNAL_JA_TRANSPORT_FAILURE,
    Stage11ControllerResult,
    Stage11ControllerValidationError,
    V2_ROUTE_ASR_ONLY,
)
from teddy_discovery_stage11_deployment import Stage11DeploymentTransportError
from teddy_discovery_stage12_batch import (
    Stage12BatchSelection,
    Stage12BatchRunner,
    Stage12BatchSystemicError,
    Stage12BatchTitleError,
    Stage12JellyfinRecognition,
    recognize_jellyfin_external_subtitle,
    select_pending_batch,
)
from teddy_discovery_stateful_live_runner import (
    StatefulLiveRunnerError,
    StatefulLiveRunnerPendingArtifactError,
    StatefulLiveRunnerTimeoutError,
    StatefulSemanticOutputValidationRetryExhausted,
)
from teddy_discovery_stage12_inventory import (
    ELIGIBLE_NEEDS_KO,
    EXISTING_KO_ABSENT,
    EXISTING_KO_UNRESOLVED,
    Stage12HoldingInventoryRecord,
    Stage12HoldingsInventoryReport,
    UNRESOLVED,
)
from teddy_discovery_stage12_rollout import (
    STATE_FAILED_RETRYABLE,
    STATE_FAILED_TERMINAL,
    STATE_PENDING,
    STATE_PUBLISHED,
    STATE_UNRESOLVED,
    Stage12InvalidTransitionError,
    Stage12RolloutStateStore,
)
from teddy_title_exclusion import ACQUIRED, try_acquire_title_lock
from teddy_discovery_stage12_rollout_smoke import write_valid_bundle
from teddy_discovery_subtitle import (
    derive_target_ko_relative,
    validate_canonical_holding,
)
from teddy_discovery_subtitle_publish import (
    SUBTITLE_PUBLISHED,
    SubtitlePublishCollisionError,
    SubtitlePublishResult,
)
from teddy_discovery_subtitle_text import parse_subtitle_bytes
from teddy_discovery_jellyfin import jellyfin_media_path


def require(condition: bool, marker: str):
    if not condition:
        raise AssertionError(marker)


def expect_raises(exception_type, callback, marker: str):
    try:
        callback()
    except exception_type:
        return
    raise AssertionError(marker)


def inventory_record(
    dvd_id: str,
    *,
    holding_id: int,
    eligibility: str = ELIGIBLE_NEEDS_KO,
    existing_ko: str = EXISTING_KO_ABSENT,
    reason: str = "NO_CANONICAL_KO_SRT",
) -> Stage12HoldingInventoryRecord:
    family = dvd_id.rsplit("-", 1)[0]
    relative_path = f"{family}/{dvd_id}/{dvd_id}.mp4"
    return Stage12HoldingInventoryRecord(
        dvd_id=dvd_id,
        holding_id=holding_id,
        holding_identity="jav:" + relative_path,
        media_path_identity=relative_path,
        source_size_bytes=100,
        source_mtime_ns=200,
        existing_ko=existing_ko,
        eligibility=eligibility,
        reason=reason,
    )


def video_for(record: Stage12HoldingInventoryRecord):
    return validate_canonical_holding(
        {
            "dvd_id": record.dvd_id,
            "storage_root": "jav",
            "relative_path": record.media_path_identity,
            "parse_status": "MATCHED",
            "present": 1,
        },
        record.dvd_id,
    )


class FakeNAS:
    """Exact-path fake that exposes only read/stat plus explicit test publish."""

    def __init__(self, records):
        self.records = {record.dvd_id: record for record in records}
        self.published: dict[str, bytes] = {}
        self.lstat_calls: list[str] = []

    def _by_path(self, relative_path):
        for record in self.records.values():
            if relative_path == record.media_path_identity:
                return record, "source"
            if relative_path == derive_target_ko_relative(video_for(record)):
                return record, "destination"
        raise AssertionError("unexpected NAS path: " + str(relative_path))

    def lstat(self, relative_path):
        self.lstat_calls.append(relative_path)
        record, kind = self._by_path(relative_path)
        if kind == "source":
            return SimpleNamespace(
                st_mode=0o100600,
                st_size=record.source_size_bytes,
                st_mtime_ns=record.source_mtime_ns,
            )
        if relative_path not in self.published:
            raise FileNotFoundError(relative_path)
        payload = self.published[relative_path]
        return SimpleNamespace(
            st_mode=0o100600,
            st_size=len(payload),
            st_mtime_ns=300,
        )


class FakeSubtitleReader:
    def __init__(self, nas: FakeNAS):
        self.nas = nas
        self.read_calls: list[tuple[str, str]] = []

    def read_subtitle_bytes(self, canonical_video, candidate):
        self.read_calls.append(
            (canonical_video.dvd_id, candidate.relative_path)
        )
        return self.nas.published[candidate.relative_path]


class FakePublisher:
    def __init__(self, nas: FakeNAS, *, collision_ids=(), fail_ids=()):
        self.nas = nas
        self.collision_ids = set(collision_ids)
        self.fail_ids = set(fail_ids)
        self.calls: list[str] = []

    def publish_korean_srt(self, *, canonical_video, artifact, target_relative):
        self.calls.append(canonical_video.dvd_id)
        if canonical_video.dvd_id in self.collision_ids:
            raise SubtitlePublishCollisionError("existing destination conflict")
        if canonical_video.dvd_id in self.fail_ids:
            raise OSError("offline publication failure")
        self.nas.published[target_relative] = artifact.payload
        return SubtitlePublishResult(
            state=SUBTITLE_PUBLISHED,
            target_relative=target_relative,
            sha256=artifact.sha256,
            byte_size=artifact.byte_size,
        )


def recognition_for(_dvd_id, video, destination):
    return Stage12JellyfinRecognition(
        item_id="item-" + video.dvd_id,
        item_path=jellyfin_media_path(video.relative_path),
        subtitle_path=jellyfin_media_path(destination),
        subtitle_language="kor",
        subtitle_codec="subrip",
        external_visible=True,
        refresh_required=False,
        refresh_method="NONE_ALREADY_VISIBLE",
    )


def controller_for(
    root: Path,
    records,
    calls,
    *,
    fail_ids=(),
    systemic_ids=(),
    validation_retry_exhausted_ids=(),
    timeout_ids=(),
    runner_error_ids=(),
    pending_artifact_error_ids=(),
    audio_error_ids=(),
    unsafe_timeline_error_ids=(),
    no_speech_ids=(),
    full_title_validation_error_ids=(),
    source_error_ids=(),
    whisper_error_ids=(),
    deployment_transport_error_ids=(),
    unexpected_ids=(),
):
    bundles = {}
    for record in records:
        bundles[record.dvd_id] = write_valid_bundle(root, record)

    def run(dvd_id):
        calls.append(dvd_id)
        if dvd_id in systemic_ids:
            raise Stage12BatchSystemicError("shared contract failure")
        if dvd_id in runner_error_ids:
            raise StatefulLiveRunnerError("generic live runner failure")
        if dvd_id in pending_artifact_error_ids:
            raise StatefulLiveRunnerPendingArtifactError(
                "remote pending artifact missing after model invocation"
            )
        if dvd_id in audio_error_ids:
            raise ASRAudioValidationError(
                "synthetic audio validation failure"
            )
        if dvd_id in unsafe_timeline_error_ids:
            raise ASRAudioUnsafeTimelineError(
                "peak net sample-clock drift exceeds three decoded frames"
            )
        if dvd_id in no_speech_ids:
            raise FullTitleASRNoSpeechError(
                "full-title ASR produced no speech segments"
            )
        if dvd_id in full_title_validation_error_ids:
            raise FullTitleASRValidationError(
                "whisper.transcribe_chunk must be callable"
            )
        if dvd_id in source_error_ids:
            raise ASRSourceError("synthetic source transfer failure")
        if dvd_id in whisper_error_ids:
            raise ASRWhisperError("synthetic remote response protocol failure")
        if dvd_id in deployment_transport_error_ids:
            raise Stage11DeploymentTransportError(
                "synthetic Stage11 transport failure"
            )
        if dvd_id in timeout_ids:
            raise StatefulLiveRunnerTimeoutError(
                timeout_seconds=3600,
                timeout_reason="ABSOLUTE_TIMEOUT",
                inactivity_timeout_seconds=600,
                absolute_timeout_seconds=3600,
                invocation_elapsed_seconds=3600,
                seconds_since_last_output_activity=0.01,
            )
        if dvd_id in unexpected_ids:
            raise RuntimeError("unexpected programmer failure")
        if dvd_id in validation_retry_exhausted_ids:
            raise StatefulSemanticOutputValidationRetryExhausted(
                part_index=2,
                attempts=2,
                max_attempts=2,
            )
        if dvd_id in fail_ids:
            raise Stage12BatchTitleError("title execution failure")
        _, clean_path, report_path, report = bundles[dvd_id]
        return Stage11ControllerResult(
            title=dvd_id,
            route=V2_ROUTE_ASR_ONLY,
            clean_path=clean_path,
            clean_sha256=report["clean_sha256"],
            report_path=report_path,
            report_sha256=hashlib.sha256(report_path.read_bytes()).hexdigest(),
            baseline_reused=True,
            targeted_reused=None,
            clean_reused=False,
            report_reused=False,
            external_ja_outcome=EXTERNAL_JA_TRANSPORT_FAILURE,
            alignment_outcome=ALIGNMENT_NOT_ATTEMPTED,
        )

    return run


def make_runner(root, records, store, *, controller_calls, nas, publisher,
                fail_ids=(), systemic_ids=(),
                validation_retry_exhausted_ids=(), unexpected_ids=(),
                timeout_ids=(), runner_error_ids=(),
                pending_artifact_error_ids=(),
                audio_error_ids=(),
                unsafe_timeline_error_ids=(),
                no_speech_ids=(),
                full_title_validation_error_ids=(),
                source_error_ids=(),
                whisper_error_ids=(),
                deployment_transport_error_ids=(),
                jellyfin=recognition_for,
                review_retirement=None):
    title_locks = root.parent / "title-locks"
    title_locks.mkdir(mode=0o750, exist_ok=True)
    controller = controller_for(
        root,
        records,
        controller_calls,
        fail_ids=fail_ids,
        systemic_ids=systemic_ids,
        validation_retry_exhausted_ids=validation_retry_exhausted_ids,
        timeout_ids=timeout_ids,
        runner_error_ids=runner_error_ids,
        pending_artifact_error_ids=pending_artifact_error_ids,
        audio_error_ids=audio_error_ids,
        unsafe_timeline_error_ids=unsafe_timeline_error_ids,
        no_speech_ids=no_speech_ids,
        full_title_validation_error_ids=full_title_validation_error_ids,
        source_error_ids=source_error_ids,
        whisper_error_ids=whisper_error_ids,
        deployment_transport_error_ids=deployment_transport_error_ids,
        unexpected_ids=unexpected_ids,
    )

    def controller_with_lock_assertion(dvd_id):
        probe = try_acquire_title_lock(dvd_id, title_locks)
        require(probe.status == "BUSY", "STAGE12_LOCK_HELD_DURING_TITLE_PROCESSING")
        return controller(dvd_id)

    return Stage12BatchRunner(
        store=store,
        inventory=Stage12HoldingsInventoryReport(tuple(records)),
        artifact_root=root,
        nas_filesystem=nas,
        subtitle_reader=FakeSubtitleReader(nas),
        publisher=publisher,
        controller_runner=controller_with_lock_assertion,
        jellyfin_recognizer=jellyfin,
        title_lock_dir=title_locks,
        review_retirement=review_retirement,
    )


class FakeJellyfinClient:
    def __init__(
        self,
        item_path,
        subtitle_path,
        *,
        already_visible=False,
        requires_full_refresh=False,
        visible_after_playback_calls=None,
        stream_path=None,
        stream_language="kor",
        stream_external=True,
        stream_codec="subrip",
    ):
        self.item_path = item_path
        self.subtitle_path = subtitle_path
        self.already_visible = already_visible
        self.requires_full_refresh = requires_full_refresh
        self.visible_after_playback_calls = visible_after_playback_calls
        self.stream_path = stream_path or subtitle_path
        self.stream_language = stream_language
        self.stream_external = stream_external
        self.stream_codec = stream_codec
        self.full_refresh_seen = False
        self.calls: list[tuple[str, str]] = []
        self.playback_calls = 0

    def _request(self, method, path):
        self.calls.append((method, path))
        if path.startswith("/Items?"):
            return {"Items": [{"Id": "exact-item", "Path": self.item_path}]}
        if path == "/Items/exact-item/PlaybackInfo":
            self.playback_calls += 1
            if self.already_visible:
                visible = True
            elif self.visible_after_playback_calls is not None:
                visible = (
                    self.playback_calls
                    >= self.visible_after_playback_calls
                )
            elif self.requires_full_refresh:
                visible = self.full_refresh_seen
            else:
                visible = self.playback_calls >= 2
            streams = []
            if visible:
                streams.append(
                    {
                        "Type": "Subtitle",
                        "IsTextSubtitleStream": True,
                        "IsExternal": self.stream_external,
                        "Language": self.stream_language,
                        "Codec": self.stream_codec,
                        "Path": self.stream_path,
                    }
                )
            return {
                "MediaSources": [
                    {"Path": self.item_path, "MediaStreams": streams}
                ]
            }
        if path.startswith("/Items/exact-item/Refresh?"):
            if "MetadataRefreshMode=FullRefresh" in path:
                self.full_refresh_seen = True
            return None
        raise AssertionError("unexpected Jellyfin call: " + method + " " + path)


def smoke_jellyfin_exact_refresh():
    item_path = "/media/adult/AAA/AAA-001/AAA-001.mp4"
    subtitle_path = "/media/adult/AAA/AAA-001/AAA-001.ko.srt"
    client = FakeJellyfinClient(item_path, subtitle_path)
    result = recognize_jellyfin_external_subtitle(
        client,
        video_relative="AAA/AAA-001/AAA-001.mp4",
        subtitle_relative="AAA/AAA-001/AAA-001.ko.srt",
        poll_interval_seconds=0,
        max_attempts=2,
        full_refresh_max_attempts=4,
    )
    require(result.external_visible is True, "JELLYFIN_REFRESH_RECOGNIZED")
    require(result.refresh_required is True, "JELLYFIN_REFRESH_REQUIRED")
    require(
        sum(path.startswith("/Items/exact-item/Refresh?") for _, path in client.calls)
        == 1,
        "JELLYFIN_ITEM_REFRESH_ONCE",
    )

    full_refresh = FakeJellyfinClient(
        item_path,
        subtitle_path,
        requires_full_refresh=True,
    )
    result = recognize_jellyfin_external_subtitle(
        full_refresh,
        video_relative="AAA/AAA-001/AAA-001.mp4",
        subtitle_relative="AAA/AAA-001/AAA-001.ko.srt",
        poll_interval_seconds=0,
        max_attempts=2,
    )
    require(
        result.external_visible is True,
        "JELLYFIN_FULL_REFRESH_RECOGNIZED",
    )
    refresh_paths = [
        path
        for _, path in full_refresh.calls
        if path.startswith("/Items/exact-item/Refresh?")
    ]
    require(
        len(refresh_paths) == 2,
        "JELLYFIN_DEFAULT_THEN_FULL_REFRESH",
    )
    require(
        "MetadataRefreshMode=Default" in refresh_paths[0],
        "JELLYFIN_DEFAULT_REFRESH_FIRST",
    )
    require(
        "MetadataRefreshMode=FullRefresh" in refresh_paths[1],
        "JELLYFIN_FULL_REFRESH_SECOND",
    )
    require(
        "FullRefresh" in result.refresh_method,
        "JELLYFIN_FULL_REFRESH_PROVENANCE",
    )

    late = FakeJellyfinClient(
        item_path,
        subtitle_path,
        visible_after_playback_calls=6,
    )
    late_result = recognize_jellyfin_external_subtitle(
        late,
        video_relative="AAA/AAA-001/AAA-001.mp4",
        subtitle_relative="AAA/AAA-001/AAA-001.ko.srt",
        poll_interval_seconds=0,
        max_attempts=2,
        full_refresh_max_attempts=4,
    )
    require(
        late_result.external_visible is True
        and late_result.refresh_method.endswith("FullRefresh"),
        "JELLYFIN_LATE_STREAM_AFTER_FULL_REFRESH_PASS",
    )

    for marker, overrides in (
        ("WRONG_PATH", {"stream_path": subtitle_path + ".other"}),
        ("WRONG_LANGUAGE", {"stream_language": "eng"}),
        ("NON_EXTERNAL", {"stream_external": False}),
    ):
        invalid = FakeJellyfinClient(
            item_path,
            subtitle_path,
            already_visible=True,
            **overrides,
        )
        expect_raises(
            Stage12BatchTitleError,
            lambda invalid=invalid: recognize_jellyfin_external_subtitle(
                invalid,
                video_relative="AAA/AAA-001/AAA-001.mp4",
                subtitle_relative="AAA/AAA-001/AAA-001.ko.srt",
                poll_interval_seconds=0,
                max_attempts=1,
                full_refresh_max_attempts=1,
            ),
            "JELLYFIN_INVALID_STREAM_REJECTED_" + marker,
        )

    absent = FakeJellyfinClient(
        item_path,
        subtitle_path,
        visible_after_playback_calls=999,
    )
    expect_raises(
        Stage12BatchTitleError,
        lambda: recognize_jellyfin_external_subtitle(
            absent,
            video_relative="AAA/AAA-001/AAA-001.mp4",
            subtitle_relative="AAA/AAA-001/AAA-001.ko.srt",
            poll_interval_seconds=0,
            max_attempts=2,
            full_refresh_max_attempts=3,
        ),
        "JELLYFIN_NO_STREAM_STAYS_FAILURE",
    )

    already = FakeJellyfinClient(
        item_path,
        subtitle_path,
        already_visible=True,
    )
    result = recognize_jellyfin_external_subtitle(
        already,
        video_relative="AAA/AAA-001/AAA-001.mp4",
        subtitle_relative="AAA/AAA-001/AAA-001.ko.srt",
        poll_interval_seconds=0,
        max_attempts=1,
    )
    require(result.refresh_required is False, "JELLYFIN_NO_REFRESH_VISIBLE")
    require(
        not any(path.startswith("/Items/exact-item/Refresh?") for _, path in already.calls),
        "JELLYFIN_ALREADY_VISIBLE_NO_REFRESH",
    )


def main():
    smoke_jellyfin_exact_refresh()

    records = (
        inventory_record("AAA-001", holding_id=1),
        inventory_record("AAA-002", holding_id=2),
        inventory_record("AAA-003", holding_id=3),
        inventory_record("AAA-004", holding_id=4),
        inventory_record(
            "ZZZ-999",
            holding_id=5,
            eligibility=UNRESOLVED,
            existing_ko=EXISTING_KO_UNRESOLVED,
            reason="SUBTITLE_INVENTORY_INVALID",
        ),
    )
    report = Stage12HoldingsInventoryReport(records)

    with TemporaryDirectory(prefix="stage12-batch-smoke-") as temp:
        root = Path(temp) / "artifacts"
        root.mkdir()
        store = Stage12RolloutStateStore(Path(temp) / "state.sqlite3")
        store.initialize_from_inventory(report)

        # Busy same-title exclusion leaves durable state untouched and skips
        # the controller/publisher. A different title can still proceed.
        title_locks = Path(temp) / "title-locks"
        title_locks.mkdir(mode=0o750)
        busy_lock = try_acquire_title_lock("AAA-001", title_locks)
        require(busy_lock.status == ACQUIRED, "TITLE_LOCK_FIXTURE_ACQUIRED")
        busy_nas = FakeNAS(records)
        busy_publisher = FakePublisher(busy_nas)
        busy_calls: list[str] = []
        busy_artifacts = Path(temp) / "busy-artifacts"
        busy_artifacts.mkdir()
        busy_runner = make_runner(
            busy_artifacts, records[:4], store, controller_calls=busy_calls,
            nas=busy_nas, publisher=busy_publisher,
        )
        busy_result = busy_runner.run(Stage12BatchSelection(1, ("AAA-001",)))
        require(
            busy_result.titles[0].final_state == "HELD_TITLE_BUSY"
            and store.get("AAA-001").status == STATE_PENDING
            and not busy_calls and not busy_publisher.calls,
            "TITLE_BUSY_NO_RUNNING_TRANSITION",
        )
        other_lock = try_acquire_title_lock("AAA-004", title_locks)
        require(other_lock.status == ACQUIRED, "OTHER_TITLE_NOT_BLOCKED")
        other_lock.release()
        busy_lock.release()

        selection = select_pending_batch(store, batch_size=3)
        require(
            selection.dvd_ids == ("AAA-001", "AAA-002", "AAA-003"),
            "SELECTOR_EXACT_LIMIT_AND_ORDER",
        )
        expect_raises(
            Stage12BatchSystemicError,
            lambda: Stage12BatchSelection(
                batch_size=4,
                dvd_ids=selection.dvd_ids,
            ),
            "BATCH_BOUND_REJECTED",
        )

        nas = FakeNAS(records)
        publisher = FakePublisher(nas)
        controller_calls: list[str] = []
        review_retirements: list[dict[str, object]] = []

        def review_retirement(**evidence):
            review_retirements.append(evidence)
            return "NO_VISIBLE_REVIEW_TRACK"

        runner = make_runner(
            root,
            records[:4],
            store,
            controller_calls=controller_calls,
            nas=nas,
            publisher=publisher,
            review_retirement=review_retirement,
        )
        result = runner.run(selection)
        require(
            result.summary()["published"] == 3
            and controller_calls == list(selection.dvd_ids)
            and publisher.calls == list(selection.dvd_ids),
            "SUCCESSFUL_SERIAL_FULL_PATH",
        )
        require(
            all(store.get(dvd_id).status == STATE_PUBLISHED for dvd_id in selection.dvd_ids),
            "SUCCESSFUL_STATE_PUBLISHED",
        )
        require(
            [entry["dvd_id"] for entry in review_retirements]
            == list(selection.dvd_ids)
            and all(
                entry["final_evidence"]["target_relative"]
                == derive_target_ko_relative(entry["video"])
                # Review identity comes from the private Review queue, not
                # from the Stage12 final report path/hash.
                and "output" not in entry and "proof_sha256" not in entry
                for entry in review_retirements
            )
            and all(
                title.review_retirement == "NO_VISIBLE_REVIEW_TRACK"
                for title in result.titles
            ),
            "FINAL_PUBLICATION_CONNECTS_REVIEW_RETIREMENT_AFTER_PROOF",
        )
        next_selection = select_pending_batch(store, batch_size=1)
        require(next_selection.dvd_ids == ("AAA-004",), "RERUN_SKIPS_COMPLETED")
        require(
            store.status_counts()[STATE_PUBLISHED] == 3,
            "NO_DUPLICATE_PUBLISHED_STATE",
        )

        # A title error is isolated and the next selected title still runs.
        isolated_root = Path(temp) / "isolated-artifacts"
        isolated_root.mkdir()
        isolated_store = Stage12RolloutStateStore(Path(temp) / "isolated.sqlite3")
        isolated_report = Stage12HoldingsInventoryReport(records[:3])
        isolated_store.initialize_from_inventory(isolated_report)
        isolated_nas = FakeNAS(records[:3])
        isolated_publisher = FakePublisher(isolated_nas)
        isolated_calls: list[str] = []
        isolated_runner = make_runner(
            isolated_root,
            records[:3],
            isolated_store,
            controller_calls=isolated_calls,
            nas=isolated_nas,
            publisher=isolated_publisher,
            fail_ids={"AAA-002"},
        )
        isolated_result = isolated_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        require(
            isolated_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and isolated_result.titles[1].final_state == STATE_FAILED_RETRYABLE
            and isolated_result.titles[0].final_state == STATE_PUBLISHED
            and isolated_result.titles[2].final_state == STATE_PUBLISHED,
            "TITLE_FAILURE_ISOLATION",
        )

        # CT108 disabled the legacy Normal Mode. The canonical-MP4 guard now
        # lives in the Codex queue path (private_batch.run_private_batch): a
        # valid canonical .ts holding must be rejected after the title lock
        # and holding resolution but BEFORE any job directory, baseline ASR,
        # external-JA acquisition, targeted ASR or Codex work, and only that
        # title may fail while the neighbouring titles are still processed.
        import os
        import socket as socket_module
        import stat as stat_module
        import teddy_discovery_stage11_private_batch as private_batch
        import teddy_discovery_stage12_review_track as review_track
        from teddy_discovery_asr import ASRError

        ts_records = (
            records[0],
            replace(
                records[1],
                holding_identity="jav:AAA/AAA-002/AAA-002.ts",
                media_path_identity="AAA/AAA-002/AAA-002.ts",
            ),
            records[2],
        )
        mp4_control_records = records[:3]
        codex_sock = Path(temp) / "codex-unconnected.sock"
        sock_owner = socket_module.socket(socket_module.AF_UNIX)
        sock_owner.bind(str(codex_sock))  # an inode only: never listened on or connected to

        def run_private_queue(name, queue_records):
            queue_root = Path(temp) / name
            queue_root.mkdir(mode=0o700)
            queue_root.chmod(0o700)
            queue_store = Stage12RolloutStateStore(queue_root / "queue.sqlite3")
            queue_store.initialize_from_inventory(
                Stage12HoldingsInventoryReport(queue_records)
            )
            by_title = {record.dvd_id: record for record in queue_records}
            baseline_calls: list[str] = []
            external_calls: list[str] = []
            targeted_calls: list[str] = []
            resolver_calls: list[str] = []
            lock_probes: dict[str, str] = {}

            def holding_resolver(dvd_id):
                resolver_calls.append(dvd_id)
                # The per-title lock is held while the queue path inspects it.
                probe = try_acquire_title_lock(dvd_id, queue_root / "locks")
                lock_probes[dvd_id] = probe.status
                if probe.acquired:
                    probe.release()
                record = by_title[dvd_id]
                return {
                    "holding_id": record.holding_id,
                    "storage_root": "jav",
                    "relative_path": record.media_path_identity,
                    "dvd_id": dvd_id,
                    "parse_status": "MATCHED",
                    "parse_method": "smoke",
                    "size_bytes": record.source_size_bytes,
                    "mtime_ns": record.source_mtime_ns,
                    "present": 1,
                }

            def baseline_transcriber(video):
                baseline_calls.append(video.dvd_id)
                raise ASRError("synthetic stop after the MP4 guard")

            def external_ja_attempt(*_args, **_kwargs):
                external_calls.append("external_ja")
                raise AssertionError("external JA must not run in this smoke")

            def targeted_runner(*_args, **_kwargs):
                targeted_calls.append("targeted")
                raise AssertionError("targeted ASR must not run in this smoke")

            saved_queue = review_track.DURABLE_PRIVATE_REVIEW_QUEUE
            saved_socket = os.environ.get("STAGE11_CODEX_SOCKET")
            review_track.DURABLE_PRIVATE_REVIEW_QUEUE = queue_root
            os.environ["STAGE11_CODEX_SOCKET"] = str(codex_sock)
            try:
                outcomes = private_batch.run_private_batch(
                    queue_root,
                    approved_titles=frozenset(by_title),
                    batch_size=len(by_title),
                    limits=None,
                    holding_resolver=holding_resolver,
                    baseline_transcriber=baseline_transcriber,
                    external_ja_attempt=external_ja_attempt,
                    targeted_runner=targeted_runner,
                )
            finally:
                review_track.DURABLE_PRIVATE_REVIEW_QUEUE = saved_queue
                if saved_socket is None:
                    os.environ.pop("STAGE11_CODEX_SOCKET", None)
                else:
                    os.environ["STAGE11_CODEX_SOCKET"] = saved_socket
            require(
                not external_calls and not targeted_calls,
                "CODEX_QUEUE_NO_EXTERNAL_OR_TARGETED_WORK",
            )
            return (queue_root, queue_store, outcomes, baseline_calls,
                    resolver_calls, lock_probes)

        (ts_queue_root, ts_queue_store, ts_outcomes, ts_baseline_calls,
         ts_resolver_calls, ts_lock_probes) = run_private_queue(
            "codex-queue-non-mp4", ts_records
        )
        ts_failure_state = ts_queue_store.get("AAA-002")
        ts_failure_provenance = json.loads(
            ts_failure_state.last_transition_provenance_json
        )
        require(
            ts_resolver_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and ts_lock_probes == {
                "AAA-001": "BUSY", "AAA-002": "BUSY", "AAA-003": "BUSY",
            },
            "CODEX_QUEUE_TITLE_LOCK_HELD_DURING_NON_MP4_PROCESSING",
        )
        require(
            ts_baseline_calls == ["AAA-001", "AAA-003"]
            and "AAA-002" not in ts_baseline_calls,
            "CANONICAL_TS_REJECTED_BEFORE_BASELINE_ASR_AND_NEIGHBOURS_STILL_RUN",
        )
        require(
            not (ts_queue_root / "AAA-002").exists()
            and (ts_queue_root / "AAA-001").is_dir()
            and (ts_queue_root / "AAA-003").is_dir()
            and stat_module.S_IMODE((ts_queue_root / "AAA-001").stat().st_mode) == 0o700,
            "CANONICAL_TS_CREATES_NO_JOB_DIRECTORY",
        )
        require(
            ts_outcomes == {
                "AAA-001": STATE_FAILED_RETRYABLE,
                "AAA-002": STATE_FAILED_RETRYABLE,
                "AAA-003": STATE_FAILED_RETRYABLE,
            }
            and ts_failure_state.status == STATE_FAILED_RETRYABLE
            and ts_failure_state.last_transition_reason == "ValueError"
            and ts_failure_provenance["private_review"] is True
            and ts_queue_store.get("AAA-001").last_transition_reason == "ASRError"
            and ts_queue_store.get("AAA-003").last_transition_reason == "ASRError"
            and all(
                ts_queue_store.get(dvd_id).status != STATE_PUBLISHED
                for dvd_id in ("AAA-001", "AAA-002", "AAA-003")
            ),
            "CANONICAL_TS_CODEX_QUEUE_TITLE_SCOPED_FAILURE_NOT_PUBLISHED",
        )

        # Control: the identical queue with an MP4 AAA-002 does reach baseline
        # ASR, so the .ts extension alone is what the guard rejected above.
        (mp4_queue_root, mp4_queue_store, mp4_outcomes, mp4_baseline_calls,
         _mp4_resolver_calls, _mp4_lock_probes) = run_private_queue(
            "codex-queue-mp4-control", mp4_control_records
        )
        require(
            mp4_baseline_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and (mp4_queue_root / "AAA-002").is_dir()
            and mp4_queue_store.get("AAA-002").last_transition_reason == "ASRError"
            and mp4_outcomes["AAA-002"] == STATE_FAILED_RETRYABLE,
            "MP4_CONTROL_REACHES_BASELINE_ASR_UNLIKE_CANONICAL_TS",
        )
        sock_owner.close()

        # The Stage12 owner still isolates a title-scoped Stage11 controller
        # error as terminal (FAILED_TERMINAL), keeps the per-title lock held
        # during processing and publishes only the neighbouring titles.
        ts_root = Path(temp) / "non-mp4-isolation-artifacts"
        ts_root.mkdir()
        ts_store = Stage12RolloutStateStore(
            Path(temp) / "non-mp4-isolation.sqlite3"
        )
        ts_store.initialize_from_inventory(Stage12HoldingsInventoryReport(ts_records))
        ts_nas = FakeNAS(ts_records)
        ts_publisher = FakePublisher(ts_nas)
        ts_calls: list[str] = []
        default_ts_controller = controller_for(ts_root, ts_records, ts_calls)
        downstream_calls: list[str] = []

        def terminal_guard_controller(dvd_id):
            if dvd_id != "AAA-002":
                return default_ts_controller(dvd_id)
            ts_calls.append(dvd_id)
            raise Stage11ControllerValidationError(
                "canonical MP4 required: Codex queue guard rejected canonical .ts"
            )

        ts_title_locks = ts_root.parent / "non-mp4-title-locks"
        ts_title_locks.mkdir(mode=0o750)

        def ts_controller_with_lock_assertion(dvd_id):
            probe = try_acquire_title_lock(dvd_id, ts_title_locks)
            require(
                probe.status == "BUSY",
                "NON_MP4_STAGE12_LOCK_HELD_DURING_TITLE_PROCESSING",
            )
            return terminal_guard_controller(dvd_id)

        ts_runner = Stage12BatchRunner(
            store=ts_store,
            inventory=Stage12HoldingsInventoryReport(ts_records),
            artifact_root=ts_root,
            nas_filesystem=ts_nas,
            subtitle_reader=FakeSubtitleReader(ts_nas),
            publisher=ts_publisher,
            controller_runner=ts_controller_with_lock_assertion,
            jellyfin_recognizer=recognition_for,
            title_lock_dir=ts_title_locks,
        )
        ts_result = ts_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        ts_failure_provenance = json.loads(
            ts_store.get("AAA-002").last_transition_provenance_json
        )
        require(
            ts_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and downstream_calls == []
            and ts_failure_provenance["error_type"]
            == "Stage11ControllerValidationError"
            and ts_result.titles[1].final_state == STATE_FAILED_TERMINAL
            and ts_result.titles[1].publication_result == "NOT_RUN"
            and ts_result.titles[1].jellyfin_recognition == "NOT_RUN"
            and ts_result.titles[0].final_state == STATE_PUBLISHED
            and ts_result.titles[2].final_state == STATE_PUBLISHED
            and ts_publisher.calls == ["AAA-001", "AAA-003"]
            and "AAA/AAA-002/AAA-002.ko.srt" not in ts_nas.published,
            "CANONICAL_TS_TERMINAL_ISOLATION_NO_ASR_CODEX_OR_PUBLISH",
        )

        # ASR validation/configuration errors remain systemic. Only Normal
        # Mode's pre-ASR input-format guard creates the title-scoped error.
        asr_config_root = Path(temp) / "asr-config-systemic-artifacts"
        asr_config_root.mkdir()
        asr_config_store = Stage12RolloutStateStore(
            Path(temp) / "asr-config-systemic.sqlite3"
        )
        asr_config_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        asr_config_nas = FakeNAS(records[:3])
        asr_config_publisher = FakePublisher(asr_config_nas)
        asr_config_calls: list[str] = []
        asr_config_runner = make_runner(
            asr_config_root,
            records[:3],
            asr_config_store,
            controller_calls=asr_config_calls,
            nas=asr_config_nas,
            publisher=asr_config_publisher,
            full_title_validation_error_ids={"AAA-002"},
        )
        expect_raises(
            Stage12BatchSystemicError,
            lambda: asr_config_runner.run(
                Stage12BatchSelection(
                    3, ("AAA-001", "AAA-002", "AAA-003")
                )
            ),
            "ASR_CONFIGURATION_VALIDATION_REMAINS_SYSTEMIC",
        )
        require(
            asr_config_calls == ["AAA-001", "AAA-002"]
            and asr_config_store.get("AAA-002").status == "RUNNING"
            and asr_config_store.get("AAA-003").status == STATE_PENDING
            and asr_config_publisher.calls == ["AAA-001"],
            "ASR_CONFIGURATION_ERROR_STOPS_BATCH",
        )

        # Bounded semantic-output retry exhaustion is a title-level retryable
        # result, and the next immutable selection member still runs.
        retry_root = Path(temp) / "semantic-retry-artifacts"
        retry_root.mkdir()
        retry_store = Stage12RolloutStateStore(Path(temp) / "semantic-retry.sqlite3")
        retry_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        retry_nas = FakeNAS(records[:3])
        retry_publisher = FakePublisher(retry_nas)
        retry_calls: list[str] = []
        retry_runner = make_runner(
            retry_root,
            records[:3],
            retry_store,
            controller_calls=retry_calls,
            nas=retry_nas,
            publisher=retry_publisher,
            validation_retry_exhausted_ids={"AAA-002"},
        )
        retry_result = retry_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        retry_state = retry_store.get("AAA-002")
        retry_provenance = json.loads(
            retry_state.last_transition_provenance_json
        )
        require(
            retry_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and retry_result.titles[1].final_state == STATE_FAILED_RETRYABLE
            and retry_state.last_transition_reason
            == "STAGE12_SEMANTIC_OUTPUT_VALIDATION_RETRY_EXHAUSTED"
            and retry_provenance["retry_performed"] is True
            and retry_provenance["semantic_output_validation_retry"]
            == {"attempts": 2, "max_attempts": 2, "part_index": 2}
            and retry_result.titles[0].final_state == STATE_PUBLISHED
            and retry_result.titles[2].final_state == STATE_PUBLISHED,
            "SEMANTIC_RETRY_EXHAUSTION_TITLE_ISOLATION",
        )

        # A Hermes timeout is isolated as a retryable title failure without
        # retrying the timed-out part in the same serial batch.
        timeout_root = Path(temp) / "timeout-artifacts"
        timeout_root.mkdir()
        timeout_store = Stage12RolloutStateStore(Path(temp) / "timeout.sqlite3")
        timeout_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        timeout_nas = FakeNAS(records[:3])
        timeout_publisher = FakePublisher(timeout_nas)
        timeout_calls: list[str] = []
        timeout_runner = make_runner(
            timeout_root,
            records[:3],
            timeout_store,
            controller_calls=timeout_calls,
            nas=timeout_nas,
            publisher=timeout_publisher,
            timeout_ids={"AAA-002"},
        )
        timeout_result = timeout_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        timeout_state = timeout_store.get("AAA-002")
        timeout_provenance = json.loads(
            timeout_state.last_transition_provenance_json
        )
        require(
            timeout_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and timeout_result.titles[1].final_state == STATE_FAILED_RETRYABLE
            and timeout_state.last_transition_reason
            == "STAGE12_HERMES_PART_TIMEOUT"
            and timeout_provenance["error_type"]
            == "StatefulLiveRunnerTimeoutError"
            and timeout_provenance["retry_performed"] is False
            and timeout_provenance["hermes_timeout"]
            == {
                "timeout_seconds": 3600,
                "timeout_reason": "ABSOLUTE_TIMEOUT",
                "configured_inactivity_timeout_seconds": 600,
                "configured_absolute_timeout_seconds": 3600,
                "invocation_elapsed_seconds": 3600,
                "seconds_since_last_output_activity": 0.01,
            }
            and timeout_result.titles[0].final_state == STATE_PUBLISHED
            and timeout_result.titles[2].final_state == STATE_PUBLISHED,
            "HERMES_TIMEOUT_TITLE_ISOLATION_AND_PROVENANCE",
        )

        pending_error_root = Path(temp) / "pending-artifact-error-artifacts"
        pending_error_root.mkdir()
        pending_error_store = Stage12RolloutStateStore(
            Path(temp) / "pending-artifact-error.sqlite3"
        )
        pending_error_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        pending_error_nas = FakeNAS(records[:3])
        pending_error_publisher = FakePublisher(pending_error_nas)
        pending_error_calls: list[str] = []
        pending_error_runner = make_runner(
            pending_error_root,
            records[:3],
            pending_error_store,
            controller_calls=pending_error_calls,
            nas=pending_error_nas,
            publisher=pending_error_publisher,
            pending_artifact_error_ids={"AAA-002"},
        )
        pending_error_result = pending_error_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        pending_error_state = pending_error_store.get("AAA-002")
        pending_error_provenance = json.loads(
            pending_error_state.last_transition_provenance_json
        )
        require(
            pending_error_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and pending_error_result.titles[1].final_state
            == STATE_FAILED_RETRYABLE
            and pending_error_result.titles[1].stage11_result == "FAIL"
            and pending_error_result.titles[1].publication_result == "NOT_RUN"
            and pending_error_result.titles[1].jellyfin_recognition == "NOT_RUN"
            and pending_error_provenance["error_type"]
            == "StatefulLiveRunnerPendingArtifactError"
            and pending_error_result.titles[0].final_state == STATE_PUBLISHED
            and pending_error_result.titles[2].final_state == STATE_PUBLISHED
            and pending_error_publisher.calls == ["AAA-001", "AAA-003"],
            "PENDING_ARTIFACT_FAILURE_TITLE_RETRYABLE_AND_BATCH_CONTINUES",
        )

        # A typed media timeline failure is operational for one title.  It is
        # isolated without broadening unrelated programmer errors.
        audio_error_root = Path(temp) / "audio-error-artifacts"
        audio_error_root.mkdir()
        audio_error_store = Stage12RolloutStateStore(
            Path(temp) / "audio-error.sqlite3"
        )
        audio_error_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        audio_error_nas = FakeNAS(records[:3])
        audio_error_publisher = FakePublisher(audio_error_nas)
        audio_error_calls: list[str] = []
        audio_error_runner = make_runner(
            audio_error_root,
            records[:3],
            audio_error_store,
            controller_calls=audio_error_calls,
            nas=audio_error_nas,
            publisher=audio_error_publisher,
            audio_error_ids={"AAA-002"},
        )
        audio_error_result = audio_error_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        audio_error_provenance = json.loads(
            audio_error_store.get(
                "AAA-002"
            ).last_transition_provenance_json
        )
        require(
            audio_error_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and audio_error_result.titles[1].final_state
            == STATE_FAILED_RETRYABLE
            and audio_error_provenance["error_type"]
            == "ASRAudioValidationError"
            and audio_error_publisher.calls == ["AAA-001", "AAA-003"],
            "AUDIO_FAILURE_TITLE_RETRYABLE_AND_BATCH_CONTINUES",
        )

        unsafe_timeline_root = Path(temp) / "unsafe-timeline-artifacts"
        unsafe_timeline_root.mkdir()
        unsafe_timeline_store = Stage12RolloutStateStore(
            Path(temp) / "unsafe-timeline.sqlite3"
        )
        unsafe_timeline_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        unsafe_timeline_nas = FakeNAS(records[:3])
        unsafe_timeline_publisher = FakePublisher(unsafe_timeline_nas)
        unsafe_timeline_calls: list[str] = []
        unsafe_timeline_runner = make_runner(
            unsafe_timeline_root,
            records[:3],
            unsafe_timeline_store,
            controller_calls=unsafe_timeline_calls,
            nas=unsafe_timeline_nas,
            publisher=unsafe_timeline_publisher,
            unsafe_timeline_error_ids={"AAA-002"},
        )
        unsafe_timeline_result = unsafe_timeline_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        unsafe_timeline_state = unsafe_timeline_store.get("AAA-002")
        unsafe_timeline_provenance = json.loads(
            unsafe_timeline_state.last_transition_provenance_json
        )
        require(
            unsafe_timeline_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and unsafe_timeline_result.summary()["unresolved"] == 1
            and unsafe_timeline_result.titles[1].stage11_result
            == "UNSAFE_AUDIO_TIMELINE"
            and unsafe_timeline_result.titles[1].final_state
            == STATE_UNRESOLVED
            and unsafe_timeline_result.titles[1].publication_result
            == "NOT_RUN"
            and unsafe_timeline_result.titles[1].jellyfin_recognition
            == "NOT_RUN"
            and unsafe_timeline_state.last_transition_reason
            == "STAGE12_UNSAFE_AUDIO_TIMELINE"
            and unsafe_timeline_provenance["error_type"]
            == "ASRAudioUnsafeTimelineError"
            and unsafe_timeline_provenance["stage11_outcome"]
            == "UNSAFE_AUDIO_TIMELINE"
            and unsafe_timeline_publisher.calls == ["AAA-001", "AAA-003"]
            and set(unsafe_timeline_nas.published)
            == {
                derive_target_ko_relative(video_for(records[0])),
                derive_target_ko_relative(video_for(records[2])),
            }
            and unsafe_timeline_result.titles[0].final_state
            == STATE_PUBLISHED
            and unsafe_timeline_result.titles[2].final_state
            == STATE_PUBLISHED,
            "UNSAFE_TIMELINE_UNRESOLVED_NO_PUBLICATION_BATCH_CONTINUES",
        )

        # A completed baseline with zero segments is a terminal unresolved
        # title outcome, while the serial batch continues safely.
        no_speech_root = Path(temp) / "no-speech-artifacts"
        no_speech_root.mkdir()
        no_speech_store = Stage12RolloutStateStore(
            Path(temp) / "no-speech.sqlite3"
        )
        no_speech_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        no_speech_nas = FakeNAS(records[:3])
        no_speech_publisher = FakePublisher(no_speech_nas)
        no_speech_calls: list[str] = []
        no_speech_runner = make_runner(
            no_speech_root,
            records[:3],
            no_speech_store,
            controller_calls=no_speech_calls,
            nas=no_speech_nas,
            publisher=no_speech_publisher,
            no_speech_ids={"AAA-002"},
        )
        no_speech_result = no_speech_runner.run(
            Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
        )
        no_speech_state = no_speech_store.get("AAA-002")
        no_speech_provenance = json.loads(
            no_speech_state.last_transition_provenance_json
        )
        require(
            no_speech_calls == ["AAA-001", "AAA-002", "AAA-003"]
            and no_speech_result.titles[1].stage11_result == "NO_SPEECH"
            and no_speech_result.titles[1].final_state == STATE_UNRESOLVED
            and no_speech_result.titles[1].publication_result == "NOT_RUN"
            and no_speech_result.titles[1].jellyfin_recognition == "NOT_RUN"
            and no_speech_state.last_transition_reason
            == "STAGE12_BASELINE_ASR_NO_SPEECH"
            and no_speech_provenance["stage11_outcome"] == "NO_SPEECH"
            and no_speech_publisher.calls == ["AAA-001", "AAA-003"]
            and no_speech_result.titles[0].final_state == STATE_PUBLISHED
            and no_speech_result.titles[2].final_state == STATE_PUBLISHED,
            "NO_SPEECH_UNRESOLVED_AND_BATCH_CONTINUES",
        )

        # Typed source, Whisper protocol, and deployment transport failures
        # remain title-scoped and retryable. Unexpected programming failures
        # below remain systemic.
        for failure_name, failure_options, expected_error_type in (
            ("SOURCE", {"source_error_ids": {"AAA-002"}}, "ASRSourceError"),
            ("REMOTE", {"whisper_error_ids": {"AAA-002"}}, "ASRWhisperError"),
            (
                "DEPLOYMENT_TRANSPORT",
                {"deployment_transport_error_ids": {"AAA-002"}},
                "Stage11DeploymentTransportError",
            ),
        ):
            failure_root = Path(temp) / (failure_name.lower() + "-error-artifacts")
            failure_root.mkdir()
            failure_store = Stage12RolloutStateStore(
                Path(temp) / (failure_name.lower() + "-error.sqlite3")
            )
            failure_store.initialize_from_inventory(
                Stage12HoldingsInventoryReport(records[:3])
            )
            failure_nas = FakeNAS(records[:3])
            failure_publisher = FakePublisher(failure_nas)
            failure_calls: list[str] = []
            failure_runner = make_runner(
                failure_root,
                records[:3],
                failure_store,
                controller_calls=failure_calls,
                nas=failure_nas,
                publisher=failure_publisher,
                **failure_options,
            )
            failure_result = failure_runner.run(
                Stage12BatchSelection(
                    3,
                    ("AAA-001", "AAA-002", "AAA-003"),
                )
            )
            failure_state = failure_store.get("AAA-002")
            failure_provenance = json.loads(
                failure_state.last_transition_provenance_json
            )
            require(
                failure_calls == ["AAA-001", "AAA-002", "AAA-003"]
                and failure_result.titles[1].final_state
                == STATE_FAILED_RETRYABLE
                and failure_result.titles[1].publication_result == "NOT_RUN"
                and failure_result.titles[1].jellyfin_recognition == "NOT_RUN"
                and failure_state.last_transition_reason
                == "STAGE12_TITLE_FAILURE"
                and failure_provenance["error_type"] == expected_error_type
                and failure_publisher.calls == ["AAA-001", "AAA-003"]
                and failure_result.titles[0].final_state == STATE_PUBLISHED
                and failure_result.titles[2].final_state == STATE_PUBLISHED,
                failure_name + "_FAILURE_REMAINS_RETRYABLE_AND_BATCH_CONTINUES",
            )

        # An unrelated programmer exception remains systemic and stops the
        # immutable serial batch.
        unexpected_root = Path(temp) / "unexpected-artifacts"
        unexpected_root.mkdir()
        unexpected_store = Stage12RolloutStateStore(
            Path(temp) / "unexpected.sqlite3"
        )
        unexpected_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        unexpected_nas = FakeNAS(records[:3])
        unexpected_publisher = FakePublisher(unexpected_nas)
        unexpected_calls: list[str] = []
        unexpected_runner = make_runner(
            unexpected_root,
            records[:3],
            unexpected_store,
            controller_calls=unexpected_calls,
            nas=unexpected_nas,
            publisher=unexpected_publisher,
            unexpected_ids={"AAA-002"},
        )
        try:
            unexpected_runner.run(
                Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
            )
        except Stage12BatchSystemicError as error:
            require(
                "RuntimeError @" in str(error)
                and "unexpected programmer failure" not in str(error),
                "UNEXPECTED_PROGRAMMER_ERROR_CAUSE_IS_PERSISTED",
            )
            require(
                isinstance(error.__cause__, RuntimeError),
                "UNEXPECTED_PROGRAMMER_ERROR_CAUSE_CHAIN_RETAINED",
            )
            require(
                str(error.__cause__) == "unexpected programmer failure",
                "UNEXPECTED_PROGRAMMER_ERROR_ORIGINAL_CONTEXT_RETAINED",
            )
        else:
            raise AssertionError(
                "UNEXPECTED_PROGRAMMER_ERROR_REMAINS_SYSTEMIC"
            )
        require(
            unexpected_calls == ["AAA-001", "AAA-002"]
            and unexpected_store.get("AAA-002").status == "RUNNING"
            and unexpected_store.get("AAA-003").status == STATE_PENDING,
            "UNEXPECTED_ERROR_DOES_NOT_CONTINUE_BATCH",
        )

        runner_error_root = Path(temp) / "runner-error-artifacts"
        runner_error_root.mkdir()
        runner_error_store = Stage12RolloutStateStore(
            Path(temp) / "runner-error.sqlite3"
        )
        runner_error_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        runner_error_nas = FakeNAS(records[:3])
        runner_error_publisher = FakePublisher(runner_error_nas)
        runner_error_calls: list[str] = []
        runner_error_runner = make_runner(
            runner_error_root,
            records[:3],
            runner_error_store,
            controller_calls=runner_error_calls,
            nas=runner_error_nas,
            publisher=runner_error_publisher,
            runner_error_ids={"AAA-002"},
        )
        expect_raises(
            Stage12BatchSystemicError,
            lambda: runner_error_runner.run(
                Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
            ),
            "GENERIC_LIVE_RUNNER_ERROR_REMAINS_SYSTEMIC",
        )
        require(
            runner_error_calls == ["AAA-001", "AAA-002"]
            and runner_error_store.get("AAA-002").status == "RUNNING"
            and runner_error_store.get("AAA-003").status == STATE_PENDING,
            "GENERIC_LIVE_RUNNER_ERROR_DOES_NOT_CONTINUE_BATCH",
        )

        # A systemic error stops the immutable serial batch immediately.
        systemic_root = Path(temp) / "systemic-artifacts"
        systemic_root.mkdir()
        systemic_store = Stage12RolloutStateStore(Path(temp) / "systemic.sqlite3")
        systemic_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport(records[:3])
        )
        systemic_nas = FakeNAS(records[:3])
        systemic_publisher = FakePublisher(systemic_nas)
        systemic_calls: list[str] = []
        systemic_runner = make_runner(
            systemic_root,
            records[:3],
            systemic_store,
            controller_calls=systemic_calls,
            nas=systemic_nas,
            publisher=systemic_publisher,
            systemic_ids={"AAA-002"},
        )
        expect_raises(
            Stage12BatchSystemicError,
            lambda: systemic_runner.run(
                Stage12BatchSelection(3, ("AAA-001", "AAA-002", "AAA-003"))
            ),
            "SYSTEMIC_FAILURE_STOPS_BATCH",
        )
        require(
            systemic_calls == ["AAA-001", "AAA-002"]
            and systemic_store.get("AAA-002").status == "RUNNING"
            and systemic_store.get("AAA-003").status == STATE_PENDING,
            "SYSTEMIC_FAILURE_NOT_SILENTLY_CONTINUED",
        )

        # Existing destination and publication failure never become PUBLISHED.
        conflict_root = Path(temp) / "conflict-artifacts"
        conflict_root.mkdir()
        conflict_store = Stage12RolloutStateStore(Path(temp) / "conflict.sqlite3")
        conflict_record = records[0]
        conflict_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport((conflict_record,))
        )
        conflict_nas = FakeNAS((conflict_record,))
        conflict_nas.published[derive_target_ko_relative(video_for(conflict_record))] = b"old"
        conflict_publisher = FakePublisher(conflict_nas)
        conflict_calls: list[str] = []
        conflict_runner = make_runner(
            conflict_root,
            (conflict_record,),
            conflict_store,
            controller_calls=conflict_calls,
            nas=conflict_nas,
            publisher=conflict_publisher,
        )
        conflict_result = conflict_runner.run(
            Stage12BatchSelection(1, (conflict_record.dvd_id,))
        )
        require(
            conflict_result.titles[0].final_state == STATE_UNRESOLVED
            and conflict_calls == []
            and conflict_publisher.calls == [],
            "EXISTING_DESTINATION_NO_OVERWRITE",
        )

        publish_fail_root = Path(temp) / "publish-fail-artifacts"
        publish_fail_root.mkdir()
        publish_fail_store = Stage12RolloutStateStore(
            Path(temp) / "publish-fail.sqlite3"
        )
        publish_fail_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport((conflict_record,))
        )
        publish_fail_nas = FakeNAS((conflict_record,))
        publish_fail_publisher = FakePublisher(
            publish_fail_nas,
            fail_ids={conflict_record.dvd_id},
        )
        publish_fail_calls: list[str] = []
        publish_fail_runner = make_runner(
            publish_fail_root,
            (conflict_record,),
            publish_fail_store,
            controller_calls=publish_fail_calls,
            nas=publish_fail_nas,
            publisher=publish_fail_publisher,
        )
        publish_fail_result = publish_fail_runner.run(
            Stage12BatchSelection(1, (conflict_record.dvd_id,))
        )
        require(
            publish_fail_result.titles[0].final_state == STATE_FAILED_RETRYABLE
            and publish_fail_store.get(conflict_record.dvd_id).status
            != STATE_PUBLISHED
            and publish_fail_nas.published == {},
            "PUBLICATION_FAILURE_NOT_PUBLISHED",
        )

        # Jellyfin recognition is a title-level result after publication.
        jellyfin_root = Path(temp) / "jellyfin-fail-artifacts"
        jellyfin_root.mkdir()
        jellyfin_store = Stage12RolloutStateStore(Path(temp) / "jellyfin.sqlite3")
        jellyfin_store.initialize_from_inventory(
            Stage12HoldingsInventoryReport((conflict_record,))
        )
        jellyfin_nas = FakeNAS((conflict_record,))
        jellyfin_publisher = FakePublisher(jellyfin_nas)
        jellyfin_calls: list[str] = []

        def jellyfin_fail(_dvd_id, _video, _destination):
            raise Stage12BatchTitleError("external subtitle not visible")

        jellyfin_runner = make_runner(
            jellyfin_root,
            (conflict_record,),
            jellyfin_store,
            controller_calls=jellyfin_calls,
            nas=jellyfin_nas,
            publisher=jellyfin_publisher,
            jellyfin=jellyfin_fail,
        )
        jellyfin_result = jellyfin_runner.run(
            Stage12BatchSelection(1, (conflict_record.dvd_id,))
        )
        jellyfin_failure_state = jellyfin_store.get(
            conflict_record.dvd_id
        )
        jellyfin_failure_provenance = json.loads(
            jellyfin_failure_state.last_transition_provenance_json
        )
        require(
            jellyfin_result.titles[0].jellyfin_recognition == "FAIL"
            and jellyfin_failure_state.status == STATE_FAILED_RETRYABLE
            and jellyfin_failure_provenance[
                "publication_provenance"
            ]["publication_performed"] is True
            and jellyfin_failure_provenance[
                "publication_provenance"
            ]["destination_sha256"]
            == jellyfin_failure_state.artifact_sha256,
            "JELLYFIN_FAILURE_RECORDED",
        )

        expect_raises(
            Stage12InvalidTransitionError,
            lambda: store.transition(
                "AAA-001",
                STATE_PENDING,
                reason="UNSAFE_RERUN",
                provenance={"test": True},
            ),
            "PUBLISHED_RERUN_REJECTED",
        )


    with TemporaryDirectory(prefix="stage12-retained-smoke-") as temp:
        root = Path(temp) / "artifacts"
        root.mkdir()
        store = Stage12RolloutStateStore(Path(temp) / "state.sqlite3")
        store.initialize_from_inventory(report)
        nas = FakeNAS(records)
        publisher = FakePublisher(nas)
        runner = make_runner(root, records[:2], store, controller_calls=[],
                             nas=nas, publisher=publisher)
        load_fixture = runner.controller_runner
        runner.reuse_existing_completion = True

        def load_retained(title):
            require(store.get(title).status == STATE_PENDING, "VALIDATE_BEFORE_RUNNING")
            return replace(load_fixture(title), clean_reused=True, report_reused=True)

        runner.controller_runner = load_retained
        expect_raises(Stage12BatchSystemicError,
                      lambda: runner.run(Stage12BatchSelection(2, ("AAA-001", "AAA-002"))),
                      "RETAINED_REJECTS_MULTI_TITLE")
        result = runner.run(Stage12BatchSelection(1, ("AAA-001",))).titles[0]
        require(result.final_state == STATE_PUBLISHED
                and publisher.calls == ["AAA-001"]
                and store.get("AAA-002").status == STATE_PENDING,
                "RETAINED_PUBLISHES_EXACT_TITLE")

    print("STAGE12_BATCH_SMOKE=PASS")


if __name__ == "__main__":
    main()
