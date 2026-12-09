from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from runpy import run_path
import sqlite3
from tempfile import TemporaryDirectory

from teddy_subtitle_status import build_status_snapshot


def write_generation_status(path, *, status, updated_at, counts,
                           current_dvd_id=None, next_dvd_id=None,
                           execution_failed_count=None,
                           execution_failed_unresolved_count=None):
    statuses = (
        "PENDING", "RUNNING", "GENERATED", "PUBLISHED",
        "FAILED_RETRYABLE", "FAILED_TERMINAL", "UNRESOLVED",
        "SKIPPED_EXISTING_KO",
    )
    service_active = status in {"running", "starting", "finishing"}
    payload = {
        "schema_version": 1,
        "updated_at": updated_at,
        "status": status,
        "service_active": service_active,
        "service_state": "active" if service_active else "inactive",
        "timer_active": False,
        "timer_state": "inactive",
        "counts": {key: counts.get(key, 0) for key in statuses},
        "current_dvd_id": current_dvd_id,
        "next_dvd_id": next_dvd_id,
        "latest_generated_dvd_id": None,
        "last_activity_at": updated_at,
    }
    if execution_failed_count is not None:
        payload["execution_failed_count"] = execution_failed_count
    if execution_failed_unresolved_count is not None:
        payload["execution_failed_unresolved_count"] = (
            execution_failed_unresolved_count
        )
    path.write_text(json.dumps(payload), encoding="utf-8")


def write_db(path, rows):
    con = sqlite3.connect(path)

    con.executescript("""
        CREATE TABLE stage12_rollout_titles (
            dvd_id TEXT PRIMARY KEY,
            status TEXT NOT NULL
        );

        CREATE TABLE stage12_rollout_events (
            event_id INTEGER PRIMARY KEY,
            dvd_id TEXT NOT NULL,
            to_status TEXT,
            transitioned_at TEXT NOT NULL
        );
    """)

    for dvd_id, status in rows:
        con.execute(
            """
            INSERT INTO stage12_rollout_titles(
                dvd_id, status
            ) VALUES (?, ?)
            """,
            (dvd_id, status),
        )

    con.execute(
        """
        INSERT INTO stage12_rollout_events(
            event_id, dvd_id, to_status, transitioned_at
        ) VALUES (1, 'AAA-001', 'PUBLISHED',
                  '1970-01-01T00:16:00+00:00')
        """
    )

    con.commit()
    con.close()


def main():
    exporter = run_path(
        "deploy/stage11-normal/stage11_generation_status_export.py"
    )
    is_execution_failure = exporter["_is_explicit_execution_failure"]
    assert is_execution_failure(
        "UNRESOLVED",
        "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_HEADROOM_LOST",
    ) is True
    assert is_execution_failure("UNRESOLVED", "UNKNOWN_REASON") is False
    assert is_execution_failure(
        "GENERATED",
        "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_HEADROOM_LOST",
    ) is False
    assert is_execution_failure("FAILED_RETRYABLE", "UNKNOWN_REASON") is True

    with TemporaryDirectory(
        prefix="subtitle-status-smoke-"
    ) as raw:
        root = Path(raw)
        db = root / "state.sqlite3"
        heartbeat = root / "runtime.json"
        generation_status = root / "generation-queue-status.json"
        review_status = root / "review-queue-status.json"

        write_db(
            db,
            (
                ("AAA-001", "PUBLISHED"),
                ("BBB-001", "PENDING"),
                ("CCC-001", "UNRESOLVED"),
            ),
        )
        review_status.write_text(
            json.dumps({
                "pending": 1, "running": 0, "visible": 2,
                "generated": 1, "held": 0, "retired": 3,
            }),
            encoding="utf-8",
        )
        write_generation_status(
            generation_status,
            status="idle",
            updated_at="1970-01-01T00:16:40+00:00",
            counts={
                "PENDING": 1, "GENERATED": 1, "PUBLISHED": 1,
                "UNRESOLVED": 1,
            },
            next_dvd_id="BBB-001",
            execution_failed_count=1,
            execution_failed_unresolved_count=1,
        )

        idle = build_status_snapshot(
            state_path=db,
            heartbeat_path=heartbeat,
            now_epoch=1000,
        )

        assert idle["status"] == "idle"
        assert idle["completed"] == 1
        assert idle["stage12_publication"]["recorded_published"] == 1
        assert idle["review_queue"]["retired"] == 3
        assert idle["remaining"] == 1
        assert idle["unresolved"] == 1
        assert idle["generation_queue"]["execution_failed_count"] == 1
        assert idle["generation_queue"]["execution_failed_unresolved_count"] == 1
        assert idle["generation_queue"]["unresolved_unclassified_count"] == 0
        assert idle["heartbeat"]["present"] is False

        review_status.write_text(
            json.dumps({
                "pending": 0, "running": 0, "visible": 0,
                "generated": 0, "held": 0,
            }),
            encoding="utf-8",
        )
        legacy_review = build_status_snapshot(
            state_path=db,
            heartbeat_path=heartbeat,
            now_epoch=1000,
        )
        assert legacy_review["review_queue"]["retired"] == 0

        heartbeat.write_text(
            json.dumps({
                "schema_version": 1,
                "runner_state": "RUNNING",
                "current_dvd_id": "BBB-001",
                "stage": "HERMES",
                "part_index": 2,
                "part_count": 5,
                "updated_at":
                    "1970-01-01T00:16:20+00:00",
            }),
            encoding="utf-8",
        )
        write_generation_status(
            generation_status,
            status="running",
            updated_at="1970-01-01T00:16:20+00:00",
            counts={"RUNNING": 1, "PUBLISHED": 1, "UNRESOLVED": 1},
            current_dvd_id="BBB-001",
        )

        running = build_status_snapshot(
            state_path=db,
            heartbeat_path=heartbeat,
            now_epoch=1000,
        )

        assert running["status"] == "running"
        assert running["current_dvd_id"] == "BBB-001"
        assert running["progress"]["part_index"] == 2
        assert running["progress"]["part_count"] == 5
        assert running["heartbeat"]["fresh"] is True

        heartbeat.write_text(
            json.dumps({
                "schema_version": 1,
                "runner_state": "RUNNING",
                "current_dvd_id": "BBB-001",
                "updated_at":
                    "1970-01-01T00:10:00+00:00",
            }),
            encoding="utf-8",
        )
        write_generation_status(
            generation_status,
            status="running",
            updated_at="1970-01-01T00:10:00+00:00",
            counts={"RUNNING": 1, "PUBLISHED": 1, "UNRESOLVED": 1},
            current_dvd_id="BBB-001",
        )

        con = sqlite3.connect(db)
        con.execute(
            """
            UPDATE stage12_rollout_titles
            SET status = 'RUNNING'
            WHERE dvd_id = 'BBB-001'
            """
        )
        con.commit()
        con.close()

        stale = build_status_snapshot(
            state_path=db,
            heartbeat_path=heartbeat,
            now_epoch=1000,
        )

        assert stale["status"] == "stale"
        assert stale["current_dvd_id"] == "BBB-001"
        assert stale["heartbeat"]["fresh"] is False

    print("SUBTITLE_STATUS_SMOKE=PASS")


if __name__ == "__main__":
    main()

