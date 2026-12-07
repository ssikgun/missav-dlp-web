"""Export allowlisted Review queue counts through the existing runtime mount."""
from __future__ import annotations

import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from teddy_discovery_stage12_review_receipts import (
    REVIEW_QUEUE_ROOT,
    ReviewReceiptError,
    review_queue_counts,
)


QUEUE_DB = REVIEW_QUEUE_ROOT / "queue.sqlite3"
STATUS_PATH = Path(
    "/opt/missav-dlp-web/discovery/stage12-runtime/review-queue-status.json"
)


def _write_status(payload: dict) -> None:
    STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", prefix=".review-queue-status-",
        suffix=".tmp", dir=STATUS_PATH.parent, delete=False,
    ) as handle:
        os.chmod(handle.name, 0o644)
        json.dump(payload, handle, ensure_ascii=False, separators=(",", ":"))
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
        temporary = Path(handle.name)
    os.replace(temporary, STATUS_PATH)


def main() -> int:
    try:
        payload = review_queue_counts(QUEUE_DB, REVIEW_QUEUE_ROOT)
    except (OSError, ReviewReceiptError):
        payload = {"status": "unavailable"}
    _write_status(payload)
    print(
        "STAGE11_REVIEW_STATUS",
        "status=" + str(payload.get("status", "available")),
        "visible=" + str(payload.get("visible", 0)),
        "retired=" + str(payload.get("retired", 0)),
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

