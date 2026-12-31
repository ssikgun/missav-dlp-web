"""Reopen one title that our own re-transcription error put on hold, once.

    python -B -m teddy_discovery_stage11_reopen --title DVD-ID \\
        --authorization "who asked for it and when"            # checks only
    ... --backup-dir /new/private/folder --apply                # does it

Without ``--apply`` nothing is changed. The title goes on from its stored
answers at the next subtitle tick; nothing is started here. Only the exact
reasons in ``REOPENABLE_EXECUTION_ERRORS`` qualify, each title once, and the
held event stays in the queue history.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sqlite3
import stat

import teddy_discovery_stage11_controller as controller
from teddy_discovery_stage11_live_adapters import build_holding_resolver
from teddy_discovery_stage11_private_batch import (
    _count_codex_attempt_evidence, _resume_claim_sequence,
)
from teddy_discovery_stage12_rollout import (
    STATE_PENDING, STATE_RUNNING, Stage12RolloutStateStore,
)
from teddy_title_exclusion import try_acquire_title_lock


CHECKPOINTS = "targeted-asr-window-checkpoints"


def _private_dir(path):
    info = path.lstat()
    if (path.resolve() != path or not stat.S_ISDIR(info.st_mode)
            or info.st_uid != os.geteuid() or stat.S_IMODE(info.st_mode) != 0o700):
        raise ValueError("Expected the stored private claim directories")
    return path


def _backup_queue(database, backup_dir):
    """Write a consistent copy of the queue into a new private folder."""
    folder = Path(backup_dir)
    if not folder.is_absolute():
        raise ValueError("The backup folder must be an absolute path")
    folder.mkdir(mode=0o700)
    target = folder / "queue.sqlite3"
    source = sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)
    copy = sqlite3.connect(target)
    try:
        source.backup(copy)
        if copy.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("The queue backup is not intact")
    finally:
        copy.close()
        source.close()
    os.chmod(target, 0o600)
    return target


def reopen(root, title, *, authorization, holding_resolver, backup_dir=None, apply=False):
    """Check everything, then (only with ``apply``) back up and reopen."""
    root = Path(root).absolute()
    database = root / "queue.sqlite3"
    if not database.is_file():
        raise ValueError("The private queue is missing")
    if apply and backup_dir is None:
        raise ValueError("Reopening needs a new backup folder")
    store = Stage12RolloutStateStore(database)
    busy = [row.dvd_id for row in store.list_states()
            if row.status in {STATE_PENDING, STATE_RUNNING}]
    if busy:
        raise ValueError("Another title is waiting or running; try again when the queue is idle")
    locks = root / "locks"
    locks.mkdir(mode=0o700, exist_ok=True)
    lock = try_acquire_title_lock(title, locks)
    if not lock.acquired:
        raise ValueError("The title is in use")
    try:
        state = store.get(title)
        video, snapshot = controller._resolve_holding(title, holding_resolver)
        request = dict(
            expected_sequence=state.transition_sequence,
            expected_reason=state.last_transition_reason,
            media_path_identity=video.relative_path,
            holding_identity="jav:" + video.relative_path,
            source_size_bytes=snapshot.source_size,
            source_mtime_ns=snapshot.source_mtime_ns,
            authorization=authorization,
        )
        store.reopen_unresolved_execution_error(title, dry_run=True, **request)

        claim = json.loads(state.last_transition_provenance_json)["resume_claim_sequence"]
        job = _private_dir(root / title / str(claim))
        staging = _private_dir(job / "staging")
        if any(_private_dir(job / "output").iterdir()):
            raise ValueError("The held claim already has output")
        baseline = controller.parse_asr_result_bytes(controller._read_private_file(
            job / controller.BASELINE_ASR_FILENAME, max_bytes=controller.MAX_ASR_ARTIFACT_BYTES,
        ))
        answers, _ = _count_codex_attempt_evidence(staging)
        summary = {
            "title": title,
            "held_reason": state.last_transition_reason,
            "held_sequence": state.transition_sequence,
            "claim_sequence": claim,
            "stored_codex_answers": answers,
            "stored_windows": sum(1 for _ in (staging / CHECKPOINTS).rglob("*.json")),
            "last_speech_end_ms": baseline.segments[-1].end_ms,
            "applied": False,
        }
        if not apply:
            return summary
        summary["backup"] = str(_backup_queue(database, backup_dir))
        reopened = store.reopen_unresolved_execution_error(title, **request)
        if _resume_claim_sequence(store, title, reopened) != claim:
            raise RuntimeError("The reopened title lost its claim")
        summary.update(applied=True, status=reopened.status,
                       sequence=reopened.transition_sequence)
        return summary
    finally:
        lock.release()


def main():
    from teddy_discovery_stage12_bulk_runner import DISCOVERY_DB
    from teddy_discovery_stage12_review_track import DURABLE_PRIVATE_REVIEW_QUEUE

    parser = argparse.ArgumentParser(description="Reopen one held Stage11 title, once")
    parser.add_argument("--title", required=True)
    parser.add_argument("--authorization", required=True)
    parser.add_argument("--backup-dir")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    summary = reopen(
        DURABLE_PRIVATE_REVIEW_QUEUE, args.title, authorization=args.authorization,
        holding_resolver=build_holding_resolver(
            environ=dict(os.environ, TEDDY_DISCOVERY_DB=str(DISCOVERY_DB))),
        backup_dir=args.backup_dir, apply=args.apply,
    )
    print(json.dumps(summary, ensure_ascii=False, indent=1), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
