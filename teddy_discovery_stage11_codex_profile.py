"""Pinned settings and receipt policy for the Stage11 Codex CLI runner."""
from __future__ import annotations
from dataclasses import dataclass
import re


CODEX_MODEL = "gpt-6-luna"
CODEX_REASONING_EFFORT = "medium"
CODEX_CLI_VERSION = "codex-cli 0.172.0"
CODEX_TIMEOUT_SECONDS = 120
CODEX_SUPPORTED_TIMEOUT_SECONDS = (30, CODEX_TIMEOUT_SECONDS)
CODEX_SANDBOX = "read-only"
CODEX_DISABLED_TOOLS = (
    "shell_tool", "view_image", "apps", "code_mode_host", "code_mode",
    "code_mode_only", "image_generation", "plugins", "remote_plugin",
    "multi_agent", "multi_agent_v2",
)


class CodexProfileSettingsError(ValueError):
    """The pinned Codex CLI policy or its execution receipt is invalid."""


@dataclass(frozen=True)
class CodexExecutionSettings:
    profile_name: str = "stage11-codex-cli"
    model: str = CODEX_MODEL
    reasoning_effort: str = CODEX_REASONING_EFFORT
    codex_cli_version: str = CODEX_CLI_VERSION
    timeout_seconds: int = CODEX_TIMEOUT_SECONDS
    sandbox: str = CODEX_SANDBOX
    tools_disabled: tuple[str, ...] = CODEX_DISABLED_TOOLS
    ephemeral: bool = True

    def __post_init__(self) -> None:
        if (self.profile_name != "stage11-codex-cli"
                or self.model != CODEX_MODEL
                or self.reasoning_effort != CODEX_REASONING_EFFORT
                or self.codex_cli_version != CODEX_CLI_VERSION
                or type(self.timeout_seconds) is not int
                or self.timeout_seconds not in CODEX_SUPPORTED_TIMEOUT_SECONDS
                or self.sandbox != CODEX_SANDBOX
                or self.tools_disabled != CODEX_DISABLED_TOOLS
                or self.ephemeral is not True):
            raise CodexProfileSettingsError("pinned Codex CLI settings differ")

    def evidence(self) -> dict[str, object]:
        return {
            "profile_name": self.profile_name,
            "model": self.model,
            "reasoning_effort": self.reasoning_effort,
            "codex_cli_version": self.codex_cli_version,
            "timeout_seconds": self.timeout_seconds,
            "sandbox": self.sandbox,
            "tools_disabled": list(self.tools_disabled),
            "ephemeral": self.ephemeral,
        }


def stage11_codex_settings() -> CodexExecutionSettings:
    return CodexExecutionSettings()


def validate_codex_settings_evidence(value: object) -> dict[str, object]:
    if type(value) is not dict or set(value) != {
        "profile_name", "model", "reasoning_effort", "codex_cli_version",
        "timeout_seconds", "sandbox", "tools_disabled", "ephemeral",
    }:
        raise CodexProfileSettingsError("Codex execution evidence fields differ")
    expected = stage11_codex_settings().evidence()
    timeout = value["timeout_seconds"]
    comparable = dict(value)
    comparable["timeout_seconds"] = CODEX_TIMEOUT_SECONDS
    if (type(timeout) is not int or timeout not in CODEX_SUPPORTED_TIMEOUT_SECONDS
            or comparable != expected):
        raise CodexProfileSettingsError("Codex execution evidence differs from pinned policy")
    return dict(value)


def validate_codex_cli_receipt(value: object, *, request_id: str,
                               stage: str, prompt_sha256: str,
                               result_sha256: str,
                               timeout_seconds: int | None = None) -> dict[str, object]:
    fields = {
        "schema_version", "request_id", "stage", "prompt_sha256",
        "result_sha256", "model", "reasoning_effort", "codex_cli_version",
        "sandbox", "tools_disabled", "ephemeral", "timeout_seconds",
        "elapsed_ms", "exit_code",
    }
    if type(value) is not dict or set(value) != fields:
        raise CodexProfileSettingsError("Codex CLI receipt fields differ")
    expected_timeout = (CODEX_TIMEOUT_SECONDS if timeout_seconds is None
                        else timeout_seconds)
    if (type(expected_timeout) is not int or expected_timeout not in CODEX_SUPPORTED_TIMEOUT_SECONDS):
        raise CodexProfileSettingsError("Codex CLI timeout is outside the supported profile")
    if (value["schema_version"] != 1
            or value["request_id"] != request_id
            or value["stage"] != stage
            or value["prompt_sha256"] != prompt_sha256
            or value["result_sha256"] != result_sha256
            or value["model"] != CODEX_MODEL
            or value["reasoning_effort"] != CODEX_REASONING_EFFORT
            or value["codex_cli_version"] != CODEX_CLI_VERSION
            or value["sandbox"] != CODEX_SANDBOX
            or value["tools_disabled"] != list(CODEX_DISABLED_TOOLS)
            or value["ephemeral"] is not True
            or value["timeout_seconds"] != expected_timeout
            or type(value["elapsed_ms"]) is not int
            or not 0 <= value["elapsed_ms"] <= expected_timeout * 1000
            or value["exit_code"] != 0):
        raise CodexProfileSettingsError("Codex CLI receipt differs from pinned policy")
    return value



def codex_receipt_matches(receipt: object, settings: CodexExecutionSettings) -> bool:
    """Check one persisted app-side envelope against the Codex-only policy."""
    if type(receipt) is not dict or type(settings) is not CodexExecutionSettings:
        return False
    try:
        settings_evidence = validate_codex_settings_evidence(
            receipt["codex_execution_settings"]
        )
        cli = validate_codex_cli_receipt(
            receipt["codex_cli_receipt"],
            request_id=receipt["request_id"],
            stage=receipt["label"],
            prompt_sha256=receipt["prompt_sha256"],
            result_sha256=receipt["stdout_sha256"],
            timeout_seconds=settings_evidence["timeout_seconds"],
        )
    except (KeyError, CodexProfileSettingsError, TypeError):
        return False
    return (
        receipt["codex_execution_settings"] == settings.evidence()
        and cli["timeout_seconds"] == settings.timeout_seconds
        and type(receipt["stderr_sha256"]) is str
        and re.fullmatch(r"[0-9a-f]{64}", receipt["stderr_sha256"]) is not None
        and receipt["runtime_session_id"] is None
        and receipt["tools_count"] == 0
        and cli["exit_code"] == 0
    )
