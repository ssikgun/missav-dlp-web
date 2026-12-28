"""Offline smoke: titles that used to block the Stage11 queue.

* no speech found in a whole title settles it at once;
* targeted re-transcription is planned with realistic times;
* adjudication batches fit the Codex time limit instead of being paid twice;
* a run that used up its allowance goes on from its stored answers.

Fake data only: temp queues, a fake Codex CLI and a fake re-transcriber. No
media, model, NAS, network, service or production path. Run one check against
the earlier behaviour with ``--control NAME`` (see CHECKS); it must fail.
``--only NAME`` runs one check.
"""

from __future__ import annotations

import contextlib
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import socket
import sqlite3
import sys
from tempfile import TemporaryDirectory
import time
from types import SimpleNamespace

import teddy_discovery_stage11_durable_tick as tick
import teddy_discovery_stage11_normal_mode as normal_mode
import teddy_discovery_stage11_private_batch as private_batch
import teddy_discovery_stage11_tick_guard as tick_guard
import teddy_discovery_stage11_v2d as v2d
import teddy_discovery_stage12_review_track as review_track
from teddy_discovery_asr import (
    ASRResult, ASRRuntimeIdentity, ASRSegment, ASRSourceSnapshot, ASRWord,
)
from teddy_discovery_asr_transcriber import FullTitleASRNoSpeechError
from teddy_discovery_codex_cli import CodexCLIError, CodexCLIResult
from teddy_discovery_stage11_codex_profile import stage11_codex_settings
from teddy_discovery_stage11_durable_tick_smoke import (
    Harness, StopAfterBaseline, _expect, _holding, _record, require,
)
from teddy_discovery_stage11_v2d_smoke import OfflineTargetedRunner
from teddy_discovery_stage12_inventory import Stage12HoldingsInventoryReport
from teddy_discovery_stage12_rollout import Stage12RolloutStateStore
from teddy_discovery_stateful_translator import derive_stateful_session_id


RUNTIME = ASRRuntimeIdentity("faster-whisper", "large-v3", "cuda", "int8_float16", None, 1)
# Largest batch prompt the fake answers in time. On real titles batches of about
# 57,000 bytes often ran into the 120-second limit and halves of them never did.
FAKE_BYTES_BEFORE_TIMEOUT = 45_000


@contextlib.contextmanager
def patched(target, **values):
    saved = {name: getattr(target, name) for name in values}
    for name, value in values.items():
        setattr(target, name, value)
    try:
        yield
    finally:
        for name, value in saved.items():
            setattr(target, name, value)


# --------------------------------------------------------------- 1. no speech
def check_no_speech():
    with TemporaryDirectory(prefix="s11-no-speech-") as temp:
        silent, ok = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        harness = Harness(temp, [silent, ok], {
            "AAA-001": FullTitleASRNoSpeechError("full-title ASR produced no speech segments"),
        })
        harness.tick_once()
        state = harness.status("AAA-001")
        provenance = json.loads(state.last_transition_provenance_json)
        require(
            state.status == "FAILED_RETRYABLE"
            and state.last_transition_reason == "STAGE11_TICK_BASELINE_NO_SPEECH"
            and provenance["error_type"] == "FullTitleASRNoSpeechError",
            "NO_SPEECH_SETTLED_ON_THE_FIRST_TICK",
        )
        health = json.loads((harness.queue / "tick-health.json").read_text(encoding="utf-8"))
        require(
            health["consecutive_failures"] == 0
            and "말소리를 찾지 못해" in health["alerts"]["needs_person"]["message"],
            "NO_SPEECH_REPORTED_WITHOUT_A_FAILED_TICK",
        )
        _expect(harness.tick_once, StopAfterBaseline, "NEXT_TITLE_ENTERS_AFTER_NO_SPEECH")
        require(harness.baseline_calls == ["AAA-001", "AAA-002"], "NO_SPEECH_NOT_READ_AGAIN")
        later = tick_guard.TickGuard(
            harness.queue, harness.store,
            now=lambda: datetime.now(timezone.utc) + timedelta(days=1),
        )
        require(
            later.requeue_one_failed([state]) is None
            and later.next_limit_continuation([state], lambda _row: None) is None,
            "NO_SPEECH_NEVER_RETRIED_BY_ITSELF",
        )
    print("PASS no speech settles at once and the next title enters", flush=True)


# ----------------------------------------------------- 2. re-transcription plan
def _baseline(record, segments, *, spacing_ms):
    rows = []
    for index in range(segments):
        start = index * spacing_ms
        text = f"合成の台詞その{index}番目です" + ("不明" if index % 40 == 7 else "")
        rows.append(ASRSegment(start, start + 2000, text, (
            ASRWord(start, start + 900, text[:5]),
            ASRWord(start + 900, start + 2000, text[5:]),
        )))
    return ASRResult(
        source_snapshot=ASRSourceSnapshot(
            record.dvd_id, record.media_path_identity,
            record.source_size_bytes, record.source_mtime_ns),
        source_language="ja", segments=tuple(rows), engine_version="1.2.1",
        engine=RUNTIME.engine, model=RUNTIME.model, device=RUNTIME.device,
        compute_type=RUNTIME.compute_type, cpu_threads=RUNTIME.cpu_threads,
        num_workers=RUNTIME.num_workers,
    )


def _window_decision(*, elapsed, codex_used, segments, windows):
    """Ask the real planner and the real adapter for one re-transcription.

    Returns the per-window timeout once the media copy (the first real step)
    would start, or the limit that stopped it before.
    """
    import teddy_discovery_asr_bounded_worker as worker
    import teddy_discovery_asr_source as source

    holding = _holding("AAA-001", "mp4")
    asr = _baseline(_record(holding), segments, spacing_ms=60_000)
    intervals, sources = [], []
    for index in range(windows):
        segment = asr.segments[index]
        source_id = v2d.stable_cue_id(v2d.EVIDENCE_SOURCE_ASR_SEGMENT, index)
        intervals.append(v2d.TargetedASRSourceInterval(
            source_id=source_id, source_index=index,
            start_ms=segment.start_ms, end_ms=segment.end_ms))
        sources.append(v2d.TargetedSecondEvidenceSource(
            source_index=index, cue_id=source_id, start_ms=segment.start_ms,
            end_ms=segment.end_ms, source_text=segment.text))
    geometry = v2d.plan_targeted_asr_source_windows_with_policy(
        tuple(intervals), policy=v2d.STAGE11_TARGETED_SECOND_EVIDENCE_WINDOW_POLICY_V1)
    plan = v2d._make_targeted_plan(asr.source_snapshot, tuple(sources), tuple(
        v2d.TargetedSecondEvidenceWindow(
            window_id=f"targeted-window-{index + 1:06d}", start_ms=item.start_ms,
            end_ms=item.end_ms, source_ids=item.source_ids, source_indices=item.source_indices)
        for index, item in enumerate(geometry)))
    require(len(plan.windows) == windows, "FIXTURE_WINDOW_COUNT")

    transport = SimpleNamespace(
        request_timeout_seconds=900.0, runtime_identity=RUNTIME, engine_version="1.2.1",
        bounded_worker_lifecycle=True)
    copies = []

    class FakeSource:
        def __init__(self, **_kwargs):
            pass

        def copy_to_temp(self, _video, *, timeout, **_kwargs):
            copies.append((transport.request_timeout_seconds, timeout))
            raise RuntimeError("synthetic stop at the media copy")

    budget = v2d._V2DRunBudget(v2d.V2DExecutionLimits(128, 21600))
    budget.started = time.monotonic() - elapsed
    budget.codex_attempts = codex_used
    token = v2d._ACTIVE_V2D_BUDGET.set(budget)
    try:
        with (patched(worker, BoundedTargetedASRTransport=lambda **_kw: transport),
              patched(source, ASRMediaSourceReader=FakeSource)):
            runner, _ = private_batch._build_private_targeted_asr_runner(
                Path("/nonexistent"), lambda _title: dict(holding), codex_timeout_seconds=120,
            )
            runner(asr, plan)
    except v2d.V2DLimitStop as stop:
        return str(stop)
    except v2d.V2DHold as hold:
        require(len(copies) == 1, f"MEDIA_COPY_REACHED {hold}")
    finally:
        v2d._ACTIVE_V2D_BUDGET.reset(token)
    # The copy keeps the time that was set aside for it.
    require(copies[0][1] >= 1800, f"COPY_TIME_KEPT {copies}")
    return copies[0][0]


def check_window_plan():
    # Measured stops: 673 segments, 47 calls, 4,186 s, at least 44 windows; and
    # 1,197 segments, 86 calls, 7,633 s, at least 54 windows. Real windows took
    # 8 to 21 seconds.
    for case in (
        dict(elapsed=4186, codex_used=47, segments=673, windows=60),
        dict(elapsed=7633, codex_used=86, segments=1197, windows=70),
        # The same titles when a later run starts from stored answers.
        dict(elapsed=60, codex_used=0, segments=673, windows=60),
        dict(elapsed=60, codex_used=0, segments=1197, windows=70),
    ):
        timeout = _window_decision(**case)
        require(type(timeout) is float and 120 <= timeout <= 900, f"WINDOWS_PLANNED {case} {timeout}")
    # A plan that really does not fit is still refused before any GPU work.
    require(
        _window_decision(elapsed=4186, codex_used=47, segments=673, windows=400)
        == "TARGETED_ASR_WINDOW_COUNT_EXCEEDS_BUDGET"
        and _window_decision(elapsed=20000, codex_used=47, segments=673, windows=1)
        == "TARGETED_ASR_WINDOW_COUNT_EXCEEDS_BUDGET",
        "IMPOSSIBLE_WINDOW_PLAN_STILL_REFUSED",
    )
    print("PASS re-transcription is planned with realistic times", flush=True)


# ---------------------------------------------------------- fake Codex pipeline
class FakeCodex:
    """Answers every Stage11 prompt and counts real (paid) calls."""

    def __init__(self):
        self.calls = []
        self.answered = {}

    def __call__(self, prompt, *, stage, request_id, timeout_seconds):
        self.calls.append(stage)
        text = prompt.decode("utf-8")
        if "SOURCE_BOUND_GROUP_BATCH=" in text:
            data = json.loads(text.rsplit("SOURCE_BOUND_GROUP_BATCH=", 1)[1])
            if len(prompt) > FAKE_BYTES_BEFORE_TIMEOUT:
                raise CodexCLIError("CODEX_TIMEOUT")
            answer = {"batch_id": data["batch_id"],
                      "source_fingerprint": data["source_fingerprint"],
                      "groups": [self._group(item) for item in data["groups"]]}
        elif "INLINE_MODEL_INPUT=" in text:
            data = json.loads(text.rsplit("INLINE_MODEL_INPUT=", 1)[1])
            answer = {
                "schema_version": data["schema_version"], "dvd_id": data["dvd_id"],
                "generation_key": data["generation_key"], "claim_token": data["claim_token"],
                "session_id": derive_stateful_session_id(
                    data["dvd_id"], data["generation_key"], data["claim_token"]),
                "cues": [{"cue_id": cue["cue_id"], "repaired_ja": None,
                          "ko": "합성 번역", "needs_audio_evidence": False}
                         for cue in data["cues"]],
            }
        elif "V2D_SOURCE_BOUND_INPUT=" in text:
            data = json.loads(text.rsplit("V2D_SOURCE_BOUND_INPUT=", 1)[1])
            request = data.get("request", data)
            ids = data["target_cue_ids"] or [cue["cue_id"] for cue in request["cues"]]
            answer = {
                "schema_version": request["schema_version"],
                "request_sha256": data["request_sha256"],
                "cues": [{"cue_id": cue_id, "action": "KEEP", "category": "DIALOGUE",
                          "reason": "synthetic", "replacement_ja": None,
                          "replacement_ko": None} for cue_id in ids],
            }
        else:
            raise AssertionError("unexpected prompt for " + stage)
        output = json.dumps(answer, ensure_ascii=False).encode("utf-8")
        digest = hashlib.sha256(prompt).hexdigest()
        self.answered[digest] = self.answered.get(digest, 0) + 1
        settings = stage11_codex_settings().evidence()
        return CodexCLIResult(output=output, receipt={
            "schema_version": 1, "request_id": request_id, "stage": stage,
            "prompt_sha256": digest, "result_sha256": hashlib.sha256(output).hexdigest(),
            "model": settings["model"], "reasoning_effort": settings["reasoning_effort"],
            "codex_cli_version": settings["codex_cli_version"], "sandbox": "read-only",
            "tools_disabled": list(settings["tools_disabled"]), "ephemeral": True,
            "timeout_seconds": timeout_seconds, "elapsed_ms": 1000, "exit_code": 0,
        })

    @staticmethod
    def _group(payload):
        group = payload["group"]
        unclear = ("targeted_second_evidence" not in payload
                   and any("不明" in member["text"] for member in group["members"]))
        status = "UNCERTAIN" if unclear else "ACCEPTED"
        return {
            "group_id": group["group_id"],
            "audio_evidence_needed": unclear,
            "candidate_decisions": [
                {"candidate_id": item["candidate_id"], "status": "ACCEPTED", "rationale": "synthetic"}
                for item in group["candidate_relations"]],
            "source_decisions": [
                {"source_key": item["source_key"], "status": status, "rationale": "synthetic"}
                for item in group["members"]],
            "outputs": [] if unclear else [
                {"japanese_text": item["text"], "rationale": "synthetic",
                 "source_spans": [{"source_key": item["source_key"],
                                   "word_start_index": None, "word_end_index": None}]}
                for item in group["members"]],
        }


class QueueWorld:
    """One private queue whose titles run through the real batch and pipeline."""

    def __init__(self, temp, dvd_id, segments):
        self.root = Path(temp) / "q"
        self.root.mkdir(mode=0o700)
        self.title = dvd_id
        self.holding = _holding(dvd_id, "mp4")
        record = _record(self.holding)
        self.store = Stage12RolloutStateStore(self.root / "queue.sqlite3")
        self.store.initialize_from_inventory(Stage12HoldingsInventoryReport((record,)))
        self.baseline = _baseline(record, segments, spacing_ms=4000)
        self.codex = FakeCodex()
        self.targeted = OfflineTargetedRunner(RUNTIME)
        self.baseline_reads = 0
        self.socket = Path(temp) / "c.sock"
        self._owner = socket.socket(socket.AF_UNIX)
        self._owner.bind(str(self.socket))  # an inode only, never connected to

    def close(self):
        self._owner.close()

    def run(self, max_codex, *, resume=False):
        def baseline(_video):
            self.baseline_reads += 1
            return self.baseline

        saved = os.environ.get("STAGE11_CODEX_SOCKET")
        os.environ["STAGE11_CODEX_SOCKET"] = str(self.socket)
        try:
            with (patched(review_track, DURABLE_PRIVATE_REVIEW_QUEUE=self.root),
                  patched(normal_mode, invoke_codex_cli=self.codex)):
                return private_batch.run_private_batch(
                    self.root, approved_titles={self.title}, batch_size=1,
                    limits=v2d.V2DExecutionLimits(max_codex, 21600),
                    holding_resolver=lambda _title: dict(self.holding),
                    baseline_transcriber=baseline, external_ja_attempt=lambda *_: None,
                    targeted_runner=self.targeted,
                    resume_failed_title=self.title if resume else None,
                )[self.title]
        finally:
            if saved is None:
                os.environ.pop("STAGE11_CODEX_SOCKET", None)
            else:
                os.environ["STAGE11_CODEX_SOCKET"] = saved

    def state(self):
        return self.store.get(self.title)

    def korean(self):
        return Path(self.state().artifact_path).read_bytes()


@contextlib.contextmanager
def queue_world(segments):
    with TemporaryDirectory(prefix="s11-lim-") as temp:
        world = QueueWorld(temp, "AAA-001", segments)
        try:
            yield world
        finally:
            world.close()


# ------------------------------------------------------------- 3. batch size
def check_batch_size():
    with queue_world(150) as world:
        require(world.run(128) == "GENERATED", f"PIPELINE_FINISHES {world.state()}")
        new_calls = len(world.codex.calls)
        timeouts = len(list((world.root / "AAA-001").rglob("*-timeout-split.json")))
    require(timeouts == 0, f"NO_BATCH_IS_PAID_TWICE timeouts={timeouts} calls={new_calls}")
    with queue_world(150) as world, patched(
        private_batch, V2D_PRIVATE_GROUP_BATCH_PROMPT_BYTES=v2d.V2D_DEFAULT_GROUP_BATCH_PROMPT_BYTES,
    ):
        require(world.run(128) == "GENERATED", "PIPELINE_FINISHES_WITH_EARLIER_BATCHES")
        old_calls = len(world.codex.calls)
    require(new_calls < old_calls, f"FEWER_CODEX_CALLS {new_calls} {old_calls}")

    # One group larger than the target is still sent alone, not refused.
    big = ("group-big", {"text": "あ" * 15000})
    small = ("group-small", {"text": "い"})
    packed = v2d._pack_group_batches("f" * 64, (small, big), prompt_limit_bytes=40_000)
    require([len(batch) for batch, *_ in packed] == [1, 1], "LARGE_GROUP_GOES_ALONE")
    _expect(lambda: v2d._pack_group_batches(
        "f" * 64, (small, ("group-huge", {"text": "あ" * 30000})), prompt_limit_bytes=40_000,
    ), v2d.V2DHold, "EXISTING_BOUND_KEPT")
    print(f"PASS batches fit the time limit ({old_calls} calls before, {new_calls} now)", flush=True)


# --------------------------------------------------- 4. go on after a limit
def check_continue():
    with queue_world(150) as world:
        require(world.run(128) == "GENERATED", "REFERENCE_RUN")
        total, expected = len(world.codex.calls), world.korean()

    # Stop at every possible call, then go on: the same subtitle comes out and
    # not one answer is paid for twice.
    for stop_at in range(1, total):
        with queue_world(150) as world:
            require(
                world.run(stop_at) == "FAILED_RETRYABLE"
                and world.state().last_transition_reason == "CODEX_ATTEMPT_LIMIT",
                f"STOPPED_AT_LIMIT {stop_at} {world.state().last_transition_reason}",
            )
            tick.check_limit_continuation(world.root, world.store, world.state())
            require(world.run(128, resume=True) == "GENERATED",
                    f"CONTINUED {stop_at} {world.state().last_transition_reason}")
            require(
                len(world.codex.calls) == total
                and max(world.codex.answered.values()) == 1
                and world.korean() == expected
                and world.baseline_reads == 1 and world.targeted.calls == 1,
                f"NO_WORK_REPEATED {stop_at} {len(world.codex.calls)} {total}",
            )

    # A claim from before this change has no batch policy file. It keeps the
    # packing its receipts were made with.
    with queue_world(150) as world, patched(
        private_batch, V2D_PRIVATE_GROUP_BATCH_PROMPT_BYTES=v2d.V2D_DEFAULT_GROUP_BATCH_PROMPT_BYTES,
    ):
        require(world.run(128) == "GENERATED", "EARLIER_CLAIM_REFERENCE")
        old_total = len(world.codex.calls)
    with queue_world(150) as world:
        with patched(private_batch,
                     V2D_PRIVATE_GROUP_BATCH_PROMPT_BYTES=v2d.V2D_DEFAULT_GROUP_BATCH_PROMPT_BYTES):
            world.run(6)
        policy = world.root / "AAA-001" / "2" / private_batch.GROUP_BATCH_POLICY_FILENAME
        policy.unlink()
        require(world.run(128, resume=True) == "GENERATED"
                and len(world.codex.calls) == old_total,
                "EARLIER_CLAIM_KEEPS_ITS_BATCHES")
    print(f"PASS a stopped run goes on without repeating work ({total - 1} stop points)", flush=True)


# ------------------------------------------------------- 5. the tick decides
def check_tick_continuation():
    commands = []

    def run_tick(world, *, hours, finish):
        class FakeProcess:
            def __init__(self, args):
                self.socket = socket.socket(socket.AF_UNIX)
                self.socket.bind(str(Path(args[-1]) / "runner.sock"))

            def poll(self):
                return None

            def terminate(self):
                self.socket.close()

            def wait(self, timeout=None):
                return 0

        def fake_run(command, **_kwargs):
            commands.append(command)
            before = world.state()
            if finish and "--resume-failed-title" in command:
                world.run(finish, resume=True)
            require(finish == 0 or world.state() != before, "FAKE_BATCH_RAN")
            done = world.state().status == "GENERATED"
            return SimpleNamespace(returncode=0 if done else 1)

        fake_subprocess = SimpleNamespace(
            Popen=FakeProcess, run=fake_run,
            CalledProcessError=__import__("subprocess").CalledProcessError,
        )
        database = world.root.parent / "discovery.sqlite3"
        with sqlite3.connect(database) as db:
            db.execute("CREATE TABLE IF NOT EXISTS holdings(dvd_id TEXT, present INT, "
                       "storage_root TEXT, parse_status TEXT, first_seen_at TEXT)")
        clock = lambda: datetime.now(timezone.utc) + timedelta(hours=hours)
        real_guard = tick_guard.TickGuard
        saved = {name: os.environ.get(name) for name in ("STAGE11_ADMIT_AFTER", "TEDDY_DISCOVERY_DB")}
        umask = os.umask(0o077)
        os.environ["STAGE11_ADMIT_AFTER"] = "2026-01-01"
        try:
            with patched(
                tick, DURABLE_PRIVATE_REVIEW_QUEUE=world.root, DISCOVERY_DB=database,
                build_holding_resolver=lambda: (lambda _title: dict(world.holding)),
                subprocess=fake_subprocess,
                drain_private_review_queue=lambda *_a, **_k: {world.title: "REVIEW_TRACK_VISIBLE"},
                TickGuard=lambda root, store: real_guard(root, store, now=clock, alert_command=""),
            ):
                tick.main()
        finally:
            os.umask(umask)
            for name, value in saved.items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value

    with queue_world(150) as world:
        world.run(4)
        run_tick(world, hours=0, finish=128)
        require(not commands, "CONTINUATION_WAITS_FOR_THE_COOLDOWN")
        run_tick(world, hours=2, finish=128)
        require(
            commands and commands[-1][-2:] == ["--resume-failed-title", "AAA-001"]
            and commands[-1][commands[-1].index("--max-codex-attempts") + 1] == "128"
            and world.state().status == "GENERATED",
            "TICK_CONTINUES_THE_STOPPED_TITLE",
        )

    # Bounded: two continuations, then a person; never a restart from zero.
    commands.clear()
    with queue_world(150) as world:
        world.run(2)
        for hours in (2, 4, 6, 8):
            run_tick(world, hours=hours, finish=2)
        require(len(commands) == 2 and all("--resume-failed-title" in c for c in commands),
                f"CONTINUATIONS_ARE_BOUNDED {len(commands)}")
        require(len(world.codex.calls) == 6 and max(world.codex.answered.values()) == 1,
                "EVERY_CALL_WAS_PROGRESS")
        lines = tick_guard.TickGuard(world.root, world.store, alert_command="").report_needs_person(
            world.store.list_states())
        require(len(lines) == 1 and "한도 안에 끝나지 않음" in lines[0], "EXHAUSTED_TITLE_REPORTED")

    # A claim whose files are gone is left alone; a batch that never claims the
    # title makes the tick fail visibly instead of looking handled.
    commands.clear()
    with queue_world(150) as world:
        world.run(2)
        staging = world.root / "AAA-001" / "2" / "staging"
        staging.rename(staging.with_name("moved"))
        run_tick(world, hours=2, finish=128)
        require(not commands and world.state().status == "FAILED_RETRYABLE",
                "MISSING_CLAIM_NOT_CONTINUED_OR_RESTARTED")
        health = json.loads((world.root / "tick-health.json").read_text(encoding="utf-8"))
        require("continue_refused:AAA-001" in health["alerts"], "MISSING_CLAIM_REPORTED")
        staging.with_name("moved").rename(staging)
        _expect(lambda: run_tick(world, hours=2, finish=0),
                __import__("subprocess").CalledProcessError, "UNCLAIMED_CONTINUATION_FAILS_TICK")
    print("PASS the tick continues a stopped title, twice at most", flush=True)


CHECKS = {
    "no-speech": check_no_speech,
    "window-plan": check_window_plan,
    "batch-size": check_batch_size,
    "continue": check_continue,
    "tick": check_tick_continuation,
}


@contextlib.contextmanager
def earlier_behaviour(name):
    """Undo one fix in memory."""
    with contextlib.ExitStack() as stack:
        if name == "no-speech":
            stack.enter_context(patched(
                tick, FullTitleASRNoSpeechError=type("Unused", (Exception,), {})))
        elif name == "window-plan":
            stack.enter_context(patched(
                private_batch, PLANNED_WINDOW_SECONDS=120,
                _expected_codex_calls_after_targeted_asr=lambda _count: 128))
        elif name == "batch-size":
            stack.enter_context(patched(
                private_batch,
                V2D_PRIVATE_GROUP_BATCH_PROMPT_BYTES=v2d.V2D_DEFAULT_GROUP_BATCH_PROMPT_BYTES))
        else:
            stack.enter_context(patched(private_batch, is_continuable_limit=lambda _r: False))
            stack.enter_context(patched(tick_guard, is_continuable_limit=lambda _r: False))
        yield


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--only" and sys.argv[2] in CHECKS:
        CHECKS[sys.argv[2]]()
        return
    if len(sys.argv) == 3 and sys.argv[1] == "--control" and sys.argv[2] in CHECKS:
        name = sys.argv[2]
        with earlier_behaviour(name):
            try:
                CHECKS[name]()
            except Exception as error:  # noqa: BLE001 - the control has to fail
                print(f"CONTROL {name} FAILS AS EXPECTED: {type(error).__name__}: {str(error)[:120]}")
                return
        raise SystemExit(f"CONTROL {name} DID NOT FAIL")
    for check in CHECKS.values():
        check()
    print("S11_LIMITS_SMOKE=PASS")


if __name__ == "__main__":
    main()
