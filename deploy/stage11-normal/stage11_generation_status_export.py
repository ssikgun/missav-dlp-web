#!/usr/bin/env python3
"""Publish a minimal, allowlisted snapshot of the private Stage11 queue."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile


QUEUE_DB = Path("/var/lib/stage11-review/private-queue/queue.sqlite3")
STATUS_PATH = Path(
    "/opt/missav-dlp-web/discovery/stage12-runtime/generation-queue-status.json"
)
SERVICE_NAME = "teddy-subtitle-v2.service"
TIMER_NAME = "teddy-subtitle-v2.timer"
KNOWN_STATUSES = (
    "PENDING",
    "RUNNING",
    "GENERATED",
    "PUBLISHED",
    "FAILED_RETRYABLE",
    "FAILED_TERMINAL",
    "UNRESOLVED",
    "SKIPPED_EXISTING_KO",
)
_EXECUTION_FAILURE_UNRESOLVED_REASON_PREFIXES = (
    "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_",
)


def _unit_state(unit_name):
    try:
        result = subprocess.run(
            ["systemctl", "show", unit_name, "--property=ActiveState", "--value"],
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    return result.stdout.strip() if result.returncode == 0 else "unknown"


def _service_state():
    return _unit_state(SERVICE_NAME)


def _safe_title_id(value):
    if type(value) is not str or not 1 <= len(value) <= 80:
        return None
    if not all(char.isascii() and (char.isalnum() or char == "-") for char in value):
        return None
    return value


def _is_explicit_execution_failure(status, reason):
    if status in {"FAILED_RETRYABLE", "FAILED_TERMINAL"}:
        return True
    return (
        status == "UNRESOLVED"
        and type(reason) is str
        and any(reason.startswith(prefix)
                for prefix in _EXECUTION_FAILURE_UNRESOLVED_REASON_PREFIXES)
    )


def _snapshot():
    uri = QUEUE_DB.resolve().as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True, timeout=5) as connection:
        connection.execute("PRAGMA query_only = ON")
        counts = {status: 0 for status in KNOWN_STATUSES}
        for status, count in connection.execute(
            "SELECT status, COUNT(*) FROM stage12_rollout_titles GROUP BY status"
        ):
            if status in counts:
                counts[status] = int(count)
        reason_counts = connection.execute(
            """SELECT status, last_transition_reason, COUNT(*)
               FROM stage12_rollout_titles
               GROUP BY status, last_transition_reason"""
        ).fetchall()
        execution_failed_unresolved_count = sum(
            int(count)
            for status, reason, count in reason_counts
            if status == "UNRESOLVED"
            and _is_explicit_execution_failure(status, reason)
        )
        execution_failed_count = (
            counts["FAILED_RETRYABLE"]
            + counts["FAILED_TERMINAL"]
            + execution_failed_unresolved_count
        )
        rows = [
            {
                "dvd_id": _safe_title_id(dvd_id),
                "status": status,
                "updated_at": updated_at,
            }
            for dvd_id, status, updated_at in connection.execute(
                """SELECT dvd_id, status, updated_at
                   FROM stage12_rollout_titles
                   ORDER BY updated_at DESC, dvd_id
                   LIMIT 100"""
            )
        ]

    rows = [row for row in rows if row["dvd_id"]]
    service_state = _service_state()
    service_active = service_state in {
        "active", "activating", "reloading", "deactivating",
    }
    timer_state = _unit_state(TIMER_NAME)
    timer_active = timer_state in {
        "active", "activating", "reloading",
    }
    running = [row for row in rows if row["status"] == "RUNNING"]
    pending = [row for row in rows if row["status"] == "PENDING"]
    latest_generated = next(
        (row for row in rows if row["status"] == "GENERATED"),
        None,
    )

    if running:
        status = "running" if service_active else "stale"
    elif service_active:
        status = "starting" if pending else (
            "finishing" if latest_generated else "starting"
        )
    elif pending:
        status = "waiting" if timer_active else "unscheduled"
    elif execution_failed_count:
        status = "attention"
    else:
        status = "idle"

    most_recent = rows[0] if rows else None
    now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace(
        "+00:00", "Z"
    )
    return {
        "schema_version": 1,
        "updated_at": now,
        "status": status,
        "service_active": service_active,
        "service_state": service_state,
        "timer_active": timer_active,
        "timer_state": timer_state,
        "counts": counts,
        "execution_failed_count": execution_failed_count,
        "execution_failed_unresolved_count": execution_failed_unresolved_count,
        "current_dvd_id": running[0]["dvd_id"] if running else None,
        "next_dvd_id": pending[0]["dvd_id"] if pending else None,
        "latest_generated_dvd_id": (
            latest_generated["dvd_id"] if latest_generated else None
        ),
        "last_activity_at": most_recent["updated_at"] if most_recent else None,
    }


def main():
    payload = _snapshot()
    STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        prefix=".generation-queue-status-",
        suffix=".tmp",
        dir=STATUS_PATH.parent,
        delete=False,
    ) as handle:
        os.chmod(handle.name, 0o644)
        json.dump(payload, handle, ensure_ascii=False, separators=(",", ":"))
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
        temporary = Path(handle.name)
    os.replace(temporary, STATUS_PATH)
    print(
        "STAGE11_DASHBOARD_STATUS",
        f"status={payload['status']}",
        f"running={payload['counts']['RUNNING']}",
        f"pending={payload['counts']['PENDING']}",
    )


if __name__ == "__main__":
    main()
