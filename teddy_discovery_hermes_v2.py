"""Compatibility aliases for historical Hermes-v2 schema imports.

The schema has no transport. Stage11 V2 uses the Codex-named contract.
"""
from teddy_discovery_codex_v2 import (
    CODEX_V2_SYSTEM_INSTRUCTION as HERMES_V2_SYSTEM_INSTRUCTION,
    CodexV2CueInput as HermesV2CueInput,
    CodexV2CueOutput as HermesV2CueOutput,
    CodexV2Error as HermesV2Error,
    CodexV2LimitError as HermesV2LimitError,
    CodexV2Request as HermesV2Request,
    CodexV2Result as HermesV2Result,
    CodexV2ValidationError as HermesV2ValidationError,
    MAX_CODEX_V2_CONTEXT_ITEMS as MAX_HERMES_V2_CONTEXT_ITEMS,
    MAX_CODEX_V2_CUE_ID_CHARS as MAX_HERMES_V2_CUE_ID_CHARS,
    MAX_CODEX_V2_REQUEST_CUES as MAX_HERMES_V2_REQUEST_CUES,
    MAX_CODEX_V2_TEXT_CHARS as MAX_HERMES_V2_TEXT_CHARS,
    MAX_CODEX_V2_WIRE_BYTES as MAX_HERMES_V2_WIRE_BYTES,
    _validate_cue_id,
    _validate_text,
    parse_codex_v2_result as parse_hermes_v2_result,
    serialize_codex_v2_request as serialize_hermes_v2_request,
    validate_codex_v2_result as validate_hermes_v2_result,
)

__all__ = [
    "HERMES_V2_SYSTEM_INSTRUCTION",
    "HermesV2CueInput",
    "HermesV2CueOutput",
    "HermesV2Error",
    "HermesV2LimitError",
    "HermesV2Request",
    "HermesV2Result",
    "HermesV2ValidationError",
    "MAX_HERMES_V2_CONTEXT_ITEMS",
    "MAX_HERMES_V2_CUE_ID_CHARS",
    "MAX_HERMES_V2_REQUEST_CUES",
    "MAX_HERMES_V2_TEXT_CHARS",
    "MAX_HERMES_V2_WIRE_BYTES",
    "parse_hermes_v2_result",
    "serialize_hermes_v2_request",
    "validate_hermes_v2_result",
]
