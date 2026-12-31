"""Durable Stage12 rollout state and publication preflight/reconciliation.

The rollout state is intentionally separate from the Discovery holdings DB.
The preflight consumes the CP1 inventory, validates an existing Stage11
artifact bundle and source snapshot, and checks one exact NAS destination.  It
never publishes, writes NAS media, edits Jellyfin, or runs a Stage11 provider
or model.  Publication reconciliation only records an audited state event
after independently supplied publication and Jellyfin evidence matches the
durable state.
"""

from __future__ import annotations

from collections.abc import Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
import argparse
import fcntl
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sqlite3
import stat
import os

from teddy_discovery_asr import ASRSourceSnapshot
from teddy_discovery_asr_artifact import (
    MAX_ASR_ARTIFACT_BYTES,
    parse_asr_result_bytes,
    require_matching_asr_source,
)
from teddy_discovery_availability import canonical_dvd_id
from teddy_discovery_completion_ssh import CompletionSSH
from teddy_discovery_jav_reconcile import RemoteJAVFilesystem
from teddy_discovery_ko_srt import generate_korean_srt
from teddy_discovery_stage11_controller import (
    BASELINE_ASR_FILENAME,
    CLEAN_SRT_FILENAME,
    MAX_STAGE11_REPORT_BYTES,
    MECHANICAL_REPORT_FILENAME,
    _parse_report,
    _validate_existing_completion,
)
from teddy_discovery_stage12_inventory import (
    ELIGIBLE_NEEDS_KO,
    EXISTING_KO_ABSENT,
    SKIPPED_EXISTING_KO,
    UNRESOLVED,
    Stage12HoldingInventoryRecord,
    Stage12HoldingsInventory,
    Stage12HoldingsInventoryReport,
    Stage12InventoryError,
    build_subtitle_ssh_reader,
)
from teddy_discovery_subtitle import (
    CanonicalVideoHolding,
    derive_target_ko_relative,
    validate_canonical_holding,
)
from teddy_discovery_subtitle_text import (
    MAX_SUBTITLE_BYTES,
    SubtitleTextError,
    parse_subtitle_bytes,
)


STATE_PENDING = "PENDING"
STATE_RUNNING = "RUNNING"
STATE_GENERATED = "GENERATED"
STATE_PUBLISHED = "PUBLISHED"
STATE_SKIPPED_EXISTING_KO = "SKIPPED_EXISTING_KO"
STATE_UNRESOLVED = "UNRESOLVED"
STATE_FAILED_RETRYABLE = "FAILED_RETRYABLE"
STATE_FAILED_TERMINAL = "FAILED_TERMINAL"
STAGE12_EXPLICIT_RETRY_START = "STAGE12_EXPLICIT_RETRY_START"
STAGE12_EXPLICIT_RETRY_CRASH_RECOVERY = (
    "STAGE12_EXPLICIT_RETRY_CRASH_RECOVERY"
)

# One UNRESOLVED outcome is about our own execution, not about the title: a
# re-transcription window failed inside the runner. Only this exact reason can
# be reopened, once per title and only by an explicit, recorded request. Every
# other UNRESOLVED title stays closed.
STAGE11_EXECUTION_ERROR_REOPENED = "STAGE11_EXECUTION_ERROR_REOPENED"
REOPENABLE_EXECUTION_ERRORS = frozenset({
    "TARGETED_ASR_EXECUTION_OR_CLEANUP_FAILED_TARGETEDSECONDEVIDENCERUNNERERROR",
})

STATE_STATUSES = (
    STATE_PENDING,
    STATE_RUNNING,
    STATE_GENERATED,
    STATE_PUBLISHED,
    STATE_SKIPPED_EXISTING_KO,
    STATE_UNRESOLVED,
    STATE_FAILED_RETRYABLE,
    STATE_FAILED_TERMINAL,
)

PUBLICATION_READY = "READY"
PUBLICATION_BLOCKED_EXISTING_KO = "BLOCKED_EXISTING_KO"
PUBLICATION_BLOCKED_INVALID_ARTIFACT = "BLOCKED_INVALID_ARTIFACT"
PUBLICATION_BLOCKED_SOURCE_DRIFT = "BLOCKED_SOURCE_DRIFT"
PUBLICATION_UNRESOLVED = "UNRESOLVED"
PUBLICATION_PROOF_BACKFILLED = "PUBLICATION_PROOF_BACKFILLED"
PUBLICATION_RECONCILED = "PUBLICATION_RECONCILED"

_JELLYFIN_MEDIA_ROOT = PurePosixPath("/media/adult")

_ALLOWED_TRANSITIONS = {
    STATE_PENDING: frozenset(
        {STATE_RUNNING, STATE_FAILED_RETRYABLE, STATE_UNRESOLVED}
    ),
    STATE_RUNNING: frozenset(
        {
            STATE_PENDING,
            STATE_GENERATED,
            STATE_FAILED_RETRYABLE,
            STATE_FAILED_TERMINAL,
            STATE_UNRESOLVED,
        }
    ),
    STATE_GENERATED: frozenset(
        {STATE_PUBLISHED, STATE_FAILED_RETRYABLE, STATE_FAILED_TERMINAL}
    ),
    STATE_PUBLISHED: frozenset(),
    STATE_SKIPPED_EXISTING_KO: frozenset(),
    STATE_UNRESOLVED: frozenset(),
    STATE_FAILED_RETRYABLE: frozenset(
        {STATE_RUNNING, STATE_FAILED_TERMINAL, STATE_UNRESOLVED}
    ),
    STATE_FAILED_TERMINAL: frozenset(),
}

_INITIAL_STATUS = {
    ELIGIBLE_NEEDS_KO: STATE_PENDING,
    SKIPPED_EXISTING_KO: STATE_SKIPPED_EXISTING_KO,
    UNRESOLVED: STATE_UNRESOLVED,
}

_STATE_SCHEMA = """
CREATE TABLE IF NOT EXISTS stage12_rollout_titles (
    dvd_id TEXT PRIMARY KEY,
    status TEXT NOT NULL CHECK (
        status IN (
            'PENDING',
            'RUNNING',
            'GENERATED',
            'PUBLISHED',
            'SKIPPED_EXISTING_KO',
            'UNRESOLVED',
            'FAILED_RETRYABLE',
            'FAILED_TERMINAL'
        )
    ),
    holding_identity TEXT NOT NULL,
    media_path_identity TEXT NOT NULL,
    existing_ko TEXT NOT NULL,
    eligibility TEXT NOT NULL,
    inventory_reason TEXT NOT NULL,
    source_size_bytes INTEGER NOT NULL CHECK (source_size_bytes > 0),
    source_mtime_ns INTEGER NOT NULL CHECK (source_mtime_ns >= 0),
    artifact_path TEXT,
    artifact_sha256 TEXT,
    report_path TEXT,
    report_sha256 TEXT,
    destination_relative TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    transition_sequence INTEGER NOT NULL CHECK (transition_sequence >= 1),
    last_transition_reason TEXT NOT NULL,
    last_transition_provenance_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS stage12_rollout_events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dvd_id TEXT NOT NULL,
    from_status TEXT,
    to_status TEXT NOT NULL,
    transition_sequence INTEGER NOT NULL CHECK (transition_sequence >= 1),
    transitioned_at TEXT NOT NULL,
    reason TEXT NOT NULL,
    provenance_json TEXT NOT NULL,
    FOREIGN KEY (dvd_id) REFERENCES stage12_rollout_titles(dvd_id)
);

CREATE INDEX IF NOT EXISTS idx_stage12_rollout_status
ON stage12_rollout_titles(status, dvd_id);

CREATE INDEX IF NOT EXISTS idx_stage12_rollout_events_title
ON stage12_rollout_events(dvd_id, transition_sequence);
"""


class Stage12RolloutError(RuntimeError):
    """Base class for durable Stage12 rollout failures."""


class Stage12RolloutValidationError(Stage12RolloutError):
    """Raised when state input or a transition is unsafe."""


class Stage12RolloutIdentityError(Stage12RolloutValidationError):
    """Raised when current inventory is detached from stored state."""


class Stage12InvalidTransitionError(Stage12RolloutValidationError):
    """Raised when a state transition is not in the frozen transition map."""


class Stage12PublicationPreflightError(Stage12RolloutError):
    """Raised for a malformed preflight dependency or configuration."""


@dataclass(frozen=True)
class Stage12RolloutState:
    dvd_id: str
    status: str
    holding_identity: str
    media_path_identity: str
    existing_ko: str
    eligibility: str
    inventory_reason: str
    source_size_bytes: int
    source_mtime_ns: int
    artifact_path: str | None
    artifact_sha256: str | None
    report_path: str | None
    report_sha256: str | None
    destination_relative: str | None
    created_at: str
    updated_at: str
    transition_sequence: int
    last_transition_reason: str
    last_transition_provenance_json: str


@dataclass(frozen=True)
class Stage12PublicationReconciliationEvidence:
    """Exact current witnesses required for publication reconciliation."""

    destination_relative: str
    destination_sha256: str
    jellyfin_item_id: str
    jellyfin_item_path: str
    jellyfin_subtitle_path: str
    subtitle_language: str
    subtitle_codec: str
    external_visible: bool
    verification_passed: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "destination_relative": self.destination_relative,
            "destination_sha256": self.destination_sha256,
            "jellyfin_item_id": self.jellyfin_item_id,
            "jellyfin_item_path": self.jellyfin_item_path,
            "jellyfin_subtitle_path": self.jellyfin_subtitle_path,
            "subtitle_language": self.subtitle_language,
            "subtitle_codec": self.subtitle_codec,
            "external_visible": self.external_visible,
            "verification_passed": self.verification_passed,
        }


@dataclass(frozen=True)
class Stage12PublicationPreflight:
    """Read-only result for one generic publication canary candidate."""

    canary_dvd_id: str | None
    source_media_path: str | None
    destination_ko_path: str | None
    destination_exists: bool | None
    clean_path: str | None
    clean_sha256: str | None
    report_path: str | None
    report_sha256: str | None
    publication_preflight: str
    reason: str

    def to_dict(self) -> dict[str, object]:
        return {
            "canary_dvd_id": self.canary_dvd_id,
            "source_media_path": self.source_media_path,
            "destination_ko_path": self.destination_ko_path,
            "destination_exists": self.destination_exists,
            "clean_path": self.clean_path,
            "clean_sha256": self.clean_sha256,
            "report_path": self.report_path,
            "report_sha256": self.report_sha256,
            "publication_preflight": self.publication_preflight,
            "reason": self.reason,
        }


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def _canonical_provenance(value: Mapping[str, object]) -> str:
    if not isinstance(value, Mapping):
        raise Stage12RolloutValidationError(
            "transition provenance must be a mapping"
        )
    try:
        return json.dumps(
            dict(value),
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        )
    except (TypeError, ValueError, UnicodeError) as error:
        raise Stage12RolloutValidationError(
            "transition provenance is not canonical JSON"
        ) from error


def _validated_dvd_id(value: object) -> str:
    if type(value) is not str or not value:
        raise Stage12RolloutValidationError(
            "dvd_id must be a non-empty canonical string"
        )
    try:
        canonical = canonical_dvd_id(value)
    except (TypeError, ValueError):
        canonical = None
    if canonical != value:
        raise Stage12RolloutValidationError(
            "dvd_id is not an exact canonical identity"
        )
    return value


def _validated_sha(value: object, *, field_name: str) -> str:
    if (
        type(value) is not str
        or re.fullmatch(r"[0-9a-f]{64}", value) is None
    ):
        raise Stage12RolloutValidationError(
            field_name + " must be a lowercase SHA-256 digest"
        )
    return value


def _validated_metadata_path(value: object, *, field_name: str) -> str:
    if type(value) is not str or not value:
        raise Stage12RolloutValidationError(
            field_name + " must be a non-empty path string"
        )
    path = Path(value)
    if not path.is_absolute() or ".." in path.parts:
        raise Stage12RolloutValidationError(
            field_name + " must be an absolute path without '..'"
        )
    if any(
        ord(character) < 32 or ord(character) == 127
        for character in value
    ):
        raise Stage12RolloutValidationError(
            field_name + " contains a control character"
        )
    return str(path)


def _validated_destination_relative(value: object) -> str:
    if type(value) is not str or not value:
        raise Stage12RolloutValidationError(
            "destination_relative must be a non-empty relative path"
        )
    path = Path(value)
    if (
        path.is_absolute()
        or ".." in path.parts
        or any(part in {"", "."} for part in path.parts)
    ):
        raise Stage12RolloutValidationError(
            "destination_relative must be a safe relative path"
        )
    if any(
        ord(character) < 32 or ord(character) == 127
        for character in value
    ):
        raise Stage12RolloutValidationError(
            "destination_relative contains a control character"
        )
    return path.as_posix()


def _validated_identity_string(
    value: object,
    *,
    field_name: str,
) -> str:
    if type(value) is not str or not value:
        raise Stage12RolloutValidationError(
            field_name + " must be a non-empty string"
        )
    if any(
        ord(character) < 32 or ord(character) == 127
        for character in value
    ):
        raise Stage12RolloutValidationError(
            field_name + " contains a control character"
        )
    return value


def _jellyfin_media_path(relative_path: str) -> str:
    path = PurePosixPath(relative_path)
    if (
        path.is_absolute()
        or not path.parts
        or ".." in path.parts
        or "\\" in relative_path
    ):
        raise Stage12RolloutValidationError(
            "relative path is invalid for Jellyfin identity"
        )
    return (_JELLYFIN_MEDIA_ROOT / path).as_posix()


def _canonical_video_for_state(
    dvd_id: str,
    media_path_identity: str,
) -> CanonicalVideoHolding:
    try:
        suffix = Path(media_path_identity).suffix
        video = validate_canonical_holding(
            {
                "dvd_id": dvd_id,
                "storage_root": "jav",
                "relative_path": media_path_identity,
                "parse_status": "MATCHED",
                "present": 1,
            },
            dvd_id,
        )
    except Exception as error:
        raise Stage12RolloutValidationError(
            "stored media identity is not canonical"
        ) from error
    if not suffix or video.video_format != suffix[1:]:
        raise Stage12RolloutValidationError(
            "stored media identity has an invalid video suffix"
        )
    return video


def _validated_inventory_record(
    record: Stage12HoldingInventoryRecord,
) -> Stage12HoldingInventoryRecord:
    if not isinstance(record, Stage12HoldingInventoryRecord):
        raise Stage12RolloutValidationError(
            "inventory report contains an invalid record"
        )
    dvd_id = _validated_dvd_id(record.dvd_id)
    if (
        record.holding_identity is None
        or record.media_path_identity is None
        or record.holding_id is None
        or record.source_size_bytes is None
        or record.source_mtime_ns is None
    ):
        raise Stage12RolloutIdentityError(
            "inventory record lacks required canonical source identity"
        )
    if record.holding_identity != "jav:" + record.media_path_identity:
        raise Stage12RolloutIdentityError(
            "inventory holding identity is detached from media identity"
        )
    _canonical_video_for_state(dvd_id, record.media_path_identity)
    return record


def _initial_status_for(record: Stage12HoldingInventoryRecord) -> str:
    try:
        return _INITIAL_STATUS[record.eligibility]
    except KeyError as error:
        raise Stage12RolloutValidationError(
            "inventory eligibility has no initial rollout status"
        ) from error


def _state_from_row(row: sqlite3.Row) -> Stage12RolloutState:
    values = dict(row)
    return Stage12RolloutState(**values)


def _event_value_from_row(row: sqlite3.Row) -> dict[str, object]:
    try:
        value = json.loads(row["provenance_json"])
    except (TypeError, ValueError, UnicodeError) as error:
        raise Stage12RolloutValidationError(
            "rollout event provenance is invalid JSON"
        ) from error
    if not isinstance(value, Mapping):
        raise Stage12RolloutValidationError(
            "rollout event provenance is not an object"
        )
    return dict(value)


def _publication_candidate_from_event(
    provenance_json: object,
) -> dict[str, object] | None:
    if type(provenance_json) is not str:
        raise Stage12RolloutValidationError(
            "rollout event provenance is not JSON text"
        )
    try:
        value = json.loads(provenance_json)
    except (TypeError, ValueError, UnicodeError) as error:
        raise Stage12RolloutValidationError(
            "rollout event provenance is invalid JSON"
        ) from error
    if not isinstance(value, Mapping):
        raise Stage12RolloutValidationError(
            "rollout event provenance is not an object"
        )
    nested = value.get("publication_provenance")
    if nested is not None:
        if not isinstance(nested, Mapping):
            raise Stage12RolloutValidationError(
                "publication provenance is not an object"
            )
        return dict(nested)
    if value.get("publication_performed") is True:
        return dict(value)
    return None


def _publication_provenance_from_events(
    event_rows: tuple[sqlite3.Row, ...],
) -> dict[str, object]:
    candidates: list[dict[str, object]] = []
    for row in event_rows:
        candidate = _publication_candidate_from_event(
            row["provenance_json"]
        )
        if candidate is not None:
            candidates.append(candidate)
    if not candidates:
        raise Stage12RolloutValidationError(
            "successful publication provenance is missing"
        )
    canonical = _canonical_provenance(candidates[0])
    for candidate in candidates[1:]:
        if _canonical_provenance(candidate) != canonical:
            raise Stage12RolloutIdentityError(
                "conflicting publication provenance"
            )
    return candidates[0]


def _validate_publication_provenance(
    state: Stage12RolloutState,
    provenance: Mapping[str, object],
    *,
    require_artifact_report_identity: bool = False,
) -> dict[str, object]:
    if not isinstance(provenance, Mapping):
        raise Stage12RolloutValidationError(
            "successful publication provenance is not an object"
        )
    candidate = dict(provenance)
    if (
        candidate.get("publication_performed") is not True
        or candidate.get("atomic_install") is not True
        or candidate.get("destination_verified") is not True
    ):
        raise Stage12RolloutValidationError(
            "publication provenance is not a verified successful install"
        )
    if state.artifact_path is None or state.report_path is None:
        raise Stage12RolloutValidationError(
            "publication reconciliation requires artifact/report identity"
        )
    _validated_metadata_path(
        state.artifact_path,
        field_name="artifact_path",
    )
    _validated_metadata_path(
        state.report_path,
        field_name="report_path",
    )
    artifact_sha = _validated_sha(
        state.artifact_sha256,
        field_name="artifact_sha256",
    )
    _validated_sha(
        state.report_sha256,
        field_name="report_sha256",
    )
    destination = _validated_destination_relative(
        state.destination_relative
    )
    canonical_destination = derive_target_ko_relative(
        _canonical_video_for_state(
            state.dvd_id,
            state.media_path_identity,
        )
    )
    if destination != canonical_destination:
        raise Stage12RolloutIdentityError(
            "publication provenance destination is not canonical"
        )
    if (
        _validated_destination_relative(
            candidate.get("destination_relative")
        )
        != destination
    ):
        raise Stage12RolloutIdentityError(
            "publication provenance destination differs from state"
        )
    if (
        _validated_sha(
            candidate.get("destination_sha256"),
            field_name="destination_sha256",
        )
        != artifact_sha
    ):
        raise Stage12RolloutIdentityError(
            "publication provenance SHA differs from CLEAN"
        )
    identity_fields = {
        "dvd_id": state.dvd_id,
        "artifact_path": state.artifact_path,
        "artifact_sha256": artifact_sha,
        "report_path": state.report_path,
        "report_sha256": state.report_sha256,
    }
    for field_name, expected in identity_fields.items():
        if field_name not in candidate:
            if require_artifact_report_identity and field_name != "dvd_id":
                raise Stage12RolloutValidationError(
                    "legacy publication proof lacks " + field_name
                )
            if require_artifact_report_identity and field_name == "dvd_id":
                raise Stage12RolloutValidationError(
                    "legacy publication proof lacks dvd_id"
                )
            continue
        if field_name.endswith("_path"):
            actual = _validated_metadata_path(
                candidate[field_name],
                field_name=field_name,
            )
        elif field_name.endswith("_sha256"):
            actual = _validated_sha(
                candidate[field_name],
                field_name=field_name,
            )
        else:
            actual = _validated_dvd_id(candidate[field_name])
        if actual != expected:
            raise Stage12RolloutIdentityError(
                "publication proof differs from stored " + field_name
            )
    return candidate


def _validate_reconciliation_evidence(
    state: Stage12RolloutState,
    evidence: Stage12PublicationReconciliationEvidence,
) -> dict[str, object]:
    if not isinstance(
        evidence,
        Stage12PublicationReconciliationEvidence,
    ):
        raise Stage12RolloutValidationError(
            "publication reconciliation evidence has an invalid type"
        )
    destination = _validated_destination_relative(
        evidence.destination_relative
    )
    state_destination = _validated_destination_relative(
        state.destination_relative
    )
    if destination != state_destination:
        raise Stage12RolloutIdentityError(
            "current destination differs from durable state"
        )
    current_sha = _validated_sha(
        evidence.destination_sha256,
        field_name="destination_sha256",
    )
    artifact_sha = _validated_sha(
        state.artifact_sha256,
        field_name="artifact_sha256",
    )
    if current_sha != artifact_sha:
        raise Stage12RolloutIdentityError(
            "current destination SHA differs from CLEAN"
        )
    item_id = _validated_identity_string(
        evidence.jellyfin_item_id,
        field_name="jellyfin_item_id",
    )
    item_path = _validated_metadata_path(
        evidence.jellyfin_item_path,
        field_name="jellyfin_item_path",
    )
    subtitle_path = _validated_metadata_path(
        evidence.jellyfin_subtitle_path,
        field_name="jellyfin_subtitle_path",
    )
    expected_item_path = _jellyfin_media_path(
        state.media_path_identity
    )
    expected_subtitle_path = _jellyfin_media_path(destination)
    if item_path != expected_item_path:
        raise Stage12RolloutIdentityError(
            "Jellyfin item path is detached from media identity"
        )
    if subtitle_path != expected_subtitle_path:
        raise Stage12RolloutIdentityError(
            "Jellyfin subtitle path is detached from destination"
        )
    if type(evidence.external_visible) is not bool or not evidence.external_visible:
        raise Stage12RolloutValidationError(
            "Jellyfin subtitle is not verified external"
        )
    if type(evidence.verification_passed) is not bool or not evidence.verification_passed:
        raise Stage12RolloutValidationError(
            "Jellyfin verification is not an explicit PASS"
        )
    language = _validated_identity_string(
        evidence.subtitle_language,
        field_name="subtitle_language",
    ).casefold()
    if language not in {"ko", "kor", "korean"}:
        raise Stage12RolloutValidationError(
            "Jellyfin subtitle language is not Korean"
        )
    codec = _validated_identity_string(
        evidence.subtitle_codec,
        field_name="subtitle_codec",
    ).casefold()
    if codec != "subrip":
        raise Stage12RolloutValidationError(
            "Jellyfin subtitle codec is not subrip"
        )
    result = evidence.to_dict()
    result["destination_relative"] = destination
    result["destination_sha256"] = current_sha
    result["jellyfin_item_id"] = item_id
    result["jellyfin_item_path"] = item_path
    result["jellyfin_subtitle_path"] = subtitle_path
    result["subtitle_language"] = language
    result["subtitle_codec"] = codec
    return result


# Replacement provenance is a separate append-only journal. Original title
# rows and first-publication events retain their frozen meaning.
_STATE_SCHEMA += """
CREATE TABLE IF NOT EXISTS stage12_replacement_events (
 dvd_id TEXT NOT NULL REFERENCES stage12_rollout_titles(dvd_id),
 sequence INTEGER NOT NULL,
 operation_id TEXT NOT NULL,
 event_json TEXT NOT NULL,
 PRIMARY KEY(dvd_id, sequence)
);
CREATE TRIGGER IF NOT EXISTS stage12_replacement_no_update
BEFORE UPDATE ON stage12_replacement_events BEGIN SELECT RAISE(ABORT, 'append-only replacement history'); END;
CREATE TRIGGER IF NOT EXISTS stage12_replacement_no_delete
BEFORE DELETE ON stage12_replacement_events BEGIN SELECT RAISE(ABORT, 'append-only replacement history'); END;
"""


class Stage12RolloutStateStore:
    """SQLite-backed Stage12 title state with atomic audited transitions."""

    def __init__(
        self,
        state_path: str | Path,
        *,
        writer_lock_path: str | Path | None = None,
    ):
        path = Path(state_path).expanduser()
        if not path.is_absolute() or path == Path("/") or ".." in path.parts:
            raise Stage12RolloutValidationError(
                "state_path must be an absolute non-root path"
            )
        if path.exists() and path.is_symlink():
            raise Stage12RolloutValidationError(
                "state_path must not be a symlink"
            )
        self.state_path = path
        self.writer_lock_path = Path(
            writer_lock_path
            or str(path) + ".lock"
        )
        if (
            not self.writer_lock_path.is_absolute()
            or ".." in self.writer_lock_path.parts
        ):
            raise Stage12RolloutValidationError(
                "writer_lock_path must be an absolute safe path"
            )

    def _connect(self) -> sqlite3.Connection:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.state_path, timeout=30)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA busy_timeout = 30000")
        connection.executescript(_STATE_SCHEMA)
        connection.commit()
        return connection

    @contextmanager
    def _transaction(self):
        self.writer_lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self.writer_lock_path.open("a+", encoding="utf-8") as lock:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            connection = self._connect()
            try:
                connection.execute("BEGIN IMMEDIATE")
                yield connection
                connection.commit()
            except Exception:
                connection.rollback()
                raise
            finally:
                connection.close()
                fcntl.flock(lock.fileno(), fcntl.LOCK_UN)

    def _get_in_transaction(
        self,
        connection: sqlite3.Connection,
        dvd_id: str,
    ) -> sqlite3.Row | None:
        return connection.execute(
            "SELECT * FROM stage12_rollout_titles WHERE dvd_id = ?",
            (dvd_id,),
        ).fetchone()

    @staticmethod
    def _assert_identity_matches(
        row: sqlite3.Row,
        record: Stage12HoldingInventoryRecord,
    ) -> None:
        for field_name in (
            "holding_identity",
            "media_path_identity",
            "existing_ko",
            "eligibility",
            "inventory_reason",
            "source_size_bytes",
            "source_mtime_ns",
        ):
            expected = (
                record.reason
                if field_name == "inventory_reason"
                else getattr(record, field_name)
            )
            if row[field_name] != expected:
                raise Stage12RolloutIdentityError(
                    "stored state is detached from current inventory: "
                    + field_name
                )

    @staticmethod
    def _assert_reinitialization_compatible(
        row: sqlite3.Row,
        desired_status: str,
    ) -> None:
        current_status = row["status"]
        if current_status == desired_status:
            return
        if desired_status == STATE_PENDING and current_status in {
            STATE_RUNNING,
            STATE_GENERATED,
            STATE_PUBLISHED,
            STATE_FAILED_RETRYABLE,
            STATE_FAILED_TERMINAL,
        }:
            return
        raise Stage12RolloutIdentityError(
            "reinitialization would change a durable rollout decision"
        )

    def initialize_from_inventory(
        self,
        report: Stage12HoldingsInventoryReport,
    ) -> dict[str, int]:
        if not isinstance(report, Stage12HoldingsInventoryReport):
            raise Stage12RolloutValidationError(
                "inventory report has an invalid type"
            )
        records = tuple(
            _validated_inventory_record(record)
            for record in report.records
        )
        seen: set[str] = set()
        for record in records:
            if record.dvd_id in seen:
                raise Stage12RolloutIdentityError(
                    "inventory contains duplicate DVD-ID state"
                )
            seen.add(record.dvd_id)

        now = _utc_now()
        with self._transaction() as connection:
            for record in sorted(records, key=lambda item: item.dvd_id):
                desired_status = _initial_status_for(record)
                existing = self._get_in_transaction(connection, record.dvd_id)
                if existing is not None:
                    self._assert_identity_matches(existing, record)
                    self._assert_reinitialization_compatible(
                        existing,
                        desired_status,
                    )
                    continue

                provenance = _canonical_provenance(
                    {
                        "operation": "INITIALIZE_FROM_INVENTORY",
                        "inventory_reason": record.reason,
                        "inventory_eligibility": record.eligibility,
                        "source": "Stage12HoldingsInventory",
                    }
                )
                connection.execute(
                    """
                    INSERT INTO stage12_rollout_titles(
                        dvd_id, status, holding_identity,
                        media_path_identity, existing_ko, eligibility,
                        inventory_reason, source_size_bytes,
                        source_mtime_ns, artifact_path, artifact_sha256,
                        report_path, report_sha256, destination_relative,
                        created_at, updated_at, transition_sequence,
                        last_transition_reason,
                        last_transition_provenance_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL,
                              NULL, NULL, NULL, ?, ?, 1, ?, ?)
                    """,
                    (
                        record.dvd_id,
                        desired_status,
                        record.holding_identity,
                        record.media_path_identity,
                        record.existing_ko,
                        record.eligibility,
                        record.reason,
                        record.source_size_bytes,
                        record.source_mtime_ns,
                        now,
                        now,
                        "INITIALIZE_FROM_INVENTORY",
                        provenance,
                    ),
                )
                connection.execute(
                    """
                    INSERT INTO stage12_rollout_events(
                        dvd_id, from_status, to_status,
                        transition_sequence, transitioned_at,
                        reason, provenance_json
                    ) VALUES (?, NULL, ?, 1, ?, ?, ?)
                    """,
                    (
                        record.dvd_id,
                        desired_status,
                        now,
                        "INITIALIZE_FROM_INVENTORY",
                        provenance,
                    ),
                )

        return self.status_counts()

    def status_counts(self) -> dict[str, int]:
        connection = self._connect()
        try:
            rows = connection.execute(
                """
                SELECT status, COUNT(*) AS count
                FROM stage12_rollout_titles
                GROUP BY status
                """
            ).fetchall()
            counts = {status: 0 for status in STATE_STATUSES}
            for row in rows:
                if row["status"] not in counts:
                    raise Stage12RolloutValidationError(
                        "state store contains an unknown status"
                    )
                counts[row["status"]] = int(row["count"])
            return counts
        finally:
            connection.close()

    def get(self, dvd_id: str) -> Stage12RolloutState:
        dvd_id = _validated_dvd_id(dvd_id)
        connection = self._connect()
        try:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "rollout state title does not exist"
                )
            return _state_from_row(row)
        finally:
            connection.close()

    def list_states(self) -> tuple[Stage12RolloutState, ...]:
        connection = self._connect()
        try:
            rows = connection.execute(
                "SELECT * FROM stage12_rollout_titles ORDER BY dvd_id"
            ).fetchall()
            return tuple(_state_from_row(row) for row in rows)
        finally:
            connection.close()

    def validate_explicit_retry(
        self,
        dvd_id: str,
        *,
        expected_sequence: int,
        media_path_identity: str,
        holding_identity: str,
        source_size_bytes: int,
        source_mtime_ns: int,
    ) -> Stage12RolloutState:
        """Validate one retryable title and its durable history without writes."""

        dvd_id = _validated_dvd_id(dvd_id)
        if type(expected_sequence) is not int or expected_sequence < 1:
            raise Stage12RolloutValidationError(
                "explicit retry requires a positive expected sequence"
            )
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "explicit retry title does not exist"
                )
            state = _state_from_row(row)
            if state.status != STATE_FAILED_RETRYABLE:
                raise Stage12InvalidTransitionError(
                    "explicit retry requires FAILED_RETRYABLE"
                )
            if state.transition_sequence != expected_sequence:
                raise Stage12InvalidTransitionError(
                    "explicit retry sequence does not match"
                )
            if (
                state.media_path_identity != media_path_identity
                or state.holding_identity != holding_identity
                or state.source_size_bytes != source_size_bytes
                or state.source_mtime_ns != source_mtime_ns
                or state.holding_identity != "jav:" + state.media_path_identity
            ):
                raise Stage12RolloutIdentityError(
                    "explicit retry source fingerprint differs from rollout"
                )
            if any(
                value is not None
                for value in (
                    state.artifact_path,
                    state.artifact_sha256,
                    state.report_path,
                    state.report_sha256,
                )
            ):
                raise Stage12RolloutIdentityError(
                    "explicit retry conflicts with recorded artifact provenance"
                )
            video = _canonical_video_for_state(
                dvd_id,
                state.media_path_identity,
            )
            expected_destination = derive_target_ko_relative(video)
            if state.destination_relative not in (None, expected_destination):
                raise Stage12RolloutIdentityError(
                    "explicit retry conflicts with recorded destination identity"
                )

            events = tuple(
                connection.execute(
                    """
                    SELECT * FROM stage12_rollout_events
                    WHERE dvd_id = ?
                    ORDER BY transition_sequence
                    """,
                    (dvd_id,),
                ).fetchall()
            )
            if (
                len(events) != state.transition_sequence
                or not events
                or int(events[-1]["transition_sequence"])
                != state.transition_sequence
                or events[-1]["to_status"] != state.status
                or events[-1]["reason"] != state.last_transition_reason
                or events[-1]["provenance_json"]
                != state.last_transition_provenance_json
            ):
                raise Stage12RolloutValidationError(
                    "explicit retry event history is inconsistent"
                )
            for event in events:
                if event["to_status"] in {STATE_GENERATED, STATE_PUBLISHED}:
                    raise Stage12RolloutIdentityError(
                        "explicit retry conflicts with prior generated or published state"
                    )
                provenance = _event_value_from_row(event)
                if provenance.get("publication_performed") is True:
                    raise Stage12RolloutIdentityError(
                        "explicit retry conflicts with publication provenance"
                    )
            return state

    def requeue_failed_generation(
        self,
        dvd_id: str,
        *,
        expected_sequence: int,
        expected_failure_reason: str,
        media_path_identity: str,
        holding_identity: str,
        source_size_bytes: int,
        source_mtime_ns: int,
        authorization: str,
    ) -> Stage12RolloutState:
        """Requeue one audited generation failure after source and history checks."""

        if type(expected_failure_reason) is not str or not expected_failure_reason:
            raise Stage12RolloutValidationError(
                "generation requeue requires the exact prior failure reason"
            )
        if type(authorization) is not str or not authorization.strip():
            raise Stage12RolloutValidationError(
                "generation requeue requires an authorization record"
            )

        state = self.validate_explicit_retry(
            dvd_id,
            expected_sequence=expected_sequence,
            media_path_identity=media_path_identity,
            holding_identity=holding_identity,
            source_size_bytes=source_size_bytes,
            source_mtime_ns=source_mtime_ns,
        )
        if state.last_transition_reason != expected_failure_reason:
            raise Stage12InvalidTransitionError(
                "generation requeue failure reason does not match"
            )
        if (
            state.eligibility != ELIGIBLE_NEEDS_KO
            or state.existing_ko != EXISTING_KO_ABSENT
            or state.destination_relative is not None
        ):
            raise Stage12RolloutIdentityError(
                "generation requeue requires an unpublished eligible title"
            )

        provenance_json = _canonical_provenance(
            {
                "operation": "STAGE11_EXPLICIT_GENERATION_REQUEUE",
                "authorization": authorization,
                "prior_failure_reason": expected_failure_reason,
                "prior_failure_sequence": expected_sequence,
                "holding_identity": holding_identity,
                "media_path_identity": media_path_identity,
                "source_size_bytes": source_size_bytes,
                "source_mtime_ns": source_mtime_ns,
            }
        )
        now = _utc_now()
        sequence = expected_sequence + 1
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "generation requeue title does not exist"
                )
            if (
                row["status"] != STATE_FAILED_RETRYABLE
                or int(row["transition_sequence"]) != expected_sequence
                or row["last_transition_reason"] != expected_failure_reason
            ):
                raise Stage12InvalidTransitionError(
                    "generation requeue state changed during preflight"
                )
            if (
                row["media_path_identity"] != media_path_identity
                or row["holding_identity"] != holding_identity
                or int(row["source_size_bytes"]) != source_size_bytes
                or int(row["source_mtime_ns"]) != source_mtime_ns
                or row["eligibility"] != ELIGIBLE_NEEDS_KO
                or row["existing_ko"] != EXISTING_KO_ABSENT
                or any(
                    row[field_name] is not None
                    for field_name in (
                        "artifact_path",
                        "artifact_sha256",
                        "report_path",
                        "report_sha256",
                        "destination_relative",
                    )
                )
            ):
                raise Stage12RolloutIdentityError(
                    "generation requeue source or publication identity changed"
                )

            cursor = connection.execute(
                """
                UPDATE stage12_rollout_titles
                SET status = ?, updated_at = ?, transition_sequence = ?,
                    last_transition_reason = ?,
                    last_transition_provenance_json = ?
                WHERE dvd_id = ? AND status = ? AND transition_sequence = ?
                """,
                (
                    STATE_PENDING,
                    now,
                    sequence,
                    "STAGE11_EXPLICIT_GENERATION_REQUEUE",
                    provenance_json,
                    dvd_id,
                    STATE_FAILED_RETRYABLE,
                    expected_sequence,
                ),
            )
            if cursor.rowcount != 1:
                raise Stage12InvalidTransitionError(
                    "generation requeue state changed during transition"
                )
            connection.execute(
                """
                INSERT INTO stage12_rollout_events(
                    dvd_id, from_status, to_status,
                    transition_sequence, transitioned_at,
                    reason, provenance_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dvd_id,
                    STATE_FAILED_RETRYABLE,
                    STATE_PENDING,
                    sequence,
                    now,
                    "STAGE11_EXPLICIT_GENERATION_REQUEUE",
                    provenance_json,
                ),
            )
            updated = self._get_in_transaction(connection, dvd_id)
            return _state_from_row(updated)

    def reopen_unresolved_execution_error(
        self,
        dvd_id: str,
        *,
        expected_sequence: int,
        expected_reason: str,
        media_path_identity: str,
        holding_identity: str,
        source_size_bytes: int,
        source_mtime_ns: int,
        authorization: str,
        dry_run: bool = False,
    ) -> Stage12RolloutState:
        """Reopen one title held by our own execution error, once.

        The title moves to FAILED_RETRYABLE so that its private claim can go
        on from the stored answers. The held event stays in the history and a
        new event is added after it. ``dry_run`` makes every check and no
        change.
        """

        dvd_id = _validated_dvd_id(dvd_id)
        if type(expected_sequence) is not int or expected_sequence < 1:
            raise Stage12RolloutValidationError(
                "reopen requires a positive expected sequence"
            )
        if expected_reason not in REOPENABLE_EXECUTION_ERRORS:
            raise Stage12InvalidTransitionError(
                "this held reason cannot be reopened"
            )
        if type(authorization) is not str or not authorization.strip():
            raise Stage12RolloutValidationError(
                "reopen requires an authorization record"
            )
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "reopen title does not exist"
                )
            state = _state_from_row(row)
            if (
                state.status != STATE_UNRESOLVED
                or state.transition_sequence != expected_sequence
                or state.last_transition_reason != expected_reason
            ):
                raise Stage12InvalidTransitionError(
                    "reopen requires the exact held state"
                )
            if (
                state.media_path_identity != media_path_identity
                or state.holding_identity != holding_identity
                or state.source_size_bytes != source_size_bytes
                or state.source_mtime_ns != source_mtime_ns
                or state.holding_identity != "jav:" + state.media_path_identity
            ):
                raise Stage12RolloutIdentityError(
                    "reopen source fingerprint differs from rollout"
                )
            if (
                state.eligibility != ELIGIBLE_NEEDS_KO
                or state.existing_ko != EXISTING_KO_ABSENT
                or any(
                    value is not None
                    for value in (
                        state.artifact_path,
                        state.artifact_sha256,
                        state.report_path,
                        state.report_sha256,
                        state.destination_relative,
                    )
                )
            ):
                raise Stage12RolloutIdentityError(
                    "reopen requires an unpublished eligible title"
                )
            events = tuple(
                connection.execute(
                    """
                    SELECT * FROM stage12_rollout_events
                    WHERE dvd_id = ? ORDER BY transition_sequence
                    """,
                    (dvd_id,),
                ).fetchall()
            )
            if (
                [int(event["transition_sequence"]) for event in events]
                != list(range(1, expected_sequence + 1))
                or events[-1]["from_status"] != STATE_RUNNING
                or events[-1]["to_status"] != STATE_UNRESOLVED
                or events[-1]["reason"] != expected_reason
                or events[-1]["provenance_json"]
                != state.last_transition_provenance_json
            ):
                raise Stage12RolloutValidationError(
                    "reopen event history is inconsistent"
                )
            if any(
                event["to_status"] in {STATE_GENERATED, STATE_PUBLISHED}
                for event in events
            ):
                raise Stage12RolloutIdentityError(
                    "reopen conflicts with prior generated or published state"
                )
            if any(
                event["reason"] == STAGE11_EXECUTION_ERROR_REOPENED
                for event in events
            ):
                raise Stage12InvalidTransitionError(
                    "this title was already reopened once"
                )
            held = _event_value_from_row(events[-1])
            claim_sequence = held.get("resume_claim_sequence")
            if (
                held.get("private_review") is not True
                or type(claim_sequence) is not int
                or not 1 <= claim_sequence < expected_sequence
            ):
                raise Stage12RolloutValidationError(
                    "reopen requires a private held claim"
                )
            if dry_run:
                return state

            provenance_json = _canonical_provenance(
                {
                    "operation": STAGE11_EXECUTION_ERROR_REOPENED,
                    "authorization": authorization,
                    "private_review": True,
                    "prior_hold_reason": expected_reason,
                    "prior_hold_sequence": expected_sequence,
                    "resume_claim_sequence": claim_sequence,
                }
            )
            now = _utc_now()
            sequence = expected_sequence + 1
            cursor = connection.execute(
                """
                UPDATE stage12_rollout_titles
                SET status = ?, updated_at = ?, transition_sequence = ?,
                    last_transition_reason = ?,
                    last_transition_provenance_json = ?
                WHERE dvd_id = ? AND status = ? AND transition_sequence = ?
                """,
                (
                    STATE_FAILED_RETRYABLE,
                    now,
                    sequence,
                    STAGE11_EXECUTION_ERROR_REOPENED,
                    provenance_json,
                    dvd_id,
                    STATE_UNRESOLVED,
                    expected_sequence,
                ),
            )
            if cursor.rowcount != 1:
                raise Stage12InvalidTransitionError(
                    "reopen state changed during transition"
                )
            connection.execute(
                """
                INSERT INTO stage12_rollout_events(
                    dvd_id, from_status, to_status,
                    transition_sequence, transitioned_at,
                    reason, provenance_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dvd_id,
                    STATE_UNRESOLVED,
                    STATE_FAILED_RETRYABLE,
                    sequence,
                    now,
                    STAGE11_EXECUTION_ERROR_REOPENED,
                    provenance_json,
                ),
            )
            return _state_from_row(self._get_in_transaction(connection, dvd_id))

    def validate_explicit_retry_recovery(
        self,
        dvd_id: str,
        *,
        expected_sequence: int,
        media_path_identity: str,
        holding_identity: str,
        source_size_bytes: int,
        source_mtime_ns: int,
    ) -> Stage12RolloutState:
        """Validate one stranded explicit retry without changing its state."""

        dvd_id = _validated_dvd_id(dvd_id)
        if type(expected_sequence) is not int or expected_sequence < 1:
            raise Stage12RolloutValidationError(
                "explicit retry recovery requires a positive expected sequence"
            )
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "explicit retry recovery title does not exist"
                )
            state = _state_from_row(row)
            if state.status != STATE_RUNNING:
                raise Stage12InvalidTransitionError(
                    "explicit retry recovery requires RUNNING"
                )
            if state.transition_sequence != expected_sequence:
                raise Stage12InvalidTransitionError(
                    "explicit retry recovery sequence does not match"
                )
            if (
                state.last_transition_reason != STAGE12_EXPLICIT_RETRY_START
                or state.media_path_identity != media_path_identity
                or state.holding_identity != holding_identity
                or state.source_size_bytes != source_size_bytes
                or state.source_mtime_ns != source_mtime_ns
                or state.holding_identity != "jav:" + state.media_path_identity
            ):
                raise Stage12RolloutIdentityError(
                    "explicit retry recovery identity or start reason differs"
                )
            if any(
                value is not None
                for value in (
                    state.artifact_path,
                    state.artifact_sha256,
                    state.report_path,
                    state.report_sha256,
                )
            ):
                raise Stage12RolloutIdentityError(
                    "explicit retry recovery conflicts with recorded artifacts"
                )
            video = _canonical_video_for_state(
                dvd_id,
                state.media_path_identity,
            )
            expected_destination = derive_target_ko_relative(video)
            if state.destination_relative not in (None, expected_destination):
                raise Stage12RolloutIdentityError(
                    "explicit retry recovery conflicts with destination identity"
                )

            events = tuple(
                connection.execute(
                    """
                    SELECT * FROM stage12_rollout_events
                    WHERE dvd_id = ? ORDER BY transition_sequence
                    """,
                    (dvd_id,),
                ).fetchall()
            )
            if (
                len(events) != state.transition_sequence
                or not events
                or int(events[-1]["transition_sequence"])
                != state.transition_sequence
                or events[-1]["from_status"] != STATE_FAILED_RETRYABLE
                or events[-1]["to_status"] != STATE_RUNNING
                or events[-1]["reason"] != STAGE12_EXPLICIT_RETRY_START
                or events[-1]["provenance_json"]
                != state.last_transition_provenance_json
            ):
                raise Stage12RolloutValidationError(
                    "explicit retry recovery event history is inconsistent"
                )
            for event in events:
                if event["to_status"] in {STATE_GENERATED, STATE_PUBLISHED}:
                    raise Stage12RolloutIdentityError(
                        "explicit retry recovery conflicts with generated or published state"
                    )
                if _event_value_from_row(event).get("publication_performed") is True:
                    raise Stage12RolloutIdentityError(
                        "explicit retry recovery conflicts with publication provenance"
                    )
            return state

    def transition(
        self,
        dvd_id: str,
        to_status: str,
        *,
        reason: str,
        provenance: Mapping[str, object],
        expected_from: str | None = None,
        expected_sequence: int | None = None,
        expected_previous_event: tuple[str | None, str, str] | None = None,
        artifact_path: str | None = None,
        artifact_sha256: str | None = None,
        report_path: str | None = None,
        report_sha256: str | None = None,
        destination_relative: str | None = None,
    ) -> Stage12RolloutState:
        dvd_id = _validated_dvd_id(dvd_id)
        if to_status not in STATE_STATUSES:
            raise Stage12InvalidTransitionError(
                "unknown target rollout status"
            )
        if type(reason) is not str or not reason:
            raise Stage12RolloutValidationError(
                "transition reason must be non-empty"
            )
        provenance_json = _canonical_provenance(provenance)
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "cannot transition a missing rollout state"
                )
            current_status = row["status"]
            current_sequence = int(row["transition_sequence"])
            if expected_from is not None and expected_from != current_status:
                raise Stage12InvalidTransitionError(
                    "transition source status does not match"
                )
            if expected_sequence is not None:
                if type(expected_sequence) is not int or expected_sequence < 1:
                    raise Stage12RolloutValidationError(
                        "expected transition sequence must be a positive exact integer"
                    )
                if expected_sequence != current_sequence:
                    raise Stage12InvalidTransitionError(
                        "rollout transition sequence does not match"
                    )
            if expected_previous_event is not None:
                if (
                    not isinstance(expected_previous_event, tuple)
                    or len(expected_previous_event) != 3
                ):
                    raise Stage12RolloutValidationError(
                        "expected previous event must be a transition tuple"
                    )
                previous_event = connection.execute(
                    """
                    SELECT from_status, to_status, reason
                    FROM stage12_rollout_events
                    WHERE dvd_id = ? AND transition_sequence = ?
                    """,
                    (dvd_id, current_sequence),
                ).fetchone()
                if previous_event is None or tuple(previous_event) != expected_previous_event:
                    raise Stage12InvalidTransitionError(
                        "latest rollout event does not match expected transition"
                    )
            if to_status not in _ALLOWED_TRANSITIONS[current_status]:
                raise Stage12InvalidTransitionError(
                    current_status + " cannot transition to " + to_status
                )
            if (
                current_status == STATE_RUNNING
                and to_status == STATE_PENDING
                and reason != "CRASH_RECOVERY"
            ):
                raise Stage12InvalidTransitionError(
                    "RUNNING to PENDING requires crash recovery"
                )

            metadata = {
                "artifact_path": row["artifact_path"],
                "artifact_sha256": row["artifact_sha256"],
                "report_path": row["report_path"],
                "report_sha256": row["report_sha256"],
                "destination_relative": row["destination_relative"],
            }
            supplied = {
                "artifact_path": artifact_path,
                "artifact_sha256": artifact_sha256,
                "report_path": report_path,
                "report_sha256": report_sha256,
                "destination_relative": destination_relative,
            }
            for field_name, value in supplied.items():
                if value is None:
                    continue
                if field_name.endswith("sha256"):
                    value = _validated_sha(value, field_name=field_name)
                elif field_name.endswith("path"):
                    value = _validated_metadata_path(value, field_name=field_name)
                elif field_name == "destination_relative":
                    value = _validated_destination_relative(value)
                if (
                    metadata[field_name] is not None
                    and metadata[field_name] != value
                ):
                    raise Stage12RolloutIdentityError(
                        field_name + " cannot be replaced after recording"
                    )
                metadata[field_name] = value

            if to_status in {STATE_GENERATED, STATE_PUBLISHED}:
                for field_name in (
                    "artifact_path",
                    "artifact_sha256",
                    "report_path",
                    "report_sha256",
                ):
                    if metadata[field_name] is None:
                        raise Stage12RolloutValidationError(
                            to_status
                            + " requires complete artifact/report provenance"
                        )
            if to_status == STATE_PUBLISHED:
                if metadata["destination_relative"] is None:
                    raise Stage12RolloutValidationError(
                        "PUBLISHED requires destination identity"
                    )
                video = _canonical_video_for_state(
                    dvd_id,
                    row["media_path_identity"],
                )
                if metadata["destination_relative"] != derive_target_ko_relative(video):
                    raise Stage12RolloutIdentityError(
                        "PUBLISHED destination is not canonical"
                    )
                if (
                    provenance.get("publication_performed") is not True
                    or provenance.get("atomic_install") is not True
                    or provenance.get("destination_verified") is not True
                    or provenance.get("destination_relative")
                    != metadata["destination_relative"]
                ):
                    raise Stage12RolloutValidationError(
                        "PUBLISHED requires verified atomic publication provenance"
                    )
                destination_sha256 = provenance.get("destination_sha256")
                _validated_sha(
                    destination_sha256,
                    field_name="destination_sha256",
                )
                if destination_sha256 != metadata["artifact_sha256"]:
                    raise Stage12RolloutIdentityError(
                        "published destination SHA differs from CLEAN artifact"
                    )

            now = _utc_now()
            sequence = int(row["transition_sequence"]) + 1
            cursor = connection.execute(
                """
                UPDATE stage12_rollout_titles
                SET status = ?, artifact_path = ?, artifact_sha256 = ?,
                    report_path = ?, report_sha256 = ?,
                    destination_relative = ?, updated_at = ?,
                    transition_sequence = ?, last_transition_reason = ?,
                    last_transition_provenance_json = ?
                WHERE dvd_id = ? AND status = ? AND transition_sequence = ?
                """,
                (
                    to_status,
                    metadata["artifact_path"],
                    metadata["artifact_sha256"],
                    metadata["report_path"],
                    metadata["report_sha256"],
                    metadata["destination_relative"],
                    now,
                    sequence,
                    reason,
                    provenance_json,
                    dvd_id,
                    current_status,
                    current_sequence,
                ),
            )
            if cursor.rowcount != 1:
                raise Stage12InvalidTransitionError(
                    "rollout state changed during transition"
                )
            connection.execute(
                """
                INSERT INTO stage12_rollout_events(
                    dvd_id, from_status, to_status,
                    transition_sequence, transitioned_at,
                    reason, provenance_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dvd_id,
                    current_status,
                    to_status,
                    sequence,
                    now,
                    reason,
                    provenance_json,
                ),
            )
            updated = self._get_in_transaction(connection, dvd_id)
            return _state_from_row(updated)

    def record_verified_publication_proof(
        self,
        dvd_id: str,
        *,
        publication_provenance: Mapping[str, object],
        evidence: Stage12PublicationReconciliationEvidence,
    ) -> Stage12RolloutState:
        """Backfill an audited proof for a legacy post-publication failure.

        The historical failure event is immutable.  This method only accepts
        a retryable failure whose event history has a GENERATED ->
        FAILED_RETRYABLE witness with the exact canonical destination, plus a
        caller-supplied publication proof and current Jellyfin verification.
        It records a same-status audit event so the normal reconciliation API
        can consume the proof without rerunning publication or generation.
        """

        dvd_id = _validated_dvd_id(dvd_id)
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "cannot backfill proof for a missing rollout state"
                )
            if row["status"] != STATE_FAILED_RETRYABLE:
                raise Stage12InvalidTransitionError(
                    row["status"]
                    + " cannot receive a legacy publication proof"
                )
            state = _state_from_row(row)
            event_rows = tuple(
                connection.execute(
                    """
                    SELECT * FROM stage12_rollout_events
                    WHERE dvd_id = ?
                    ORDER BY event_id
                    """,
                    (dvd_id,),
                ).fetchall()
            )
            validated_provenance = _validate_publication_provenance(
                state,
                publication_provenance,
                require_artifact_report_identity=True,
            )
            verification = _validate_reconciliation_evidence(
                state,
                evidence,
            )

            backfill_seen = False
            for event_row in event_rows:
                if event_row["reason"] != PUBLICATION_PROOF_BACKFILLED:
                    continue
                event_value = _event_value_from_row(event_row)
                stored_provenance = event_value.get(
                    "publication_provenance"
                )
                stored_verification = event_value.get(
                    "jellyfin_verification"
                )
                if not isinstance(stored_provenance, Mapping):
                    raise Stage12RolloutValidationError(
                        "stored backfilled publication proof is not an object"
                    )
                if not isinstance(stored_verification, Mapping):
                    raise Stage12RolloutValidationError(
                        "stored backfilled Jellyfin verification is not an object"
                    )
                stored_provenance = _validate_publication_provenance(
                    state,
                    stored_provenance,
                    require_artifact_report_identity=True,
                )
                if (
                    _canonical_provenance(stored_provenance)
                    == _canonical_provenance(validated_provenance)
                    and _canonical_provenance(dict(stored_verification))
                    == _canonical_provenance(verification)
                ):
                    backfill_seen = True
                    continue
                raise Stage12RolloutIdentityError(
                    "conflicting legacy publication proof backfill"
                )
            if backfill_seen:
                return state

            existing_candidates = [
                candidate
                for event_row in event_rows
                if (candidate := _publication_candidate_from_event(
                    event_row["provenance_json"]
                ))
                is not None
            ]
            if existing_candidates:
                existing_provenance = _publication_provenance_from_events(
                    event_rows
                )
                existing_provenance = _validate_publication_provenance(
                    state,
                    existing_provenance,
                )
                if _canonical_provenance(existing_provenance) == _canonical_provenance(
                    validated_provenance
                ):
                    raise Stage12RolloutIdentityError(
                        "publication proof already exists; backfill is not required"
                    )
                raise Stage12RolloutIdentityError(
                    "conflicting publication provenance"
                )

            legacy_publication_witness = False
            for event_row in event_rows:
                if (
                    event_row["from_status"] != STATE_GENERATED
                    or event_row["to_status"] != STATE_FAILED_RETRYABLE
                ):
                    continue
                event_value = _event_value_from_row(event_row)
                try:
                    _validated_identity_string(
                        event_value.get("operation"),
                        field_name="legacy failure operation",
                    )
                    _validated_identity_string(
                        event_value.get("error_type"),
                        field_name="legacy failure error_type",
                    )
                except Stage12RolloutValidationError:
                    continue
                if event_value.get("retry_performed") is not False:
                    continue
                legacy_destination = event_value.get(
                    "destination_relative",
                    event_value.get("destination"),
                )
                if legacy_destination is None:
                    continue
                if (
                    _validated_destination_relative(legacy_destination)
                    == _validated_destination_relative(
                        state.destination_relative
                    )
                ):
                    legacy_publication_witness = True
                    break
            if not legacy_publication_witness:
                raise Stage12RolloutValidationError(
                    "legacy publication witness is missing"
                )

            for event_row in event_rows:
                event_value = _event_value_from_row(event_row)
                prior_verification = event_value.get(
                    "jellyfin_verification"
                )
                if prior_verification is None:
                    continue
                if not isinstance(prior_verification, Mapping):
                    raise Stage12RolloutValidationError(
                        "stored Jellyfin verification is not an object"
                    )
                if (
                    _canonical_provenance(dict(prior_verification))
                    != _canonical_provenance(verification)
                ):
                    raise Stage12RolloutIdentityError(
                        "conflicting Jellyfin reconciliation evidence"
                    )

            now = _utc_now()
            sequence = int(row["transition_sequence"]) + 1
            provenance = _canonical_provenance(
                {
                    "operation": "STAGE12_PUBLICATION_PROOF_BACKFILL",
                    "event": PUBLICATION_PROOF_BACKFILLED,
                    "legacy": True,
                    "publication_provenance": validated_provenance,
                    "jellyfin_verification": verification,
                    "nas_write_performed": False,
                    "controller_call_performed": False,
                }
            )
            cursor = connection.execute(
                """
                UPDATE stage12_rollout_titles
                SET updated_at = ?, transition_sequence = ?,
                    last_transition_reason = ?,
                    last_transition_provenance_json = ?
                WHERE dvd_id = ? AND status = ?
                """,
                (
                    now,
                    sequence,
                    PUBLICATION_PROOF_BACKFILLED,
                    provenance,
                    dvd_id,
                    STATE_FAILED_RETRYABLE,
                ),
            )
            if cursor.rowcount != 1:
                raise Stage12InvalidTransitionError(
                    "rollout state changed during proof backfill"
                )
            connection.execute(
                """
                INSERT INTO stage12_rollout_events(
                    dvd_id, from_status, to_status,
                    transition_sequence, transitioned_at,
                    reason, provenance_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dvd_id,
                    STATE_FAILED_RETRYABLE,
                    STATE_FAILED_RETRYABLE,
                    sequence,
                    now,
                    PUBLICATION_PROOF_BACKFILLED,
                    provenance,
                ),
            )
            updated = self._get_in_transaction(connection, dvd_id)
            return _state_from_row(updated)

    def reconcile_published(
        self,
        dvd_id: str,
        *,
        evidence: Stage12PublicationReconciliationEvidence,
    ) -> Stage12RolloutState:
        """Reconcile a verified publication without rerunning or rewriting it.

        This is deliberately not part of the general transition table.  It
        accepts only a retryable post-publication failure with an explicit
        successful publication witness in the durable event history and an
        independently supplied exact destination/Jellyfin verification.
        """

        dvd_id = _validated_dvd_id(dvd_id)
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError(
                    "cannot reconcile a missing rollout state"
                )
            current_status = row["status"]
            if current_status not in {
                STATE_FAILED_RETRYABLE,
                STATE_PUBLISHED,
            }:
                raise Stage12InvalidTransitionError(
                    current_status
                    + " cannot be reconciled to "
                    + STATE_PUBLISHED
                )
            state = _state_from_row(row)
            event_rows = tuple(
                connection.execute(
                    """
                    SELECT * FROM stage12_rollout_events
                    WHERE dvd_id = ?
                    ORDER BY event_id
                    """,
                    (dvd_id,),
                ).fetchall()
            )
            publication_provenance = (
                _publication_provenance_from_events(event_rows)
            )
            publication_provenance = _validate_publication_provenance(
                state,
                publication_provenance,
            )
            verification = _validate_reconciliation_evidence(
                state,
                evidence,
            )

            for event_row in event_rows:
                try:
                    event_value = json.loads(
                        event_row["provenance_json"]
                    )
                except (TypeError, ValueError, UnicodeError) as error:
                    raise Stage12RolloutValidationError(
                        "rollout event provenance is invalid JSON"
                    ) from error
                if not isinstance(event_value, Mapping):
                    raise Stage12RolloutValidationError(
                        "rollout event provenance is not an object"
                    )
                prior_verification = event_value.get(
                    "jellyfin_verification"
                )
                if prior_verification is not None:
                    if not isinstance(prior_verification, Mapping):
                        raise Stage12RolloutValidationError(
                            "stored Jellyfin verification is not an object"
                        )
                    if (
                        _canonical_provenance(dict(prior_verification))
                        != _canonical_provenance(verification)
                    ):
                        raise Stage12RolloutIdentityError(
                            "conflicting Jellyfin reconciliation evidence"
                        )

                for known_key in (
                    "jellyfin_recognition",
                    "jellyfin_verification",
                ):
                    known = event_value.get(known_key)
                    if not isinstance(known, Mapping):
                        continue
                    known_values = {
                        "item_id": known.get(
                            "item_id",
                            known.get("jellyfin_item_id"),
                        ),
                        "item_path": known.get(
                            "item_path",
                            known.get("jellyfin_item_path"),
                        ),
                        "subtitle_path": known.get(
                            "subtitle_path",
                            known.get("jellyfin_subtitle_path"),
                        ),
                        "subtitle_language": known.get(
                            "subtitle_language",
                            known.get("language"),
                        ),
                        "external_visible": known.get(
                            "external_visible"
                        ),
                    }
                    expected_values = {
                        "item_id": verification[
                            "jellyfin_item_id"
                        ],
                        "item_path": verification[
                            "jellyfin_item_path"
                        ],
                        "subtitle_path": verification[
                            "jellyfin_subtitle_path"
                        ],
                        "subtitle_language": verification[
                            "subtitle_language"
                        ],
                        "external_visible": verification[
                            "external_visible"
                        ],
                    }
                    for field_name, known_value in known_values.items():
                        if known_value is None:
                            continue
                        if field_name == "subtitle_language":
                            known_value = str(known_value).casefold()
                        if known_value != expected_values[field_name]:
                            raise Stage12RolloutIdentityError(
                                "stored Jellyfin identity conflicts with "
                                + field_name
                            )

            if current_status == STATE_PUBLISHED:
                return state

            now = _utc_now()
            sequence = int(row["transition_sequence"]) + 1
            provenance = _canonical_provenance(
                {
                    "operation": "STAGE12_PUBLICATION_RECONCILIATION",
                    "event": PUBLICATION_RECONCILED,
                    "publication_provenance": publication_provenance,
                    "jellyfin_verification": verification,
                    "nas_write_performed": False,
                    "controller_call_performed": False,
                }
            )
            cursor = connection.execute(
                """
                UPDATE stage12_rollout_titles
                SET status = ?, updated_at = ?, transition_sequence = ?,
                    last_transition_reason = ?,
                    last_transition_provenance_json = ?
                WHERE dvd_id = ? AND status = ?
                """,
                (
                    STATE_PUBLISHED,
                    now,
                    sequence,
                    PUBLICATION_RECONCILED,
                    provenance,
                    dvd_id,
                    STATE_FAILED_RETRYABLE,
                ),
            )
            if cursor.rowcount != 1:
                raise Stage12InvalidTransitionError(
                    "rollout state changed during reconciliation"
                )
            connection.execute(
                """
                INSERT INTO stage12_rollout_events(
                    dvd_id, from_status, to_status,
                    transition_sequence, transitioned_at,
                    reason, provenance_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dvd_id,
                    STATE_FAILED_RETRYABLE,
                    STATE_PUBLISHED,
                    sequence,
                    now,
                    PUBLICATION_RECONCILED,
                    provenance,
                ),
            )
            updated = self._get_in_transaction(connection, dvd_id)
            return _state_from_row(updated)

    def recover_running(self, dvd_id: str) -> Stage12RolloutState:
        return self.transition(
            dvd_id,
            STATE_PENDING,
            expected_from=STATE_RUNNING,
            reason="CRASH_RECOVERY",
            provenance={
                "operation": "RECOVER_RUNNING",
                "from": STATE_RUNNING,
                "to": STATE_PENDING,
            },
        )

    def recover_explicit_retry_running(
        self,
        dvd_id: str,
        *,
        expected_sequence: int,
    ) -> Stage12RolloutState:
        """Move one stranded explicit retry to retryable, with event CAS."""

        return self.transition(
            dvd_id,
            STATE_FAILED_RETRYABLE,
            expected_from=STATE_RUNNING,
            expected_sequence=expected_sequence,
            expected_previous_event=(
                STATE_FAILED_RETRYABLE,
                STATE_RUNNING,
                STAGE12_EXPLICIT_RETRY_START,
            ),
            reason=STAGE12_EXPLICIT_RETRY_CRASH_RECOVERY,
            provenance={
                "operation": "RECOVER_EXPLICIT_RETRY",
                "from": STATE_RUNNING,
                "to": STATE_FAILED_RETRYABLE,
                "recovery": "EXPLICIT_RETRY_CRASH",
                "recovered_start_reason": STAGE12_EXPLICIT_RETRY_START,
            },
        )


    def read_replacement_original(self, dvd_id: str) -> Stage12RolloutState:
        """Read-only original state/proof; never migrate schema during preflight."""
        dvd_id = _validated_dvd_id(dvd_id)
        connection = sqlite3.connect(self.state_path.as_uri() + '?mode=ro', uri=True)
        connection.row_factory = sqlite3.Row
        try:
            connection.execute('BEGIN')
            row = self._get_in_transaction(connection, dvd_id)
            if row is None:
                raise Stage12RolloutValidationError('replacement title does not exist')
            state = _state_from_row(row)
            if state.status == STATE_PUBLISHED:
                events = tuple(connection.execute(
                    'SELECT * FROM stage12_rollout_events WHERE dvd_id=? ORDER BY event_id',
                    (dvd_id,)).fetchall())
                _validate_publication_provenance(state, _publication_provenance_from_events(events))
            return state
        finally:
            connection.close()

    def replacement_history(self, dvd_id: str) -> tuple[dict[str, object], ...]:
        """Append-only replacement journal, separate from original publications."""
        dvd_id = _validated_dvd_id(dvd_id)
        connection = sqlite3.connect(self.state_path.as_uri() + '?mode=ro', uri=True)
        try:
            if connection.execute("SELECT 1 FROM sqlite_master WHERE name='stage12_replacement_events'").fetchone() is None:
                return ()
            rows = connection.execute(
                'SELECT event_json FROM stage12_replacement_events WHERE dvd_id=? ORDER BY sequence',
                (dvd_id,),
            ).fetchall()
            return tuple(json.loads(row[0]) for row in rows)
        finally:
            connection.close()

    def effective_publication(self, dvd_id: str) -> Stage12RolloutState:
        """Current artifact view; the original published row/events are immutable."""
        from dataclasses import replace
        state = self.read_replacement_original(dvd_id)
        history = self.replacement_history(dvd_id)
        for event in reversed(history):
            if event['effective_sha256'] == event['plan']['new_sha256']:
                plan = event['plan']
                return replace(state, artifact_sha256=plan['new_sha256'],
                               artifact_path=plan['artifact_path'], report_path=plan['report_path'],
                               report_sha256=plan['report_sha256'])
        return state

    def append_replacement(self, plan: Mapping[str, object], phase: str, *,
                           expected_sequence: int, nas_sha256: str | None = None,
                           jellyfin_evidence: Stage12PublicationReconciliationEvidence | None = None,
                           backup_relative: str | None = None,
                           backup_sha256: str | None = None,
                           authorization=None) -> dict[str, object]:
        """Native transactional API. Only append; never update publication history.

        The caller holds a title-scoped execution lock across external effects.
        Event sequence CAS also rejects stale/competing journal mutations.
        """
        from dataclasses import replace
        from teddy_discovery_stage12_replacement import (
            validate_authorization, validate_plan, validate_backup_evidence,
        )
        plan = validate_plan(plan)
        validate_authorization(authorization, plan['dvd_id'], plan['old_sha256'], plan['new_sha256'])
        transitions = {
            None: {'INTENT_RECORDED'},
            'INTENT_RECORDED': {'NAS_PENDING', 'FAILED_TERMINAL'},
            'NAS_PENDING': {'NAS_REPLACED', 'FAILED_RETRYABLE', 'FAILED_TERMINAL'},
            'NAS_REPLACED': {'JELLYFIN_PENDING', 'FAILED_TERMINAL'},
            'JELLYFIN_PENDING': {'COMPLETED', 'FAILED_RETRYABLE', 'FAILED_TERMINAL'},
            'FAILED_RETRYABLE': {'NAS_PENDING', 'JELLYFIN_PENDING', 'FAILED_TERMINAL'},
            'COMPLETED': set(), 'FAILED_TERMINAL': set(),
        }
        with self._transaction() as connection:
            row = self._get_in_transaction(connection, plan['dvd_id'])
            if row is None:
                raise Stage12RolloutValidationError('replacement title does not exist')
            state = _state_from_row(row)
            if state.status != STATE_PUBLISHED:
                raise Stage12RolloutValidationError('replacement requires PUBLISHED')
            publication_rows = tuple(connection.execute(
                'SELECT * FROM stage12_rollout_events WHERE dvd_id=? ORDER BY event_id',
                (plan['dvd_id'],)).fetchall())
            _validate_publication_provenance(state, _publication_provenance_from_events(publication_rows))
            events = tuple(json.loads(r[0]) for r in connection.execute(
                'SELECT event_json FROM stage12_replacement_events WHERE dvd_id=? ORDER BY sequence',
                (plan['dvd_id'],)).fetchall())
            if type(expected_sequence) is not int or expected_sequence != len(events):
                raise Stage12RolloutValidationError('replacement event sequence is stale')
            last = events[-1] if events else None
            same = last is not None and last['operation_id'] == plan['operation_id']
            if same and last['plan'] != plan:
                raise Stage12RolloutValidationError('replacement operation provenance detached')
            if not same and last is not None and last['phase'] != 'COMPLETED':
                raise Stage12RolloutValidationError('another replacement is unresolved')
            previous_phase = last['phase'] if same else None
            if phase not in transitions.get(previous_phase, set()):
                raise Stage12RolloutValidationError('invalid replacement phase transition')
            effective_sha = last['effective_sha256'] if last else state.artifact_sha256
            prior_backup = None
            if same and last is not None and (last.get('backup_relative') is not None
                                               or last.get('backup_sha256') is not None):
                prior_backup = validate_backup_evidence(
                    plan, last.get('backup_relative'), last.get('backup_sha256'))
            if prior_backup is not None:
                if backup_relative is None and backup_sha256 is None:
                    backup_relative = prior_backup['backup_relative']
                    backup_sha256 = prior_backup['backup_sha256']
                elif (backup_relative != prior_backup['backup_relative']
                      or backup_sha256 != prior_backup['backup_sha256']):
                    raise Stage12RolloutValidationError('replacement backup provenance changed')
            requires_backup = (
                phase in {'NAS_REPLACED', 'JELLYFIN_PENDING', 'COMPLETED'}
                or (phase == 'FAILED_RETRYABLE' and effective_sha == plan['new_sha256'])
                or prior_backup is not None
            )
            backup = None
            if backup_relative is not None or backup_sha256 is not None:
                try:
                    backup = validate_backup_evidence(plan, backup_relative, backup_sha256)
                except Exception as error:
                    raise Stage12RolloutValidationError('replacement backup evidence is invalid') from error
            elif requires_backup:
                raise Stage12RolloutValidationError('replacement backup evidence is required')
            if not same and effective_sha != plan['old_sha256']:
                raise Stage12RolloutValidationError('replacement old SHA differs from effective publication')
            expected_fingerprint = {key: getattr(state, key) for key in (
                'holding_identity', 'media_path_identity', 'source_size_bytes', 'source_mtime_ns')}
            if plan['source_fingerprint'] != expected_fingerprint or plan['destination_relative'] != state.destination_relative:
                raise Stage12RolloutValidationError('replacement source/destination detached')
            if phase in {'NAS_REPLACED', 'JELLYFIN_PENDING', 'COMPLETED'}:
                if nas_sha256 != plan['new_sha256']:
                    raise Stage12RolloutValidationError('replacement new NAS witness required')
                effective_sha = plan['new_sha256']
            elif nas_sha256 is not None:
                _validated_sha(nas_sha256, field_name='replacement NAS SHA')
            jellyfin = None
            if phase == 'COMPLETED':
                jellyfin = _validate_reconciliation_evidence(
                    replace(state, artifact_sha256=plan['new_sha256']), jellyfin_evidence)
            timestamp = _utc_now()
            operation_sequence = last['replacement_sequence'] if same else sum(
                event['phase'] == 'INTENT_RECORDED' for event in events) + 1
            event = dict(dvd_id=plan['dvd_id'], operation_id=plan['operation_id'],
                         replacement_sequence=operation_sequence,
                         started_at=last['started_at'] if same else timestamp,
                         sequence=len(events)+1, phase=phase, plan=plan,
                         operator_approved=True, source_fingerprint=expected_fingerprint,
                         nas_sha256=nas_sha256, jellyfin_verification=jellyfin,
                         backup_relative=(backup['backup_relative'] if backup else None),
                         backup_sha256=(backup['backup_sha256'] if backup else None),
                         effective_sha256=effective_sha, timestamp=timestamp,
                         completed_at=timestamp if phase == 'COMPLETED' else None)
            connection.execute(
                'INSERT INTO stage12_replacement_events(dvd_id,sequence,operation_id,event_json) VALUES(?,?,?,?)',
                (plan['dvd_id'], event['sequence'], plan['operation_id'], _canonical_provenance(event)))
            return event

    @contextmanager
    def replacement_execution_lock(self, dvd_id: str):
        """Serialize one title's external effects; unrelated titles stay independent."""
        dvd_id = _validated_dvd_id(dvd_id)
        path = Path(str(self.writer_lock_path) + '.replacement-' + dvd_id)
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor = os.open(path, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
        try:
            info = os.fstat(descriptor)
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise Stage12RolloutValidationError('unsafe replacement execution lock')
            fcntl.flock(descriptor, fcntl.LOCK_EX)
            yield
        finally:
            os.close(descriptor)


def _safe_artifact_root(value: str | Path) -> Path:
    path = Path(value).expanduser()
    if not path.is_absolute() or path == Path("/") or ".." in path.parts:
        raise Stage12PublicationPreflightError(
            "artifact_root must be an absolute non-root path"
        )
    if Path("/var/tmp") == path or Path("/var/tmp") in path.parents:
        raise Stage12PublicationPreflightError(
            "calibration artifacts under /var/tmp are forbidden"
        )
    if path.exists() and path.is_symlink():
        raise Stage12PublicationPreflightError(
            "artifact_root must not be a symlink"
        )
    return path


def _artifact_path(root: Path, dvd_id: str, filename: str) -> Path:
    directory = root / dvd_id
    path = directory / filename
    if path.parent != directory or path.name != filename:
        raise Stage12PublicationPreflightError(
            "artifact path is not bounded to the title directory"
        )
    return path


def _read_local_regular(path: Path, *, max_bytes: int) -> bytes:
    try:
        before = path.stat()
        info = path.lstat()
    except OSError as error:
        raise Stage12PublicationPreflightError(
            "artifact file cannot be inspected"
        ) from error
    if not stat.S_ISREG(info.st_mode) or path.is_symlink():
        raise Stage12PublicationPreflightError(
            "artifact file is not a regular non-symlink file"
        )
    if before.st_size <= 0 or before.st_size > max_bytes:
        raise Stage12PublicationPreflightError(
            "artifact file is outside its bounded size"
        )
    try:
        payload = path.read_bytes()
        after = path.stat()
    except OSError as error:
        raise Stage12PublicationPreflightError(
            "artifact file cannot be read"
        ) from error
    if (
        len(payload) != before.st_size
        or after.st_size != before.st_size
        or after.st_mtime_ns != before.st_mtime_ns
    ):
        raise Stage12PublicationPreflightError(
            "artifact file changed during read"
        )
    return payload


def _record_video(record: Stage12HoldingInventoryRecord) -> CanonicalVideoHolding:
    if record.dvd_id is None or record.media_path_identity is None:
        raise Stage12PublicationPreflightError(
            "canary record lacks source identity"
        )
    return _canonical_video_for_state(
        record.dvd_id,
        record.media_path_identity,
    )


def _artifact_bundle_paths(
    artifact_root: Path,
    dvd_id: str,
) -> tuple[Path, Path, Path]:
    return (
        _artifact_path(artifact_root, dvd_id, BASELINE_ASR_FILENAME),
        _artifact_path(artifact_root, dvd_id, CLEAN_SRT_FILENAME),
        _artifact_path(artifact_root, dvd_id, MECHANICAL_REPORT_FILENAME),
    )


def _path_presence(path: Path) -> str:
    try:
        info = path.lstat()
    except FileNotFoundError:
        return "ABSENT"
    except OSError:
        return "INVALID"
    if not stat.S_ISREG(info.st_mode) or path.is_symlink():
        return "INVALID"
    return "PRESENT"


def _preflight_artifact_bundle(
    record: Stage12HoldingInventoryRecord,
    artifact_root: Path,
) -> tuple[Path, Path, str, str]:
    baseline_path, clean_path, report_path = _artifact_bundle_paths(
        artifact_root,
        record.dvd_id,
    )
    presence = tuple(
        _path_presence(path)
        for path in (baseline_path, clean_path, report_path)
    )
    if presence != ("PRESENT", "PRESENT", "PRESENT"):
        raise Stage12PublicationPreflightError(
            "artifact bundle is incomplete or unsafe"
        )

    clean_raw = _read_local_regular(
        clean_path,
        max_bytes=MAX_SUBTITLE_BYTES,
    )
    clean_sha = hashlib.sha256(clean_raw).hexdigest()
    try:
        document = parse_subtitle_bytes(clean_raw, "srt")
        canonical = generate_korean_srt(document.cues)
    except SubtitleTextError as error:
        raise Stage12PublicationPreflightError(
            "CLEAN SRT is malformed"
        ) from error
    if canonical.payload != clean_raw or canonical.sha256 != clean_sha:
        raise Stage12PublicationPreflightError(
            "CLEAN SRT is not canonical"
        )

    report_raw = _read_local_regular(
        report_path,
        max_bytes=MAX_STAGE11_REPORT_BYTES,
    )
    report_sha = hashlib.sha256(report_raw).hexdigest()
    try:
        report = _parse_report(report_raw)
    except Exception as error:
        raise Stage12PublicationPreflightError(
            "mechanical report is invalid"
        ) from error
    if (
        report["title"] != record.dvd_id
        or report["clean_artifact_path"] != str(clean_path)
        or report["clean_sha256"] != clean_sha
        or report["baseline_artifact_path"] != str(baseline_path)
        or report["publication_performed"] is not False
    ):
        raise Stage12PublicationPreflightError(
            "mechanical report is detached from CLEAN artifact"
        )

    quality_counts = report["source_quality_counts"]
    if (
        type(quality_counts) is not dict
        or set(quality_counts)
        != {"KEEP", "REQUIRE_SECOND_EVIDENCE", "OMIT"}
        or any(
            type(value) is not int or value < 0
            for value in quality_counts.values()
        )
        or sum(quality_counts.values()) <= 0
    ):
        raise Stage12PublicationPreflightError(
            "mechanical report source-quality counts are invalid"
        )
    for field_name in ("targeted_source_count", "targeted_window_count"):
        value = report[field_name]
        if type(value) is not int or value < 0:
            raise Stage12PublicationPreflightError(
                "mechanical report " + field_name + " is invalid"
            )
    targeted_reused = (
        None
        if report["targeted_reused"] == "not_applicable"
        else report["targeted_reused"]
    )
    try:
        _validate_existing_completion(
            report_path,
            clean_path,
            baseline_path,
            title=record.dvd_id,
            baseline_sha256=report["baseline_sha256"],
            baseline_reused=report["baseline_reused"],
            source_quality_counts=quality_counts,
            targeted_reused=targeted_reused,
            targeted_source_count=report["targeted_source_count"],
            targeted_window_count=report["targeted_window_count"],
        )
    except Exception as error:
        raise Stage12PublicationPreflightError(
            "mechanical report completion contract is invalid"
        ) from error

    baseline_raw = _read_local_regular(
        baseline_path,
        max_bytes=MAX_ASR_ARTIFACT_BYTES,
    )
    baseline_sha = hashlib.sha256(baseline_raw).hexdigest()
    if report["baseline_sha256"] != baseline_sha:
        raise Stage12PublicationPreflightError(
            "mechanical report is detached from baseline artifact"
        )
    try:
        baseline_result = parse_asr_result_bytes(baseline_raw)
        video = _record_video(record)
        snapshot = ASRSourceSnapshot.from_holding(
            video,
            source_size=record.source_size_bytes,
            source_mtime_ns=record.source_mtime_ns,
        )
        require_matching_asr_source(baseline_result, snapshot)
    except Exception as error:
        raise Stage12PublicationPreflightError(
            "baseline artifact source snapshot is detached"
        ) from error

    return clean_path, report_path, clean_sha, report_sha


def _preflight_record(
    record: Stage12HoldingInventoryRecord,
    *,
    artifact_root: Path,
    nas_filesystem: object,
) -> Stage12PublicationPreflight:
    video = _record_video(record)
    source_path = record.media_path_identity
    destination_path = derive_target_ko_relative(video)
    clean_path = _artifact_path(artifact_root, record.dvd_id, CLEAN_SRT_FILENAME)
    report_path = _artifact_path(
        artifact_root,
        record.dvd_id,
        MECHANICAL_REPORT_FILENAME,
    )
    try:
        clean_path, report_path, clean_sha, report_sha = _preflight_artifact_bundle(
            record,
            artifact_root,
        )
    except Stage12PublicationPreflightError as error:
        return Stage12PublicationPreflight(
            canary_dvd_id=record.dvd_id,
            source_media_path=source_path,
            destination_ko_path=destination_path,
            destination_exists=None,
            clean_path=str(clean_path),
            clean_sha256=None,
            report_path=str(report_path),
            report_sha256=None,
            publication_preflight=PUBLICATION_BLOCKED_INVALID_ARTIFACT,
            reason=type(error).__name__,
        )

    lstat = getattr(nas_filesystem, "lstat", None)
    if not callable(lstat):
        raise Stage12PublicationPreflightError(
            "NAS preflight filesystem lacks read-only lstat"
        )
    try:
        source_stat = lstat(source_path)
    except FileNotFoundError:
        return Stage12PublicationPreflight(
            canary_dvd_id=record.dvd_id,
            source_media_path=source_path,
            destination_ko_path=destination_path,
            destination_exists=None,
            clean_path=str(clean_path),
            clean_sha256=clean_sha,
            report_path=str(report_path),
            report_sha256=report_sha,
            publication_preflight=PUBLICATION_BLOCKED_SOURCE_DRIFT,
            reason="SOURCE_MEDIA_MISSING",
        )
    except OSError:
        return Stage12PublicationPreflight(
            canary_dvd_id=record.dvd_id,
            source_media_path=source_path,
            destination_ko_path=destination_path,
            destination_exists=None,
            clean_path=str(clean_path),
            clean_sha256=clean_sha,
            report_path=str(report_path),
            report_sha256=report_sha,
            publication_preflight=PUBLICATION_UNRESOLVED,
            reason="SOURCE_MEDIA_READ_FAILED",
        )

    if (
        not stat.S_ISREG(int(getattr(source_stat, "st_mode", 0)))
        or int(getattr(source_stat, "st_size", -1)) != record.source_size_bytes
        or int(getattr(source_stat, "st_mtime_ns", -1)) != record.source_mtime_ns
    ):
        return Stage12PublicationPreflight(
            canary_dvd_id=record.dvd_id,
            source_media_path=source_path,
            destination_ko_path=destination_path,
            destination_exists=None,
            clean_path=str(clean_path),
            clean_sha256=clean_sha,
            report_path=str(report_path),
            report_sha256=report_sha,
            publication_preflight=PUBLICATION_BLOCKED_SOURCE_DRIFT,
            reason="SOURCE_SNAPSHOT_MISMATCH",
        )

    try:
        lstat(destination_path)
    except FileNotFoundError:
        return Stage12PublicationPreflight(
            canary_dvd_id=record.dvd_id,
            source_media_path=source_path,
            destination_ko_path=destination_path,
            destination_exists=False,
            clean_path=str(clean_path),
            clean_sha256=clean_sha,
            report_path=str(report_path),
            report_sha256=report_sha,
            publication_preflight=PUBLICATION_READY,
            reason="VALID_ARTIFACT_SOURCE_AND_EMPTY_DESTINATION",
        )
    except OSError:
        return Stage12PublicationPreflight(
            canary_dvd_id=record.dvd_id,
            source_media_path=source_path,
            destination_ko_path=destination_path,
            destination_exists=None,
            clean_path=str(clean_path),
            clean_sha256=clean_sha,
            report_path=str(report_path),
            report_sha256=report_sha,
            publication_preflight=PUBLICATION_UNRESOLVED,
            reason="DESTINATION_READ_FAILED",
        )

    return Stage12PublicationPreflight(
        canary_dvd_id=record.dvd_id,
        source_media_path=source_path,
        destination_ko_path=destination_path,
        destination_exists=True,
        clean_path=str(clean_path),
        clean_sha256=clean_sha,
        report_path=str(report_path),
        report_sha256=report_sha,
        publication_preflight=PUBLICATION_BLOCKED_EXISTING_KO,
        reason="CANONICAL_DESTINATION_EXISTS",
    )


def _empty_preflight(reason: str) -> Stage12PublicationPreflight:
    return Stage12PublicationPreflight(
        canary_dvd_id=None,
        source_media_path=None,
        destination_ko_path=None,
        destination_exists=None,
        clean_path=None,
        clean_sha256=None,
        report_path=None,
        report_sha256=None,
        publication_preflight=PUBLICATION_UNRESOLVED,
        reason=reason,
    )


def select_publication_canary(
    report: Stage12HoldingsInventoryReport,
    *,
    artifact_root: str | Path,
    nas_filesystem: object,
    operator_selected_dvd_id: str | None = None,
) -> Stage12PublicationPreflight:
    """Select the first artifact-backed eligible title deterministically."""

    if not isinstance(report, Stage12HoldingsInventoryReport):
        raise Stage12PublicationPreflightError(
            "inventory report has an invalid type"
        )
    root = _safe_artifact_root(artifact_root)
    eligible = tuple(
        record
        for record in sorted(
            report.records,
            key=lambda item: (item.dvd_id or "", item.media_path_identity or ""),
        )
        if (
            record.eligibility == ELIGIBLE_NEEDS_KO
            and record.existing_ko == EXISTING_KO_ABSENT
        )
    )
    if operator_selected_dvd_id is not None:
        selected_id = _validated_dvd_id(operator_selected_dvd_id)
        eligible = tuple(
            record for record in eligible if record.dvd_id == selected_id
        )
        if not eligible:
            return _empty_preflight("OPERATOR_SELECTED_TITLE_NOT_ELIGIBLE")

    saw_artifact = False
    for record in eligible:
        _validated_inventory_record(record)
        baseline_path, clean_path, report_path = _artifact_bundle_paths(
            root,
            record.dvd_id,
        )
        presence = tuple(
            _path_presence(path)
            for path in (baseline_path, clean_path, report_path)
        )
        if presence == ("ABSENT", "ABSENT", "ABSENT"):
            continue
        saw_artifact = True
        return _preflight_record(
            record,
            artifact_root=root,
            nas_filesystem=nas_filesystem,
        )

    if saw_artifact:
        return _empty_preflight("NO_VALID_ARTIFACT_BACKED_CANDIDATE")
    return _empty_preflight("NO_EXISTING_STAGE11_ARTIFACT_FOR_ELIGIBLE_TITLE")


def build_nas_preflight_filesystem(
    *,
    nas_host: str,
    nas_user: str,
    nas_key: str,
    nas_known_hosts: str,
    nas_library_root: str,
) -> RemoteJAVFilesystem:
    ssh = CompletionSSH(
        host=nas_host,
        user=nas_user,
        key=nas_key,
        known_hosts=nas_known_hosts,
        downloads_root="",
        library_root=nas_library_root,
    )
    return RemoteJAVFilesystem(
        ssh,
        library_root=nas_library_root,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Materialize Stage12 state and run publication preflight"
    )
    parser.add_argument("--db-path", required=True)
    parser.add_argument("--state-path", required=True)
    parser.add_argument("--artifact-root", required=True)
    parser.add_argument("--nas-host", required=True)
    parser.add_argument("--nas-user", required=True)
    parser.add_argument("--nas-key", required=True)
    parser.add_argument("--nas-known-hosts", required=True)
    parser.add_argument("--nas-library-root", required=True)
    args = parser.parse_args(argv)

    try:
        subtitle_reader = build_subtitle_ssh_reader(
            nas_host=args.nas_host,
            nas_user=args.nas_user,
            nas_key=args.nas_key,
            nas_known_hosts=args.nas_known_hosts,
            nas_library_root=args.nas_library_root,
        )
        inventory = Stage12HoldingsInventory(
            db_path=args.db_path,
            subtitle_reader=subtitle_reader,
        ).run()
        store = Stage12RolloutStateStore(args.state_path)
        counts = store.initialize_from_inventory(inventory)
        nas_filesystem = build_nas_preflight_filesystem(
            nas_host=args.nas_host,
            nas_user=args.nas_user,
            nas_key=args.nas_key,
            nas_known_hosts=args.nas_known_hosts,
            nas_library_root=args.nas_library_root,
        )
        preflight = select_publication_canary(
            inventory,
            artifact_root=args.artifact_root,
            nas_filesystem=nas_filesystem,
        )
    except (Stage12InventoryError, Stage12RolloutError) as error:
        print("STAGE12_CP2=FAIL")
        print("REASON=" + type(error).__name__)
        return 1

    print("STAGE12_CP2=PASS")
    print("TOTAL_STATE_RECORDS=" + str(sum(counts.values())))
    for status in STATE_STATUSES:
        print(status + "=" + str(counts[status]))
    for key, value in preflight.to_dict().items():
        if isinstance(value, bool):
            value = int(value)
        print(key.upper() + "=" + str(value))
    return 0


__all__ = [
    "PUBLICATION_BLOCKED_EXISTING_KO",
    "PUBLICATION_BLOCKED_INVALID_ARTIFACT",
    "PUBLICATION_BLOCKED_SOURCE_DRIFT",
    "PUBLICATION_PROOF_BACKFILLED",
    "PUBLICATION_RECONCILED",
    "PUBLICATION_READY",
    "PUBLICATION_UNRESOLVED",
    "STATE_FAILED_RETRYABLE",
    "STATE_FAILED_TERMINAL",
    "STATE_GENERATED",
    "STATE_PENDING",
    "STATE_PUBLISHED",
    "STATE_RUNNING",
    "STATE_SKIPPED_EXISTING_KO",
    "STATE_STATUSES",
    "STATE_UNRESOLVED",
    "Stage12InvalidTransitionError",
    "Stage12PublicationPreflight",
    "Stage12PublicationPreflightError",
    "Stage12PublicationReconciliationEvidence",
    "Stage12RolloutError",
    "Stage12RolloutIdentityError",
    "Stage12RolloutState",
    "Stage12RolloutStateStore",
    "Stage12RolloutValidationError",
    "build_nas_preflight_filesystem",
    "select_publication_canary",
]


if __name__ == "__main__":
    raise SystemExit(main())
