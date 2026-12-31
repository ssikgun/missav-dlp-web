"""Offline smoke: a re-transcription error near the end of a title.

* a window whose padding reaches past the audio is transcribed, not refused;
* a title held by that error is reopened once and goes on from its answers;
* every other held, failed or finished title stays exactly as it is.

Fake data only: temp queues, a fake Codex CLI, a fake decoder and a fake
re-transcriber. No media, model, NAS, network, service or production path.
``--control NAME`` runs one check against the earlier behaviour; it must fail.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import numpy

import teddy_discovery_stage11_durable_tick as tick
import teddy_discovery_stage11_private_batch as private_batch
import teddy_discovery_stage11_reopen as reopen_tool
import teddy_discovery_stage11_tick_guard as tick_guard
import teddy_discovery_stage11_v2d as v2d
import teddy_discovery_targeted_second_evidence_runner as runner
from teddy_discovery_asr import ASRSegment
from teddy_discovery_asr_audio import ASRAudioChunk, ASRAudioValidationError
from teddy_discovery_asr_source import ASRLocalMediaSource
from teddy_discovery_stage11_durable_tick_smoke import _expect, require
from teddy_discovery_stage11_limits_smoke import RUNTIME, patched, queue_world
from teddy_discovery_targeted_asr_window import TargetedASRWindow
from teddy_discovery_stage12_rollout import (
    STAGE11_EXECUTION_ERROR_REOPENED as REOPENED, Stage12RolloutStateStore,
)


HELD = "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_TARGETEDSECONDEVIDENCERUNNERERROR"
ASKED = "synthetic request"
# Segments start every 4 s and last 2 s; index 47 and 7 are the unclear ones.
SEGMENTS = 48
LAST_SPEECH_END_MS = 47 * 4000 + 2000


class Audio:
    """Decoder and re-transcriber for one title of a given length."""

    def __init__(self, end_ms, *, start_ms=0, broken=False):
        self.start_ms, self.end_ms, self.broken = start_ms, end_ms, broken
        self.heard = []

    def chunks(self, source, *, chunk_seconds, start_seconds, end_seconds):
        if self.broken:
            raise ASRAudioValidationError("synthetic decoder failure")
        start = max(self.start_ms, round(start_seconds * 1000))
        end = min(self.end_ms, round(end_seconds * 1000))
        yield ASRAudioChunk(source.source_snapshot, start, end, 16000,
                            numpy.zeros((end - start) * 16, dtype="float32"))

    def transcribe_targeted_chunk(self, chunk):
        self.heard.append((chunk.start_ms, chunk.end_ms))
        return (ASRSegment(chunk.start_ms, chunk.end_ms, "合成追加音声根拠"),)


def real_adapter(world, audio):
    """The real adapter and window runner around the fake decoder."""
    @contextlib.contextmanager
    def copy_to_temp(_video, **_kwargs):
        yield ASRLocalMediaSource(
            local_path=str(world.root / "unused.mp4"),
            source_snapshot=world.baseline.source_snapshot,
            temp_directory=str(world.root))

    transport = SimpleNamespace(
        runtime_identity=RUNTIME, engine_version="1.2.1", request_timeout_seconds=120.0,
        bounded_worker_lifecycle=True,
        transcribe_targeted_chunk=audio.transcribe_targeted_chunk)
    world.targeted = v2d.build_v2d_targeted_asr_adapter(
        holding_resolver=lambda _title: dict(world.holding),
        source_provider=SimpleNamespace(copy_to_temp=copy_to_temp),
        targeted_transport=transport, audio_chunk_iterator=audio.chunks,
    )


def ask(world, **options):
    return reopen_tool.reopen(
        world.root, world.title, authorization=ASKED,
        holding_resolver=lambda _title: dict(world.holding), **options)


def events(world, title=None):
    with sqlite3.connect(world.root / "queue.sqlite3") as db:
        return db.execute(
            "SELECT from_status,to_status,transition_sequence,reason,provenance_json "
            "FROM stage12_rollout_events WHERE dvd_id=? ORDER BY transition_sequence",
            (title or world.title,)).fetchall()


def exact_bounds(chunk, window):
    """The earlier rule: the padding had to be there too."""
    return chunk.start_ms == window.start_ms and chunk.end_ms == window.end_ms


def hold(world, *, broken=False):
    """End the way the live title did: the last window, under the earlier rule."""
    audio = Audio(LAST_SPEECH_END_MS + 900, broken=broken)
    real_adapter(world, audio)
    log = io.StringIO()
    with contextlib.redirect_stdout(log), patched(runner, _window_bounds_covered=exact_bounds):
        require(world.run(128) == "UNRESOLVED", f"HELD {world.state()}")
    require(world.state().last_transition_reason == HELD, "HELD_REASON_UNCHANGED")
    cause = ("targeted audio window extraction failed) <- "
             "ASRAudioValidationError(synthetic decoder failure)" if broken else
             "audio window timing does not match the requested window)")
    require("TARGETED_ASR_FAILURE_CAUSE TargetedSecondEvidenceRunnerError(" + cause
            in log.getvalue(), f"CAUSE_WRITTEN_TO_JOURNAL {log.getvalue()}")
    require(len(audio.heard) == (0 if broken else 1), "EARLIER_WINDOWS_WERE_DONE")


# --------------------------------------------------------- 1. the end of audio
def check_audio_edge():
    # Padding asks for 5 s after the last unclear line; the audio ends sooner.
    for tail in (0, 1, 900, 4999, 5000, 9000):
        with queue_world(SEGMENTS) as world:
            audio = Audio(LAST_SPEECH_END_MS + tail)
            real_adapter(world, audio)
            require(world.run(128) == "GENERATED",
                    f"END_OF_AUDIO tail={tail} {world.state().last_transition_reason}")
            require(audio.heard[-1][1] == LAST_SPEECH_END_MS + min(tail, 5000)
                    and len(audio.heard) == 2, f"HEARD_TO_THE_END {audio.heard}")

    # Only the padding may be missing, and only in this window kind.
    snapshot = object.__new__(ASRAudioChunk)
    window = object.__new__(runner.TargetedSecondEvidenceWindow)
    for start, end, ok in (
        (10_000, 30_000, True), (10_000, 25_000, True), (15_000, 30_000, True),
        (10_000, 24_999, False), (15_001, 30_000, False),
        (9_999, 30_000, False), (10_000, 30_001, False),
    ):
        object.__setattr__(window, "start_ms", 10_000)
        object.__setattr__(window, "end_ms", 30_000)
        object.__setattr__(snapshot, "start_ms", start)
        object.__setattr__(snapshot, "end_ms", end)
        require(runner._window_bounds_covered(snapshot, window) is ok, f"PADDING_ONLY {start} {end}")
        other = TargetedASRWindow(10_000, 30_000, ("ja-000001",))
        require(runner._window_bounds_covered(snapshot, other) is (start == 10_000 and end == 30_000),
                f"OTHER_WINDOWS_EXACT {start} {end}")
    print("PASS a window that reaches past the audio is transcribed", flush=True)


# ------------------------------------------------------- 2. reopen and go on
def check_reopen():
    with queue_world(SEGMENTS) as world:
        real_adapter(world, Audio(LAST_SPEECH_END_MS + 900))
        require(world.run(128) == "GENERATED", "REFERENCE_RUN")
        total, expected = len(world.codex.calls), world.korean()

    with queue_world(SEGMENTS) as world:
        hold(world)
        paid = len(world.codex.calls)
        before = events(world)
        summary = ask(world)
        require(summary["applied"] is False and summary["stored_codex_answers"] == paid
                and summary["stored_windows"] == 1
                and summary["last_speech_end_ms"] == LAST_SPEECH_END_MS
                and events(world) == before, f"CHECK_CHANGES_NOTHING {summary}")
        _expect(lambda: ask(world, apply=True), ValueError, "BACKUP_REQUIRED")

        backup = world.root.parent / "backup"
        ask(world, apply=True, backup_dir=str(backup))
        after = events(world)
        provenance = json.loads(after[-1][4])
        require(after[:-1] == before and after[-1][:4] == (
            "UNRESOLVED", "FAILED_RETRYABLE", len(before) + 1, REOPENED)
            and provenance["prior_hold_reason"] == HELD
            and provenance["authorization"] == ASKED, "HISTORY_KEPT")
        require(Stage12RolloutStateStore(backup / "queue.sqlite3").get(world.title).status
                == "UNRESOLVED", "BACKUP_IS_FROM_BEFORE")

        # The tick picks it at once and goes on; it never starts over.
        guard = tick_guard.TickGuard(world.root, world.store, alert_command="")
        states = world.store.list_states()
        require(guard.requeue_one_failed(states) is None, "NEVER_RESTARTED_FROM_ZERO")
        require(guard.next_limit_continuation(
            states, lambda row: tick.check_limit_continuation(world.root, world.store, row),
        ) == world.title, "TICK_CONTINUES_IT")

        audio = Audio(LAST_SPEECH_END_MS + 900)
        real_adapter(world, audio)
        require(world.run(128, resume=True) == "GENERATED",
                f"FINISHED {world.state().last_transition_reason}")
        require(len(world.codex.calls) == total and max(world.codex.answered.values()) == 1
                and world.baseline_reads == 1 and world.korean() == expected
                and len(audio.heard) == 1,
                f"NO_ANSWER_PAID_TWICE {len(world.codex.calls)} {total}")
        _expect(lambda: ask(world), Exception, "FINISHED_TITLE_STAYS")

    # Once: the same error again closes the title for good.
    with queue_world(SEGMENTS) as world:
        hold(world, broken=True)
        ask(world, apply=True, backup_dir=str(world.root.parent / "b1"))
        with contextlib.redirect_stdout(io.StringIO()):
            require(world.run(128, resume=True) == "UNRESOLVED", "FAILED_AGAIN")
        last = events(world)
        _expect(lambda: ask(world, apply=True, backup_dir=str(world.root.parent / "b2")),
                Exception, "SECOND_REOPEN_REFUSED")
        require(events(world) == last and not (world.root.parent / "b2").exists(),
                "REFUSAL_CHANGES_NOTHING")
    print(f"PASS a held title goes on once ({paid} answers kept, {total - paid} more)", flush=True)


# ------------------------------------------------------ 3. everything else
def check_others():
    def rewrite(world, status, reason):
        """Give the held title another end, in the table and its history."""
        with sqlite3.connect(world.root / "queue.sqlite3") as db:
            db.execute("UPDATE stage12_rollout_titles SET status=?,last_transition_reason=?",
                       (status, reason))
            db.execute("UPDATE stage12_rollout_events SET to_status=?,reason=? "
                       "WHERE transition_sequence=3", (status, reason))

    refused = (
        ("UNRESOLVED", "INITIALIZE_FROM_INVENTORY"),
        ("UNRESOLVED", "CODEX_POLICY_REFUSAL"),
        ("UNRESOLVED", "TARGETED_ASR_EVIDENCE_EMPTY_OR_NOISY"),
        ("UNRESOLVED", "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_HEADROOM_LOST"),
        ("UNRESOLVED", HELD + "_X"),
        ("FAILED_RETRYABLE", "CODEX_ATTEMPT_LIMIT"),
        ("FAILED_RETRYABLE", "STAGE11_TICK_BASELINE_NO_SPEECH"),
        ("FAILED_RETRYABLE", HELD),
        ("FAILED_TERMINAL", HELD),
        ("GENERATED", HELD),
        ("PENDING", HELD),
        ("RUNNING", HELD),
    )
    with queue_world(SEGMENTS) as world:
        hold(world)
        for number, (status, reason) in enumerate(refused):
            rewrite(world, status, reason)
            before = events(world), world.state()
            folder = world.root.parent / f"r{number}"
            _expect(lambda: ask(world, apply=True, backup_dir=str(folder)),
                    Exception, f"REFUSED {status} {reason}")
            require((events(world), world.state()) == before and not folder.exists(),
                    f"UNCHANGED {status} {reason}")
        rewrite(world, "UNRESOLVED", HELD)

        # The source file changed, or the stored work is gone.
        real = dict(world.holding)
        world.holding["size_bytes"] = real["size_bytes"] + 1
        _expect(lambda: ask(world), Exception, "CHANGED_SOURCE_REFUSED")
        world.holding.update(real)
        staging = world.root / world.title / "2" / "staging"
        staging.rename(staging.with_name("moved"))
        _expect(lambda: ask(world), Exception, "MISSING_WORK_REFUSED")
        staging.with_name("moved").rename(staging)

        # A reopen event alone does not make another kind of hold continuable.
        ask(world, apply=True, backup_dir=str(world.root.parent / "ok"))
        with sqlite3.connect(world.root / "queue.sqlite3") as db:
            db.execute("UPDATE stage12_rollout_events SET reason='CODEX_POLICY_REFUSAL' "
                       "WHERE transition_sequence=3")
        _expect(lambda: private_batch._resume_claim_sequence(
            world.store, world.title, world.state()), ValueError, "HOLD_KIND_IS_CHECKED")
    print(f"PASS {len(refused)} other ends stay closed", flush=True)


CHECKS = {"audio-edge": check_audio_edge, "reopen": check_reopen, "others": check_others}


@contextlib.contextmanager
def earlier_behaviour(name):
    """Undo one fix in memory."""
    if name == "audio-edge":
        change = patched(runner, _window_bounds_covered=exact_bounds)
    elif name == "reopen":
        change = patched(tick_guard, is_continuable=tick_guard.is_continuable_limit)
    else:
        import teddy_discovery_stage12_rollout as rollout

        class Everything:
            def __contains__(self, _reason):
                return True

        change = patched(rollout, REOPENABLE_EXECUTION_ERRORS=Everything())
    with change:
        yield


def main():
    args = sys.argv[1:]
    if args[:1] == ["--control"]:
        with earlier_behaviour(args[1]):
            CHECKS[args[1]]()
        return
    for check in CHECKS.values():
        check()
    print("S11_REOPEN_SMOKE=PASS", flush=True)


if __name__ == "__main__":
    main()
