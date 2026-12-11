"""Proof-bound receipts for the optional Stage12 Review sidecar.

This module owns only private queue metadata. It never publishes or removes a
NAS file. Callers must record the receipt returned by the existing publisher,
and may mark a track RETIRED only after the separate exact-file retirement
operation has succeeded.
"""
from __future__ import annotations

from hashlib import sha256
import inspect
import json
import os
from pathlib import Path, PurePosixPath
import re
import sqlite3
import stat
from tempfile import NamedTemporaryFile


REVIEW_RECEIPT_SCHEMA_VERSION = 1
REVIEW_TRACK_VISIBLE = "REVIEW_TRACK_VISIBLE"
REVIEW_TRACK_RETIRED = "REVIEW_TRACK_RETIRED"
REVIEW_QUEUE_ROOT = Path("/var/lib/stage11-review/private-queue")

_TITLE_RE = re.compile(r"[A-Za-z0-9-]{1,80}\Z")
_SHA256_RE = re.compile(r"[0-9a-f]{64}\Z")
_MAX_JSON_BYTES = 16 * 1024 * 1024


class ReviewReceiptError(ValueError):
    """A Review receipt or marker is malformed, detached, or ambiguous."""


def _canonical_json(value: object) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def _sha256(value: object, field: str) -> str:
    if type(value) is not str or _SHA256_RE.fullmatch(value) is None:
        raise ReviewReceiptError(field + " must be a lowercase SHA-256")
    return value


def _safe_relative(value: object, field: str) -> str:
    if type(value) is not str or not value or "\\" in value or "\x00" in value:
        raise ReviewReceiptError(field + " must be a normalized relative POSIX path")
    path = PurePosixPath(value)
    if (path.is_absolute() or path.as_posix() != value
            or any(part in ("", ".", "..") or part.startswith(".") for part in path.parts)):
        raise ReviewReceiptError(field + " contains an unsafe path component")
    return value


def _private_output(output: str | Path) -> tuple[Path, Path]:
    path = Path(output)
    try:
        info = path.lstat()
        parent = path.parent
        parent_info = parent.lstat()
        if (not path.is_absolute() or path.resolve(strict=True) != path
                or not stat.S_ISDIR(info.st_mode) or path.is_symlink()
                or not stat.S_ISDIR(parent_info.st_mode) or parent.is_symlink()
                or parent.resolve(strict=True) != parent):
            raise ReviewReceiptError("Review output directory is not canonical")
        if os.name == "posix" and (parent_info.st_mode & 0o077):
            raise ReviewReceiptError("Review receipt parent must be owner-only")
    except OSError as error:
        raise ReviewReceiptError("Review output directory cannot be inspected") from error
    return path, parent


def _read_regular(path: Path, *, max_bytes: int = 4096) -> bytes:
    try:
        before = path.lstat()
        if (not stat.S_ISREG(before.st_mode) or path.is_symlink()
                or before.st_size <= 0 or before.st_size > max_bytes):
            raise ReviewReceiptError("receipt path is not a bounded regular file")
        flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(path, flags)
        with os.fdopen(fd, "rb") as handle:
            opened = os.fstat(handle.fileno())
            raw = handle.read(max_bytes + 1)
            after = os.stat(path, follow_symlinks=False)
        identity = lambda item: (
            item.st_dev, item.st_ino, item.st_size, item.st_mtime_ns, item.st_ctime_ns
        )
        if (identity(before) != identity(opened) or identity(before) != identity(after)
                or len(raw) != before.st_size or len(raw) > max_bytes):
            raise ReviewReceiptError("receipt changed while being read")
        return raw
    except OSError as error:
        raise ReviewReceiptError("receipt file cannot be read safely") from error


def _read_json(path: Path, *, max_bytes: int = 4096) -> dict:
    try:
        payload = json.loads(_read_regular(path, max_bytes=max_bytes).decode("utf-8"))
    except (UnicodeDecodeError, ValueError, json.JSONDecodeError) as error:
        raise ReviewReceiptError("receipt JSON is malformed") from error
    if type(payload) is not dict:
        raise ReviewReceiptError("receipt JSON must be an object")
    return payload


def _immutable_json(path: Path, payload: dict) -> dict:
    """Create one private JSON record atomically; never replace a conflicting one."""
    path.parent.mkdir(mode=0o700, parents=False, exist_ok=True)
    if path.parent.is_symlink() or path.parent.resolve(strict=True) != path.parent:
        raise ReviewReceiptError("receipt parent changed or is symlinked")
    raw = _canonical_json(payload) + b"\n"
    with NamedTemporaryFile(
        mode="wb", dir=path.parent, prefix=".review-receipt-", delete=False
    ) as handle:
        temporary = Path(handle.name)
        os.chmod(temporary, 0o600)
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    try:
        try:
            os.link(temporary, path)
        except FileExistsError:
            existing = _read_json(path, max_bytes=_MAX_JSON_BYTES)
            if existing != payload:
                raise ReviewReceiptError("conflicting proof-bound receipt already exists")
            return existing
        directory_fd = os.open(path.parent, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
        return payload
    finally:
        temporary.unlink(missing_ok=True)


def _receipt_file(parent: Path, proof_sha256: str) -> Path:
    return parent / ("review-receipt-" + _sha256(proof_sha256, "proof_sha256") + ".json")


def _visible_file(parent: Path, proof_sha256: str) -> Path:
    return parent / ("review-visible-" + _sha256(proof_sha256, "proof_sha256") + ".json")


def _retired_file(parent: Path, proof_sha256: str) -> Path:
    return parent / ("review-retired-" + _sha256(proof_sha256, "proof_sha256") + ".json")


def _receipt_body(*, dvd_id: str, proof_sha256: str, video_relative: str,
                  source_size_bytes: int, source_mtime_ns: int,
                  target_relative: str, publication_state: str,
                  review_sha256: str, byte_size: int) -> dict:
    if type(dvd_id) is not str or _TITLE_RE.fullmatch(dvd_id) is None:
        raise ReviewReceiptError("dvd_id is invalid")
    if (type(source_size_bytes) is not int or source_size_bytes <= 0
            or type(source_mtime_ns) is not int or source_mtime_ns < 0
            or type(byte_size) is not int or byte_size <= 0):
        raise ReviewReceiptError("receipt size or source fingerprint is invalid")
    if (type(publication_state) is not str
            or publication_state not in {"PUBLISHED", "SKIPPED_EXISTING_KO"}):
        raise ReviewReceiptError("publication state is not a Review publisher result")
    return {
        "schema_version": REVIEW_RECEIPT_SCHEMA_VERSION,
        "dvd_id": dvd_id,
        "proof_sha256": _sha256(proof_sha256, "proof_sha256"),
        "source": {
            "video_relative": _safe_relative(video_relative, "video_relative"),
            "size_bytes": source_size_bytes,
            "mtime_ns": source_mtime_ns,
        },
        "review": {
            "target_relative": _safe_relative(target_relative, "target_relative"),
            "sha256": _sha256(review_sha256, "review_sha256"),
            "byte_size": byte_size,
        },
        "publication_state": publication_state,
        "retirement_eligible": publication_state == "PUBLISHED",
    }


def record_review_publication(output: str | Path, *, dvd_id: str,
                              proof_sha256: str, video: object,
                              source_size_bytes: int, source_mtime_ns: int,
                              publication: object, expected_sha256: str,
                              expected_byte_size: int) -> dict:
    """Persist the exact publisher receipt before visibility polling continues.

    A skipped existing file is never treated as created by this proof. If a
    matching first PUBLISHED receipt already exists, a later skip reuses it.
    """
    from teddy_discovery_subtitle import derive_target_ko_relative

    _output, parent = _private_output(output)
    if getattr(video, "dvd_id", None) != dvd_id:
        raise ReviewReceiptError("Review video identity differs from DVD-ID")
    target = derive_target_ko_relative(video).removesuffix(".ko.srt") + ".Review.ko.srt"
    state = getattr(publication, "state", None)
    receipt_target = getattr(publication, "target_relative", None)
    digest = getattr(publication, "sha256", None)
    byte_size = getattr(publication, "byte_size", None)
    if (receipt_target != target or digest != expected_sha256
            or byte_size != expected_byte_size):
        raise ReviewReceiptError("publisher receipt differs from prepared Review artifact")

    body = _receipt_body(
        dvd_id=dvd_id, proof_sha256=proof_sha256,
        video_relative=video.relative_path,
        source_size_bytes=source_size_bytes, source_mtime_ns=source_mtime_ns,
        target_relative=target, publication_state=state,
        review_sha256=digest, byte_size=byte_size,
    )
    receipt = {**body, "receipt_sha256": sha256(_canonical_json(body)).hexdigest()}
    path = _receipt_file(parent, proof_sha256)
    if path.exists() or path.is_symlink():
        existing = read_review_publication(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
        for key in ("source", "review"):
            if existing[key] != receipt[key]:
                raise ReviewReceiptError("Review retry changed its source or artifact")
        if existing["publication_state"] == "PUBLISHED":
            return existing
        if state == "PUBLISHED":
            raise ReviewReceiptError("an unowned skipped file cannot become a PUBLISHED receipt")
        return existing
    return _immutable_json(path, receipt)


def read_review_publication(output: str | Path, *, dvd_id: str,
                            proof_sha256: str) -> dict:
    _output, parent = _private_output(output)
    payload = _read_json(_receipt_file(parent, proof_sha256), max_bytes=8192)
    keys = {"schema_version", "dvd_id", "proof_sha256", "source", "review",
            "publication_state", "retirement_eligible", "receipt_sha256"}
    if set(payload) != keys:
        raise ReviewReceiptError("Review receipt fields differ from schema")
    body = {key: payload[key] for key in keys if key != "receipt_sha256"}
    if (type(payload["schema_version"]) is not int
            or payload["schema_version"] != REVIEW_RECEIPT_SCHEMA_VERSION
            or payload["dvd_id"] != dvd_id or payload["proof_sha256"] != proof_sha256
            or payload["receipt_sha256"] != sha256(_canonical_json(body)).hexdigest()):
        raise ReviewReceiptError("Review receipt identity or digest differs")
    if type(payload["source"]) is not dict or set(payload["source"]) != {
        "video_relative", "size_bytes", "mtime_ns"
    }:
        raise ReviewReceiptError("Review source fingerprint schema differs")
    if type(payload["review"]) is not dict or set(payload["review"]) != {
        "target_relative", "sha256", "byte_size"
    }:
        raise ReviewReceiptError("Review artifact schema differs")
    expected = _receipt_body(
        dvd_id=payload["dvd_id"], proof_sha256=payload["proof_sha256"],
        video_relative=payload["source"]["video_relative"],
        source_size_bytes=payload["source"]["size_bytes"],
        source_mtime_ns=payload["source"]["mtime_ns"],
        target_relative=payload["review"]["target_relative"],
        publication_state=payload["publication_state"],
        review_sha256=payload["review"]["sha256"],
        byte_size=payload["review"]["byte_size"],
    )
    if payload["retirement_eligible"] is not expected["retirement_eligible"]:
        raise ReviewReceiptError("Review ownership flag differs from publication receipt")
    return payload


def mark_review_visible(output: str | Path, *, dvd_id: str,
                        proof_sha256: str) -> dict:
    receipt = read_review_publication(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
    _output, parent = _private_output(output)
    marker = {
        "schema_version": REVIEW_RECEIPT_SCHEMA_VERSION,
        "dvd_id": dvd_id,
        "proof_sha256": proof_sha256,
        "receipt_sha256": receipt["receipt_sha256"],
        "review_sha256": receipt["review"]["sha256"],
        "state": REVIEW_TRACK_VISIBLE,
    }
    path = _visible_file(parent, proof_sha256)
    if path.exists() or path.is_symlink():
        existing = _read_json(path, max_bytes=4096)
        if existing == marker:
            return existing
        legacy = {"dvd_id": dvd_id, "proof_sha256": proof_sha256,
                  "state": REVIEW_TRACK_VISIBLE}
        if existing == legacy:
            return existing
        raise ReviewReceiptError("conflicting Review visibility marker already exists")
    return _immutable_json(path, marker)


def review_track_state(output: str | Path, *, dvd_id: str,
                       proof_sha256: str) -> str:
    """Return RETIRED before VISIBLE so queue drains cannot repost old proofs."""
    _output, parent = _private_output(output)
    retired_path = _retired_file(parent, proof_sha256)
    if retired_path.exists() or retired_path.is_symlink():
        retired = _read_json(retired_path, max_bytes=4096)
        receipt = read_review_publication(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
        if (set(retired) != {"schema_version", "dvd_id", "proof_sha256",
                             "receipt_sha256", "review_sha256", "final_sha256", "state"}
                or retired.get("schema_version") != REVIEW_RECEIPT_SCHEMA_VERSION
                or retired.get("state") != REVIEW_TRACK_RETIRED
                or retired.get("dvd_id") != dvd_id
                or retired.get("proof_sha256") != proof_sha256
                or retired.get("receipt_sha256") != receipt["receipt_sha256"]
                or retired.get("review_sha256") != receipt["review"]["sha256"]
                or _SHA256_RE.fullmatch(str(retired.get("final_sha256", ""))) is None):
            raise ReviewReceiptError("Review retirement marker is detached")
        return REVIEW_TRACK_RETIRED

    visible_path = _visible_file(parent, proof_sha256)
    if not visible_path.exists() and not visible_path.is_symlink():
        return "REVIEW_TRACK_GENERATED"
    visible = _read_json(visible_path, max_bytes=4096)
    legacy = {"dvd_id": dvd_id, "proof_sha256": proof_sha256,
              "state": REVIEW_TRACK_VISIBLE}
    if visible == legacy:
        return "REVIEW_TRACK_VISIBLE_LEGACY"
    receipt = read_review_publication(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
    expected = {
        "schema_version": REVIEW_RECEIPT_SCHEMA_VERSION,
        "dvd_id": dvd_id,
        "proof_sha256": proof_sha256,
        "receipt_sha256": receipt["receipt_sha256"],
        "review_sha256": receipt["review"]["sha256"],
        "state": REVIEW_TRACK_VISIBLE,
    }
    if visible != expected:
        raise ReviewReceiptError("Review visibility marker is detached")
    return REVIEW_TRACK_VISIBLE


def mark_review_retired(output: str | Path, *, dvd_id: str,
                        proof_sha256: str, final_sha256: str) -> dict:
    """Record retirement after the caller has removed and verified exact bytes."""
    _sha256(final_sha256, "final_sha256")
    receipt = read_review_publication(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
    if not receipt["retirement_eligible"]:
        raise ReviewReceiptError("Review file was not created by a unique PUBLISHED receipt")
    state = review_track_state(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
    _output, parent = _private_output(output)
    path = _retired_file(parent, proof_sha256)
    if path.exists() or path.is_symlink():
        existing = _read_json(path, max_bytes=4096)
        if (existing.get("state") == REVIEW_TRACK_RETIRED
                and existing.get("schema_version") == REVIEW_RECEIPT_SCHEMA_VERSION
                and existing.get("dvd_id") == dvd_id
                and existing.get("proof_sha256") == proof_sha256
                and existing.get("receipt_sha256") == receipt["receipt_sha256"]
                and existing.get("review_sha256") == receipt["review"]["sha256"]
                and _SHA256_RE.fullmatch(str(existing.get("final_sha256", ""))) is not None):
            return existing
        raise ReviewReceiptError("conflicting Review retirement marker already exists")
    if state != REVIEW_TRACK_VISIBLE:
        raise ReviewReceiptError("only a proof-bound visible Review track can be retired")
    marker = {
        "schema_version": REVIEW_RECEIPT_SCHEMA_VERSION,
        "dvd_id": dvd_id,
        "proof_sha256": proof_sha256,
        "receipt_sha256": receipt["receipt_sha256"],
        "review_sha256": receipt["review"]["sha256"],
        "final_sha256": final_sha256,
        "state": REVIEW_TRACK_RETIRED,
    }
    return _immutable_json(path, marker)


def retire_review_after_final(
    output: str | Path, *, dvd_id: str, proof_sha256: str, video: object,
    source_size_bytes: int, source_mtime_ns: int, final_evidence: dict,
    final_recognition: object, review_remover,
) -> str:
    """Remove one owned visible Review sidecar after a verified final publish.

    Stage12 supplies evidence it already read back from the canonical final
    path. ``review_remover`` must independently verify the bound source,
    final and Review bytes at the NAS boundary before unlinking only the exact
    Review target. The retirement marker is created only after that operation
    confirms REMOVED or ALREADY_ABSENT.
    """
    from teddy_discovery_jellyfin import jellyfin_media_path
    from teddy_discovery_subtitle import derive_target_ko_relative

    if (not callable(review_remover)
            or getattr(video, "dvd_id", None) != dvd_id
            or type(source_size_bytes) is not int or source_size_bytes <= 0
            or type(source_mtime_ns) is not int or source_mtime_ns < 0):
        raise ReviewReceiptError("final retirement identity is invalid")

    state = review_track_state(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
    if state == REVIEW_TRACK_RETIRED:
        return REVIEW_TRACK_RETIRED
    if state == "REVIEW_TRACK_VISIBLE_LEGACY":
        return "REVIEW_TRACK_LEGACY_PRESERVED"
    if state != REVIEW_TRACK_VISIBLE:
        return "NO_VISIBLE_REVIEW_TRACK"

    receipt = read_review_publication(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
    if not receipt["retirement_eligible"]:
        return "UNOWNED_REVIEW_TRACK_PRESERVED"
    expected_source = {
        "video_relative": getattr(video, "relative_path", None),
        "size_bytes": source_size_bytes,
        "mtime_ns": source_mtime_ns,
    }
    if receipt["source"] != expected_source:
        raise ReviewReceiptError("Review receipt source differs from the final")

    final_relative = derive_target_ko_relative(video)
    review_relative = final_relative.removesuffix(".ko.srt") + ".Review.ko.srt"
    if receipt["review"]["target_relative"] != review_relative:
        raise ReviewReceiptError("Review receipt target is not canonical")
    if (type(final_evidence) is not dict
            or set(final_evidence) != {
                "target_relative", "sha256", "byte_size",
                "source_size_bytes", "source_mtime_ns",
            }
            or final_evidence["target_relative"] != final_relative
            or type(final_evidence["sha256"]) is not str
            or _SHA256_RE.fullmatch(final_evidence["sha256"]) is None
            or type(final_evidence["byte_size"]) is not int
            or final_evidence["byte_size"] <= 0
            or type(final_evidence["source_size_bytes"]) is not int
            or final_evidence["source_size_bytes"] != source_size_bytes
            or type(final_evidence["source_mtime_ns"]) is not int
            or final_evidence["source_mtime_ns"] != source_mtime_ns):
        raise ReviewReceiptError("canonical final evidence is incomplete or detached")

    if (type(getattr(final_recognition, "item_id", None)) is not str
            or not final_recognition.item_id
            or getattr(final_recognition, "external_visible", None) is not True
            or getattr(final_recognition, "item_path", None)
            != jellyfin_media_path(video.relative_path)
            or getattr(final_recognition, "subtitle_path", None)
            != jellyfin_media_path(final_relative)
            or str(getattr(final_recognition, "subtitle_language", "")).casefold()
            not in {"ko", "kor", "korean"}
            or str(getattr(final_recognition, "subtitle_codec", "")).casefold()
            != "subrip"):
        raise ReviewReceiptError("canonical final is not the exact visible Korean stream")

    removed = review_remover(
        video=video,
        review_relative=review_relative,
        review_sha256=receipt["review"]["sha256"],
        review_byte_size=receipt["review"]["byte_size"],
        final_evidence=final_evidence,
        source_size_bytes=source_size_bytes,
        source_mtime_ns=source_mtime_ns,
    )
    if (type(removed) is not dict
            or set(removed) != {"state", "review_sha256"}
            or removed["state"] not in {"REMOVED", "ALREADY_ABSENT"}
            or removed["review_sha256"] != receipt["review"]["sha256"]):
        raise ReviewReceiptError("exact Review removal was not confirmed")
    mark_review_retired(
        output, dvd_id=dvd_id, proof_sha256=proof_sha256,
        final_sha256=final_evidence["sha256"],
    )
    return REVIEW_TRACK_RETIRED


def _private_review_queue_entry(root: Path, title: str, row: dict):
    """Resolve only the durable generation proof or one successful continuation."""
    if row["status"] == "GENERATED" and row["last_transition_reason"] == "PRIVATE_PROVISIONAL_SRT_READY":
        proof = Path(row["report_path"] or "")
        title_root = root / title
        if (proof.name != "v2d-proof-v1.json" or not proof.is_absolute()
                or not proof.is_relative_to(title_root) or proof.is_symlink()
                or proof.resolve(strict=True) != proof):
            raise ReviewReceiptError("queued review proof is outside its private title")
        return proof.parent, _sha256(row["report_sha256"], "report_sha256")
    if row["status"] != "UNRESOLVED":
        return None

    candidates = []
    title_root = root / title
    if not title_root.exists():
        return None
    for marker in title_root.glob("[0-9]*/private-continuations/resume-*-finished.json"):
        if marker.is_symlink() or marker.resolve(strict=True) != marker:
            raise ReviewReceiptError("private continuation ledger path is not canonical")
        finished = _read_json(marker, max_bytes=64 * 1024)
        if (finished.get("state") != "PRIVATE_CONTINUATION_READY"
                or finished.get("pipeline_state") != "PRIVATE_PROVISIONAL_SRT_READY"):
            continue
        claim = marker.parent.parent
        if str(finished.get("claim_sequence")) != claim.name:
            raise ReviewReceiptError("private review claim sequence differs")
        hashes = finished.get("output_hashes")
        if type(hashes) is not dict:
            raise ReviewReceiptError("private continuation output hashes are missing")
        candidates.append((claim / "output", _sha256(hashes.get("v2d-proof-v1.json"), "continuation proof hash")))
    if len(candidates) > 1:
        raise ReviewReceiptError("multiple eligible private continuation outputs")
    if not candidates:
        return None
    output, digest = candidates[0]
    if output.is_symlink() or output.resolve(strict=True) != output:
        raise ReviewReceiptError("private continuation output path is not canonical")
    return output, digest


def resolve_registered_review_output(root: str | Path, *, dvd_id: str):
    """Return the private Review output and V2-D proof SHA queued for a title.

    The Stage12 final report path/hash is never a Review identity. Only the
    private Review queue row (or its single successful continuation) names the
    Review output, and the proof bytes on disk must still match that queued
    SHA. Returns None when no Review output is registered; any duplicate,
    ambiguous, non-canonical or hash-mismatched record raises so callers
    preserve the Review file.
    """
    root = Path(root)
    if type(dvd_id) is not str or _TITLE_RE.fullmatch(dvd_id) is None:
        raise ReviewReceiptError("dvd_id is invalid")
    database = root / "queue.sqlite3"
    try:
        root_info = root.lstat()
        database_info = database.lstat()
    except OSError as error:
        raise ReviewReceiptError("private Review queue cannot be inspected") from error
    if (not root.is_absolute() or root.resolve(strict=True) != root
            or not stat.S_ISDIR(root_info.st_mode) or root_info.st_mode & 0o077
            or not stat.S_ISREG(database_info.st_mode) or database_info.st_mode & 0o077):
        raise ReviewReceiptError("expected an owner-only private Review queue")
    if os.name == "posix" and (root_info.st_uid != os.geteuid()
                               or database_info.st_uid != os.geteuid()):
        raise ReviewReceiptError("Review queue owner differs from the runner")
    try:
        with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True, timeout=5) as connection:
            connection.execute("PRAGMA query_only = ON")
            matches = connection.execute(
                """SELECT status, last_transition_reason, report_path, report_sha256
                   FROM stage12_rollout_titles WHERE dvd_id=?""",
                (dvd_id,),
            ).fetchall()
    except sqlite3.Error as error:
        raise ReviewReceiptError("private Review queue cannot be read") from error
    if len(matches) > 1:
        raise ReviewReceiptError("private Review queue title is duplicated")
    if not matches:
        return None
    status, reason, report_path, report_sha256 = matches[0]
    entry = _private_review_queue_entry(root, dvd_id, {
        "status": status, "last_transition_reason": reason,
        "report_path": report_path, "report_sha256": report_sha256,
    })
    if entry is None:
        return None
    output, proof_sha256 = entry
    proof_raw = _read_regular(output / "v2d-proof-v1.json", max_bytes=_MAX_JSON_BYTES)
    if sha256(proof_raw).hexdigest() != proof_sha256:
        raise ReviewReceiptError("queued V2-D proof hash differs from its output")
    try:
        proof = json.loads(proof_raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as error:
        raise ReviewReceiptError("queued V2-D proof is malformed") from error
    if type(proof) is not dict or proof.get("dvd_id") != dvd_id:
        raise ReviewReceiptError("queued V2-D proof belongs to another title")
    return output, proof_sha256


def retire_registered_review_after_final(
    root: str | Path, *, dvd_id: str, video: object,
    source_size_bytes: int, source_mtime_ns: int, final_evidence: dict,
    final_recognition: object, review_remover,
) -> str:
    """Retire the Review track registered in the private queue for a final.

    Missing registrations are preserved and reported; ambiguous or detached
    registrations raise before any NAS operation is attempted.
    """
    entry = resolve_registered_review_output(root, dvd_id=dvd_id)
    if entry is None:
        return "NO_REGISTERED_REVIEW_OUTPUT"
    output, proof_sha256 = entry
    return retire_review_after_final(
        output, dvd_id=dvd_id, proof_sha256=proof_sha256, video=video,
        source_size_bytes=source_size_bytes, source_mtime_ns=source_mtime_ns,
        final_evidence=final_evidence, final_recognition=final_recognition,
        review_remover=review_remover,
    )


def drain_private_review_queue(root: str | Path, *, approved_titles,
                               review_runner, timeout_seconds: int = 0) -> dict:
    """Drain only selected provisional titles through a receipt-aware runner.

    ``review_runner`` must accept ``record_publication`` and invoke it with
    ``video``, ``prepared``, and the exact publisher result before waiting for
    Jellyfin visibility. Its return value is either a status string or a dict
    with a ``state`` key. RETIRED and already-visible proofs are skipped before
    the runner is called.
    """
    root = Path(root)
    titles = tuple(sorted(set(approved_titles)))
    if (not callable(review_runner) or type(timeout_seconds) is not int
            or not 0 <= timeout_seconds <= 660
            or any(type(title) is not str or _TITLE_RE.fullmatch(title) is None for title in titles)):
        raise ReviewReceiptError("one bounded approved Review queue is required")
    try:
        parameters = inspect.signature(review_runner).parameters.values()
    except (TypeError, ValueError) as error:
        raise ReviewReceiptError("Review runner receipt callback cannot be inspected") from error
    if not any(parameter.name == "record_publication"
               or parameter.kind == inspect.Parameter.VAR_KEYWORD
               for parameter in parameters):
        raise ReviewReceiptError("Review runner does not accept the durable receipt callback")
    database = root / "queue.sqlite3"
    try:
        root_info = root.stat() if root.exists() else None
        database_info = database.stat() if database.exists() else None
        if (not root.is_absolute() or root.resolve(strict=True) != root
                or root.is_symlink() or not root.is_dir()
                or root_info is None or root_info.st_mode & 0o077
                or database.is_symlink() or not database.is_file()
                or database_info is None or database_info.st_mode & 0o077):
            raise ReviewReceiptError("expected an owner-only private Review queue")
        if os.name == "posix" and (
                root_info.st_uid != os.geteuid()
                or database_info.st_uid != os.geteuid()):
            raise ReviewReceiptError("Review queue owner differs from the runner")
        uri = database.as_uri() + "?mode=ro"
        with sqlite3.connect(uri, uri=True, timeout=5) as connection:
            connection.execute("PRAGMA query_only = ON")
            rows = {}
            for title in titles:
                matches = connection.execute(
                    """SELECT dvd_id, status, last_transition_reason,
                              report_path, report_sha256
                       FROM stage12_rollout_titles WHERE dvd_id=?""",
                    (title,),
                ).fetchall()
                if len(matches) > 1:
                    raise ReviewReceiptError("private Review queue title is duplicated")
                if matches:
                    dvd_id, status, reason, report_path, report_sha256 = matches[0]
                    rows[title] = {
                        "dvd_id": dvd_id, "status": status,
                        "last_transition_reason": reason,
                        "report_path": report_path, "report_sha256": report_sha256,
                    }
    except sqlite3.Error as error:
        raise ReviewReceiptError("private Review queue cannot be read") from error

    outcomes = {}
    for title in titles:
        try:
            row = rows.get(title)
            if row is None:
                outcomes[title] = "NO_PROVISIONAL_OUTPUT"
                continue
            entry = _private_review_queue_entry(root, title, row)
            if entry is None:
                outcomes[title] = "NO_PROVISIONAL_OUTPUT"
                continue
            output, proof_sha256 = entry
            current = review_track_state(output, dvd_id=title, proof_sha256=proof_sha256)
            if current == REVIEW_TRACK_RETIRED:
                outcomes[title] = REVIEW_TRACK_RETIRED
                continue
            if current in {REVIEW_TRACK_VISIBLE, "REVIEW_TRACK_VISIBLE_LEGACY"}:
                outcomes[title] = current
                continue

            def record_publication(*, video, prepared, publication):
                return record_review_publication(
                    output, dvd_id=title, proof_sha256=proof_sha256,
                    video=video, source_size_bytes=prepared.source_size,
                    source_mtime_ns=prepared.source_mtime_ns,
                    publication=publication,
                    expected_sha256=prepared.artifact.sha256,
                    expected_byte_size=prepared.artifact.byte_size,
                )

            result = review_runner(
                dvd_id=title, output=output, proof_sha256=proof_sha256,
                timeout_seconds=timeout_seconds,
                record_publication=record_publication,
            )
            status = result.get("state") if type(result) is dict else result
            if status == REVIEW_TRACK_VISIBLE:
                mark_review_visible(output, dvd_id=title, proof_sha256=proof_sha256)
            outcomes[title] = status if type(status) is str else "REVIEW_RESULT_INVALID"
        except (OSError, ValueError, RuntimeError) as error:
            outcomes[title] = "REVIEW_PUBLICATION_PENDING_OPERATOR_" + type(error).__name__
    return outcomes


def review_queue_counts(database: str | Path, root: str | Path = REVIEW_QUEUE_ROOT) -> dict:
    """Read allowlisted Review counters; never opens SQLite for writing."""
    database, root = Path(database), Path(root)
    counts = dict(pending=0, running=0, visible=0, generated=0, held=0, retired=0)
    try:
        root_info = root.stat()
        database_info = database.stat()
    except OSError as error:
        raise ReviewReceiptError("private Review queue paths cannot be inspected") from error
    if (not root.is_absolute() or root.is_symlink() or root.resolve(strict=True) != root
            or not stat.S_ISDIR(root_info.st_mode) or root_info.st_mode & 0o077
            or database != root / "queue.sqlite3" or database.is_symlink()
            or not stat.S_ISREG(database_info.st_mode) or database_info.st_mode & 0o077):
        raise ReviewReceiptError("private Review queue paths are not canonical")
    uri = database.as_uri() + "?mode=ro"
    try:
        with sqlite3.connect(uri, uri=True, timeout=5) as connection:
            connection.execute("PRAGMA query_only = ON")
            rows = connection.execute(
                """SELECT dvd_id, status, last_transition_reason,
                          report_path, report_sha256
                   FROM stage12_rollout_titles ORDER BY dvd_id"""
            ).fetchall()
    except sqlite3.Error as error:
        raise ReviewReceiptError("private Review queue cannot be read") from error

    for dvd_id, status, reason, report_path, report_sha256 in rows:
        if type(dvd_id) is not str or _TITLE_RE.fullmatch(dvd_id) is None:
            counts["held"] += 1
            continue
        row = {
            "status": status,
            "last_transition_reason": reason,
            "report_path": report_path,
            "report_sha256": report_sha256,
        }
        try:
            entry = _private_review_queue_entry(root, dvd_id, row)
            if entry is not None:
                output, proof_sha256 = entry
                state = review_track_state(output, dvd_id=dvd_id, proof_sha256=proof_sha256)
                if state == REVIEW_TRACK_RETIRED:
                    counts["retired"] += 1
                elif state in {REVIEW_TRACK_VISIBLE, "REVIEW_TRACK_VISIBLE_LEGACY"}:
                    counts["visible"] += 1
                else:
                    counts["generated"] += 1
            elif status in {"PENDING", "RUNNING"}:
                counts[status.lower()] += 1
            elif status in {"UNRESOLVED", "FAILED_RETRYABLE", "FAILED_TERMINAL"}:
                counts["held"] += 1
        except (OSError, ValueError, ReviewReceiptError):
            counts["held"] += 1
    return counts


__all__ = [
    "REVIEW_QUEUE_ROOT",
    "REVIEW_RECEIPT_SCHEMA_VERSION",
    "REVIEW_TRACK_RETIRED",
    "REVIEW_TRACK_VISIBLE",
    "ReviewReceiptError",
    "drain_private_review_queue",
    "mark_review_retired",
    "resolve_registered_review_output",
    "retire_registered_review_after_final",
    "retire_review_after_final",
    "mark_review_visible",
    "read_review_publication",
    "record_review_publication",
    "review_queue_counts",
    "review_track_state",
]


