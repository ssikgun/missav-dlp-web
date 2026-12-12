"""Offline smoke for the Stage11 tick guard: stalls, retries and alerts.

Fake data only: a temp queue and discovery DB, a fake inventory, a fake
baseline, a fake Codex supervisor and a fake private batch that only moves the
temp queue. No media, model, NAS, Jellyfin, network, service or production path.
Run with ``--control`` to show the same stuck RUNNING row against the tick as it
was before the guard (expected: every tick fails).
"""
from __future__ import annotations

from datetime import timedelta
import json
import os
from pathlib import Path
import socket as socket_module
import sqlite3
import subprocess as real_subprocess
import sys
import tempfile as real_tempfile
from tempfile import TemporaryDirectory

import teddy_discovery_stage11_durable_tick as tick
import teddy_discovery_stage11_tick_guard as guard_module
import teddy_discovery_stage12_rollout as rollout_module
from teddy_discovery_asr_source import ASRSourceError
from teddy_discovery_stage11_durable_tick_smoke import _holding, _record
from teddy_discovery_stage12_inventory import Stage12HoldingsInventoryReport
from teddy_discovery_stage12_rollout import Stage12RolloutStateStore
from teddy_title_exclusion import try_acquire_title_lock

HOUR = 3600


def require(condition, marker):
    if not condition:
        raise AssertionError(marker)
    print("PASS", marker, flush=True)


class World:
    """A private temp world for the tick, with a movable clock."""

    def __init__(self, temp, holdings, *, batch=None, baseline_errors=None,
                 preflight_error=None, drain=None, alert_command=""):
        self.temp = Path(temp)
        self.holdings = {item["dvd_id"]: item for item in holdings}
        self.batch = dict(batch or {})          # title -> list of outcomes
        self.baseline_errors = dict(baseline_errors or {})
        self.preflight_error = preflight_error
        self.drain_results = drain or {}
        self.drain_calls = []
        self.batch_calls = []
        self.baseline_calls = []
        self.offset = 0
        self.alert_command = alert_command
        self.queue = self.temp / "queue"
        self.queue.mkdir(mode=0o700)
        self.run_dir = self.temp / "run"
        self.run_dir.mkdir(mode=0o700)
        self.db = self.temp / "discovery.sqlite3"
        with sqlite3.connect(self.db) as db:
            db.execute(
                "CREATE TABLE holdings(dvd_id TEXT, present INT, storage_root TEXT, "
                "parse_status TEXT, first_seen_at TEXT)"
            )
        self.store = Stage12RolloutStateStore(self.queue / "queue.sqlite3")

    # -- fixtures -------------------------------------------------------
    def discover(self, *titles):
        with sqlite3.connect(self.db) as db:
            for title in titles:
                db.execute("INSERT INTO holdings VALUES(?,?,?,?,?)",
                           (title, 1, "jav", "MATCHED", "2026-12-0" + title[-1]))

    def seed(self, title, status, *, reason="SEED", baseline=True):
        record = _record(self.holdings[title])
        self.store.initialize_from_inventory(Stage12HoldingsInventoryReport((record,)))
        if baseline:
            self.make_baseline(title)
        if status == "PENDING":
            return
        state = self.store.get(title)
        self.store.transition(title, "RUNNING", reason="STAGE11_PRIVATE_V2_CLAIM",
                              expected_from="PENDING", expected_sequence=state.transition_sequence,
                              provenance={"private_review": True})
        if status == "RUNNING":
            return
        state = self.store.get(title)
        if status == "GENERATED":
            self._generated(title, state)
            return
        self.store.transition(title, status, reason=reason, expected_from="RUNNING",
                              expected_sequence=state.transition_sequence,
                              provenance={"private_review": True})

    def _generated(self, title, state):
        self.store.transition(
            title, "GENERATED", reason="PRIVATE_PROVISIONAL_SRT_READY",
            expected_from="RUNNING", expected_sequence=state.transition_sequence,
            provenance={"private_review": True},
            artifact_path=f"/var/tmp/fake/{title}/clean-ko-v1.srt", artifact_sha256="a" * 64,
            report_path=f"/var/tmp/fake/{title}/v2d-proof-v1.json", report_sha256="b" * 64,
        )

    def make_baseline(self, title):
        path = self.queue / "baselines" / title / "baseline-asr-v1.json"
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        path.write_text("{}")

    def advance(self, seconds):
        self.offset += seconds

    def status(self, title):
        return self.store.get(title)

    def health(self):
        return json.loads((self.queue / guard_module.HEALTH_FILENAME).read_text())

    # -- one tick -------------------------------------------------------
    def tick_once(self, main=None):
        world = self

        def resolve(title):
            return dict(world.holdings[title])

        class FakeInventory:
            def __init__(self, *, holdings_loader, **_ignored):
                self.loader = holdings_loader

            def run(self):
                loaded = self.loader(None)["holdings"]
                return Stage12HoldingsInventoryReport(tuple(_record(h) for h in loaded))

        class FakeWorker:
            def __init__(self, **_ignored):
                pass

            def read_only_preflight(self):
                if world.preflight_error is not None:
                    raise world.preflight_error

        def fake_baseline_adapter(**_ignored):
            def baseline(video):
                world.baseline_calls.append(video.dvd_id)
                if video.dvd_id in world.baseline_errors:
                    raise world.baseline_errors[video.dvd_id]
                return {"fake": True}
            return baseline

        class FakeSupervisor:
            def __init__(self, argv):
                directory = Path(argv[-1])
                self.server = socket_module.socket(socket_module.AF_UNIX)
                self.server.bind(str(directory / "runner.sock"))
                self.returncode = None

            def poll(self):
                return self.returncode

            def terminate(self):
                self.server.close()
                self.returncode = 0

            def wait(self, timeout=None):
                return 0

        def fake_run(command, env=None, check=False):
            title = command[command.index("--allow-title") + 1]
            world.batch_calls.append(title)
            outcome = world.batch[title].pop(0)
            state = world.store.get(title)
            world.store.transition(title, "RUNNING", reason="STAGE11_PRIVATE_V2_CLAIM",
                                   expected_from="PENDING",
                                   expected_sequence=state.transition_sequence,
                                   provenance={"private_review": True})
            state = world.store.get(title)
            if outcome == "crash":
                return real_subprocess.CompletedProcess(command, -9)
            if outcome == "generated":
                world._generated(title, state)
                return real_subprocess.CompletedProcess(command, 0)
            world.store.transition(title, outcome, reason="CodexOutputValidationExhausted",
                                   expected_from="RUNNING",
                                   expected_sequence=state.transition_sequence,
                                   provenance={"private_review": True})
            return real_subprocess.CompletedProcess(command, 1)

        class FakeSubprocess:
            CalledProcessError = real_subprocess.CalledProcessError
            Popen = FakeSupervisor
            run = staticmethod(fake_run)

        class FakeTempfile:
            NamedTemporaryFile = staticmethod(real_tempfile.NamedTemporaryFile)

            @staticmethod
            def TemporaryDirectory(dir=None, prefix=None):
                return real_tempfile.TemporaryDirectory(dir=world.run_dir, prefix=prefix)

        def fake_drain(root, *, approved_titles, timeout_seconds=0):
            world.drain_calls.append(tuple(approved_titles))
            return {title: world.drain_results.get(title, "REVIEW_TRACK_VISIBLE")
                    for title in approved_titles}

        patched = {
            "DURABLE_PRIVATE_REVIEW_QUEUE": self.queue, "DISCOVERY_DB": self.db,
            "build_holding_resolver": lambda: resolve,
            "Stage12HoldingsInventory": FakeInventory,
            "build_subtitle_ssh_reader": lambda **_kw: None,
            "BoundedTargetedASRTransport": FakeWorker,
            "ASRMediaSourceReader": lambda **_kw: None,
            "build_baseline_adapter": fake_baseline_adapter,
            "serialize_asr_result": lambda result: b"{}",
            "subprocess": FakeSubprocess, "tempfile": FakeTempfile,
            "drain_private_review_queue": fake_drain,
        }
        saved = {name: getattr(tick, name) for name in patched if hasattr(tick, name)}
        saved_clock = guard_module.utc_now
        saved_store_clock = rollout_module._utc_now
        saved_env = {k: os.environ.get(k) for k in (
            "TEDDY_DISCOVERY_DB", "STAGE11_ADMIT_AFTER", guard_module.ALERT_COMMAND_ENV,
            "TEDDY_TITLE_LOCK_DIR")}
        saved_umask = os.umask(0o077)
        os.umask(saved_umask)
        real_clock = guard_module.utc_now
        try:
            for name, value in patched.items():
                setattr(tick, name, value)
            guard_module.utc_now = lambda: real_clock() + timedelta(seconds=world.offset)
            # The queue records times with the same moved clock as the guard.
            rollout_module._utc_now = lambda: guard_module.utc_now().isoformat(
                timespec="microseconds")
            os.environ["STAGE11_ADMIT_AFTER"] = "2026-01-01"
            os.environ[guard_module.ALERT_COMMAND_ENV] = self.alert_command
            os.environ.pop("TEDDY_TITLE_LOCK_DIR", None)
            return (main or tick.main)()
        finally:
            for name, value in saved.items():
                setattr(tick, name, value)
            guard_module.utc_now = saved_clock
            rollout_module._utc_now = saved_store_clock
            for key, value in saved_env.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
            os.umask(saved_umask)


def expect_raises(callback, exception_type):
    try:
        callback()
    except exception_type:
        return True
    return False


def scenario_stale_running():
    # A RUNNING row left by a killed run: before the guard every tick raised.
    with TemporaryDirectory(prefix="s11-guard-stale-") as temp:
        a, b = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        world = World(temp, [a, b], batch={"AAA-002": ["generated"], "AAA-001": ["generated"]})
        world.seed("AAA-001", "RUNNING")
        world.discover("AAA-001", "AAA-002")

        world.tick_once()
        require(world.status("AAA-001").status == "RUNNING" and not world.batch_calls,
                "RECENT_RUNNING_LEFT_ALONE_WITHIN_GRACE_PERIOD")

        world.advance(8 * HOUR)
        world.tick_once()
        state = world.status("AAA-001")
        require(state.status == "FAILED_RETRYABLE"
                and state.last_transition_reason == guard_module.STALE_RUNNING_REASON,
                "STALE_RUNNING_RECOVERED_TO_FAILED_RETRYABLE")
        require(world.batch_calls == ["AAA-002"] and world.status("AAA-002").status == "GENERATED",
                "NEXT_TITLE_PROCESSED_IN_SAME_TICK_AFTER_RECOVERY")
        require("stale_running:AAA-001" in world.health()["alerts"], "STALE_RUNNING_ALERT_RECORDED")

        world.advance(2 * HOUR)
        world.tick_once()
        require(world.batch_calls == ["AAA-002", "AAA-001"]
                and world.status("AAA-001").status == "GENERATED",
                "RECOVERED_TITLE_AUTO_RETRIED_AND_FINISHED")


def scenario_running_owned():
    # A RUNNING title whose lock is held by a live process is not touched.
    with TemporaryDirectory(prefix="s11-guard-owned-") as temp:
        a = _holding("AAA-001", "mp4")
        world = World(temp, [a])
        world.seed("AAA-001", "RUNNING")
        locks = world.queue / "locks"
        locks.mkdir(mode=0o700)
        held = try_acquire_title_lock("AAA-001", locks)
        try:
            world.advance(8 * HOUR)
            world.tick_once()
        finally:
            held.release()
        require(world.status("AAA-001").status == "RUNNING"
                and world.health()["consecutive_failures"] == 0
                and "running_too_long:AAA-001" not in world.health()["alerts"],
                "RUNNING_WITH_LIVE_LOCK_NOT_TOUCHED_AND_NOT_A_FAILURE")
        held = try_acquire_title_lock("AAA-001", locks)
        try:
            world.advance(2 * HOUR)
            world.tick_once()
        finally:
            held.release()
        require(world.status("AAA-001").status == "RUNNING"
                and "running_too_long:AAA-001" in world.health()["alerts"],
                "OWNED_RUNNING_PAST_NINE_HOURS_ALERTS")


def scenario_bounded_retry():
    # FAILED_RETRYABLE titles get two retries after a cooldown, then an alert.
    with TemporaryDirectory(prefix="s11-guard-retry-") as temp:
        a, ts = _holding("AAA-001", "mp4"), _holding("AAA-002", "ts")
        world = World(temp, [a, ts], batch={"AAA-001": ["FAILED_RETRYABLE"] * 3})
        world.seed("AAA-001", "FAILED_RETRYABLE", reason="CodexOutputValidationExhausted")
        world.seed("AAA-002", "PENDING", baseline=False)
        state = world.status("AAA-002")
        world.store.transition("AAA-002", "FAILED_RETRYABLE", reason="STAGE11_TICK_NON_MP4_HOLDING",
                               expected_from="PENDING", expected_sequence=state.transition_sequence,
                               provenance={"stage11_durable_tick": True})

        world.tick_once()
        require(not world.batch_calls, "NO_RETRY_BEFORE_COOLDOWN")
        world.advance(2 * HOUR)
        world.tick_once()
        require(world.batch_calls == ["AAA-001"]
                and world.status("AAA-001").status == "FAILED_RETRYABLE"
                and world.health()["consecutive_failures"] == 0,
                "FIRST_AUTO_RETRY_RAN_AND_HANDLED_FAILURE_IS_NOT_A_TICK_FAILURE")
        world.advance(2 * HOUR)
        world.tick_once()
        world.advance(2 * HOUR)
        world.tick_once()
        world.advance(2 * HOUR)
        world.tick_once()
        require(world.batch_calls == ["AAA-001", "AAA-001"],
                "AUTO_RETRY_STOPS_AFTER_TWO_TRIES")
        message = world.health()["alerts"]["needs_person"]["message"]
        require("AAA-001" in message and "AAA-002" in message,
                "NEEDS_PERSON_ALERT_LISTS_EXHAUSTED_AND_NON_RETRYABLE_TITLES")


def scenario_new_title_first():
    # A newly downloaded title goes before an old retry.
    with TemporaryDirectory(prefix="s11-guard-order-") as temp:
        a, b = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        world = World(temp, [a, b], batch={"AAA-001": ["generated"], "AAA-002": ["generated"]})
        world.seed("AAA-001", "FAILED_RETRYABLE", reason="CodexOutputValidationExhausted")
        world.discover("AAA-002")
        world.make_baseline("AAA-002")
        world.advance(2 * HOUR)
        world.tick_once()
        require(world.batch_calls == ["AAA-002"], "NEW_TITLE_BEFORE_RETRY")
        world.tick_once()
        require(world.batch_calls == ["AAA-002", "AAA-001"], "RETRY_AFTER_NEW_TITLE")


def scenario_failures_alert_and_park(alert_dir):
    # Repeated failures on one title alert after 3 ticks and set the title
    # aside after 24, so the next title can go.
    with TemporaryDirectory(prefix="s11-guard-park-") as temp:
        log = Path(alert_dir) / "alerts.log"
        script = Path(alert_dir) / "alert.sh"
        script.write_text("#!/bin/sh\n{ echo \"== $STAGE11_ALERT_KEY\"; cat; echo; } >> "
                          + str(log) + "\n")
        os.chmod(script, 0o755)
        a, b = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        world = World(temp, [a, b], baseline_errors={"AAA-001": ASRSourceError("synthetic")},
                      batch={"AAA-002": ["generated"]}, alert_command=str(script))
        world.discover("AAA-001", "AAA-002")
        for number in range(1, 3):
            require(expect_raises(world.tick_once, ASRSourceError), f"TICK_{number}_FAILS")
        require(not log.exists(), "NO_ALERT_BEFORE_THREE_FAILURES")
        expect_raises(world.tick_once, ASRSourceError)
        text = log.read_text()
        require("== tick_failing" in text and "3번 연속 실패" in text and "AAA-001" in text,
                "ALERT_COMMAND_GOT_KOREAN_MESSAGE_AFTER_THREE_FAILURES")
        size = len(text)
        expect_raises(world.tick_once, ASRSourceError)
        require(len(log.read_text()) == size, "SAME_PROBLEM_NOT_RESENT_RIGHT_AWAY")
        world.advance(7 * HOUR)
        expect_raises(world.tick_once, ASRSourceError)
        require(len(log.read_text()) > size, "ONGOING_PROBLEM_RESENT_AFTER_SIX_HOURS")
        for _ in range(6, 25):
            expect_raises(world.tick_once, ASRSourceError)
        state = world.status("AAA-001")
        require(state.status == "FAILED_RETRYABLE"
                and state.last_transition_reason == guard_module.PENDING_EXHAUSTED_REASON,
                "TITLE_SET_ASIDE_AFTER_24_FAILURES")
        world.tick_once()
        require(world.status("AAA-002").status == "GENERATED", "NEXT_TITLE_RUNS_AFTER_SET_ASIDE")
        require("다시 정상" in log.read_text(), "RECOVERY_MESSAGE_SENT")


def scenario_infra_not_parked():
    # A shared-machinery failure (GPU worker preflight) alerts but never sets
    # titles aside, since the next title would fail the same way.
    with TemporaryDirectory(prefix="s11-guard-infra-") as temp:
        a = _holding("AAA-001", "mp4")
        world = World(temp, [a], preflight_error=OSError("synthetic worker down"))
        world.discover("AAA-001")
        for _ in range(30):
            expect_raises(world.tick_once, OSError)
        require(world.status("AAA-001").status == "PENDING"
                and "tick_failing" in world.health()["alerts"],
                "INFRA_FAILURE_ALERTS_BUT_KEEPS_TITLE_PENDING")


def scenario_batch_broke():
    # A batch that crashes and leaves RUNNING is still a tick failure (and the
    # next tick recovers it); a broken batch is not mistaken for a handled one.
    with TemporaryDirectory(prefix="s11-guard-batch-") as temp:
        a = _holding("AAA-001", "mp4")
        world = World(temp, [a], batch={"AAA-001": ["crash"]})
        world.discover("AAA-001")
        world.make_baseline("AAA-001")
        require(expect_raises(world.tick_once, real_subprocess.CalledProcessError)
                and world.status("AAA-001").status == "RUNNING",
                "CRASHED_BATCH_REPORTED_AS_TICK_FAILURE")
        world.advance(HOUR)
        world.tick_once()
        require(world.status("AAA-001").status == "FAILED_RETRYABLE", "CRASHED_BATCH_RECOVERED_NEXT_TICK")


def scenario_review_retry():
    # GENERATED titles whose review track was not published are retried with a
    # cooldown and a limit; visible ones are checked once and then left alone.
    with TemporaryDirectory(prefix="s11-guard-review-") as temp:
        a, b = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        world = World(temp, [a, b], drain={"AAA-002": "PENDING_JELLYFIN_VISIBILITY"})
        world.seed("AAA-001", "GENERATED")
        world.seed("AAA-002", "GENERATED")
        world.tick_once()
        require(world.drain_calls == [("AAA-001", "AAA-002")], "FIRST_IDLE_TICK_CHECKS_ALL_GENERATED")
        world.tick_once()
        require(len(world.drain_calls) == 1, "COOLDOWN_BETWEEN_REVIEW_RETRIES")
        for _ in range(10):
            world.advance(2 * HOUR)
            world.tick_once()
        require(all(call == ("AAA-002",) for call in world.drain_calls[1:])
                and len(world.drain_calls) == guard_module.REVIEW_RETRY_LIMIT,
                "VISIBLE_SETTLED_AND_STUCK_ONE_RETRIED_UP_TO_LIMIT")
        message = world.health()["alerts"]["needs_person"]["message"]
        require("AAA-002" in message and "AAA-001" not in message, "REVIEW_FAILURE_NEEDS_PERSON_ALERT")


def control_before_guard():
    """Show the pre-guard behaviour: one stale RUNNING row fails every tick."""
    source = real_subprocess.run(
        ["git", "show", "7e07f38:teddy_discovery_stage11_durable_tick.py"],
        capture_output=True, text=True, check=True,
    ).stdout
    namespace = {"__name__": "s11_tick_before_guard"}
    exec(compile(source, "tick_before_guard", "exec"), namespace)
    with TemporaryDirectory(prefix="s11-guard-control-") as temp:
        a, b = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        world = World(temp, [a, b])
        world.seed("AAA-001", "RUNNING")
        world.discover("AAA-001", "AAA-002")
        namespace["DURABLE_PRIVATE_REVIEW_QUEUE"] = world.queue
        failures = 0
        for _ in range(5):
            world.advance(8 * HOUR)
            try:
                namespace["main"]()
            except RuntimeError as error:
                failures += 1
                last = str(error)
        print("CONTROL_FAILED_TICKS", failures, "/ 5:", last)
        require(failures == 5 and world.status("AAA-001").status == "RUNNING",
                "CONTROL_OLD_TICK_STUCK_ON_RUNNING")


def main():
    if "--control" in sys.argv:
        control_before_guard()
        print("S11_TICK_GUARD_CONTROL=STUCK_AS_EXPECTED")
        return
    scenario_stale_running()
    scenario_running_owned()
    scenario_bounded_retry()
    scenario_new_title_first()
    with TemporaryDirectory(prefix="s11-guard-alerts-") as alert_dir:
        scenario_failures_alert_and_park(alert_dir)
    scenario_infra_not_parked()
    scenario_batch_broke()
    scenario_review_retry()
    print("S11_TICK_GUARD_SMOKE=PASS")


if __name__ == "__main__":
    main()
