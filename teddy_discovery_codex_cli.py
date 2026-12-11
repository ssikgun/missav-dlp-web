"""Client for the dedicated, unprivileged CT108 Codex CLI socket runner.

Prompts and model responses travel over one local Unix socket. The app never
receives a shell command, host path, Codex credential, or runner environment.
"""
from __future__ import annotations

import base64
from dataclasses import dataclass
import hashlib
import json
import os
import re
import socket
import struct
from typing import Mapping

from teddy_discovery_stage11_codex_profile import CODEX_DISABLED_TOOLS


PROTOCOL_VERSION = 1
DEFAULT_SOCKET_PATH = "/run/stage11-codex/runner.sock"
MAX_PROMPT_BYTES = 128_000
MAX_RESPONSE_BYTES = 12 * 1024 * 1024
REQUEST_TIMEOUT_SECONDS = 120
SUPPORTED_REQUEST_TIMEOUT_SECONDS = (30, REQUEST_TIMEOUT_SECONDS)
_REQUEST_ID_RE = re.compile(r"^[A-Za-z0-9._:-]{1,160}$")
_STAGE_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,79}$")


class CodexCLIError(RuntimeError):
    """A bounded Codex runner transport or execution failure."""

    def __init__(self, code: str, *, receipt: Mapping[str, object] | None = None):
        self.code = code
        self.receipt = dict(receipt) if receipt is not None else None
        super().__init__("Codex CLI request failed: " + code)


@dataclass(frozen=True)
class CodexCLIResult:
    output: bytes
    receipt: Mapping[str, object]


def _receive_exact(connection: socket.socket, count: int) -> bytes:
    chunks: list[bytes] = []
    remaining = count
    while remaining:
        chunk = connection.recv(remaining)
        if not chunk:
            raise CodexCLIError("RUNNER_EOF")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def invoke(
    prompt: bytes | str,
    *,
    stage: str,
    request_id: str,
    timeout_seconds: int = REQUEST_TIMEOUT_SECONDS,
    socket_path: str | None = None,
) -> CodexCLIResult:
    """Send one text-only request and validate the host-authored receipt."""
    if type(prompt) is str:
        prompt_bytes = prompt.encode("utf-8")
    elif type(prompt) is bytes:
        prompt_bytes = prompt
    else:
        raise CodexCLIError("PROMPT_TYPE_INVALID")
    if not 0 < len(prompt_bytes) <= MAX_PROMPT_BYTES:
        raise CodexCLIError("PROMPT_SIZE_INVALID")
    if _STAGE_RE.fullmatch(stage) is None:
        raise CodexCLIError("STAGE_INVALID")
    if _REQUEST_ID_RE.fullmatch(request_id) is None:
        raise CodexCLIError("REQUEST_ID_INVALID")
    if type(timeout_seconds) is not int or timeout_seconds not in SUPPORTED_REQUEST_TIMEOUT_SECONDS:
        raise CodexCLIError("TIMEOUT_INVALID")
    request = {
        "protocol_version": PROTOCOL_VERSION,
        "request_id": request_id,
        "stage": stage,
        "prompt_sha256": hashlib.sha256(prompt_bytes).hexdigest(),
        "prompt_b64": base64.b64encode(prompt_bytes).decode("ascii"),
        "timeout_seconds": timeout_seconds,
    }
    raw = json.dumps(
        request, ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("ascii")
    if len(raw) > MAX_PROMPT_BYTES * 2:
        raise CodexCLIError("REQUEST_SIZE_INVALID")
    path = socket_path or os.environ.get(
        "STAGE11_CODEX_SOCKET", DEFAULT_SOCKET_PATH
    )
    if type(path) is not str or not path.startswith("/") or "\x00" in path:
        raise CodexCLIError("SOCKET_PATH_INVALID")
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as connection:
            connection.settimeout(timeout_seconds + 20)
            connection.connect(path)
            connection.sendall(struct.pack("!I", len(raw)) + raw)
            header = _receive_exact(connection, 4)
            size = struct.unpack("!I", header)[0]
            if not 0 < size <= MAX_RESPONSE_BYTES:
                raise CodexCLIError("RESPONSE_SIZE_INVALID")
            response_raw = _receive_exact(connection, size)
    except CodexCLIError:
        raise
    except (OSError, TimeoutError) as error:
        raise CodexCLIError("RUNNER_TRANSPORT_UNAVAILABLE") from error

    try:
        response = json.loads(response_raw.decode("ascii"))
    except (UnicodeError, ValueError) as error:
        raise CodexCLIError("RESPONSE_JSON_INVALID") from error
    fields = {
        "protocol_version", "request_id", "stage", "state", "failure_code",
        "prompt_sha256", "result_sha256", "result_b64", "receipt",
    }
    if type(response) is not dict or set(response) != fields:
        raise CodexCLIError("RESPONSE_FIELDS_INVALID")
    prompt_sha = hashlib.sha256(prompt_bytes).hexdigest()
    if (response["protocol_version"] != PROTOCOL_VERSION
            or response["request_id"] != request_id
            or response["stage"] != stage
            or response["prompt_sha256"] != prompt_sha):
        raise CodexCLIError("RESPONSE_IDENTITY_MISMATCH")
    receipt = response["receipt"]
    if type(receipt) is not dict:
        raise CodexCLIError("RECEIPT_INVALID")
    if response["state"] != "COMPLETED":
        code = response["failure_code"]
        if type(code) is not str or re.fullmatch(r"[A-Z0-9_]{1,64}", code) is None:
            code = "RUNNER_FAILED"
        raise CodexCLIError(code, receipt=receipt)
    if response["failure_code"] is not None or type(response["result_b64"]) is not str:
        raise CodexCLIError("SUCCESS_RESPONSE_INVALID", receipt=receipt)
    try:
        output = base64.b64decode(response["result_b64"], validate=True)
    except (ValueError, TypeError) as error:
        raise CodexCLIError("RESULT_ENCODING_INVALID", receipt=receipt) from error
    if (not output
            or len(output) > MAX_RESPONSE_BYTES
            or hashlib.sha256(output).hexdigest() != response["result_sha256"]
            or receipt.get("result_sha256") != response["result_sha256"]
            or receipt.get("prompt_sha256") != prompt_sha):
        raise CodexCLIError("RESULT_RECEIPT_MISMATCH", receipt=receipt)
    expected_receipt = {
        "schema_version", "request_id", "stage", "prompt_sha256",
        "result_sha256", "model", "reasoning_effort", "codex_cli_version",
        "sandbox", "tools_disabled", "ephemeral", "timeout_seconds",
        "elapsed_ms", "exit_code",
    }
    if set(receipt) != expected_receipt:
        raise CodexCLIError("RECEIPT_FIELDS_INVALID")
    if (receipt["schema_version"] != 1
            or receipt["request_id"] != request_id
            or receipt["stage"] != stage
            or receipt["sandbox"] != "read-only"
            or receipt["tools_disabled"] != list(CODEX_DISABLED_TOOLS)
            or receipt["ephemeral"] is not True
            or receipt["timeout_seconds"] != timeout_seconds
            or receipt["exit_code"] != 0):
        raise CodexCLIError("RECEIPT_POLICY_MISMATCH")
    return CodexCLIResult(output=output, receipt=receipt)
