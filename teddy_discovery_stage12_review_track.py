"""Prepare one provisional Korean sidecar without granting final publication."""
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import time
from urllib.parse import urlencode

from teddy_discovery_ko_srt import GENERATED_SRT_READY, GeneratedKoreanSRT
from teddy_discovery_stage12_rollout import _read_local_regular
from teddy_discovery_subtitle import CanonicalVideoHolding, derive_target_ko_relative
from teddy_discovery_subtitle_text import MAX_SUBTITLE_BYTES, parse_subtitle_bytes


@dataclass(frozen=True)
class Stage12ReviewTrack:
    target_relative: str
    artifact: GeneratedKoreanSRT
    source_size: int
    source_mtime_ns: int


def prepare_review_track(output: Path, *, video: CanonicalVideoHolding, source_size: int,
                         source_mtime_ns: int, expected_proof_sha256: str) -> Stage12ReviewTrack:
    """Verify an intact private output pair and current source before preparing a sidecar."""
    if type(source_size) is not int or source_size <= 0 or type(source_mtime_ns) is not int or source_mtime_ns < 0:
        raise ValueError("invalid current source fingerprint")

    def read(name, limit=MAX_SUBTITLE_BYTES):
        return _read_local_regular(output / name, max_bytes=limit)

    proof_raw = read("v2d-proof-v1.json", 16 * 1024 * 1024)
    if sha256(proof_raw).hexdigest() != expected_proof_sha256:
        raise ValueError("review proof hash differs")
    proof = json.loads(proof_raw)
    if (proof.get("dvd_id") != video.dvd_id
            or proof.get("state") != "PRIVATE_PROVISIONAL_SRT_READY"
            or proof.get("provisional_trial_only") is not True
            or proof.get("stage12_publish_eligible") is not False):
        raise ValueError("expected a source-bound provisional output")
    names = ("ja-master-v1.json", "clean-ja-v1.srt", "clean-ko-v1.srt")
    master_raw, ja, ko = (
        read(name, 16 * 1024 * 1024 if name == names[0] else MAX_SUBTITLE_BYTES)
        for name in names
    )
    for name, raw in zip(names, (master_raw, ja, ko), strict=True):
        if proof["outputs"].get(name) != sha256(raw).hexdigest():
            raise ValueError("review artifact hash differs")
    snapshot = json.loads(master_raw)["source_snapshot"]
    if snapshot != {
        "dvd_id": video.dvd_id,
        "video_relative_sha256": sha256(video.relative_path.encode()).hexdigest(),
        "source_size": source_size,
        "source_mtime_ns": source_mtime_ns,
    }:
        raise ValueError("review output belongs to a different source")
    ja_times, ko_times = (
        tuple((cue.start_ms, cue.end_ms) for cue in parse_subtitle_bytes(raw, "srt").cues)
        for raw in (ja, ko)
    )
    if (not ja_times or ja_times != ko_times
            or any(a[1] > b[0] for a, b in zip(ko_times, ko_times[1:]))):
        raise ValueError("review pair timing is invalid")
    return Stage12ReviewTrack(
        derive_target_ko_relative(video).removesuffix(".ko.srt") + ".Review.ko.srt",
        GeneratedKoreanSRT(GENERATED_SRT_READY, ko, len(ko_times), sha256(ko).hexdigest(), len(ko)),
        source_size, source_mtime_ns,
    )


# Only remove this pilot's exact review sidecar. No symlinked directory or
# file is followed; the canonical subtitle name cannot reach unlink here.
_REVIEW_ROLLBACK = r"""
import hashlib
import json
import os
import stat
import sys

root, relative, digest, count = sys.argv[1:]
parts = relative.split("/")
if (len(parts) != 3 or any(not part or part.startswith(".") for part in parts)
        or parts[-1] != parts[-2] + ".Review.ko.srt"):
    raise SystemExit("unsafe review path")
directory = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
try:
    for part in root.strip("/").split("/") + parts[:-1]:
        if not part or part in (".", ".."):
            raise SystemExit("unsafe directory")
        child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=directory)
        os.close(directory)
        directory = child
    try:
        f = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
    except FileNotFoundError:
        print(json.dumps({"state":"ABSENT"}))
        raise SystemExit(0)
    with os.fdopen(f, "rb") as handle:
        before = os.fstat(handle.fileno())
        if not stat.S_ISREG(before.st_mode) or before.st_size != int(count):
            raise SystemExit("review size or type differs")
        if hashlib.sha256(handle.read(int(count) + 1)).hexdigest() != digest:
            raise SystemExit("review fingerprint differs")
        after = os.stat(parts[-1], dir_fd=directory, follow_symlinks=False)
        identity = lambda value: (value.st_dev, value.st_ino, value.st_size, value.st_mtime_ns, value.st_ctime_ns)
        if identity(before) != identity(after):
            raise SystemExit("review changed during rollback")
        os.unlink(parts[-1], dir_fd=directory)
        os.fsync(directory)
        print(json.dumps({"state":"REMOVED"}))
finally:
    os.close(directory)
"""


_REVIEW_FINAL_BOUND_RETIRE = r"""
import hashlib
import json
import os
import stat
import sys

root, video_relative, final_relative, review_relative = sys.argv[1:5]
review_sha, review_size, final_sha, final_size, source_size, source_mtime = sys.argv[5:]
try:
    review_size = int(review_size)
    final_size = int(final_size)
    source_size = int(source_size)
    source_mtime = int(source_mtime)
except ValueError:
    raise SystemExit("REVIEW_RETIREMENT_REJECTED")

def fail():
    raise SystemExit("REVIEW_RETIREMENT_REJECTED")

def parts(value):
    result = value.split("/")
    if len(result) != 3 or any(not item or item in (".", "..") or item.startswith(".") for item in result):
        fail()
    return result

video_parts = parts(video_relative)
final_parts = parts(final_relative)
review_parts = parts(review_relative)
dvd_id = video_parts[1]
if (not os.path.isabs(root) or os.path.normpath(root) != root or root == "/"
        or video_parts[0] != dvd_id.rsplit("-", 1)[0]
        or video_parts[2].rsplit(".", 1)[0] != dvd_id
        or final_parts != video_parts[:2] + [dvd_id + ".ko.srt"]
        or review_parts != video_parts[:2] + [dvd_id + ".Review.ko.srt"]
        or len(review_sha) != 64 or any(ch not in "0123456789abcdef" for ch in review_sha)
        or len(final_sha) != 64 or any(ch not in "0123456789abcdef" for ch in final_sha)
        or review_size <= 0 or final_size <= 0 or source_size <= 0 or source_mtime < 0):
    fail()

def key(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)

def open_parent():
    fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in root.strip("/").split("/") + video_parts[:-1]:
            if not part or part in (".", ".."):
                fail()
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        return fd
    except BaseException:
        os.close(fd)
        raise

def read_exact(parent, name, expected_sha, expected_size):
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
    try:
        before = os.fstat(fd)
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size != expected_size:
            fail()
        digest = hashlib.sha256()
        remaining = expected_size
        while remaining:
            block = os.read(fd, min(65536, remaining))
            if not block:
                fail()
            digest.update(block)
            remaining -= len(block)
        if os.read(fd, 1) or digest.hexdigest() != expected_sha:
            fail()
        after = os.fstat(fd)
        path_info = os.stat(name, dir_fd=parent, follow_symlinks=False)
        if key(before) != key(after) or key(before) != key(path_info):
            fail()
        return before
    finally:
        os.close(fd)

def check_source(parent):
    fd = os.open(video_parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
    try:
        before = os.fstat(fd)
        after = os.stat(video_parts[-1], dir_fd=parent, follow_symlinks=False)
        if (not stat.S_ISREG(before.st_mode) or before.st_nlink != 1
                or (before.st_size, before.st_mtime_ns) != (source_size, source_mtime)
                or key(before) != key(after)):
            fail()
        return before
    finally:
        os.close(fd)

parent = open_parent()
try:
    check_source(parent)
    final_info = read_exact(parent, final_parts[-1], final_sha, final_size)
    try:
        review_info = read_exact(parent, review_parts[-1], review_sha, review_size)
    except FileNotFoundError:
        check_source(parent)
        read_exact(parent, final_parts[-1], final_sha, final_size)
        result = {"state": "ALREADY_ABSENT", "review_sha256": review_sha}
    else:
        check_source(parent)
        current_final = read_exact(parent, final_parts[-1], final_sha, final_size)
        current_review = read_exact(parent, review_parts[-1], review_sha, review_size)
        if key(final_info) != key(current_final) or key(review_info) != key(current_review):
            fail()
        os.unlink(review_parts[-1], dir_fd=parent)
        os.fsync(parent)
        try:
            os.stat(review_parts[-1], dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            fail()
        result = {"state": "REMOVED", "review_sha256": review_sha}
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))
finally:
    os.close(parent)
"""


def rollback_created_review_track(ssh, *, video, prepared, publication):
    """Remove only the exact review bytes after this run recorded their creation."""
    from teddy_discovery_subtitle_publish import SUBTITLE_PUBLISHED

    expected = derive_target_ko_relative(video).removesuffix(".ko.srt") + ".Review.ko.srt"
    if (publication.state != SUBTITLE_PUBLISHED
            or prepared.target_relative != expected or publication.target_relative != expected
            or publication.sha256 != prepared.artifact.sha256
            or publication.byte_size != prepared.artifact.byte_size):
        raise ValueError("rollback is not bound to the created review track")
    answer = json.loads(ssh._run_python(
        _REVIEW_ROLLBACK, ssh.library_root, expected,
        publication.sha256, str(publication.byte_size),
    ))
    if answer not in ({"state": "REMOVED"}, {"state": "ABSENT"}):
        raise ValueError("unexpected review rollback result")
    return answer["state"]


def retire_review_sidecar(ssh, *, video, review_relative, review_sha256,
                          review_byte_size, final_evidence,
                          source_size_bytes, source_mtime_ns):
    """Remove only receipt-pinned Review bytes beside the verified final SRT."""
    from teddy_discovery_subtitle import derive_target_ko_relative

    final_relative = derive_target_ko_relative(video)
    expected_review = final_relative.removesuffix(".ko.srt") + ".Review.ko.srt"
    fields = {
        "target_relative", "sha256", "byte_size",
        "source_size_bytes", "source_mtime_ns",
    }
    if (review_relative != expected_review
            or type(review_sha256) is not str
            or len(review_sha256) != 64
            or any(char not in "0123456789abcdef" for char in review_sha256)
            or type(review_byte_size) is not int or review_byte_size <= 0
            or type(source_size_bytes) is not int or source_size_bytes <= 0
            or type(source_mtime_ns) is not int or source_mtime_ns < 0
            or type(final_evidence) is not dict or set(final_evidence) != fields
            or final_evidence["target_relative"] != final_relative
            or type(final_evidence["sha256"]) is not str
            or len(final_evidence["sha256"]) != 64
            or any(char not in "0123456789abcdef" for char in final_evidence["sha256"])
            or type(final_evidence["byte_size"]) is not int
            or final_evidence["byte_size"] <= 0
            or final_evidence["source_size_bytes"] != source_size_bytes
            or final_evidence["source_mtime_ns"] != source_mtime_ns):
        raise ValueError("review retirement target or proof is detached")
    result = json.loads(ssh._run_python(
        _REVIEW_FINAL_BOUND_RETIRE,
        ssh.library_root,
        video.relative_path,
        final_relative,
        expected_review,
        review_sha256,
        str(review_byte_size),
        final_evidence["sha256"],
        str(final_evidence["byte_size"]),
        str(source_size_bytes),
        str(source_mtime_ns),
    ))
    expected_states = {"REMOVED", "ALREADY_ABSENT"}
    if (type(result) is not dict
            or set(result) != {"state", "review_sha256"}
            or result["state"] not in expected_states
            or result["review_sha256"] != review_sha256):
        raise ValueError("NAS did not confirm the exact Review retirement")
    return result



def wait_for_jellyfin_review_file(client, *, expected_path: str,
                                  timeout_seconds: int = 660,
                                  poll_seconds: int = 15) -> bool:
    """Wait for Jellyfin's own filesystem view before asking it to scan."""
    path = PurePosixPath(expected_path)
    if (not path.is_absolute() or path.as_posix() != expected_path
            or any(part in (".", "..") for part in path.parts)
            or not path.name.endswith(".Review.ko.srt")):
        raise ValueError("invalid Jellyfin review sidecar path")
    if (type(timeout_seconds) is not int or not 0 <= timeout_seconds <= 660
            or type(poll_seconds) is not int or not 1 <= poll_seconds <= 60):
        raise ValueError("invalid Jellyfin visibility wait")
    query = urlencode({
        "path": path.parent.as_posix(),
        "includeFiles": "true",
        "includeDirectories": "false",
    })
    deadline = time.monotonic() + timeout_seconds
    while True:
        entries = client._request("GET", "/Environment/DirectoryContents?" + query)
        if type(entries) is not list:
            raise ValueError("invalid Jellyfin directory response")
        matches = [entry for entry in entries if isinstance(entry, dict)
                   and entry.get("Path") == expected_path
                   and entry.get("Name") == path.name and entry.get("Type") == "File"]
        if len(matches) == 1:
            return True
        if matches:
            raise ValueError("Jellyfin returned duplicate review sidecars")
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return False
        time.sleep(min(poll_seconds, remaining))


def publish_and_recognize_review_track(*, video, prepared, publisher, jellyfin,
                                       record_publication, timeout_seconds=660):
    """Install one optional track, record its receipt, then scan when visible.

    A cache timeout is resumable: the exact no-overwrite publisher recognizes
    the same bytes on the next attempt and never replaces a different file.
    """
    from teddy_discovery_stage12_batch import (
        _jellyfin_external_subtitle_probe, recognize_jellyfin_external_subtitle,
    )
    from teddy_discovery_subtitle_publish import SUBTITLE_PUBLISHED, SUBTITLE_SKIPPED_EXISTING_KO

    expected = derive_target_ko_relative(video).removesuffix(".ko.srt") + ".Review.ko.srt"
    if prepared.target_relative != expected or not callable(record_publication):
        raise ValueError("invalid review track publication target or receipt callback")
    if type(timeout_seconds) is not int or not 0 <= timeout_seconds <= 660:
        raise ValueError("invalid Jellyfin visibility wait")
    item_id, media_path, sidecar_path, _ = _jellyfin_external_subtitle_probe(
        jellyfin, video_relative=video.relative_path, subtitle_relative=expected,
    )
    result = publisher.publish_korean_review_srt(
        canonical_video=video, artifact=prepared.artifact,
        source_size=prepared.source_size, source_mtime_ns=prepared.source_mtime_ns,
    )
    if (result.state not in {SUBTITLE_PUBLISHED, SUBTITLE_SKIPPED_EXISTING_KO}
            or result.target_relative != expected or result.sha256 != prepared.artifact.sha256
            or result.byte_size != prepared.artifact.byte_size):
        raise ValueError("review publication receipt mismatch")
    record_publication(
        video=video,
        prepared=prepared,
        publication=result,
    )
    if not wait_for_jellyfin_review_file(
        jellyfin, expected_path=sidecar_path, timeout_seconds=timeout_seconds,
    ):
        return "PENDING_JELLYFIN_VISIBILITY", None

    recognized = recognize_jellyfin_external_subtitle(
        jellyfin, video_relative=video.relative_path, subtitle_relative=expected,
    )
    if recognized.item_id != item_id:
        raise ValueError("Jellyfin review item changed during publication")
    playback = jellyfin._request("GET", "/Items/" + item_id + "/PlaybackInfo")
    streams = [
        stream
        for source in playback["MediaSources"] if source.get("Path") == media_path
        for stream in source["MediaStreams"] if stream.get("Path") == sidecar_path
    ]
    if not streams or not all(stream.get("IsDefault") is False
                              and stream.get("IsForced") is False for stream in streams):
        raise ValueError("review track is not optional in Jellyfin")
    return "REVIEW_TRACK_VISIBLE", recognized




@dataclass(frozen=True)
class FinalPromotionPlan:
    action: str
    canonical_target: str
    candidate_sha256: str | None = None
    current_sha256: str | None = None


def prepare_final_promotion(*, video, record, nas, final_inspector=None, approved_root=None,
                            expected_new_sha256=None, expected_old_sha256=None):
    """Route only a validated final completion to existing Stage12 operations."""
    from teddy_discovery_stage11_normal_mode import validate_normal_completion
    from teddy_discovery_stage12_rollout import _artifact_bundle_paths, _preflight_artifact_bundle

    canonical = derive_target_ko_relative(video)
    if approved_root is None:
        return FinalPromotionPlan("WAITING_FOR_FINAL", canonical)
    if record.dvd_id != video.dvd_id or record.media_path_identity != video.relative_path:
        raise ValueError("final candidate belongs to a different holding")
    root = Path(approved_root)
    clean, report, payload_sha, report_sha = _preflight_artifact_bundle(record, root)
    baseline, _, _ = _artifact_bundle_paths(root, video.dvd_id)
    completion = validate_normal_completion(report, clean, baseline, title=video.dvd_id)
    if (payload_sha != expected_new_sha256 or completion.clean_sha256 != payload_sha
            or completion.report_sha256 != report_sha):
        raise ValueError("final candidate hash differs from approval")

    source = nas.stat_library(video.relative_path)
    if source is None or (source["size"], source["mtime_ns"]) != (
        record.source_size_bytes, record.source_mtime_ns,
    ):
        raise ValueError("canonical media source changed")
    if nas.stat_library(canonical) is None:
        if expected_old_sha256 is not None:
            raise ValueError("approved existing final subtitle is missing")
        return FinalPromotionPlan("PUBLISH_NEW_FINAL", canonical, payload_sha)
    if final_inspector is None:
        raise ValueError("canonical replacement witness is required")
    witness = final_inspector.inspect(video, canonical)
    if (witness.source_size_bytes, witness.source_mtime_ns) != (
        record.source_size_bytes, record.source_mtime_ns,
    ):
        raise ValueError("canonical subtitle source changed")
    if witness.sha256 == payload_sha:
        return FinalPromotionPlan("VERIFY_EXISTING_FINAL", canonical, payload_sha, witness.sha256)
    if witness.sha256 != expected_old_sha256:
        raise ValueError("existing final subtitle differs from replacement approval")
    return FinalPromotionPlan("REPLACE_EXISTING_FINAL", canonical, payload_sha, witness.sha256)


def retire_review_after_final(*, dvd_id, video,
                              source_size_bytes, source_mtime_ns,
                              final_evidence, final_recognition, ssh,
                              queue_root=None):
    """Retire one durable proof-bound Review track after Stage12 final checks.

    The Review output and V2-D proof SHA come from the private Review queue,
    never from the Stage12 final report path/hash.
    """
    from teddy_discovery_stage12_review_receipts import (
        retire_registered_review_after_final,
    )

    return retire_registered_review_after_final(
        DURABLE_PRIVATE_REVIEW_QUEUE if queue_root is None else queue_root,
        dvd_id=dvd_id,
        video=video,
        source_size_bytes=source_size_bytes,
        source_mtime_ns=source_mtime_ns,
        final_evidence=final_evidence,
        final_recognition=final_recognition,
        review_remover=lambda **values: retire_review_sidecar(ssh, **values),
    )


def run_one_review_track(*, dvd_id, output: Path, proof_sha256,
                         record_publication=None, timeout_seconds=660):
    """Publish and verify one explicitly selected private output."""
    from dataclasses import asdict
    import os
    import sqlite3
    from tempfile import mkdtemp

    from teddy_discovery_completion_ssh import CompletionSSH
    from teddy_discovery_jellyfin import JellyfinClient
    from teddy_discovery_stage12_bulk_runner import (
        DISCOVERY_DB, JELLYFIN_API_KEY, JELLYFIN_BASE_URL, LOCK_PATH, NAS, RunnerLock,
    )
    from teddy_discovery_subtitle import validate_canonical_holding
    from teddy_discovery_subtitle_publish import SubtitleSSHMutator
    from teddy_discovery_stage12_review_receipts import (
        record_review_publication as persist_review_publication,
    )

    os.umask(0o077)
    if (not output.is_absolute() or output.resolve(strict=True) != output
            or output.parent.stat().st_uid != os.geteuid()
            or output.parent.stat().st_mode & 0o077):
        raise ValueError("expected an owner-only private job")
    with sqlite3.connect(Path(DISCOVERY_DB).as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "select * from holdings where dvd_id=? and storage_root='jav' and present=1",
            (dvd_id,),
        ).fetchall()
    if len(rows) != 1:
        raise ValueError("expected one canonical holding")
    video = validate_canonical_holding(dict(rows[0]), dvd_id)
    nas = CompletionSSH(
        host=NAS["nas_host"], user=NAS["nas_user"], key=NAS["nas_key"],
        known_hosts=NAS["nas_known_hosts"], downloads_root="/",
        library_root=NAS["nas_library_root"],
    )
    jellyfin = JellyfinClient(
        base_url=JELLYFIN_BASE_URL, api_key_path=JELLYFIN_API_KEY, timeout=10,
    )

    with RunnerLock(LOCK_PATH):
        source = nas.stat_library(video.relative_path)
        if source is None:
            raise ValueError("canonical NAS source missing")
        ready = prepare_review_track(
            output, video=video, source_size=source["size"],
            source_mtime_ns=source["mtime_ns"], expected_proof_sha256=proof_sha256,
        )
        audit = Path(mkdtemp(prefix="optional-review-stage12-", dir=output.parent))
        print("REVIEW_LEDGER=" + str(audit), flush=True)

        def save(name, value):
            with (audit / name).open("x", encoding="utf-8") as f:
                json.dump(value, f)
                f.flush()
                os.fsync(f.fileno())

        def persist_publication(*, video, prepared, publication):
            if record_publication is None:
                receipt = persist_review_publication(
                    output, dvd_id=dvd_id, proof_sha256=proof_sha256,
                    video=video, source_size_bytes=prepared.source_size,
                    source_mtime_ns=prepared.source_mtime_ns,
                    publication=publication,
                    expected_sha256=prepared.artifact.sha256,
                    expected_byte_size=prepared.artifact.byte_size,
                )
            else:
                receipt = record_publication(
                    video=video, prepared=prepared, publication=publication,
                )
            save("publication.json", asdict(publication))
            return receipt

        save("plan.json", {
            "video_relative": video.relative_path, "proof_sha256": proof_sha256,
            "source_size": ready.source_size, "source_mtime_ns": ready.source_mtime_ns,
            "target_relative": ready.target_relative, "sha256": ready.artifact.sha256,
        })
        status, recognized = publish_and_recognize_review_track(
            video=video, prepared=ready, publisher=SubtitleSSHMutator(nas),
            jellyfin=jellyfin, record_publication=persist_publication,
            timeout_seconds=timeout_seconds,
        )
        save("result.json", {
            "state": status, "recognition": None if recognized is None else asdict(recognized),
        })
        print(status)
        return status



DURABLE_PRIVATE_REVIEW_QUEUE = Path("/var/lib/stage11-review/private-queue")


def drain_private_review_queue(root: Path, *, approved_titles, timeout_seconds=0):
    """Drain the queue through the canonical read-only, receipt-bound adapter."""
    from teddy_discovery_stage12_review_receipts import (
        drain_private_review_queue as drain_receipt_bound_queue,
    )

    return drain_receipt_bound_queue(
        root,
        approved_titles=approved_titles,
        review_runner=run_one_review_track,
        timeout_seconds=timeout_seconds,
    )


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--private-queue", type=Path)
    parser.add_argument("--dvd-id", action="append", required=True)
    parser.add_argument("--proof-sha256")
    parser.add_argument("--execute", required=True, action="store_true")
    args = parser.parse_args()
    if args.private_queue is not None:
        if args.proof_sha256 is not None:
            parser.error("the private queue provides the proof pins")
        outcomes = drain_private_review_queue(args.private_queue, approved_titles=args.dvd_id)
        for title, state in outcomes.items():
            print(title, state)
        normal = {"REVIEW_TRACK_VISIBLE", "PENDING_JELLYFIN_VISIBILITY", "NO_PROVISIONAL_OUTPUT"}
        return 0 if outcomes and all(state in normal for state in outcomes.values()) else 2
    if len(args.dvd_id) != 1 or args.proof_sha256 is None:
        parser.error("one output requires one title and a proof hash")
    state = run_one_review_track(
        dvd_id=args.dvd_id[0], output=args.output, proof_sha256=args.proof_sha256,
    )
    return 0 if state == "REVIEW_TRACK_VISIBLE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
