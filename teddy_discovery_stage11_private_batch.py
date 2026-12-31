"""Run an approved Stage11 V2 batch on a private copy of the rollout queue."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import stat
import time

from teddy_discovery_asr import ASRError
from teddy_discovery_codex_cli import CodexCLIError, DEFAULT_SOCKET_PATH
import teddy_discovery_stage11_controller as controller
from teddy_discovery_stage11_codex_profile import stage11_codex_settings
from teddy_discovery_stage11_ja_master import build_ja_master_review_set
from teddy_discovery_stage11_normal_mode import NativeNormalFirstPass
from teddy_discovery_stage11_tick_guard import is_continuable_limit
from teddy_discovery_stage11_utterance_groups import build_utterance_review_plan
from teddy_discovery_stage11_v2d import (
    V2D_MAX_PROMPT_BYTES, V2D_PRIVATE_GROUP_BATCH_PROMPT_BYTES,
    V2DError, V2DExecutionLimits, V2DLimitStop, _ACTIVE_V2D_BUDGET,
    build_v2d_targeted_asr_adapter, run_v2d_pipeline,
)
from teddy_discovery_stage12_batch import select_pending_batch
from teddy_discovery_stage12_rollout import (
    REOPENABLE_EXECUTION_ERRORS,
    STAGE11_EXECUTION_ERROR_REOPENED,
    STATE_FAILED_RETRYABLE,
    STATE_GENERATED,
    STATE_PENDING,
    STATE_RUNNING,
    STATE_UNRESOLVED,
    Stage12RolloutStateStore,
)
from teddy_title_exclusion import BUSY, try_acquire_title_lock

GROUP_BATCH_POLICY_FILENAME = "group-batch-policy-v1.json"
# Time planned for one targeted window. Measured windows took 8 to 21 seconds
# including the shared source copy; the request timeout still stops a hung one.
PLANNED_WINDOW_SECONDS = 60


def _expected_codex_calls_after_targeted_asr(segment_count):
    """Upper estimate of the Codex calls left after targeted re-transcription.

    Those are the second adjudication, translation in shards of 32 lines and
    the review. Finished titles needed 14 calls for 215 baseline segments, 27
    for 417 and 37 for 713; this gives 23, 33 and 48.
    """
    return 12 + math.ceil(segment_count / 20)


def _write_group_batch_policy(job):
    _write_private_json_once(Path(job) / GROUP_BATCH_POLICY_FILENAME, {
        "schema_version": 1, "prompt_limit_bytes": V2D_PRIVATE_GROUP_BATCH_PROMPT_BYTES,
    })


def _read_group_batch_policy(job):
    """Batch target of an existing claim, or None for the earlier default.

    Stored receipts belong to one exact packing. A continuation has to pack
    the groups the same way or it would pay for all of them again.
    """
    path = Path(job) / GROUP_BATCH_POLICY_FILENAME
    if not (path.exists() or path.is_symlink()):
        return None
    value = json.loads(controller._read_private_file(path, max_bytes=4096))
    if (type(value) is not dict or set(value) != {"schema_version", "prompt_limit_bytes"}
            or value["schema_version"] != 1
            or type(value["prompt_limit_bytes"]) is not int
            or not 1 <= value["prompt_limit_bytes"] <= V2D_MAX_PROMPT_BYTES):
        raise ValueError("Private group batch policy is invalid")
    return value["prompt_limit_bytes"]


def _resume_claim_sequence(store, title, terminal_state, *, allow_targeted_asr_hold=False):
    reopened = (
        terminal_state.status == STATE_FAILED_RETRYABLE
        and terminal_state.last_transition_reason == STAGE11_EXECUTION_ERROR_REOPENED
    )
    failed = reopened or (
        terminal_state.status == STATE_FAILED_RETRYABLE
        and (terminal_state.last_transition_reason in {
            "Stage11ControllerValidationError", "CodexOutputValidationExhausted",
            "STAGE11_PRIVATE_V2_INTERRUPTED_REVIEW",
        } or is_continuable_limit(terminal_state.last_transition_reason))
    )
    targeted_hold = (
        allow_targeted_asr_hold
        and terminal_state.status == STATE_UNRESOLVED
        and terminal_state.last_transition_reason in {
            "TARGETED_ASR_ADAPTER_UNAVAILABLE",
            "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_HEADROOM_LOST",
            "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_STATUS_UNVERIFIED",
        }
    )
    # A reopened title has one more event: run, hold, reopen.
    run_offset = 2 if reopened else 1
    if (not (failed or targeted_hold) or terminal_state.transition_sequence < run_offset + 1):
        raise ValueError("Private Stage11 state is not eligible for exact-stage continuation")

    connection = store._connect()
    try:
        terminal = connection.execute(
            "SELECT from_status,to_status,transition_sequence,reason,provenance_json "
            "FROM stage12_rollout_events WHERE dvd_id=? AND transition_sequence=?",
            (title, terminal_state.transition_sequence),
        ).fetchone()
        prior_run = connection.execute(
            "SELECT from_status,to_status,transition_sequence,reason,provenance_json "
            "FROM stage12_rollout_events WHERE dvd_id=? AND transition_sequence=?",
            (title, terminal_state.transition_sequence - run_offset),
        ).fetchone()
        held = connection.execute(
            "SELECT to_status,reason FROM stage12_rollout_events "
            "WHERE dvd_id=? AND transition_sequence=?",
            (title, terminal_state.transition_sequence - 1),
        ).fetchone() if reopened else None
    finally:
        connection.close()

    if (terminal is None or terminal[1] != terminal_state.status
            or terminal[3] != terminal_state.last_transition_reason):
        raise ValueError("Private terminal event differs from the current title state")
    if reopened and (held is None or held[0] != STATE_UNRESOLVED
                     or held[1] not in REOPENABLE_EXECUTION_ERRORS):
        raise ValueError("The reopened title was not held by an execution error")
    if (prior_run is None or prior_run[1] != STATE_RUNNING
            or prior_run[3] not in {"STAGE11_PRIVATE_V2_CLAIM", "STAGE11_PRIVATE_V2_RESUME"}):
        raise ValueError("The terminal private title has no resumable V2 claim")
    try:
        terminal_provenance = json.loads(terminal[4])
        provenance = json.loads(prior_run[4])
    except (TypeError, ValueError, json.JSONDecodeError) as error:
        raise ValueError("The private continuation provenance is invalid") from error
    if terminal_provenance.get("private_review") is not True or provenance.get("private_review") is not True:
        raise ValueError("Private review provenance is missing")
    claim_sequence = provenance.get("resume_claim_sequence", prior_run[2])
    if type(claim_sequence) is not int or claim_sequence < 1:
        raise ValueError("The prior private claim sequence is invalid")

    connection = store._connect()
    try:
        origin = connection.execute(
            "SELECT to_status,reason,provenance_json FROM stage12_rollout_events "
            "WHERE dvd_id=? AND transition_sequence=?",
            (title, claim_sequence),
        ).fetchone()
    finally:
        connection.close()
    if origin is None or origin[0] != STATE_RUNNING or origin[1] != "STAGE11_PRIVATE_V2_CLAIM":
        raise ValueError("The original private claim event is missing")
    try:
        origin_provenance = json.loads(origin[2])
    except (TypeError, ValueError, json.JSONDecodeError) as error:
        raise ValueError("The original private claim provenance is invalid") from error
    if origin_provenance.get("private_review") is not True:
        raise ValueError("The original claim is not private")
    if provenance.get("resume_claim_sequence", prior_run[2]) != claim_sequence:
        raise ValueError("The original claim identity changed")
    return claim_sequence


def _write_private_json_once(path, value):
    path = Path(path)
    parent = path.parent
    parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if (parent.resolve() != parent or stat.S_IMODE(parent.stat().st_mode) != 0o700
            or parent.stat().st_uid != os.geteuid()):
        raise ValueError("Private continuation ledger directory is invalid")
    raw = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False,
    ).encode("utf-8")
    if not 0 < len(raw) <= 64 * 1024:
        raise ValueError("Private continuation record exceeds its bound")
    descriptor = os.open(
        path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600,
    )
    try:
        os.fchmod(descriptor, 0o600)
        with os.fdopen(descriptor, "wb", closefd=True) as stream:
            descriptor = -1
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        if descriptor >= 0:
            os.close(descriptor)
    directory_fd = os.open(parent, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)


def _count_codex_attempt_evidence(staging):
    staging = Path(staging)
    receipts = sum(1 for item in staging.rglob("*.receipt.json") if item.is_file() and not item.is_symlink())
    timeouts = sum(1 for item in staging.rglob("*-timeout-split.json") if item.is_file() and not item.is_symlink())
    return receipts, timeouts


def _validate_private_continuation_budget(root, title, claim_sequence, limits, *, gpu_hold=False):
    root = Path(root)
    path = root / ("private-v2-budget-gpu.json" if gpu_hold else "private-v2-budget-v8.json")
    info = path.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
            or info.st_uid != os.geteuid() or stat.S_IMODE(info.st_mode) != 0o600
            or path.resolve() != path):
        raise ValueError("Private continuation budget ledger is invalid")
    raw = controller._read_private_file(path, max_bytes=16 * 1024)
    value = json.loads(raw)
    expected = {
        "schema_version", "title", "claim_sequence",
        "total_codex_attempt_cap", "pre_staging_codex_attempts",
        "authorized_wall_seconds", "authorized_continuation_runs",
    }
    if type(value) is not dict or set(value) != expected:
        raise ValueError("Private continuation budget fields differ")
    if (value["schema_version"] != 1 or value["title"] != title
            or value["claim_sequence"] != claim_sequence
            or type(value["total_codex_attempt_cap"]) is not int
            or type(value["pre_staging_codex_attempts"]) is not int
            or type(value["authorized_wall_seconds"]) is not int
            or type(value["authorized_continuation_runs"]) is not int
            or value["authorized_continuation_runs"] != (1 if gpu_hold else 8)):
        raise ValueError("Private continuation budget is detached from this claim")
    staging = root / title / str(claim_sequence) / "staging"
    receipts, timeouts = _count_codex_attempt_evidence(staging)
    used = value["pre_staging_codex_attempts"] + receipts + timeouts
    remaining = value["total_codex_attempt_cap"] - used
    if remaining < 1 or limits.max_codex_attempts > remaining:
        raise ValueError("Requested Codex attempts exceed the title's remaining allowance")
    if limits.max_wall_seconds > value["authorized_wall_seconds"]:
        raise ValueError("Requested wall time exceeds the one-run continuation authorization")
    ledger = root / title / str(claim_sequence) / "private-continuations"
    previous_runs = _prior_resumable_continuations(
        ledger, allow_checkpointed_targeted=True,
    )
    if previous_runs >= value["authorized_continuation_runs"]:
        raise ValueError("The authorized private continuation has already been consumed")
    return {
        "previous_codex_attempts": used,
        "remaining_codex_attempts": remaining,
        "wall_seconds_cap": value["authorized_wall_seconds"],
    }


def _build_private_targeted_asr_runner(
    root, holding_resolver, *, codex_timeout_seconds,
    checkpoint_reuse_only=False, worker_config_path=None,
):
    """Build the bounded VM122 Whisper adapter with a title-local deadline."""
    from teddy_discovery_asr_bounded_worker import BoundedTargetedASRTransport
    from teddy_discovery_asr_source import ASRMediaSourceReader, ASR_MEDIA_TEMP_RESERVE_BYTES
    # Reuse only canonical NAS source coordinates; do not build a CT120/Hermes bridge.
    from teddy_discovery_stage12_bulk_runner import NAS

    minimum_window_timeout = 120
    maximum_window_timeout = 900
    source_copy_reserve = 1800
    finalization_reserve = 600
    planning_margin = 60
    timeout_choices = []
    source_provider = ASRMediaSourceReader(
        host=NAS["nas_host"],
        user=NAS["nas_user"],
        key=NAS["nas_key"],
        known_hosts=NAS["nas_known_hosts"],
        library_root=NAS["nas_library_root"],
        temp_root=str(Path(root) / "targeted-asr-media"),
        require_disk_backed=True,
        reserve_bytes=ASR_MEDIA_TEMP_RESERVE_BYTES,
    )
    transport = BoundedTargetedASRTransport(
        request_timeout_seconds=maximum_window_timeout,
        **({"config_path": worker_config_path} if worker_config_path is not None else {}),
    )

    expected_codex_calls = None

    def post_asr_reserve_seconds():
        budget = _ACTIVE_V2D_BUDGET.get()
        if budget is None:
            return 0
        remaining_attempts = max(
            0, budget.limits.max_codex_attempts - budget.codex_attempts,
        )
        if expected_codex_calls is not None:
            remaining_attempts = min(remaining_attempts, expected_codex_calls)
        return remaining_attempts * codex_timeout_seconds + finalization_reserve

    base_runner = build_v2d_targeted_asr_adapter(
        holding_resolver=holding_resolver,
        source_provider=source_provider,
        targeted_transport=transport,
        post_targeted_asr_reserve_seconds_provider=post_asr_reserve_seconds,
        planned_window_seconds=PLANNED_WINDOW_SECONDS,
    )

    def select_window_timeout(window_count):
        budget = _ACTIVE_V2D_BUDGET.get()
        if budget is None:
            raise V2DLimitStop("TARGETED_ASR_SHARED_BUDGET_UNAVAILABLE")
        if type(window_count) is not int or window_count < 1:
            raise V2DLimitStop("TARGETED_ASR_WINDOW_COUNT_INVALID")
        post_reserve = post_asr_reserve_seconds()
        available = math.floor(
            budget.remaining() - post_reserve
            - source_copy_reserve - planning_margin
        )
        # A window may use its full timeout only while the others stay near the
        # planned time, so the session needs the planned total and room for one
        # full timeout, not every window's timeout at once.
        timeout = min(maximum_window_timeout,
                      max(minimum_window_timeout, available // window_count))
        needed = max(minimum_window_timeout, window_count * PLANNED_WINDOW_SECONDS)
        if available < needed:
            timeout_choices.append({
                "window_count": window_count,
                "request_timeout_seconds": None,
                "reason_code": "TARGETED_ASR_WINDOW_COUNT_EXCEEDS_BUDGET",
            })
            raise V2DLimitStop("TARGETED_ASR_WINDOW_COUNT_EXCEEDS_BUDGET")
        transport.request_timeout_seconds = float(timeout)
        timeout_choices.append({
            "window_count": window_count,
            "request_timeout_seconds": int(timeout),
            "post_asr_reserve_seconds": post_reserve,
            "source_copy_reserve_seconds": source_copy_reserve,
            "planning_margin_seconds": planning_margin,
        })

    def targeted(asr_result, plan):
        nonlocal expected_codex_calls
        expected_codex_calls = _expected_codex_calls_after_targeted_asr(
            len(asr_result.segments),
        )
        pending_windows = base_runner.pending_window_count(asr_result, plan)
        if checkpoint_reuse_only and pending_windows:
            raise V2DHold("TARGETED_ASR_CHECKPOINTS_INCOMPLETE")
        if pending_windows:
            select_window_timeout(pending_windows)
        return base_runner(asr_result, plan)

    def targeted_external_ja(request):
        if checkpoint_reuse_only:
            raise V2DHold("TARGETED_ASR_REUSE_ONLY_EXTERNAL_JA_UNCHECKPOINTED")
        select_window_timeout(len(request.windows))
        return base_runner.targeted_external_ja(request)

    def targeted_outside_span(plan):
        if checkpoint_reuse_only:
            raise V2DHold("TARGETED_ASR_REUSE_ONLY_OUTSIDE_SPAN_UNCHECKPOINTED")
        select_window_timeout(len(plan.windows))
        return base_runner.targeted_outside_span(plan)

    targeted.runtime_identity = base_runner.runtime_identity
    targeted.engine_version = base_runner.engine_version
    targeted.bounded_worker_lifecycle = base_runner.bounded_worker_lifecycle
    targeted.targeted_external_ja = targeted_external_ja
    targeted.targeted_outside_span = targeted_outside_span
    targeted.timeout_choices = timeout_choices
    targeted.checkpoint_reuse_only = bool(checkpoint_reuse_only)
    targeted.pending_window_count = base_runner.pending_window_count
    targeted.configure_checkpoint_directory = base_runner.configure_checkpoint_directory
    return targeted, transport


def _prior_resumable_continuations(ledger, *, allow_checkpointed_targeted=False):
    ledger = Path(ledger)
    if not ledger.exists():
        return 0
    starts = sorted(ledger.glob("resume-*-started.json"))
    expected_title = ledger.parent.parent.name
    try:
        expected_claim = int(ledger.parent.name)
    except ValueError as error:
        raise ValueError("Private continuation ledger has no claim sequence") from error
    for started in starts:
        ordinal = started.stem.split("-")[1]
        finished = ledger / f"resume-{ordinal}-finished.json"
        if not finished.is_file() or finished.is_symlink():
            raise ValueError("A prior private continuation has no terminal record")
        started_value = json.loads(controller._read_private_file(started, max_bytes=64 * 1024))
        value = json.loads(controller._read_private_file(finished, max_bytes=64 * 1024))
        if (started_value.get("title") != expected_title
                or started_value.get("claim_sequence") != expected_claim
                or value.get("claim_sequence") != expected_claim):
            raise ValueError("A prior private continuation belongs to another claim")
        no_call_resource_stop = (
            value.get("state") == "PRIVATE_CONTINUATION_LIMIT_STOP"
            and value.get("pipeline_state") == "LIMIT_STOP"
            and value.get("reason_code") in {
                "WALL_TIME_LIMIT_BEFORE_TARGETED_ASR",
                "TARGETED_ASR_WINDOW_COUNT_EXCEEDS_BUDGET",
            }
            and value.get("codex_attempts_started") == 0
            and value.get("targeted_asr_requests_started") == 0
        )
        one_unmaterialized_targeted_failure = False
        checkpointed_targeted_evidence = False
        prior_reason = value.get("reason_code")
        prior_requests = value.get("targeted_asr_requests_started")
        reason_and_request_count_match = (
            (prior_reason in {
                "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED",
                "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_WORKER_CLEANUP_UNVERIFIED_LOCAL_LLM_API_UNVERIFIED",
            } and prior_requests == 1)
            or (
                prior_reason
                == "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_RUNTIME_LIMIT"
                and type(prior_requests) is int
                and 1 <= prior_requests <= 512
            )
            or (prior_reason == "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_TARGETEDSECONDEVIDENCERUNNERERROR"
                and prior_requests == 0)
        )
        if (value.get("state") == "PRIVATE_CONTINUATION_HOLD"
                and value.get("pipeline_state") == "HOLD"
                and reason_and_request_count_match
                and type(prior_requests) is int
                and value.get("codex_attempts_started") == 0
                and value.get("output_hashes") == {}):
            choices = value.get("targeted_asr_timeout_choices")
            if type(choices) is list and len(choices) == 1 and type(choices[0]) is dict:
                choice = choices[0]
                windows = choice.get("window_count")
                timeout = choice.get("request_timeout_seconds")
                one_unmaterialized_targeted_failure = (
                    type(windows) is int and windows > 0
                    and type(timeout) is int and 120 <= timeout <= 900
                )
        if (allow_checkpointed_targeted
                and value.get("state") == "PRIVATE_CONTINUATION_HOLD"
                and value.get("pipeline_state") == "HOLD"
                and prior_reason == "TARGETED_ASR_EVIDENCE_EMPTY_OR_NOISY"
                and type(prior_requests) is int
                and 1 <= prior_requests <= 512
                and value.get("codex_attempts_started") == 0
                and value.get("output_hashes") == {}):
            choices = value.get("targeted_asr_timeout_choices")
            checkpoint_root = ledger.parent / "staging" / "targeted-asr-window-checkpoints"
            try:
                info = checkpoint_root.lstat()
                checkpoint_files = tuple(checkpoint_root.rglob("*.json"))
                checkpointed_targeted_evidence = (
                    stat.S_ISDIR(info.st_mode)
                    and not stat.S_ISLNK(info.st_mode)
                    and info.st_uid == os.geteuid()
                    and stat.S_IMODE(info.st_mode) == 0o700
                    and type(choices) is list and len(choices) == 1
                    and type(choices[0]) is dict
                    and choices[0].get("window_count") == prior_requests
                    and type(choices[0].get("request_timeout_seconds")) is int
                    and 120 <= choices[0]["request_timeout_seconds"] <= 900
                    and len(checkpoint_files) == prior_requests
                    and all(path.is_file() and not path.is_symlink()
                            for path in checkpoint_files)
                )
            except OSError:
                checkpointed_targeted_evidence = False
        if not (no_call_resource_stop or one_unmaterialized_targeted_failure
                or checkpointed_targeted_evidence):
            raise ValueError("A prior continuation has nonresumable or materialized work")
    return len(starts)


def _start_private_continuation(
    job, *, sequence, metadata, allow_checkpointed_targeted=False,
):
    ledger = Path(job) / "private-continuations"
    ledger.mkdir(mode=0o700, exist_ok=True)
    if (ledger.resolve() != ledger or stat.S_IMODE(ledger.stat().st_mode) != 0o700
            or ledger.stat().st_uid != os.geteuid()):
        raise ValueError("Private continuation ledger is not isolated")
    prior = _prior_resumable_continuations(
        ledger, allow_checkpointed_targeted=allow_checkpointed_targeted,
    )
    if sequence != prior + 1 or sequence > 8:
        raise ValueError("Private continuation authorization is exhausted")
    path = ledger / f"resume-{sequence:04d}-started.json"
    _write_private_json_once(path, metadata)
    return ledger


def _finish_private_continuation(ledger, *, sequence, metadata):
    path = Path(ledger) / f"resume-{sequence:04d}-finished.json"
    _write_private_json_once(path, metadata)

class ReviewContinuationExecutor(NativeNormalFirstPass):
    """Require earlier language stages to replay their exact stored receipts."""

    def invoke(self, prompt, directory, label, validator, *,
               codex_settings=None, reuse_only=False):
        return super().invoke(
            prompt, directory, label, validator, codex_settings=codex_settings,
            reuse_only=reuse_only or not label.startswith(("v2d-triage", "v2d-targeted-final-review")),
        )


def run_private_batch(
    root, *, approved_titles, batch_size, limits, holding_resolver,
    baseline_transcriber, external_ja_attempt, targeted_runner=None,
    speaker_evidence_provider=None, resume_failed_title=None,
    resume_unresolved_title=None, resume_review_only=False,
):
    """Reuse the durable queue and write fresh V2 review artifacts under root."""
    root = Path(root).absolute()
    from teddy_discovery_stage12_review_track import DURABLE_PRIVATE_REVIEW_QUEUE

    info = root.lstat()
    if (root.resolve() != root
            or (root != DURABLE_PRIVATE_REVIEW_QUEUE and Path("/var/tmp") not in root.parents)
            or not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid()
            or stat.S_IMODE(info.st_mode) != 0o700):
        raise ValueError("Use an owned private job directory under /var/tmp or the durable review queue")
    db = root / "queue.sqlite3"
    info = db.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.geteuid():
        raise ValueError("Expected an isolated queue.sqlite3 copy")
    socket = Path(os.environ.get("STAGE11_CODEX_SOCKET", DEFAULT_SOCKET_PATH))
    if not socket.is_absolute() or not socket.is_socket():
        raise RuntimeError("The dedicated CT108 Codex runner socket is unavailable")
    store = Stage12RolloutStateStore(db)
    if resume_review_only and resume_failed_title is None:
        raise ValueError("Review-only continuation requires an interrupted private title")
    if resume_failed_title is not None:
        interrupted = (
            store.get(resume_failed_title).last_transition_reason
            == "STAGE11_PRIVATE_V2_INTERRUPTED_REVIEW"
        )
        if interrupted != resume_review_only:
            raise ValueError("Interrupted review must use review-only continuation")
    if sum(value is not None for value in (resume_failed_title, resume_unresolved_title)) > 1:
        raise ValueError("Select only one private continuation mode")
    if resume_failed_title is None and resume_unresolved_title is None:
        selected_titles = select_pending_batch(store, batch_size=batch_size).dvd_ids
        if not set(selected_titles).issubset(approved_titles):
            raise ValueError("Selected work includes a title outside the approved scope")
    elif resume_failed_title is not None:
        if (batch_size != 1 or resume_failed_title not in approved_titles):
            raise ValueError("Resume requires one explicitly approved private title")
        _resume_claim_sequence(store, resume_failed_title, store.get(resume_failed_title))
        selected_titles = (resume_failed_title,)
    else:
        if (batch_size != 1 or resume_unresolved_title not in approved_titles):
            raise ValueError("Held continuation requires one explicitly approved private title")
        held_state = store.get(resume_unresolved_title)
        _resume_claim_sequence(
            store, resume_unresolved_title, held_state, allow_targeted_asr_hold=True,
        )
        selected_titles = (resume_unresolved_title,)

    locks = root / "locks"
    locks.mkdir(mode=0o700, exist_ok=True)
    if locks.resolve() != locks or stat.S_IMODE(locks.stat().st_mode) != 0o700:
        raise ValueError("Expected private title locks under the job directory")

    settings = stage11_codex_settings()
    outcomes = {}
    for title in selected_titles:
        pending = store.get(title)
        resume_claim = None
        private_held_continuation = resume_unresolved_title == title
        continuation_sequence = None
        continuation_ledger = None
        continuation_started_monotonic = None
        continuation_before_receipts = 0
        continuation_before_timeouts = 0
        output = None
        if resume_failed_title == title:
            resume_claim = _resume_claim_sequence(store, title, pending)
        elif private_held_continuation:
            resume_claim = _resume_claim_sequence(
                store, title, pending, allow_targeted_asr_hold=True,
            )
        with try_acquire_title_lock(title, locks) as lock:
            if lock.status == BUSY:
                outcomes[title] = "BUSY"
                continue
            if not lock.acquired:
                raise RuntimeError("Private title lock unavailable")
            provenance = {"codex": settings.evidence(), "private_review": True}
            if resume_claim is None:
                running = store.transition(
                    title, STATE_RUNNING, reason="STAGE11_PRIVATE_V2_CLAIM",
                    expected_from=STATE_PENDING, expected_sequence=pending.transition_sequence,
                    provenance=provenance,
                )
                job_claim_sequence = running.transition_sequence
            elif private_held_continuation:
                # Preserve the terminal UNRESOLVED queue event. The private
                # continuation has its own immutable run ledger and never
                # reopens the shared rollout state machine.
                running = pending
                job_claim_sequence = resume_claim
            else:
                provenance["resume_claim_sequence"] = resume_claim
                running = store.transition(
                    title, STATE_RUNNING, reason="STAGE11_PRIVATE_V2_RESUME",
                    expected_from=STATE_FAILED_RETRYABLE,
                    expected_sequence=pending.transition_sequence,
                    provenance=provenance,
                )
                job_claim_sequence = resume_claim
            try:
                video, snapshot = controller._resolve_holding(title, holding_resolver)
                if (video.video_format != "mp4"
                        or video.relative_path != running.media_path_identity
                        or snapshot.source_size != running.source_size_bytes
                        or snapshot.source_mtime_ns != running.source_mtime_ns):
                    raise ValueError("Canonical MP4 source differs from the queue record")

                job = root / title / str(job_claim_sequence)
                if resume_claim is None:
                    job.parent.mkdir(mode=0o700, exist_ok=True)
                    if (job.parent.resolve() != job.parent
                            or stat.S_IMODE(job.parent.stat().st_mode) != 0o700):
                        raise ValueError("Expected a private title directory")
                    job.mkdir(mode=0o700)
                    staging = job / "staging"
                    output = job / "output"
                    staging.mkdir(mode=0o700)
                    output.mkdir(mode=0o700)
                    _write_group_batch_policy(job)
                else:
                    if (job.parent.resolve() != job.parent
                            or stat.S_IMODE(job.parent.stat().st_mode) != 0o700):
                        raise ValueError("Expected a private title directory")
                    for directory in (job, job / "staging", job / "output"):
                        info = directory.lstat()
                        if (directory.resolve() != directory
                                or not stat.S_ISDIR(info.st_mode)
                                or info.st_uid != os.geteuid()
                                or stat.S_IMODE(info.st_mode) != 0o700):
                            raise ValueError("Expected existing private resume directories")
                    staging = job / "staging"
                    output = job / "output"
                    if private_held_continuation and any(output.iterdir()):
                        raise ValueError("Held private continuation requires an empty output directory")
                baseline, _, _ = controller._dispatch_baseline(
                    job / controller.BASELINE_ASR_FILENAME,
                    canonical_video=video, source_snapshot=snapshot,
                    baseline_transcriber=baseline_transcriber, allow_create=True,
                )
                route, _, _ = controller._select_route(video, baseline, external_ja_attempt)
                application = route.alignment_application
                bundle = application.bundle if application is not None else route.evidence_bundle
                if bundle is None or bundle.asr_result != baseline:
                    raise ValueError("Japanese source route detached from baseline")
                turns = () if speaker_evidence_provider is None else speaker_evidence_provider(video, baseline)
                plan = build_utterance_review_plan(
                    build_ja_master_review_set(bundle, alignment_application=application),
                    speaker_turns=turns,
                )
                if private_held_continuation:
                    continuation_before_receipts, continuation_before_timeouts = _count_codex_attempt_evidence(staging)
                    continuation_started_monotonic = time.monotonic()
                    started_at = datetime.now(timezone.utc).isoformat()
                    baseline_raw = controller._read_private_file(
                        job / controller.BASELINE_ASR_FILENAME,
                        max_bytes=controller.MAX_ASR_ARTIFACT_BYTES,
                    )
                    ledger = job / "private-continuations"
                    existing_runs = tuple(ledger.glob("resume-*-started.json")) if ledger.exists() else ()
                    prior_resumable_runs = _prior_resumable_continuations(
                        ledger, allow_checkpointed_targeted=private_held_continuation,
                    )
                    if len(existing_runs) != prior_resumable_runs:
                        raise ValueError("Private continuation ledger has an unexpected run state")
                    continuation_sequence = prior_resumable_runs + 1
                    continuation_ledger = _start_private_continuation(
                        job, sequence=continuation_sequence,
                        allow_checkpointed_targeted=private_held_continuation,
                        metadata={
                            "schema_version": 1,
                            "state": "STARTED",
                            "title": title,
                            "claim_sequence": job_claim_sequence,
                            "prior_queue_status": pending.status,
                            "prior_queue_sequence": pending.transition_sequence,
                            "prior_queue_reason": pending.last_transition_reason,
                            "baseline_asr_sha256": hashlib.sha256(baseline_raw).hexdigest(),
                            "prior_codex_receipts": continuation_before_receipts,
                            "prior_timeout_splits": continuation_before_timeouts,
                            "codex_attempts_budget": limits.max_codex_attempts,
                            "wall_seconds_budget": limits.max_wall_seconds,
                            "targeted_asr_timeout_policy": {
                                "minimum_window_seconds": 120,
                                "maximum_window_seconds": 900,
                                "source_copy_reserve_seconds": 1800,
                                "finalization_reserve_seconds": 600,
                                "planning_margin_seconds": 60,
                                "codex_timeout_seconds": settings.timeout_seconds,
                            },
                            "codex_profile": settings.evidence(),
                            "started_at_utc": started_at,
                        },
                    )
                executor = ReviewContinuationExecutor() if resume_review_only else NativeNormalFirstPass()
                result = run_v2d_pipeline(
                    plan, invoke=executor.invoke, codex_settings=settings,
                    staging_root=staging, output_directory=output,
                    claim_token=job_claim_sequence, targeted_runner=targeted_runner,
                    execution_limits=limits, private_provisional_completion=True,
                    use_short_id_mapping_for_uncached=True,
                    bounded_translation_requests=True,
                    batch_prompt_limit_bytes=_read_group_batch_policy(job),
                    reuse_verified_translation=resume_review_only,
                )
                if controller._resolve_holding(title, holding_resolver) != (video, snapshot):
                    raise ValueError("Canonical source changed during generation")
            except (ASRError, OSError, ValueError, controller.Stage11ControllerError) as error:
                cause = error.__cause__
                reason = (getattr(error, "code", None)
                          or (cause.code if isinstance(cause, CodexCLIError) else type(error).__name__))
                policy_refusal = reason == "CODEX_POLICY_REFUSAL"
                output_is_empty = (output is not None and output.is_dir()
                                   and not any(output.iterdir()))
                policy_hold = policy_refusal and output_is_empty
                if private_held_continuation and continuation_ledger is not None:
                    after_receipts, after_timeouts = _count_codex_attempt_evidence(staging)
                    private_outcome = (
                        "PRIVATE_CONTINUATION_HOLD" if policy_hold
                        else "PRIVATE_CONTINUATION_FAILED"
                    )
                    finished_metadata = {
                        "schema_version": 1,
                        "state": private_outcome if policy_hold else "EXCEPTION",
                        "reason_code": reason,
                        "claim_sequence": job_claim_sequence,
                        "codex_attempts_observed": max(0, after_receipts - continuation_before_receipts)
                            + max(0, after_timeouts - continuation_before_timeouts),
                        "elapsed_seconds": round(time.monotonic() - continuation_started_monotonic, 3),
                        "targeted_asr_timeout_choices": list(
                            getattr(targeted_runner, "timeout_choices", ())
                        ),
                        "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                    }
                    if policy_hold:
                        finished_metadata.update({
                            "pipeline_state": "HOLD",
                            "output_hashes": {},
                        })
                        if getattr(targeted_runner, "checkpoint_reuse_only", False):
                            finished_metadata["targeted_asr_requests_started"] = 0
                    _finish_private_continuation(
                        continuation_ledger, sequence=continuation_sequence,
                        metadata=finished_metadata,
                    )
                    outcomes[title] = private_outcome
                elif private_held_continuation:
                    print(f"PRIVATE_CONTINUATION_PREFLIGHT_ERROR={type(error).__name__}: {error}", flush=True)
                    outcomes[title] = "PRIVATE_CONTINUATION_PREFLIGHT_FAILED"
                elif policy_hold:
                    store.transition(
                        title, STATE_UNRESOLVED, reason="CODEX_POLICY_REFUSAL",
                        expected_from=STATE_RUNNING, expected_sequence=running.transition_sequence,
                        provenance={
                            "private_review": True,
                            "codex_policy_refusal": True,
                            "resume_claim_sequence": job_claim_sequence,
                        },
                    )
                    outcomes[title] = STATE_UNRESOLVED
                else:
                    failure_provenance = {
                        "private_review": True,
                        "resume_claim_sequence": job_claim_sequence,
                    }
                    store.transition(
                        title, STATE_FAILED_RETRYABLE, reason=reason,
                        expected_from=STATE_RUNNING, expected_sequence=running.transition_sequence,
                        provenance=failure_provenance,
                    )
                    outcomes[title] = STATE_FAILED_RETRYABLE
                if isinstance(cause, CodexCLIError) and cause.code != "CODEX_TIMEOUT":
                    raise RuntimeError("CT108 Codex runner failed: " + cause.code) from error
                continue

            if private_held_continuation:
                after_receipts, after_timeouts = _count_codex_attempt_evidence(staging)
                if result.state == "HOLD":
                    private_outcome = "PRIVATE_CONTINUATION_HOLD"
                elif result.state == "LIMIT_STOP":
                    private_outcome = "PRIVATE_CONTINUATION_LIMIT_STOP"
                elif result.state in {"CLEAN_SRT_READY", "PRIVATE_PROVISIONAL_SRT_READY"}:
                    private_outcome = "PRIVATE_CONTINUATION_READY"
                else:
                    raise V2DError("Unexpected V2 continuation result state")
                _finish_private_continuation(
                    continuation_ledger, sequence=continuation_sequence,
                    metadata={
                        "schema_version": 1,
                        "state": private_outcome,
                        "pipeline_state": result.state,
                        "reason_code": result.reason_code,
                        "claim_sequence": job_claim_sequence,
                        "codex_attempts_started": result.codex_attempts_started,
                        "codex_attempts_observed": max(0, after_receipts - continuation_before_receipts)
                            + max(0, after_timeouts - continuation_before_timeouts),
                        "targeted_asr_requests_started": result.targeted_asr_requests_started,
                        "elapsed_seconds": round(result.elapsed_seconds, 3),
                        "targeted_asr_timeout_choices": list(
                            getattr(targeted_runner, "timeout_choices", ())
                        ),
                        "output_hashes": dict(result.output_hashes),
                        "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                    },
                )
                outcomes[title] = private_outcome
                continue

            metadata = {}
            if result.state == "HOLD":
                status = STATE_UNRESOLVED
            elif result.state == "LIMIT_STOP":
                status = STATE_FAILED_RETRYABLE
            elif result.state in {"CLEAN_SRT_READY", "PRIVATE_PROVISIONAL_SRT_READY"}:
                hashes = dict(result.output_hashes)
                status = STATE_GENERATED
                metadata = dict(
                    artifact_path=str(output / "clean-ko-v1.srt"),
                    artifact_sha256=hashes["clean-ko-v1.srt"],
                    report_path=str(output / "v2d-proof-v1.json"),
                    report_sha256=hashes["v2d-proof-v1.json"],
                )
            else:
                raise V2DError("Unexpected V2 result state")
            store.transition(
                title, status, reason=result.reason_code or result.state,
                expected_from=STATE_RUNNING, expected_sequence=running.transition_sequence,
                provenance={"private_review": True, "output_hashes": dict(result.output_hashes),
                            "codex_attempts": result.codex_attempts_started,
                            "resume_claim_sequence": job_claim_sequence},
                **metadata,
            )
            outcomes[title] = status
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--baseline-root", type=Path, required=True,
                        help="Source-bound baseline-asr-v1.json under each title directory")
    parser.add_argument("--allow-title", action="append", required=True)
    parser.add_argument("--batch-size", type=int, required=True)
    parser.add_argument("--max-codex-attempts", type=int, required=True)
    parser.add_argument("--max-wall-seconds", type=int, required=True)
    parser.add_argument("--resume-failed-title", help="Resume one approved title from its exact private claim")
    parser.add_argument("--resume-review-only", action="store_true",
                        help="Reuse all completed pre-review evidence during an interrupted review continuation")
    parser.add_argument("--resume-unresolved-title",
                        help="Continue one allow-listed targeted-ASR hold under its exact private claim")
    parser.add_argument("--resume-gpu-hold-worker-config", type=Path)
    parser.add_argument("--publish-review-queue", action="store_true",
                        help="Drain provisional outputs for the approved titles after the private batch")
    args = parser.parse_args()
    gpu_hold = args.resume_gpu_hold_worker_config is not None
    if gpu_hold:
        if not args.resume_unresolved_title:
            parser.error("GPU recovery requires --resume-unresolved-title")
        state = Stage12RolloutStateStore(args.root / "queue.sqlite3").get(args.resume_unresolved_title)
        if state.last_transition_reason not in {
            "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_HEADROOM_LOST",
            "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_VM122_REMOTE_GPU_STATUS_UNVERIFIED",
        }:
            parser.error("GPU recovery requires a matching GPU hold")
    elif args.resume_unresolved_title:
        state = Stage12RolloutStateStore(args.root / "queue.sqlite3").get(args.resume_unresolved_title)
        if state.last_transition_reason != "TARGETED_ASR_ADAPTER_UNAVAILABLE":
            parser.error("This hold requires the GPU recovery path")
    if args.resume_unresolved_title:
        limits = V2DExecutionLimits(args.max_codex_attempts, args.max_wall_seconds)
        budget = _validate_private_continuation_budget(
            args.root, args.resume_unresolved_title, 2, limits, gpu_hold=gpu_hold,
        )
        print(
            "PRIVATE_CONTINUATION_BUDGET "
            + str(budget["previous_codex_attempts"])
            + " used / " + str(budget["remaining_codex_attempts"])
            + " attempts remaining; wall cap "
            + str(budget["wall_seconds_cap"]) + "s",
            flush=True,
        )

    def prepared_baseline(video):
        path = args.baseline_root / video.dvd_id / controller.BASELINE_ASR_FILENAME
        raw = controller._read_private_file(path, max_bytes=controller.MAX_ASR_ARTIFACT_BYTES)
        return controller.parse_asr_result_bytes(raw)

    from teddy_discovery_organizer import load_db_state
    db_path = os.environ.get("TEDDY_DISCOVERY_DB", "").strip()
    if not db_path:
        raise RuntimeError("TEDDY_DISCOVERY_DB is not configured")
    db_state = load_db_state(Path(db_path))

    def resolve_holding(title):
        matches = [item for item in db_state.get("holdings", [])
                   if item.get("dvd_id") == title]
        if len(matches) != 1:
            raise ValueError("Canonical holding is not unique")
        return matches[0]

    targeted_runner, targeted_transport = _build_private_targeted_asr_runner(
        args.root, resolve_holding,
        codex_timeout_seconds=stage11_codex_settings().timeout_seconds,
        checkpoint_reuse_only=((args.resume_unresolved_title is not None and not gpu_hold)
                               or args.resume_review_only),
        worker_config_path=args.resume_gpu_hold_worker_config,
    )
    if args.resume_unresolved_title:
        if not gpu_hold:
            print("TARGETED_ASR_CHECKPOINT_REUSE_ONLY enabled", flush=True)
        targeted_transport.read_only_preflight()
        print("VM122 targeted Whisper read-only preflight PASS", flush=True)

    outcomes = run_private_batch(
        args.root, approved_titles=set(args.allow_title), batch_size=args.batch_size,
        limits=V2DExecutionLimits(args.max_codex_attempts, args.max_wall_seconds),
        holding_resolver=resolve_holding,
        baseline_transcriber=prepared_baseline, external_ja_attempt=lambda *_: None,
        targeted_runner=targeted_runner,
        resume_failed_title=args.resume_failed_title,
        resume_unresolved_title=args.resume_unresolved_title,
        resume_review_only=args.resume_review_only,
    )
    for title, status in outcomes.items():
        print(title, status, flush=True)
    from teddy_discovery_stage12_review_track import (
        DURABLE_PRIVATE_REVIEW_QUEUE, drain_private_review_queue,
    )

    root = args.root.absolute()
    if args.publish_review_queue or root == DURABLE_PRIVATE_REVIEW_QUEUE:
        publication = drain_private_review_queue(root, approved_titles=args.allow_title)
        for title, state in publication.items():
            print("REVIEW_PUBLICATION", title, state, flush=True)
        if root == DURABLE_PRIVATE_REVIEW_QUEUE:
            from teddy_discovery_stage11_review_status import main as export_review_status
            export_review_status()
    return 0 if STATE_GENERATED in outcomes.values() or "PRIVATE_CONTINUATION_READY" in outcomes.values() else 1


if __name__ == "__main__":
    raise SystemExit(main())
