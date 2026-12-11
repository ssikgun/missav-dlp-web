"""Offline smoke for the durable tick's pre-RUNNING failure handling.

Fake data only: a temp queue and discovery DB, a fake inventory, and a fake
baseline adapter. No media, model, NAS, network, service or production path.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

import teddy_discovery_stage11_durable_tick as tick
from teddy_discovery_asr import ASRValidationError
from teddy_discovery_asr_source import ASRSourceError
from teddy_discovery_asr_transcriber import _validated_canonical_video
from teddy_discovery_stage12_inventory import (
    EXISTING_KO_ABSENT,
    ELIGIBLE_NEEDS_KO,
    Stage12HoldingInventoryRecord,
    Stage12HoldingsInventoryReport,
)
from teddy_discovery_stage12_rollout import Stage12RolloutStateStore


def require(condition, marker):
    if not condition:
        raise AssertionError(marker)


class StopAfterBaseline(Exception):
    """Sentinel: the tick reached the baseline step for a healthy title."""


def _holding(dvd_id, suffix):
    family = dvd_id.rsplit("-", 1)[0]
    return {
        "holding_id": int(dvd_id.rsplit("-", 1)[1]),
        "storage_root": "jav",
        "relative_path": f"{family}/{dvd_id}/{dvd_id}.{suffix}",
        "dvd_id": dvd_id,
        "parse_status": "MATCHED",
        "parse_method": "smoke",
        "size_bytes": 100,
        "mtime_ns": 200,
        "present": 1,
    }


def _record(holding):
    path = holding["relative_path"]
    return Stage12HoldingInventoryRecord(
        dvd_id=holding["dvd_id"],
        holding_id=holding["holding_id"],
        holding_identity="jav:" + path,
        media_path_identity=path,
        source_size_bytes=holding["size_bytes"],
        source_mtime_ns=holding["mtime_ns"],
        existing_ko=EXISTING_KO_ABSENT,
        eligibility=ELIGIBLE_NEEDS_KO,
        reason="NO_CANONICAL_KO_SRT",
    )


class Harness:
    """Patch the tick's module globals to a private temp world."""

    def __init__(self, temp, holdings, baseline_errors=None):
        self.temp = Path(temp)
        self.holdings = {item["dvd_id"]: item for item in holdings}
        self.baseline_errors = dict(baseline_errors or {})
        self.baseline_calls = []
        self.queue = self.temp / "queue"
        self.queue.mkdir(mode=0o700)
        self.db = self.temp / "discovery.sqlite3"
        with sqlite3.connect(self.db) as db:
            db.execute(
                "CREATE TABLE holdings(dvd_id TEXT, present INT, storage_root TEXT, "
                "parse_status TEXT, first_seen_at TEXT)"
            )
            for index, item in enumerate(holdings):
                db.execute(
                    "INSERT INTO holdings VALUES(?,?,?,?,?)",
                    (item["dvd_id"], 1, "jav", "MATCHED", f"2026-12-0{index + 1}"),
                )
        self.store = Stage12RolloutStateStore(self.queue / "queue.sqlite3")

    def tick_once(self):
        harness = self

        def resolve(title):
            return dict(harness.holdings[title])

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
                harness.preflights = getattr(harness, "preflights", 0) + 1

        def fake_baseline_adapter(**_ignored):
            def baseline(video):
                harness.baseline_calls.append(video.dvd_id)
                # The real transcriber validates the canonical MP4 before any
                # source copy; reuse that exact validation here.
                _validated_canonical_video(video)
                if video.dvd_id in harness.baseline_errors:
                    raise harness.baseline_errors[video.dvd_id]
                raise StopAfterBaseline(video.dvd_id)
            return baseline

        class ForbiddenSubprocess:
            def __getattr__(self, name):
                raise AssertionError("tick must not start a supervisor in this smoke")

        saved = {
            name: getattr(tick, name)
            for name in (
                "DURABLE_PRIVATE_REVIEW_QUEUE", "DISCOVERY_DB", "build_holding_resolver",
                "Stage12HoldingsInventory", "build_subtitle_ssh_reader",
                "BoundedTargetedASRTransport", "ASRMediaSourceReader",
                "build_baseline_adapter", "subprocess",
            )
        }
        saved_env = {k: os.environ.get(k) for k in ("TEDDY_DISCOVERY_DB", "STAGE11_ADMIT_AFTER")}
        saved_umask = os.umask(0o077)
        os.umask(saved_umask)
        try:
            tick.DURABLE_PRIVATE_REVIEW_QUEUE = self.queue
            tick.DISCOVERY_DB = self.db
            tick.build_holding_resolver = lambda: resolve
            tick.Stage12HoldingsInventory = FakeInventory
            tick.build_subtitle_ssh_reader = lambda **_kw: None
            tick.BoundedTargetedASRTransport = FakeWorker
            tick.ASRMediaSourceReader = lambda **_kw: None
            tick.build_baseline_adapter = fake_baseline_adapter
            tick.subprocess = ForbiddenSubprocess()
            os.environ["STAGE11_ADMIT_AFTER"] = "2026-01-01"
            return tick.main()
        finally:
            for name, value in saved.items():
                setattr(tick, name, value)
            for key, value in saved_env.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
            os.umask(saved_umask)

    def status(self, title):
        return self.store.get(title)


def _expect(callback, exception_type, marker):
    try:
        callback()
    except exception_type:
        return
    raise AssertionError(marker)


def main():
    # 1. A title that is already PENDING and fails the baseline step before
    #    RUNNING (the stuck state of the older tick) is parked, not retried
    #    forever, and the next tick admits the next title.
    with TemporaryDirectory(prefix="s11-tick-stuck-") as temp:
        ts, ok = _holding("AAA-001", "ts"), _holding("AAA-002", "mp4")
        harness = Harness(temp, [ts, ok])
        harness.store.initialize_from_inventory(Stage12HoldingsInventoryReport((_record(ts),)))
        require(harness.status("AAA-001").status == "PENDING", "FIXTURE_TS_PENDING")
        harness.tick_once()
        state = harness.status("AAA-001")
        provenance = json.loads(state.last_transition_provenance_json)
        require(
            state.status == "FAILED_RETRYABLE"
            and state.last_transition_reason == "STAGE11_TICK_NON_MP4_HOLDING"
            and provenance["phase"] == "before_running"
            and provenance["video_format"] == "ts"
            and not harness.baseline_calls and not getattr(harness, "preflights", 0),
            "PENDING_TS_PARKED_BEFORE_PREFLIGHT_AND_BASELINE",
        )
        _expect(harness.tick_once, StopAfterBaseline, "NEXT_TITLE_ADMITTED_AND_REACHES_BASELINE")
        require(
            harness.baseline_calls == ["AAA-002"]
            and harness.status("AAA-002").status == "PENDING"
            and harness.status("AAA-001").status == "FAILED_RETRYABLE"
            and harness.status("AAA-001").transition_sequence == state.transition_sequence,
            "PARKED_TITLE_NOT_REPICKED_AND_NEXT_ADMITTED",
        )

    # 2. Admission guard: a fresh .ts discovery is recorded (visible) and parked
    #    immediately; the following title is admitted on the next tick.
    with TemporaryDirectory(prefix="s11-tick-admission-") as temp:
        ts, ok = _holding("AAA-001", "ts"), _holding("AAA-002", "mp4")
        harness = Harness(temp, [ts, ok])
        harness.tick_once()
        require(
            harness.status("AAA-001").status == "FAILED_RETRYABLE"
            and harness.status("AAA-001").last_transition_reason == "STAGE11_TICK_NON_MP4_HOLDING"
            and not harness.baseline_calls,
            "ADMISSION_PARKS_NON_MP4_WITHOUT_BASELINE",
        )
        _expect(harness.tick_once, StopAfterBaseline, "NEXT_TITLE_ADMITTED_AFTER_ADMISSION_GUARD")
        require(harness.baseline_calls == ["AAA-002"], "ONLY_HEALTHY_TITLE_REACHES_BASELINE")

    # 3. A deterministic title-scoped baseline failure on an .mp4 title is also
    #    parked as FAILED_RETRYABLE with the error type in the reason.
    with TemporaryDirectory(prefix="s11-tick-baseline-error-") as temp:
        bad, ok = _holding("AAA-001", "mp4"), _holding("AAA-002", "mp4")
        harness = Harness(temp, [bad, ok], {"AAA-001": ASRValidationError("synthetic invalid source")})
        harness.tick_once()
        state = harness.status("AAA-001")
        provenance = json.loads(state.last_transition_provenance_json)
        require(
            state.status == "FAILED_RETRYABLE"
            and state.last_transition_reason == "STAGE11_TICK_BASELINE_REJECTED_ASRValidationError"
            and provenance["error_type"] == "ASRValidationError"
            and harness.baseline_calls == ["AAA-001"],
            "TITLE_SCOPED_BASELINE_FAILURE_PARKED",
        )
        _expect(harness.tick_once, StopAfterBaseline, "NEXT_TITLE_ADMITTED_AFTER_BASELINE_FAILURE")
        require(harness.baseline_calls == ["AAA-001", "AAA-002"], "PARKED_BASELINE_FAILURE_NOT_REPICKED")

    # 4. A transient/infrastructure failure (source/transport) is NOT parked:
    #    the title stays PENDING and the error still surfaces so the next tick
    #    retries it, exactly as before.
    with TemporaryDirectory(prefix="s11-tick-transient-") as temp:
        item = _holding("AAA-001", "mp4")
        harness = Harness(temp, [item], {"AAA-001": ASRSourceError("synthetic transient source failure")})
        _expect(harness.tick_once, ASRSourceError, "TRANSIENT_FAILURE_STILL_RAISES")
        require(harness.status("AAA-001").status == "PENDING", "TRANSIENT_FAILURE_KEEPS_PENDING")
        _expect(harness.tick_once, ASRSourceError, "TRANSIENT_FAILURE_RETRIED_NEXT_TICK")
        require(harness.baseline_calls == ["AAA-001", "AAA-001"], "TRANSIENT_RETRY_COUNT")

    print("S11_DURABLE_TICK_PRE_RUNNING_SMOKE=PASS")


if __name__ == "__main__":
    main()
