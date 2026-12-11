"""Admit and process at most one newly discovered holding."""
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import time

from teddy_discovery_stage12_bulk_runner import DISCOVERY_DB, NAS
from teddy_discovery_stage11_live_adapters import build_holding_resolver, build_baseline_adapter
from teddy_discovery_asr_source import ASRMediaSourceReader, ASR_MEDIA_TEMP_RESERVE_BYTES
from teddy_discovery_asr_bounded_worker import BoundedTargetedASRTransport
from teddy_discovery_stage11_controller import serialize_asr_result
from teddy_discovery_stage12_inventory import Stage12HoldingsInventory, build_subtitle_ssh_reader
from teddy_discovery_stage12_rollout import Stage12RolloutStateStore
from teddy_discovery_stage12_review_track import DURABLE_PRIVATE_REVIEW_QUEUE, drain_private_review_queue
from teddy_discovery_stage11_review_status import main as export_status
from teddy_discovery_asr import ASRValidationError
from teddy_discovery_asr_transcriber import FullTitleASRValidationError
from teddy_discovery_subtitle import CanonicalHoldingValidationError, validate_canonical_holding

# Deterministic, title-scoped rejections. These happen before the title is
# claimed (RUNNING), so without parking they would leave it PENDING and the tick
# would re-pick it every run, never admitting another title. Transient source or
# transport failures are deliberately not listed: they keep the title PENDING.
TITLE_SCOPED_BASELINE_ERRORS = (
    ASRValidationError, FullTitleASRValidationError, CanonicalHoldingValidationError,
)


def park_before_running(store, title, *, reason, error_type=None, video_format=None):
    """PENDING -> FAILED_RETRYABLE for a title rejected before any claim.

    FAILED_RETRYABLE is not selected by the tick (PENDING only) and the reason
    is not in the private-batch resume allow-list, so it is not auto re-picked.
    """
    state = store.get(title)
    provenance = {"stage11_durable_tick": True, "phase": "before_running"}
    if error_type is not None:
        provenance["error_type"] = error_type
    if video_format is not None:
        provenance["video_format"] = video_format
    store.transition(
        title, "FAILED_RETRYABLE", reason=reason,
        expected_from="PENDING", expected_sequence=state.transition_sequence,
        provenance=provenance,
    )
    print("PARKED", title, "FAILED_RETRYABLE", reason, flush=True)


def main():
    os.umask(0o077)
    root = DURABLE_PRIVATE_REVIEW_QUEUE
    store = Stage12RolloutStateStore(root / "queue.sqlite3")
    states = store.list_states()
    if any(row.status == "RUNNING" for row in states):
        raise RuntimeError("An interrupted generation claim requires recovery")
    pending = [row.dvd_id for row in states if row.status == "PENDING"]
    if len(pending) > 1:
        raise RuntimeError("Expected at most one pending title")
    os.environ["TEDDY_DISCOVERY_DB"] = str(DISCOVERY_DB)
    resolve = build_holding_resolver()
    if not pending:
        cutoff = os.environ["STAGE11_ADMIT_AFTER"]
        known = {row.dvd_id for row in states}
        with sqlite3.connect(DISCOVERY_DB.as_uri() + "?mode=ro", uri=True) as db:
            rows = db.execute(
                """SELECT dvd_id FROM holdings WHERE present=1 AND storage_root='jav'
                AND parse_status='MATCHED' AND first_seen_at > ?
                ORDER BY first_seen_at, dvd_id""", (cutoff,),
            ).fetchall()
        title = next((title for title, in rows if title and title not in known), None)
        if title is None:
            return
        report = Stage12HoldingsInventory(
            db_path=DISCOVERY_DB, subtitle_reader=build_subtitle_ssh_reader(**NAS),
            holdings_loader=lambda _: {"holdings": [resolve(title)]},
        ).run()
        store.initialize_from_inventory(report)
        if store.get(title).status != "PENDING":
            return
    else:
        title = pending[0]

    baseline = root / "baselines" / title / "baseline-asr-v1.json"
    if not baseline.exists():
        # Reject a non-MP4 or invalid canonical holding before the GPU preflight
        # and the media copy; the baseline transcriber only accepts canonical MP4.
        try:
            video = validate_canonical_holding(resolve(title), title)
        except CanonicalHoldingValidationError as error:
            park_before_running(
                store, title, reason="STAGE11_TICK_BASELINE_REJECTED_" + type(error).__name__,
                error_type=type(error).__name__,
            )
            return
        if video.video_format != "mp4":
            park_before_running(
                store, title, reason="STAGE11_TICK_NON_MP4_HOLDING",
                video_format=video.video_format,
            )
            return
        baseline.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        worker = BoundedTargetedASRTransport(request_timeout_seconds=900)
        worker.read_only_preflight()
        source = ASRMediaSourceReader(
            host=NAS["nas_host"], user=NAS["nas_user"], key=NAS["nas_key"],
            known_hosts=NAS["nas_known_hosts"], library_root=NAS["nas_library_root"],
            temp_root=str(root / "targeted-asr-media"), require_disk_backed=True,
            reserve_bytes=ASR_MEDIA_TEMP_RESERVE_BYTES,
        )
        try:
            result = build_baseline_adapter(
                holding_resolver=resolve, source_provider=source, whisper=worker,
            )(video)
        except TITLE_SCOPED_BASELINE_ERRORS as error:
            park_before_running(
                store, title, reason="STAGE11_TICK_BASELINE_REJECTED_" + type(error).__name__,
                error_type=type(error).__name__, video_format=video.video_format,
            )
            return
        with tempfile.NamedTemporaryFile(dir=baseline.parent, delete=False) as handle:
            handle.write(serialize_asr_result(result))
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(handle.name, baseline)

    with tempfile.TemporaryDirectory(dir="/run", prefix="s11-v2-normal-") as directory:
        socket = Path(directory) / "runner.sock"
        supervisor = subprocess.Popen([
            "/usr/bin/python3", "-B", "deploy/stage11-normal/stage11_codex_runner.py",
            "isolated-supervisor", directory,
        ])
        try:
            for _ in range(40):
                if socket.is_socket():
                    break
                if supervisor.poll() is not None:
                    raise RuntimeError("Codex supervisor exited")
                time.sleep(0.25)
            if not socket.is_socket():
                raise RuntimeError("Codex supervisor socket did not become ready")
            subprocess.run([
                "/opt/stage11-stt-venv/bin/python", "-B", "-m",
                "teddy_discovery_stage11_private_batch", "--root", str(root),
                "--baseline-root", str(root / "baselines"), "--allow-title", title,
                "--batch-size", "1", "--max-codex-attempts", "128",
                "--max-wall-seconds", "21600",
            ], env=dict(os.environ, STAGE11_CODEX_SOCKET=str(socket)), check=True)
            print(drain_private_review_queue(root, approved_titles=[title], timeout_seconds=660))
        finally:
            if supervisor.poll() is None:
                supervisor.terminate()
                supervisor.wait(timeout=10)
            socket.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        main()
    finally:
        export_status()
