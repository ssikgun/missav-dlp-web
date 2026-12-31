"""Keep the Stage11 durable tick moving when one title gets stuck, and say so.

The durable tick processes one title at a time. Before this guard, three
situations stopped it for good without telling anyone:

* a title left in RUNNING by a killed or crashed run made every later tick
  raise, so no other title was ever processed again;
* a FAILED_RETRYABLE title was never tried again;
* a title in which no speech was found stayed PENDING and failed every tick;
* a failing tick, or a review track that could not be published, was only
  visible in the journal.

This module only uses transitions the rollout store already allows, the
existing private title locks, the existing audited requeue, and the existing
receipt-bound review drain. It keeps its own small ledger next to the queue
(``tick-health.json``) and raises alerts as journal lines, in that ledger, and
optionally through an operator-configured command (``STAGE11_ALERT_COMMAND``).
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile

from teddy_discovery_stage12_rollout import (
    STAGE11_EXECUTION_ERROR_REOPENED,
    STATE_FAILED_RETRYABLE,
    STATE_FAILED_TERMINAL,
    STATE_GENERATED,
    STATE_PENDING,
    STATE_RUNNING,
    STATE_UNRESOLVED,
)
from teddy_title_exclusion import ACQUIRED, BUSY, try_acquire_title_lock


HEALTH_FILENAME = "tick-health.json"
HEALTH_SCHEMA_VERSION = 1
MAX_HEALTH_BYTES = 256 * 1024

STALE_RUNNING_REASON = "STAGE11_TICK_STALE_RUNNING_RECOVERED"
PENDING_EXHAUSTED_REASON = "STAGE11_TICK_PENDING_FAILURES_EXHAUSTED"
REQUEUE_REASON = "STAGE11_EXPLICIT_GENERATION_REQUEUE"
AUTO_RETRY_AUTHORIZATION = "STAGE11_TICK_AUTO_RETRY"
NO_SPEECH_REASON = "STAGE11_TICK_BASELINE_NO_SPEECH"
CONTINUE_REASON = "STAGE11_PRIVATE_V2_RESUME"

# A RUNNING row must be at least this old before the tick may call it stale,
# even when no process holds its title lock.
STALE_RUNNING_MIN_AGE_SECONDS = 15 * 60
# A title still owned after this long outlived the 8-hour service cap: say so.
RUNNING_TOO_LONG_SECONDS = 9 * 60 * 60
# Automatic retries per title, and the wait after its last failure.
MAX_AUTO_RETRIES = 2
AUTO_RETRY_COOLDOWN_SECONDS = 60 * 60
# A title that only ran out of its per-run allowance keeps every answer already
# paid for, so it goes on from there instead of starting over. Each run has the
# same allowance as before and there are as many extra runs as retries.
MAX_LIMIT_CONTINUATIONS = 2
LIMIT_STOP_REASONS = frozenset({
    "CODEX_ATTEMPT_LIMIT", "TARGETED_ASR_WINDOW_COUNT_EXCEEDS_BUDGET",
})
WALL_LIMIT_PREFIX = "WALL_TIME_LIMIT"
# Consecutive failed ticks before an alert, and (for the title-specific baseline
# step only) before the PENDING title is set aside so others can go first.
FAILURE_ALERT_THRESHOLD = 3
PENDING_FAILURE_LIMIT = 24
# Review track (NAS + Jellyfin) publication retries for GENERATED titles.
REVIEW_RETRY_LIMIT = 6
REVIEW_RETRY_COOLDOWN_SECONDS = 60 * 60
REVIEW_TITLES_PER_TICK = 8
# An ongoing problem is announced again after this long.
ALERT_REPEAT_SECONDS = 6 * 60 * 60
ALERT_COMMAND_ENV = "STAGE11_ALERT_COMMAND"
ALERT_COMMAND_TIMEOUT_SECONDS = 30

# Reasons the tick itself records for deterministic, title-scoped rejections.
# Retrying them cannot succeed, so they are never retried automatically.
NO_AUTO_RETRY_PREFIXES = (
    "STAGE11_TICK_NON_MP4_HOLDING",
    "STAGE11_TICK_BASELINE_REJECTED_",
    NO_SPEECH_REASON,
)
SETTLED_REVIEW_STATES = frozenset({
    "REVIEW_TRACK_VISIBLE", "REVIEW_TRACK_VISIBLE_LEGACY",
    "REVIEW_TRACK_RETIRED", "NO_PROVISIONAL_OUTPUT",
})
# Steps whose failure is about the title itself rather than shared machinery.
PARKABLE_PHASES = frozenset({"baseline"})


def is_continuable_limit(reason) -> bool:
    """True when a run stopped only because its own allowance ran out."""
    return type(reason) is str and (
        reason in LIMIT_STOP_REASONS or reason.startswith(WALL_LIMIT_PREFIX)
    )


def is_continuable(reason) -> bool:
    """True when the title goes on with its stored claim, never from zero."""
    return is_continuable_limit(reason) or reason == STAGE11_EXECUTION_ERROR_REOPENED


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(value: datetime) -> str:
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def _parse(value) -> datetime | None:
    if type(value) is not str or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def _age_seconds(value, now: datetime) -> float | None:
    parsed = _parse(value)
    return None if parsed is None else (now - parsed).total_seconds()


def _empty_health() -> dict:
    return {
        "schema_version": HEALTH_SCHEMA_VERSION,
        "updated_at": None,
        "last_success_at": None,
        "consecutive_failures": 0,
        "failing_title": None,
        "failing_phase": None,
        "last_error": None,
        "first_failure_at": None,
        "review": {},
        "alerts": {},
    }


class TickGuard:
    """Per-tick helper around the private queue. Not thread-safe; one tick."""

    def __init__(self, root: Path, store, *, now=None, alert_command=None):
        self.root = Path(root)
        self.store = store
        self._now = now if now is not None else (lambda: utc_now())
        self.alert_command = (
            os.environ.get(ALERT_COMMAND_ENV, "").strip()
            if alert_command is None else alert_command
        )
        self.path = self.root / HEALTH_FILENAME
        self.health = self._load()
        self.title = None
        self.phase = "start"

    # ------------------------------------------------------------------ ledger
    def _load(self) -> dict:
        try:
            info = self.path.lstat()
        except FileNotFoundError:
            return _empty_health()
        except OSError:
            return _empty_health()
        if (not stat.S_ISREG(info.st_mode) or info.st_size > MAX_HEALTH_BYTES
                or info.st_uid != os.geteuid()):
            print("STAGE11_TICK_HEALTH_LEDGER_IGNORED invalid file", flush=True)
            return _empty_health()
        try:
            value = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            print("STAGE11_TICK_HEALTH_LEDGER_IGNORED unreadable", flush=True)
            return _empty_health()
        if type(value) is not dict or value.get("schema_version") != HEALTH_SCHEMA_VERSION:
            return _empty_health()
        health = _empty_health()
        health.update({key: value[key] for key in health if key in value})
        if type(health["review"]) is not dict:
            health["review"] = {}
        if type(health["alerts"]) is not dict:
            health["alerts"] = {}
        if type(health["consecutive_failures"]) is not int:
            health["consecutive_failures"] = 0
        return health

    def save(self) -> None:
        self.health["updated_at"] = _iso(self._now())
        payload = json.dumps(self.health, ensure_ascii=False, sort_keys=True, indent=1)
        if len(payload.encode("utf-8")) > MAX_HEALTH_BYTES:
            # Keep the alerts and counters; drop settled review bookkeeping.
            self.health["review"] = {
                title: entry for title, entry in self.health["review"].items()
                if not entry.get("settled")
            }
            payload = json.dumps(self.health, ensure_ascii=False, sort_keys=True, indent=1)
        handle = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=self.root, prefix=".tick-health-",
            suffix=".tmp", delete=False,
        )
        try:
            with handle:
                os.chmod(handle.name, 0o600)
                handle.write(payload + "\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(handle.name, self.path)
        except BaseException:
            Path(handle.name).unlink(missing_ok=True)
            raise

    # ------------------------------------------------------------------ alerts
    def raise_alert(self, key: str, message: str, *, repeat: bool = False,
                    signature: str | None = None) -> None:
        """Record an alert; send it when new, changed, or (repeat) overdue.

        ``signature`` names what the problem is; a message whose wording only
        changes (for example a growing failure count) is not sent again until
        the repeat interval passes.
        """
        now = self._now()
        alerts = self.health["alerts"]
        entry = alerts.get(key)
        if type(entry) is not dict:
            entry = None
        signature = message if signature is None else signature
        changed = entry is None or entry.get("signature") != signature
        due = (
            changed
            or (repeat and (_age_seconds(entry.get("sent_at"), now) or 0) >= ALERT_REPEAT_SECONDS)
        )
        if entry is None:
            entry = {"since": _iso(now)}
        entry["message"] = message
        entry["signature"] = signature
        entry["active"] = True
        alerts[key] = entry
        if not due:
            return
        print("STAGE11_TICK_ALERT", key, message, flush=True)
        entry["sent_at"] = _iso(now)
        entry["delivery"] = self._deliver(key, message)

    def clear_alert(self, key: str, *, resolved_message: str | None = None) -> None:
        entry = self.health["alerts"].pop(key, None)
        if type(entry) is dict and entry.get("active") and resolved_message:
            print("STAGE11_TICK_ALERT_RESOLVED", key, resolved_message, flush=True)
            self._deliver(key + ":resolved", resolved_message)

    def _deliver(self, key: str, message: str) -> str:
        command = self.alert_command
        if not command:
            return "JOURNAL_ONLY"
        path = Path(command)
        try:
            info = path.stat()
        except OSError:
            print("STAGE11_TICK_ALERT_DELIVERY_FAILED command missing", flush=True)
            return "COMMAND_MISSING"
        if (not path.is_absolute() or not stat.S_ISREG(info.st_mode)
                or not os.access(path, os.X_OK) or info.st_mode & 0o022):
            print("STAGE11_TICK_ALERT_DELIVERY_FAILED command not trusted", flush=True)
            return "COMMAND_REJECTED"
        try:
            result = subprocess.run(
                [str(path)], input=message, text=True, capture_output=True,
                timeout=ALERT_COMMAND_TIMEOUT_SECONDS, check=False,
                env=dict(os.environ, STAGE11_ALERT_KEY=key),
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            print("STAGE11_TICK_ALERT_DELIVERY_FAILED", type(error).__name__, flush=True)
            return "COMMAND_FAILED"
        if result.returncode != 0:
            print("STAGE11_TICK_ALERT_DELIVERY_FAILED exit", result.returncode, flush=True)
            return "COMMAND_FAILED"
        return "SENT"

    # ------------------------------------------------------- stale RUNNING rows
    def _lock_dirs(self) -> list[Path]:
        locks = self.root / "locks"
        locks.mkdir(mode=0o700, exist_ok=True)
        dirs = [locks]
        shared = os.environ.get("TEDDY_TITLE_LOCK_DIR", "").strip()
        if shared and Path(shared) != locks:
            dirs.append(Path(shared))
        return dirs

    def recover_stale_running(self, running_rows) -> str:
        """Return BUSY if a live run owns a RUNNING title, else recover all.

        A title lock is a flock held by the process doing the work, so the
        kernel drops it when that process dies. A RUNNING row whose lock can
        be taken, and which is older than the grace period, has no owner.
        It moves to FAILED_RETRYABLE (an allowed transition), from where the
        automatic retry below picks it up later.
        """
        now = self._now()
        for row in running_rows:
            age = _age_seconds(row.updated_at, now)
            if age is None or age < STALE_RUNNING_MIN_AGE_SECONDS:
                print("STAGE11_TICK_RUNNING_TOO_RECENT", row.dvd_id, flush=True)
                return BUSY
            attempts = []
            try:
                for directory in self._lock_dirs():
                    attempt = try_acquire_title_lock(row.dvd_id, directory)
                    attempts.append(attempt)
                    if attempt.status != ACQUIRED:
                        print("STAGE11_TICK_RUNNING_OWNED", row.dvd_id, attempt.status, flush=True)
                        if age >= RUNNING_TOO_LONG_SECONDS:
                            self.raise_alert(
                                "running_too_long:" + row.dvd_id,
                                f"자막 작업 {row.dvd_id}이(가) {int(age // 3600)}시간째 "
                                "진행 중으로 남아 있어요. 보통은 8시간 안에 끝나거나 "
                                "끊기니 확인이 필요해요.",
                                signature=row.dvd_id + "|" + str(attempt.status),
                            )
                        return BUSY
                current = self.store.get(row.dvd_id)
                if (current.status != STATE_RUNNING
                        or current.transition_sequence != row.transition_sequence):
                    return BUSY
                self.store.transition(
                    row.dvd_id, STATE_FAILED_RETRYABLE, reason=STALE_RUNNING_REASON,
                    expected_from=STATE_RUNNING,
                    expected_sequence=row.transition_sequence,
                    provenance={
                        "stage11_durable_tick": True,
                        "private_review": True,
                        "recovered_from": STATE_RUNNING,
                        "recovered_reason": row.last_transition_reason,
                        "running_since": row.updated_at,
                    },
                )
            finally:
                for attempt in attempts:
                    attempt.release()
            print("STAGE11_TICK_STALE_RUNNING_RECOVERED", row.dvd_id, flush=True)
            self.raise_alert(
                "stale_running:" + row.dvd_id,
                f"자막 작업 {row.dvd_id}이(가) 중간에 끊긴 채 멈춰 있어서 풀었어요. "
                "다른 영상은 계속 진행되고, 이 영상은 잠시 뒤 자동으로 다시 시도해요.",
            )
        return "RECOVERED"

    # --------------------------------------------------- automatic retries
    def auto_retry_count(self, dvd_id: str) -> int:
        connection = self.store._connect()
        try:
            rows = connection.execute(
                "SELECT provenance_json FROM stage12_rollout_events "
                "WHERE dvd_id=? AND reason=?",
                (dvd_id, REQUEUE_REASON),
            ).fetchall()
        finally:
            connection.close()
        count = 0
        for (raw,) in rows:
            try:
                value = json.loads(raw)
            except (TypeError, ValueError):
                continue
            authorization = value.get("authorization") if type(value) is dict else None
            if type(authorization) is str and authorization.startswith(AUTO_RETRY_AUTHORIZATION):
                count += 1
        return count

    def continuation_count(self, dvd_id: str) -> int:
        connection = self.store._connect()
        try:
            return connection.execute(
                "SELECT COUNT(*) FROM stage12_rollout_events WHERE dvd_id=? AND reason=?",
                (dvd_id, CONTINUE_REASON),
            ).fetchone()[0]
        finally:
            connection.close()

    def next_limit_continuation(self, states, can_continue) -> str | None:
        """Pick the oldest title that ran out of allowance, or that a person
        reopened after an execution error, and can go on.

        Nothing is changed here: the private batch moves the title to RUNNING
        itself, under its lock, for the same claim. ``can_continue(row)`` raises
        when the stored claim cannot be continued; that title is left for a
        person and never silently restarted from the beginning.
        """
        now = self._now()
        for row in sorted(
            (row for row in states if row.status == STATE_FAILED_RETRYABLE
             and is_continuable(row.last_transition_reason)),
            key=lambda row: (row.updated_at or "", row.dvd_id),
        ):
            used = self.continuation_count(row.dvd_id)
            if used >= MAX_LIMIT_CONTINUATIONS:
                continue
            age = _age_seconds(row.updated_at, now)
            # A person asked for the reopened title now; only a limit waits.
            reopened = row.last_transition_reason == STAGE11_EXECUTION_ERROR_REOPENED
            if age is None or (age < AUTO_RETRY_COOLDOWN_SECONDS and not reopened):
                continue
            try:
                can_continue(row)
            except (OSError, ValueError) as error:
                print("STAGE11_TICK_CONTINUE_REFUSED", row.dvd_id,
                      type(error).__name__, flush=True)
                self.raise_alert(
                    "continue_refused:" + row.dvd_id,
                    f"자막 작업 {row.dvd_id}은(는) 멈춘 곳부터 이어서 해야 하는데, 저장된 작업을 "
                    "쓸 수 없어요. 확인이 필요해요.",
                )
                continue
            print("STAGE11_TICK_CONTINUE", row.dvd_id,
                  f"{used + 1}/{MAX_LIMIT_CONTINUATIONS}",
                  row.last_transition_reason, flush=True)
            return row.dvd_id
        return None

    @staticmethod
    def auto_retry_allowed_reason(reason) -> bool:
        return type(reason) is str and not any(
            reason.startswith(prefix) for prefix in NO_AUTO_RETRY_PREFIXES
        )

    def requeue_one_failed(self, states) -> str | None:
        """Move the oldest eligible FAILED_RETRYABLE title back to PENDING."""
        now = self._now()
        failed = sorted(
            (row for row in states if row.status == STATE_FAILED_RETRYABLE),
            key=lambda row: (row.updated_at or "", row.dvd_id),
        )
        for row in failed:
            if (not self.auto_retry_allowed_reason(row.last_transition_reason)
                    or is_continuable(row.last_transition_reason)):
                continue
            used = self.auto_retry_count(row.dvd_id)
            if used >= MAX_AUTO_RETRIES:
                continue
            age = _age_seconds(row.updated_at, now)
            if age is None or age < AUTO_RETRY_COOLDOWN_SECONDS:
                continue
            try:
                self.store.requeue_failed_generation(
                    row.dvd_id,
                    expected_sequence=row.transition_sequence,
                    expected_failure_reason=row.last_transition_reason,
                    media_path_identity=row.media_path_identity,
                    holding_identity=row.holding_identity,
                    source_size_bytes=row.source_size_bytes,
                    source_mtime_ns=row.source_mtime_ns,
                    authorization=f"{AUTO_RETRY_AUTHORIZATION} {used + 1}/{MAX_AUTO_RETRIES}",
                )
            except Exception as error:  # noqa: BLE001 - store refusal means "not this one"
                print("STAGE11_TICK_AUTO_RETRY_REFUSED", row.dvd_id,
                      type(error).__name__, flush=True)
                continue
            print("STAGE11_TICK_AUTO_RETRY", row.dvd_id, f"{used + 1}/{MAX_AUTO_RETRIES}",
                  row.last_transition_reason, flush=True)
            return row.dvd_id
        return None

    # ------------------------------------------- tick failures and parking
    def begin(self, phase: str, title: str | None = None) -> None:
        self.phase = phase
        if title is not None:
            self.title = title

    def record_success(self) -> None:
        self.health.update(
            consecutive_failures=0, failing_title=None, failing_phase=None,
            last_error=None, first_failure_at=None, last_success_at=_iso(self._now()),
        )
        self.clear_alert(
            "tick_failing",
            resolved_message="자막 자동 처리가 다시 정상으로 돌아왔어요.",
        )

    def record_failure(self, error: BaseException) -> None:
        now = self._now()
        health = self.health
        same = (health["failing_title"] == self.title
                and health["failing_phase"] == self.phase)
        health["consecutive_failures"] = (health["consecutive_failures"] + 1) if same else 1
        if not same or not health["first_failure_at"]:
            health["first_failure_at"] = _iso(now)
        health["failing_title"] = self.title
        health["failing_phase"] = self.phase
        health["last_error"] = type(error).__name__
        count = health["consecutive_failures"]
        print("STAGE11_TICK_FAILED", self.phase, self.title or "-", type(error).__name__,
              f"consecutive={count}", flush=True)
        if count >= FAILURE_ALERT_THRESHOLD:
            where = f" ({self.title})" if self.title else ""
            self.raise_alert(
                "tick_failing",
                f"자막 자동 처리가 {count}번 연속 실패했어요{where}. "
                f"단계: {self.phase}, 오류 종류: {type(error).__name__}. "
                "기계나 연결 문제일 수 있어 확인이 필요해요.",
                repeat=True,
                signature=f"{self.title}|{self.phase}|{type(error).__name__}",
            )
        if (self.phase in PARKABLE_PHASES and self.title is not None
                and count >= PENDING_FAILURE_LIMIT):
            self._park_pending(error)

    def _park_pending(self, error: BaseException) -> None:
        try:
            state = self.store.get(self.title)
            if state.status != STATE_PENDING:
                return
            self.store.transition(
                self.title, STATE_FAILED_RETRYABLE, reason=PENDING_EXHAUSTED_REASON,
                expected_from=STATE_PENDING, expected_sequence=state.transition_sequence,
                provenance={
                    "stage11_durable_tick": True,
                    "phase": self.phase,
                    "error_type": type(error).__name__,
                    "consecutive_failures": self.health["consecutive_failures"],
                },
            )
        except Exception as park_error:  # noqa: BLE001 - never hide the tick error
            print("STAGE11_TICK_PARK_FAILED", type(park_error).__name__, flush=True)
            return
        print("PARKED", self.title, STATE_FAILED_RETRYABLE, PENDING_EXHAUSTED_REASON, flush=True)
        self.health.update(consecutive_failures=0, failing_title=None,
                           failing_phase=None, first_failure_at=None)

    # ------------------------------------------- review track publication
    def redrain_generated(self, states, drain) -> dict:
        """Retry review-track publication for GENERATED titles not yet visible."""
        now = self._now()
        review = self.health["review"]
        candidates = []
        for row in sorted(states, key=lambda item: item.dvd_id):
            if row.status != STATE_GENERATED:
                continue
            entry = review.get(row.dvd_id)
            if type(entry) is not dict:
                entry = {}
            if entry.get("settled") and entry.get("sequence") == row.transition_sequence:
                continue
            if entry.get("sequence") != row.transition_sequence:
                entry = {"sequence": row.transition_sequence, "attempts": 0}
                review[row.dvd_id] = entry
            if entry.get("attempts", 0) >= REVIEW_RETRY_LIMIT:
                continue
            age = _age_seconds(entry.get("last_attempt_at"), now)
            if age is not None and age < REVIEW_RETRY_COOLDOWN_SECONDS:
                continue
            candidates.append(row.dvd_id)
            if len(candidates) >= REVIEW_TITLES_PER_TICK:
                break
        if not candidates:
            return {}
        self.begin("review_retry")
        outcomes = drain(self.root, approved_titles=candidates, timeout_seconds=660)
        for title in candidates:
            outcome = outcomes.get(title, "REVIEW_RESULT_MISSING")
            entry = review[title]
            if outcome in SETTLED_REVIEW_STATES:
                entry["settled"] = True
                entry["outcome"] = outcome
                continue
            entry["attempts"] = int(entry.get("attempts", 0)) + 1
            entry["last_attempt_at"] = _iso(now)
            entry["outcome"] = outcome
            print("STAGE11_TICK_REVIEW_RETRY", title, outcome,
                  f"{entry['attempts']}/{REVIEW_RETRY_LIMIT}", flush=True)
        return outcomes

    # ------------------------------------------- titles needing a person
    def report_needs_person(self, states) -> list[str]:
        """Keep one alert listing every title the tick will not retry itself."""
        lines = []
        for row in sorted(states, key=lambda item: item.dvd_id):
            reason = row.last_transition_reason or "-"
            if row.status == STATE_FAILED_RETRYABLE:
                if reason == NO_SPEECH_REASON:
                    lines.append(f"{row.dvd_id}: 말소리를 찾지 못해 자막을 만들지 않음 ({reason})")
                elif is_continuable_limit(reason):
                    if self.continuation_count(row.dvd_id) >= MAX_LIMIT_CONTINUATIONS:
                        lines.append(
                            f"{row.dvd_id}: 이어서 {MAX_LIMIT_CONTINUATIONS}번 더 해도 "
                            f"한도 안에 끝나지 않음 ({reason})"
                        )
                elif not self.auto_retry_allowed_reason(reason):
                    lines.append(f"{row.dvd_id}: 자동으로 다시 할 수 없는 실패 ({reason})")
                elif self.auto_retry_count(row.dvd_id) >= MAX_AUTO_RETRIES:
                    lines.append(f"{row.dvd_id}: 자동 재시도 {MAX_AUTO_RETRIES}번 모두 실패 ({reason})")
            elif row.status in {STATE_UNRESOLVED, STATE_FAILED_TERMINAL}:
                lines.append(f"{row.dvd_id}: 보류됨 ({reason})")
            elif row.status == STATE_GENERATED:
                entry = self.health["review"].get(row.dvd_id)
                if (type(entry) is dict and not entry.get("settled")
                        and entry.get("attempts", 0) >= REVIEW_RETRY_LIMIT):
                    lines.append(
                        f"{row.dvd_id}: 자막은 만들었지만 Jellyfin 리뷰 트랙 올리기가 "
                        f"{REVIEW_RETRY_LIMIT}번 실패 ({entry.get('outcome')})"
                    )
        if lines:
            self.raise_alert(
                "needs_person",
                "사람 확인이 필요한 자막 " + str(len(lines)) + "편:\n" + "\n".join(lines),
            )
        else:
            self.clear_alert("needs_person")
        return lines
