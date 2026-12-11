"""Unattended external-JA Normal Mode using existing Stage11 boundaries.

No supplemental candidate can enter playback. Stage12 alone publishes. Native
Codex runs in a fresh isolated profile with the previously proven zero-tool
configuration; deterministic package IDs are independent of native runtime IDs.
"""
from __future__ import annotations

import argparse
import base64
from dataclasses import asdict, replace
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import uuid
from collections import Counter

import teddy_discovery_stage11_controller as controller
from teddy_discovery_alignment_acceptance import AlignmentAcceptancePolicy
from teddy_discovery_alignment import (
    MAX_AFFINE_CONSENSUS_DUAL_FIT_PAIR_VISITS,
    MAX_AFFINE_CONSENSUS_DUAL_NEW_SLOPES,
    MAX_AFFINE_CONSENSUS_SLOPE_CACHE_ENTRIES,
)
from teddy_discovery_asr import ASRError
from teddy_discovery_stage11_live_adapters import _align_external_payload
from teddy_discovery_stateful_boundary import (
    bind_stateful_absorption_preparation, serialize_stateful_boundary_evidence,
    validate_stateful_absorption,
)
from teddy_discovery_stateful_controller import build_stateful_whole_title_query, build_stateful_part_query
from teddy_discovery_stateful_hybrid import prepare_stateful_hybrid
from teddy_discovery_stateful_parts import build_stateful_part_plan, parse_stateful_part, assemble_stateful_result, serialize_stateful_part, _validated_output_cue
from teddy_discovery_stateful_translator import (
    StatefulSubtitleResult,
    serialize_stateful_package, serialize_stateful_model_input, serialize_stateful_result,
    parse_stateful_result, stateful_session_id_for_package,
    bind_stateful_model_input_generation_key,
)
from teddy_discovery_stage11_codex_profile import (
    CodexExecutionSettings,
    CodexProfileSettingsError,
    codex_receipt_matches,
    stage11_codex_settings,
    validate_codex_cli_receipt,
    validate_codex_settings_evidence,
)
from teddy_discovery_codex_cli import CodexCLIError, invoke as invoke_codex_cli

from teddy_discovery_mozzi_backend import (
    MOZZI_BACKEND_ID,
    MOZZI_PROFILE_AUTHORITY,
    MOZZI_PROFILE_NAME,
    MOZZI_TARGET_HOST,
    MOZZI_TARGET_SERVER,
    MOZZI_TRANSPORT_PROTOCOL,
    MozziSubtitleBackend,
    MozziSubtitleBackendError,
)
from teddy_discovery_subtitle import SubtitleCandidate
from teddy_discovery_subtitle_external import ExternalSubtitlePayload
from teddy_discovery_subtitle_source_quality import classify_source_document, OMIT_METADATA
from teddy_discovery_subtitle_text import SubtitleCue, MAX_SUBTITLE_BYTES

PROOF_NAME = 'normal-mode-proof-v2.json'
SOURCE_NAME = 'normal-mode-source-v1.json'
DUAL_BUDGET_PROVENANCE = {
    'mode': 'isolated-dual-fit-v1',
    'pair_visits': MAX_AFFINE_CONSENSUS_DUAL_FIT_PAIR_VISITS,
    'new_exact_slopes': MAX_AFFINE_CONSENSUS_DUAL_NEW_SLOPES,
    'cache_entries': MAX_AFFINE_CONSENSUS_SLOPE_CACHE_ENTRIES,
}
USER_INTERVENTION = 0
AUTO_INSERT = False
MAX_NATIVE_PROMPT_BYTES = 128000
MAX_VALIDATION_ATTEMPTS = 2  # Existing native semantic validation retry bound.
NATIVE_ABSOLUTE_TIMEOUT = 30
NATIVE_INACTIVITY_TIMEOUT = 30
NATIVE_SETTINGS_FILENAME = 'stage11-codex-execution-settings-v1.json'
MOZZI_BINDING_FILENAME = 'stage11-mozzi-execution-binding-v1.json'
TIRITH_WARNING = ('  ⚠ tirith security scanner enabled but not available '
                  '— command scanning will use pattern matching only\r\n').encode()
# Byte-identical to the previously verified canary277 tool-free profile. No auth.
class CodexOutputValidationExhausted(controller.Stage11ControllerValidationError):
    """Both bounded Codex responses failed the Stage11 output contract."""
    code = "CODEX_OUTPUT_INVALID"


class CodexPolicyRefusal(controller.Stage11ControllerValidationError):
    """Codex declined a request instead of returning the contracted output."""
    code = "CODEX_POLICY_REFUSAL"


class CodexFileOperationUnavailable(controller.Stage11ControllerValidationError):
    """Codex answered with a file capability error instead of structured output."""
    code = "CODEX_FILE_OPERATION_UNAVAILABLE"


def _codex_decline_reason(raw):
    if type(raw) is not bytes or not 0 < len(raw) <= 4096:
        return None
    text = raw.decode("utf-8", errors="replace").strip().casefold()
    text = text.replace("’", "'").replace("‘", "'")
    if not text.startswith(("i can't", "i cannot", "i am unable", "i'm unable", "i'm sorry", "i am sorry")):
        return None
    if not any(term in text[:1024] for term in ("can't", "cannot", "unable", "not able")):
        return None
    file_operation = re.search(r"\b(?:file operations?|read files?|write files?|write to|filesystem)\b", text)
    capability_limit = re.search(
        r"\b(?:read[ -]only|(?:tools?|shell) (?:are |is )?(?:unavailable|disabled))\b", text,
    )
    if file_operation and capability_limit:
        return CodexFileOperationUnavailable
    return CodexPolicyRefusal


def wire(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def store(path, raw):
    return controller._install_or_reuse(path, raw, max_bytes=16 * 1024 * 1024)


def _settings_object_from_evidence(value):
    evidence = dict(validate_codex_settings_evidence(value))
    evidence["tools_disabled"] = tuple(evidence["tools_disabled"])
    return CodexExecutionSettings(**evidence)


def _bind_staging_codex_settings(directory, settings):
    if type(settings) is not CodexExecutionSettings:
        raise controller.Stage11ControllerValidationError(
            "pinned Stage11 Codex CLI settings are required")
    mozzi_path = directory / MOZZI_BINDING_FILENAME
    if mozzi_path.exists() or mozzi_path.is_symlink():
        raise controller.Stage11ControllerArtifactError(
            "Codex and CT121 Mozzi evidence cannot share a staging directory")
    path = directory / NATIVE_SETTINGS_FILENAME
    expected = wire(settings.evidence())
    if path.exists() or path.is_symlink():
        try:
            persisted = json.loads(controller._read_private_file(path, max_bytes=65536))
            validate_codex_settings_evidence(persisted)
        except Exception as error:
            raise controller.Stage11ControllerArtifactError(
                "staged Codex settings binding is invalid") from error
        if wire(persisted) != expected:
            raise controller.Stage11ControllerArtifactError(
                "staged Codex settings differ from the pinned policy")
        return persisted
    if any(directory.iterdir()):
        raise controller.Stage11ControllerArtifactError(
            "existing first-pass artifacts lack a Codex settings binding")
    store(path, expected)
    return settings.evidence()


def native_prompt(query, package, *, part_ids=None):
    # Keep the same canonical semantic query and explicit identity contract.
    # Inline the deterministic model-input projection for the zero-tool CLI.
    data = json.loads(serialize_stateful_model_input(package))
    if part_ids is not None:
        selected = set(part_ids)
        # Whole-title external text remains read-only context in bounded fallback.
        data['whole_title_ja_context'] = [{'cue_id':c['cue_id'],'external_ja':c['external_ja']} for c in data['cues']]
        data['cues'] = [c for c in data['cues'] if c['cue_id'] in selected]
    def encode(data):
        return (query + '\nNATIVE_STDOUT_CONTRACT: This tool-free execution supplies the input inline. '
        'Do not read or write files or call tools. Return only the required JSON envelope on stdout; '
        'the external controller validates and saves it. The embedded input replaces any file-reading '
        'instruction above. External JA is the text backbone. Never overwrite coherent external JA '
        'with uncertain STT. Preserve supported dialogue when uncertain. Do not add missing dialogue. '
        'No user questions or approval requests.\nINLINE_MODEL_INPUT=' + wire(data).decode()).encode()
    prompt=encode(data)
    if part_ids is not None and len(prompt)>MAX_NATIVE_PROMPT_BYTES:
        # Fall back to the existing cue-local/neighbor context already carried
        # by each semantic input cue; never drop any requested source/output ID.
        data.pop('whole_title_ja_context')
        data['context_scope']='PART_AND_RETAINED_ORIGINAL_NEIGHBORS'
        prompt=encode(data)
    return prompt


def _validate_mozzi_receipt_provenance(receipt, *, expected_identity, expected_profile_evidence=None):
    """Verify a CT121 Mozzi receipt and reject CT120 or inconsistent profile receipts."""
    if type(receipt) is not dict:
        raise controller.Stage11ControllerArtifactError('CT121 Mozzi receipt is invalid')
    if 'codex_execution_settings' in receipt:
        raise controller.Stage11ControllerArtifactError(
            'CT120 Codex execution settings receipt cannot be reused by CT121 Mozzi')
    for key in ('backend', 'target_server', 'target_host', 'transport', 'profile', 'profile_authority'):
        if receipt.get(key) != expected_identity[key]:
            raise controller.Stage11ControllerArtifactError(
                f'CT121 Mozzi receipt {key} differs from bound backend')
    if receipt.get('model_override_count') != 0:
        raise controller.Stage11ControllerArtifactError(
            'CT121 Mozzi receipt reports nonzero model overrides')
    sid = receipt.get('runtime_session_id')
    if type(sid) is not str or re.fullmatch(r'[A-Za-z0-9_-]{8,120}', sid) is None:
        raise controller.Stage11ControllerArtifactError(
            'CT121 Mozzi receipt runtime_session_id is invalid')
    reported = receipt.get('server_reported_profile_evidence')
    if reported is not None and type(reported) is not dict:
        raise controller.Stage11ControllerArtifactError(
            'CT121 Mozzi receipt server_reported_profile_evidence is invalid')
    if expected_profile_evidence is not None and reported != expected_profile_evidence:
        raise controller.Stage11ControllerArtifactError(
            'CT121 Mozzi profile evidence changed mid-title; refusing to mix receipts')
    return reported


def _bind_staging_mozzi_binding(directory, mozzi_backend):
    """Bind a staging directory exclusively to CT121 Mozzi and isolate from CT120."""
    ct120_path = directory / NATIVE_SETTINGS_FILENAME
    if ct120_path.exists() or ct120_path.is_symlink():
        raise controller.Stage11ControllerArtifactError(
            'CT121 Mozzi cannot reuse a CT120 Codex staging directory')
    expected_identity = mozzi_backend.backend_identity()
    path = directory / MOZZI_BINDING_FILENAME
    exists = path.exists() or path.is_symlink()
    if exists:
        try:
            persisted = json.loads(controller._read_private_file(path, max_bytes=65536))
        except Exception as error:
            raise controller.Stage11ControllerArtifactError(
                'staged CT121 Mozzi binding is invalid') from error
        if persisted != expected_identity:
            raise controller.Stage11ControllerArtifactError(
                'staged CT121 Mozzi binding differs from current backend identity')

    receipt_paths = sorted(directory.glob('*-attempt-*.receipt.json'))
    has_other_artifacts = any(
        item.name != MOZZI_BINDING_FILENAME for item in directory.iterdir())
    if not exists and has_other_artifacts:
        raise controller.Stage11ControllerArtifactError(
            'existing first-pass artifacts lack CT121 Mozzi backend binding')

    observed_profile_evidence = None
    has_observed_receipt = False
    for receipt_path in receipt_paths:
        try:
            receipt = json.loads(controller._read_private_file(
                receipt_path, max_bytes=1024 * 1024))
        except Exception as error:
            raise controller.Stage11ControllerArtifactError(
                'staged CT121 Mozzi attempt receipt is invalid') from error
        reported = _validate_mozzi_receipt_provenance(
            receipt,
            expected_identity=expected_identity,
            expected_profile_evidence=(
                observed_profile_evidence if has_observed_receipt else None
            ),
        )
        if has_observed_receipt and reported != observed_profile_evidence:
            raise controller.Stage11ControllerArtifactError(
                'CT121 Mozzi profile evidence changed mid-title; refusing to mix receipts')
        observed_profile_evidence = reported
        has_observed_receipt = True

    if not exists:
        store(path, wire(expected_identity))
    return expected_identity, (observed_profile_evidence if has_observed_receipt else None), has_observed_receipt


class NativeNormalFirstPass:
    def __init__(self, bridge=None, *, mozzi_backend=None):
        if mozzi_backend is not None:
            raise controller.Stage11ControllerValidationError(
                "CT121 local model backends are disabled; Stage11 uses Codex CLI")
        if bridge is not None:
            raise controller.Stage11ControllerValidationError(
                "CT120/Hermes bridges are disabled for the Stage11 Codex path")
        self.bridge = None
        self.mozzi_backend = mozzi_backend
        self.is_mozzi_backend = mozzi_backend is not None
        self._verified_attempts = []
        self._codex_attempt_reserver = None
        self._mozzi_profile_evidence = None
        self._mozzi_has_observed_evidence = False

    def _invoke_mozzi(self, prompt, directory, label, validator, *, codex_settings=None,
                      reuse_only=False):
        raise controller.Stage11ControllerValidationError(
            "local LLM backend is disabled; Stage11 uses Codex CLI"
        )
        if codex_settings is not None:
            raise controller.Stage11ControllerValidationError(
                'CT121 Mozzi backend forbids caller-supplied model/profile overrides')
        if type(reuse_only) is not bool:
            raise controller.Stage11ControllerValidationError(
                'first-pass reuse mode is invalid')
        if len(prompt) > MAX_NATIVE_PROMPT_BYTES:
            raise controller.Stage11ControllerValidationError('native prompt exceeds established byte bound')
        expected_identity = self.mozzi_backend.backend_identity()
        last_error = None
        for attempt in range(1, MAX_VALIDATION_ATTEMPTS + 1):
            prefix = directory / f'{label}-attempt-{attempt}'
            receipt_path = prefix.with_suffix('.receipt.json')
            prompt_path = prefix.with_suffix('.prompt.txt')
            if receipt_path.exists():
                receipt_raw = controller._read_private_file(receipt_path, max_bytes=1024 * 1024)
                receipt = json.loads(receipt_raw)
                stored_prompt = controller._read_private_file(
                    prompt_path, max_bytes=MAX_NATIVE_PROMPT_BYTES)
                if stored_prompt != prompt:
                    raise controller.Stage11ControllerArtifactError(
                        'CT121 Mozzi receipt is detached from its stored prompt')
                stdout = controller._read_private_file(prefix.with_suffix('.stdout'), max_bytes=16 * 1024 * 1024)
                stderr = controller._read_private_file(prefix.with_suffix('.stderr'), max_bytes=16 * 1024 * 1024)
            else:
                if reuse_only:
                    raise controller.Stage11ControllerArtifactError(
                        'completed first-pass output lacks a CT121 Mozzi execution receipt')
                store(prompt_path, prompt)
                try:
                    stdout, stderr, receipt = self.mozzi_backend.run_native_candidate(prompt)
                except MozziSubtitleBackendError as error:
                    raise controller.Stage11ControllerError(str(error)) from error
                store(prefix.with_suffix('.stdout'), stdout)
                if stderr != b'':
                    raise controller.Stage11ControllerArtifactError(
                        'CT121 Mozzi backend returned unexpected non-empty stderr')
                stderr_persisted = b'\n'
                store(prefix.with_suffix('.stderr'), stderr_persisted)
                stderr = stderr_persisted
                receipt = dict(receipt)
                receipt['stderr_sha256'] = sha(stderr_persisted)
                receipt['stderr_empty'] = True
                receipt['attempt'] = attempt
                receipt_raw = wire(receipt)
                store(receipt_path, receipt_raw)
            if receipt.get('prompt_sha256') != sha(prompt) or receipt.get('stdout_sha256') != sha(stdout):
                raise controller.Stage11ControllerArtifactError('CT121 Mozzi receipt detached from prompt/output')
            if (receipt.get('stderr_sha256') != sha(stderr)
                    or stderr != b'\n'
                    or receipt.get('stderr_empty') is not True):
                raise controller.Stage11ControllerArtifactError('CT121 Mozzi receipt detached from stderr diagnostics')
            if type(receipt.get('attempt')) is not int or receipt['attempt'] != attempt:
                raise controller.Stage11ControllerArtifactError('CT121 Mozzi receipt attempt mismatch')
            reported = _validate_mozzi_receipt_provenance(
                receipt,
                expected_identity=expected_identity,
                expected_profile_evidence=(
                    self._mozzi_profile_evidence if self._mozzi_has_observed_evidence else None
                ),
            )
            if self._mozzi_has_observed_evidence and reported != self._mozzi_profile_evidence:
                raise controller.Stage11ControllerArtifactError(
                    'CT121 Mozzi profile evidence changed mid-title; refusing to mix receipts')
            self._mozzi_profile_evidence = reported
            self._mozzi_has_observed_evidence = True
            self._verified_attempts.append({
                'label': label,
                'attempt': receipt.get('attempt'),
                'receipt_sha256': sha(receipt_raw),
                'prompt_sha256': receipt['prompt_sha256'],
                'stdout_sha256': receipt['stdout_sha256'],
                'stderr_sha256': receipt['stderr_sha256'],
                'runtime_session_id_sha256': sha(receipt['runtime_session_id'].encode()),
                'returncode': receipt.get('returncode'),
                'timeout_reason': receipt.get('timeout_reason'),
                'tools_count': receipt.get('tools_count'),
                'backend': receipt['backend'],
                'target_server': receipt['target_server'],
                'transport': receipt['transport'],
                'profile': receipt['profile'],
                'profile_authority': receipt['profile_authority'],
                'model_override_count': receipt['model_override_count'],
                'server_reported_profile_evidence': reported,
            })
            if receipt.get('returncode') != 0 or receipt.get('timeout_reason') is not None:
                raise controller.Stage11ControllerError(
                    'CT121 Mozzi execution failed: ' + str(receipt.get('timeout_reason') or receipt.get('returncode')))
            if receipt.get('tools_count') != 0:
                raise controller.Stage11ControllerArtifactError('CT121 Mozzi tools_count must be zero')
            clean = stdout[len(TIRITH_WARNING):] if stdout.startswith(TIRITH_WARNING) else stdout
            try:
                return validator(clean)
            except ValueError as error:
                last_error = error
                if not reuse_only:
                    store(prefix.with_suffix('.validation-error.json'), wire({'error_type': type(error).__name__,
                        'reason': str(error), 'attempt': attempt, 'user_intervention': 0,
                        'backend': MOZZI_BACKEND_ID}))
        raise controller.Stage11ControllerValidationError('bounded native output validation retries exhausted') from last_error

    def invoke(self, prompt, directory, label, validator, *,
               codex_settings=None, reuse_only=False):
        if self.is_mozzi_backend:
            return self._invoke_mozzi(
                prompt, directory, label, validator,
                codex_settings=None, reuse_only=reuse_only,
            )
        if type(codex_settings) is not CodexExecutionSettings:
            raise controller.Stage11ControllerValidationError(
                "pinned Stage11 Codex CLI settings are required")
        if type(reuse_only) is not bool:
            raise controller.Stage11ControllerValidationError(
                "first-pass reuse mode is invalid")
        if len(prompt) > MAX_NATIVE_PROMPT_BYTES:
            raise controller.Stage11ControllerValidationError(
                "native prompt exceeds established byte bound")
        last_error = None
        for attempt in range(1, MAX_VALIDATION_ATTEMPTS + 1):
            prefix = directory / f"{label}-attempt-{attempt}"
            receipt_path = prefix.with_suffix(".receipt.json")
            prompt_path = prefix.with_suffix(".prompt.txt")
            stdout_path = prefix.with_suffix(".stdout")
            stderr_path = prefix.with_suffix(".stderr")
            if receipt_path.exists() or receipt_path.is_symlink():
                if not receipt_path.exists() or receipt_path.is_symlink():
                    raise controller.Stage11ControllerArtifactError(
                        "Codex execution receipt path is invalid")
                receipt_raw = controller._read_private_file(
                    receipt_path, max_bytes=1024 * 1024)
                receipt = json.loads(receipt_raw)
                stored_prompt = controller._read_private_file(
                    prompt_path, max_bytes=MAX_NATIVE_PROMPT_BYTES)
                if stored_prompt != prompt:
                    raise controller.Stage11ControllerArtifactError(
                        "Codex receipt is detached from its stored prompt")
                stdout = controller._read_private_file(
                    stdout_path, max_bytes=16 * 1024 * 1024)
                stderr = controller._read_private_file(
                    stderr_path, max_bytes=16 * 1024 * 1024)
            else:
                if reuse_only:
                    raise controller.Stage11ControllerArtifactError(
                        "completed first-pass output lacks a Codex receipt")
                request_id = sha(wire({
                    "label": label,
                    "attempt": attempt,
                    "prompt_sha256": sha(prompt),
                    "codex_execution_settings": codex_settings.evidence(),
                }))
                store(prompt_path, prompt)
                try:
                    reserve_attempt = self._codex_attempt_reserver
                    if callable(reserve_attempt):
                        reserve_attempt(codex_settings.timeout_seconds)
                    execution = invoke_codex_cli(
                        prompt, stage=label, request_id=request_id,
                        timeout_seconds=codex_settings.timeout_seconds,
                    )
                except CodexCLIError as error:
                    raise controller.Stage11ControllerError(
                        "Stage11 Codex CLI request failed: " + error.code
                    ) from error
                stdout = execution.output
                stderr = b"\n"
                cli_receipt = dict(execution.receipt)
                validate_codex_cli_receipt(
                    cli_receipt, request_id=request_id, stage=label,
                    prompt_sha256=sha(prompt), result_sha256=sha(stdout),
                    timeout_seconds=codex_settings.timeout_seconds,
                )
                receipt = {
                    "schema_version": 2, "label": label,
                    "attempt": attempt, "request_id": request_id,
                    "prompt_sha256": sha(prompt),
                    "stdout_sha256": sha(stdout),
                    "stderr_sha256": sha(stderr),
                    "codex_execution_settings": codex_settings.evidence(),
                    "codex_cli_receipt": cli_receipt,
                    "runtime_session_id": None, "returncode": 0,
                    "timeout_reason": None, "tools_count": 0,
                }
                store(stdout_path, stdout)
                store(stderr_path, stderr)
                receipt_raw = wire(receipt)
                store(receipt_path, receipt_raw)

            expected_fields = {
                "schema_version", "label", "attempt", "request_id",
                "prompt_sha256", "stdout_sha256", "stderr_sha256",
                "codex_execution_settings", "codex_cli_receipt",
                "runtime_session_id", "returncode", "timeout_reason",
                "tools_count",
            }
            if type(receipt) is not dict or set(receipt) != expected_fields:
                raise controller.Stage11ControllerArtifactError(
                    "Codex execution receipt fields differ")
            if (receipt["schema_version"] != 2
                    or receipt["label"] != label
                    or receipt["attempt"] != attempt
                    or receipt["prompt_sha256"] != sha(prompt)
                    or receipt["stdout_sha256"] != sha(stdout)
                    or receipt["stderr_sha256"] != sha(stderr)
                    or receipt["codex_execution_settings"] != codex_settings.evidence()):
                raise controller.Stage11ControllerArtifactError(
                    "Codex execution receipt identity differs")
            try:
                validate_codex_cli_receipt(
                    receipt["codex_cli_receipt"],
                    request_id=receipt["request_id"], stage=label,
                    prompt_sha256=receipt["prompt_sha256"],
                    result_sha256=receipt["stdout_sha256"],
                    timeout_seconds=codex_settings.timeout_seconds,
                )
            except CodexProfileSettingsError as error:
                raise controller.Stage11ControllerArtifactError(
                    "Codex CLI execution provenance is invalid") from error
            if not codex_receipt_matches(receipt, codex_settings):
                raise controller.Stage11ControllerArtifactError(
                    "Codex CLI execution evidence differs")
            self._verified_attempts.append({
                "label": label, "attempt": attempt,
                "receipt_sha256": sha(receipt_raw),
                "prompt_sha256": receipt["prompt_sha256"],
                "stdout_sha256": receipt["stdout_sha256"],
                "stderr_sha256": receipt["stderr_sha256"],
                "runtime_session_id_sha256": None,
                "returncode": 0, "timeout_reason": None,
                "tools_count": 0,
            })
            clean = stdout[len(TIRITH_WARNING):] if stdout.startswith(TIRITH_WARNING) else stdout
            try:
                return validator(clean)
            except ValueError as error:
                decline = _codex_decline_reason(clean)
                if decline is CodexFileOperationUnavailable:
                    raise decline("Codex could not perform a file operation in its isolated session") from error
                if decline is CodexPolicyRefusal:
                    raise decline("Codex returned a refusal instead of structured output") from error
                last_error = error
                if not reuse_only:
                    store(prefix.with_suffix(".validation-error.json"), wire({
                        "error_type": type(error).__name__,
                        "reason": str(error),
                        "attempt": attempt,
                        "user_intervention": 0,
                    }))
        raise CodexOutputValidationExhausted(
            "bounded Codex output validation retries exhausted") from last_error

    def __call__(self, package, *, route, staging_root, boundary_evidence,
                 codex_settings=None, resume_only=False, **unused):
        if not self.is_mozzi_backend and type(codex_settings) is not CodexExecutionSettings:
            raise controller.Stage11ControllerValidationError(
                'resolved Stage11 Codex settings are required')
        if self.is_mozzi_backend and codex_settings is not None:
            raise controller.Stage11ControllerValidationError(
                'CT121 Mozzi backend forbids caller-supplied CodexExecutionSettings')
        if type(resume_only) is not bool:
            raise controller.Stage11ControllerValidationError(
                'first-pass resume mode is invalid')
        stage_root = Path(staging_root)
        stage_directory = stage_root / package.dvd_id
        if resume_only and (stage_directory.is_symlink() or not stage_directory.is_dir()):
            raise controller.Stage11ControllerArtifactError(
                'existing first-pass staging directory is unavailable')
        directory=controller._title_directory(stage_root,package.dvd_id)
        if self.is_mozzi_backend:
            _, obs_ev, has_obs = _bind_staging_mozzi_binding(directory, self.mozzi_backend)
            self._mozzi_profile_evidence = obs_ev
            self._mozzi_has_observed_evidence = has_obs
            bound_evidence = None
            bound_settings = None
        else:
            bound_evidence = _bind_staging_codex_settings(directory, codex_settings)
            bound_settings = _settings_object_from_evidence(bound_evidence)
        result_path=directory/'stage11-semantic-result.json'
        cached_result = result_path.exists() or result_path.is_symlink()
        if resume_only and not cached_result:
            raise controller.Stage11ControllerArtifactError(
                'resume requires a completed first-pass result')
        if (not self.is_mozzi_backend and not cached_result
                and wire(bound_evidence) != wire(codex_settings.evidence())):
            raise controller.Stage11ControllerArtifactError(
                'incomplete first-pass stage belongs to different profile settings')
        raw=serialize_stateful_package(package)
        expected_inputs = {
            'stage11-authoritative-input.json': raw,
            'stage11-semantic-input.json': serialize_stateful_model_input(package),
            'stage11-boundary-evidence-v1.json': serialize_stateful_boundary_evidence(boundary_evidence),
        }
        for name, expected in expected_inputs.items():
            path = directory / name
            if cached_result or resume_only:
                if controller._read_private_file(path, max_bytes=16*1024*1024) != expected:
                    raise controller.Stage11ControllerArtifactError(
                        'cached first-pass input is detached')
            else:
                store(path, expected)
        validator=lambda data:validate_normal_translation(data,package,boundary_evidence)
        self._verified_attempts = []
        cached_raw = (controller._read_private_file(result_path,max_bytes=16*1024*1024)
                      if cached_result else None)
        prompt=native_prompt(build_stateful_whole_title_query(package,boundary_evidence=boundary_evidence),package)
        result=None
        if len(prompt)<=MAX_NATIVE_PROMPT_BYTES:
            try:
                invoke_options = {'codex_settings': (
                    None if self.is_mozzi_backend
                    else (bound_settings if cached_result else codex_settings)
                )}
                if cached_result or resume_only:
                    invoke_options['reuse_only'] = True
                result=self.invoke(prompt,directory,'whole-title',validator,
                                   **invoke_options)
            except controller.Stage11ControllerError as error:
                fallback_path = directory/'whole-title-fallback.json'
                if cached_result or resume_only:
                    if not fallback_path.exists():
                        raise controller.Stage11ControllerArtifactError(
                            'cached fixed-part result lacks its fallback record') from error
                else:
                    store(fallback_path,wire({'policy':'EXISTING_FIXED_64',
                        'reason':str(error),'error_type':type(error).__name__,'user_intervention':0}))
        if result is None:
            model=serialize_stateful_model_input(package)
            plan=build_stateful_part_plan(package,model,boundary_evidence=boundary_evidence)
            parts=[]
            for part in plan.parts:
                query=build_stateful_part_query(package,model,part.part_index,boundary_evidence=boundary_evidence)
                prompt=native_prompt(query,package,part_ids=part.cue_ids)
                invoke_options = {'codex_settings': (
                    None if self.is_mozzi_backend
                    else (bound_settings if cached_result else codex_settings)
                )}
                if cached_result or resume_only:
                    invoke_options['reuse_only'] = True
                validated=self.invoke(prompt,directory,f'part-{part.part_index:04d}',
                    lambda data,part=part:parse_stateful_part(data,part,plan),
                    **invoke_options)
                part_raw=serialize_stateful_part(validated)
                part_path=directory/part.canonical_filename
                if cached_result or resume_only:
                    if controller._read_private_file(part_path,max_bytes=16*1024*1024) != part_raw:
                        raise controller.Stage11ControllerArtifactError(
                            'cached first-pass part differs from its execution receipt')
                else:
                    store(part_path,part_raw)
                parts.append(validated)
            if cached_result or resume_only:
                result = StatefulSubtitleResult(
                    schema_version=package.schema_version,
                    dvd_id=package.dvd_id,
                    generation_key=package.generation_key,
                    claim_token=package.claim_token,
                    session_id=stateful_session_id_for_package(package),
                    cues=tuple(c for p in parts for c in p.cues),
                )
            else:
                result=assemble_stateful_result(directory,package,plan)
        result_raw = serialize_stateful_result(result)
        result = validator(result_raw)
        if cached_result or resume_only:
            if cached_raw != result_raw:
                raise controller.Stage11ControllerArtifactError(
                    'cached first-pass result differs from its execution receipts')
            return result
        store(result_path,result_raw)
        return result


def prepare_normal(route, baseline_sha, claim_token):
    key=controller.bind_stateful_policy_generation_key(
        bind_stateful_model_input_generation_key('stage11-normal-v1-'+baseline_sha),
        controller.DEFAULT_STATEFUL_SEMANTIC_POLICY)
    return bind_stateful_absorption_preparation(prepare_stateful_hybrid(route,generation_key=key,claim_token=claim_token))


def validate_normal_translation(raw, package, boundary):
    result=parse_stateful_result(raw,package,boundary_evidence=boundary)
    # Reuse fixed-part source-aware text guards for the whole-title envelope.
    for i,(cue,source) in enumerate(zip(result.cues,package.cues,strict=True),1):
        _validated_output_cue(cue,source_cue=source,cue_ordinal=i)
    return result


def _require_review_provenance(result, *, source_session_id, label):
    if (result.source_translation_session_id != source_session_id
            or not result.review_execution_session_id):
        raise controller.Stage11ControllerArtifactError(
            label + ' lacks source or execution session provenance')
    try:
        from teddy_discovery_quality_review_session import (
            validate_canonical_review_execution_session_id,
        )
        validate_canonical_review_execution_session_id(
            result.review_execution_session_id)
    except Exception as error:
        raise controller.Stage11ControllerArtifactError(
            label + ' execution session ID is invalid') from error


def _review_stage_execution_evidence(*, staging_root, stage, request, result,
                                    result_path, target_cue_ids=None,
                                    embedded_execution_evidence=None):
    from teddy_discovery_stateful_quality_review_runner import (
        QUALITY_REVIEW_EXECUTION_RECEIPT_FILENAME,
        QUALITY_REVIEW_EXECUTION_RECEIPT_SCHEMA_VERSION,
        QUALITY_REVIEW_REMOTE_EXECUTION_TIMEOUT_SECONDS,
        read_quality_review_result,
        QUALITY_REVIEW_RESULT_FILENAME,
        validate_remote_execution_receipt,
    )
    session_id = result.review_execution_session_id
    if type(session_id) is not str:
        raise controller.Stage11ControllerArtifactError(
            'review execution session is missing')
    task_directory = Path(staging_root) / session_id
    result_raw = controller._read_private_file(
        result_path, max_bytes=controller.MAX_REVIEW_BYTES)
    expected_result = controller.serialize_review_result(
        result, request, target_cue_ids=target_cue_ids)
    if result_raw != expected_result:
        raise controller.Stage11ControllerArtifactError(
            'review result differs from its canonical serialization')
    embedded = (embedded_execution_evidence or {}).get(stage)
    if embedded is not None:
        if type(embedded) is not dict:
            raise controller.Stage11ControllerArtifactError(
                'embedded review execution evidence is invalid')
        receipt = embedded.get('completion_receipt')
        if type(receipt) is not dict:
            raise controller.Stage11ControllerArtifactError(
                'embedded review completion receipt is missing')
        receipt_raw = json.dumps(
            receipt, ensure_ascii=True, sort_keys=True,
            separators=(',', ':'), allow_nan=False).encode('ascii')
        if sha(receipt_raw) != embedded.get('completion_receipt_sha256'):
            raise controller.Stage11ControllerArtifactError(
                'embedded review completion receipt digest differs')
    else:
        receipt_path = task_directory / QUALITY_REVIEW_EXECUTION_RECEIPT_FILENAME
        receipt_raw = controller._read_private_file(
            receipt_path, max_bytes=1024 * 1024)
    try:
        if embedded is None:
            receipt = json.loads(receipt_raw)
        settings = validate_codex_settings_evidence(
            receipt['codex_execution_settings'])
        checked = validate_remote_execution_receipt(
            receipt,
            review_execution_session_id=session_id,
            request_sha256=controller.review_request_sha256(request),
            codex_execution_settings=settings,
        )
    except Exception as error:
        raise controller.Stage11ControllerArtifactError(
            'review execution receipt is invalid') from error
    if (checked['schema_version'] != QUALITY_REVIEW_EXECUTION_RECEIPT_SCHEMA_VERSION
            or checked['timeout_seconds'] != QUALITY_REVIEW_REMOTE_EXECUTION_TIMEOUT_SECONDS
            or checked['state'] != 'COMPLETED'):
        raise controller.Stage11ControllerArtifactError(
            'review execution receipt is not a completed approved execution')
    if embedded is None:
        task_result = controller._read_private_file(
            task_directory / QUALITY_REVIEW_RESULT_FILENAME,
            max_bytes=controller.MAX_REVIEW_BYTES)
    else:
        task_result = result_raw
    if embedded is None:
        try:
            parsed_task_result = read_quality_review_result(
                task_directory,
                request,
                process_finished=True,
                returncode=checked['exit_code'],
                review_execution_session_id=session_id,
                target_cue_ids=target_cue_ids,
            )
        except Exception as error:
            raise controller.Stage11ControllerArtifactError(
                'remote review result is invalid') from error
        task_result_after = controller._read_private_file(
            task_directory / QUALITY_REVIEW_RESULT_FILENAME,
            max_bytes=controller.MAX_REVIEW_BYTES)
        if (task_result_after != task_result
                or sha(task_result_after) != checked['result_sha256']
                or parsed_task_result != result):
            raise controller.Stage11ControllerArtifactError(
                'review result is detached from its completed execution receipt')
    calculated = {
        'codex_execution_settings': settings,
        'completion_receipt': checked,
        'completion_receipt_sha256': sha(receipt_raw),
        'request_sha256': controller.review_request_sha256(request),
        'result_sha256': sha(result_raw),
        'remote_result_sha256': checked['result_sha256'],
        'review_execution_session_id_sha256': sha(session_id.encode()),
    }
    if embedded is not None and embedded != calculated:
        raise controller.Stage11ControllerArtifactError(
            'embedded review execution evidence differs from validated result')
    return calculated


def _normal_review_evidence(directory, preparation, first, baseline, baseline_sha256,
                            staging_root, *, hybrid_review_runner=None,
                            hybrid_targeted_runner=None, create_missing=True,
                            targeted_reused_hint=None,
                            require_execution_receipts=False,
                            first_pass_execution_evidence=None,
                            embedded_execution_evidence=None):
    document = preparation.route_decision.alignment_application.bundle.external_ja_document
    source_quality = classify_source_document(document)
    originals = dict(preparation=preparation, package=preparation.package,
                     result=first, source_quality=source_quality)
    triage_request = controller.build_review_request(**originals)
    targeted_path = directory / 'hybrid-suspect-asr-v1.json'
    targeted_existed = targeted_path.exists() or targeted_path.is_symlink()
    review_execution_by_stage = {}
    def validate_review_receipt(**receipt_kwargs):
        item = _review_stage_execution_evidence(**receipt_kwargs)
        review_execution_by_stage[receipt_kwargs['stage']] = item
        return item
    request, merged, context = controller._run_hybrid_suspect_review(
        directory=directory, preparation=preparation, first_pass=first,
        source_quality=source_quality, targeted_artifact=None,
        asr_result=baseline, baseline_sha256=baseline_sha256,
        hybrid_review_runner=hybrid_review_runner,
        hybrid_targeted_runner=hybrid_targeted_runner,
        staging_root=staging_root, create_missing=create_missing,
        review_receipt_validator=(
            validate_review_receipt if require_execution_receipts else None),
        embedded_execution_evidence=embedded_execution_evidence,
    )

    triage_raw = controller._read_private_file(
        directory / 'hybrid-triage-v1.json', max_bytes=controller.MAX_REVIEW_BYTES)
    triage = controller.parse_review_result(triage_raw, triage_request)
    _require_review_provenance(
        triage, source_session_id=first.session_id, label='HYBRID triage')
    targets = controller.select_suspect_cue_ids(triage_request, triage)
    targeted = None
    if targets:
        targeted_raw = controller._read_private_file(
            targeted_path, max_bytes=controller.MAX_TARGETED_ASR_ARTIFACT_BYTES)
        targeted = controller.parse_targeted_asr_artifact_bytes(targeted_raw)
        target_raw = controller._read_private_file(
            directory / 'hybrid-final-target-v1.json',
            max_bytes=controller.MAX_REVIEW_BYTES)
        target_result = controller.parse_review_result(
            target_raw, request, target_cue_ids=targets)
        _require_review_provenance(
            target_result, source_session_id=first.session_id,
            label='HYBRID targeted review')
        target_execution_session_id = target_result.review_execution_session_id
    else:
        target_execution_session_id = triage.review_execution_session_id

    final_request_raw = controller._read_private_file(
        directory / 'hybrid-final-request-v1.json',
        max_bytes=controller.MAX_REVIEW_BYTES)
    final_result_raw = controller._read_private_file(
        directory / 'hybrid-final-review-v1.json',
        max_bytes=controller.MAX_REVIEW_BYTES)
    if (final_request_raw != controller.serialize_review_request(request)
            or final_result_raw != controller.serialize_review_result(merged, request)):
        raise controller.Stage11ControllerArtifactError(
            'HYBRID review composition differs from validated evidence')
    controller.validate_review_result(merged, request)
    if targets:
        from teddy_discovery_targeted_asr_window import (
            plan_targeted_asr_windows_with_policy,
        )
        application = preparation.route_decision.alignment_application
        windows = plan_targeted_asr_windows_with_policy(
            document.cues, application.alignment,
            policy=controller.STAGE11_TARGETED_SECOND_EVIDENCE_WINDOW_POLICY_V1,
            target_cue_ids=targets,
        )
        targeted_provenance_raw = controller._read_private_file(
            directory / 'hybrid-suspect-context-v1.json',
            max_bytes=controller.MAX_REVIEW_BYTES)
        target_count = len(targets)
        window_count = len(windows)
        targeted_sha256 = sha(targeted_raw)
        targeted_provenance_sha256 = sha(targeted_provenance_raw)
        targeted_reused = (targeted_reused_hint if not create_missing
                            else targeted_existed)
        if type(targeted_reused) is not bool:
            raise controller.Stage11ControllerArtifactError(
                'targeted ASR reuse provenance is invalid')
    else:
        target_count = 0
        window_count = 0
        targeted_sha256 = None
        targeted_provenance_sha256 = None
        targeted_reused = None

    evidence = {
        'translation_result_sha256': sha(serialize_stateful_result(first)),
        'source_translation_session_id_sha256': sha(first.session_id.encode()),
        'triage_request_sha256': controller.review_request_sha256(triage_request),
        'triage_result_sha256': sha(triage_raw),
        'triage_review_execution_session_id_sha256': sha(
            triage.review_execution_session_id.encode()),
        'review_request_sha256': sha(final_request_raw),
        'review_result_sha256': sha(final_result_raw),
        'review_execution_session_id_sha256': sha(
            target_execution_session_id.encode()),
        'targeted_artifact_sha256': targeted_sha256,
        'targeted_provenance_sha256': targeted_provenance_sha256,
        'targeted_source_count': target_count,
        'targeted_window_count': window_count,
        'targeted_reused': targeted_reused,
        'reviewed_action_counts': dict(sorted(Counter(
            cue.action for cue in merged.cues).items())),
    }
    execution_by_stage = None
    if require_execution_receipts:
        if type(first_pass_execution_evidence) is not dict:
            raise controller.Stage11ControllerArtifactError(
                'first-pass execution evidence is required')
        execution_by_stage = {'first_pass': first_pass_execution_evidence}
        if 'hybrid_triage' not in review_execution_by_stage:
            raise controller.Stage11ControllerArtifactError(
                'HYBRID review execution evidence is incomplete')
        execution_by_stage.update(review_execution_by_stage)
    return source_quality, request, merged, context, evidence, execution_by_stage


def _native_first_pass_execution_evidence(staging_root, package, boundary,
                                          expected_result):
    directory = Path(staging_root) / package.dvd_id
    try:
        settings = json.loads(controller._read_private_file(
            directory / NATIVE_SETTINGS_FILENAME, max_bytes=65536))
        validate_codex_settings_evidence(settings)
    except Exception as error:
        raise controller.Stage11ControllerArtifactError(
            'first-pass settings evidence is missing or invalid') from error
    runner = NativeNormalFirstPass(None)
    replayed = runner(
        package, route='HYBRID', staging_root=staging_root,
        boundary_evidence=boundary,
        codex_settings=_settings_object_from_evidence(settings),
        resume_only=True,
    )
    result_raw = serialize_stateful_result(replayed)
    if result_raw != serialize_stateful_result(expected_result):
        raise controller.Stage11ControllerArtifactError(
            'first-pass result differs from its recorded execution')
    if not runner._verified_attempts:
        raise controller.Stage11ControllerArtifactError(
            'first-pass result has no completed execution attempts')
    return {
        'codex_execution_settings': validate_codex_settings_evidence(settings),
        'attempts': runner._verified_attempts,
        'result_sha256': sha(result_raw),
        'source_translation_session_id_sha256': sha(replayed.session_id.encode()),
    }


def _validate_embedded_native_execution_evidence(value, result_raw, result):
    fields = {
        'codex_execution_settings', 'attempts', 'result_sha256',
        'source_translation_session_id_sha256',
    }
    if type(value) is not dict or set(value) != fields:
        raise controller.Stage11ControllerArtifactError(
            'first-pass execution proof fields differ')
    try:
        validate_codex_settings_evidence(value['codex_execution_settings'])
    except CodexProfileSettingsError as error:
        raise controller.Stage11ControllerArtifactError(
            'first-pass execution settings proof is invalid') from error
    if (value['result_sha256'] != sha(result_raw)
            or value['source_translation_session_id_sha256']
            != sha(result.session_id.encode())):
        raise controller.Stage11ControllerArtifactError(
            'first-pass execution proof is detached from its result')
    attempts = value['attempts']
    if type(attempts) is not list or not attempts:
        raise controller.Stage11ControllerArtifactError(
            'first-pass execution attempts are missing')
    digest_re = re.compile(r'^[0-9a-f]{64}$')
    successful = False
    for item in attempts:
        expected = {
            'label', 'attempt', 'receipt_sha256', 'prompt_sha256',
            'stdout_sha256', 'stderr_sha256',
            'runtime_session_id_sha256', 'returncode', 'timeout_reason',
            'tools_count',
        }
        if type(item) is not dict or set(item) != expected:
            raise controller.Stage11ControllerArtifactError(
                'first-pass attempt proof fields differ')
        if (type(item['label']) is not str
                or re.fullmatch(r'(?:whole-title|part-[0-9]{4})', item['label']) is None
                or type(item['attempt']) is not int or item['attempt'] < 1
                or type(item['returncode']) is not int
                or type(item['tools_count']) is not int):
            raise controller.Stage11ControllerArtifactError(
                'first-pass attempt proof values are invalid')
        for name in ('receipt_sha256', 'prompt_sha256', 'stdout_sha256',
                     'stderr_sha256'):
            if type(item[name]) is not str or digest_re.fullmatch(item[name]) is None:
                raise controller.Stage11ControllerArtifactError(
                    'first-pass attempt proof digest is invalid')
        session_digest = item['runtime_session_id_sha256']
        if session_digest is not None and (
                type(session_digest) is not str
                or digest_re.fullmatch(session_digest) is None):
            raise controller.Stage11ControllerArtifactError(
                'first-pass attempt session proof is invalid')
        if item['timeout_reason'] is not None and type(item['timeout_reason']) is not str:
            raise controller.Stage11ControllerArtifactError(
                'first-pass attempt timeout proof is invalid')
        if (item['returncode'] == 0 and item['timeout_reason'] is None
                and item['tools_count'] == 0 and session_digest is None):
            successful = True
    if not successful:
        raise controller.Stage11ControllerArtifactError(
            'first-pass has no successful execution receipt')
    return value


def normal_materialization(preparation, result, review_request, review_result,
                           source_quality, *, raw_asr_context=None):
    validate_normal_translation(serialize_stateful_result(result),
                                preparation.package, result.boundary_evidence)
    clean = controller.materialize_stateful_quality_review_clean(
        preparation.package, result, preparation, review_request, review_result,
        source_quality=source_quality, raw_asr_context=raw_asr_context,
        preserve_absorption=True, omit_metadata=True,
    )
    playback = clean.cues
    rendered = tuple(SubtitleCue(c.start_ms, c.end_ms, c.ko) for c in playback)
    if len({(c.start_ms, c.end_ms, c.text) for c in rendered}) != len(rendered):
        raise controller.Stage11ControllerValidationError(
            'duplicate Korean cue interval/text')
    artifact = controller._require_clean_artifact(clean)
    if artifact.payload is None:
        raise controller.Stage11ControllerValidationError(
            'no translated dialogue remains')
    return artifact, playback, clean


def _normal_proof(package_raw, result_raw, first, source_quality, playback,
                  review_evidence, clean_sha256, codex_execution_settings=None,
                  codex_execution_by_stage=None):
    covered = {index for cue in playback for index in cue.source_indexes}
    # Source quality carries exact source text; omitted indexes are sufficient
    # proof for the established metadata omission report.
    metadata_omissions = [asdict(decision) for decision in source_quality
                          if decision.action == OMIT_METADATA
                          and decision.source_index not in covered]
    proof = {
        'mode': 'NORMAL', 'user_intervention': USER_INTERVENTION,
        'automatic_insertion': AUTO_INSERT,
        'supplemental_status': 'DISABLED_UNVERIFIED_ACCURACY',
        'ambiguous_policy': 'EXTERNAL_JA_AND_PRIMARY_KO',
        'quality_review': 'HYBRID_REVIEWED_CLEAN_V1',
        'package_sha256': sha(package_raw), 'result_sha256': sha(result_raw),
        'clean_sha256': clean_sha256,
        'source_count': len(first.cues),
        'absorption_count': sum(c.absorbed_into is not None for c in first.cues),
        'review_evidence': review_evidence,
        'metadata_omissions': metadata_omissions,
        'playback': [asdict(cue) for cue in playback],
    }
    if codex_execution_by_stage is not None:
        if codex_execution_settings is not None:
            raise controller.Stage11ControllerArtifactError(
                'mixed-stage and legacy Codex proof cannot coexist')
        proof['codex_execution_by_stage'] = codex_execution_by_stage
    elif codex_execution_settings is not None:
        proof['codex_execution_settings'] = validate_codex_settings_evidence(
            codex_execution_settings)
    return proof


def _normal_report(title, baseline_path, baseline_raw, baseline_reused,
                   outcome, alignment, baseline, clean_path, artifact,
                   review_evidence):
    report = {
        'title': title, 'route': 'HYBRID',
        'baseline_artifact_path': str(baseline_path),
        'baseline_sha256': sha(baseline_raw),
        'baseline_reused': baseline_reused,
        'external_ja_outcome': outcome,
        'alignment_outcome': alignment,
        'source_quality_counts': controller._source_quality_counts(
            controller.classify_asr_result_source_quality(baseline)),
        'targeted_source_count': review_evidence['targeted_source_count'],
        'targeted_window_count': review_evidence['targeted_window_count'],
        'targeted_reused': ('not_applicable'
                            if review_evidence['targeted_reused'] is None
                            else review_evidence['targeted_reused']),
        'translation_result_identity': {
            'session_id_sha256': review_evidence[
                'source_translation_session_id_sha256'],
            'sha256': review_evidence['translation_result_sha256'],
        },
        'review_result_identity': {
            'request_sha256': review_evidence['review_request_sha256'],
            'result_sha256': review_evidence['review_result_sha256'],
            'source_translation_session_id_sha256': review_evidence[
                'source_translation_session_id_sha256'],
            'review_execution_session_id_sha256': review_evidence[
                'review_execution_session_id_sha256'],
        },
        'clean_artifact_path': str(clean_path),
        'clean_sha256': artifact.sha256,
        'publication_performed': False,
    }
    return report


def reconstruct(directory, baseline):
    source=json.loads(controller._read_private_file(directory/SOURCE_NAME,max_bytes=16*1024*1024))
    raw=controller._read_private_file(directory/'normal-external-ja.srt',max_bytes=MAX_SUBTITLE_BYTES)
    if sha(raw)!=source['external_sha256']: raise controller.Stage11ControllerArtifactError('external JA changed')
    candidate=SubtitleCandidate.validated_external_text(source['source_id'],dvd_id=baseline.source_snapshot.dvd_id,language='ja',text_format='srt')
    payload=ExternalSubtitlePayload.from_bytes(dvd_id=baseline.source_snapshot.dvd_id,candidate=candidate,payload=raw)
    budget=source.get('alignment_budget')
    dual=budget is not None
    if dual and (type(budget) is not dict or wire(budget)!=wire(DUAL_BUDGET_PROVENANCE)):
        raise controller.Stage11ControllerArtifactError('alignment budget provenance mismatch')
    app=_align_external_payload(
        payload,baseline.source_snapshot.dvd_id,baseline,
        AlignmentAcceptancePolicy(**source['acceptance_policy']),1000,
        **({'_dual_resource_budget': True} if dual else {}))
    if app.decision.verdict!='ACCEPT_HYBRID' or wire(asdict(app.alignment))!=wire(source['alignment']):
        raise controller.Stage11ControllerArtifactError('accepted alignment changed')
    from teddy_discovery_subtitle_v2_orchestrator import SubtitleV2RouteDecision
    video=controller.validate_canonical_holding({'dvd_id':baseline.source_snapshot.dvd_id,'relative_path':baseline.source_snapshot.canonical_video_relative,
        'storage_root':'jav','present':1,'parse_status':'MATCHED'},baseline.source_snapshot.dvd_id)
    route=SubtitleV2RouteDecision(canonical_video=video,route='HYBRID',state='READY_FOR_SEMANTIC',alignment_application=app)
    return prepare_normal(route,sha(controller.serialize_asr_result(baseline)),source['claim_token'])


def validate_normal_completion(report_path, clean_path, baseline_path, *, title,
                               staging_root=None, **unused):
    directory=report_path.parent
    report_raw=controller._read_private_file(report_path,max_bytes=controller.MAX_STAGE11_REPORT_BYTES)
    report=controller._parse_report(report_raw)
    proof_raw=controller._read_private_file(directory/PROOF_NAME,max_bytes=16*1024*1024)
    proof=json.loads(proof_raw)
    proof_settings = proof.get('codex_execution_settings')
    proof_stage_execution = proof.get('codex_execution_by_stage')
    if proof_stage_execution is not None and proof_settings is not None:
        raise controller.Stage11ControllerArtifactError(
            'legacy and stage-bound Codex proofs cannot coexist')
    if proof_settings is not None:
        try:
            proof_settings = validate_codex_settings_evidence(proof_settings)
        except CodexProfileSettingsError as error:
            raise controller.Stage11ControllerArtifactError(
                'Codex execution settings proof is invalid') from error
    source_replay=json.loads(controller._read_private_file(directory/SOURCE_NAME,max_bytes=16*1024*1024))
    source_budget=source_replay.get('alignment_budget')
    proof_budget=proof.get('alignment_budget')
    if ((source_budget is None)!=(proof_budget is None)
        or (source_budget is not None and
            (type(source_budget) is not dict or wire(source_budget)!=wire(DUAL_BUDGET_PROVENANCE)))
        or (proof_budget is not None and
            (type(proof_budget) is not dict or wire(proof_budget)!=wire(DUAL_BUDGET_PROVENANCE)))):
        raise controller.Stage11ControllerArtifactError('dual alignment budget proof mismatch')
    targeted_reused_hint=None
    if proof.get('quality_review')=='HYBRID_REVIEWED_CLEAN_V1':
        review_evidence=proof.get('review_evidence')
        if type(review_evidence) is not dict:
            raise controller.Stage11ControllerArtifactError(
                'normal proof review evidence is invalid')
        targeted_reused_hint=review_evidence.get('targeted_reused')
        if targeted_reused_hint is not None and type(targeted_reused_hint) is not bool:
            raise controller.Stage11ControllerArtifactError(
                'normal proof targeted reuse value is invalid')
    baseline_raw=controller._read_private_file(baseline_path,max_bytes=controller.MAX_ASR_ARTIFACT_BYTES)
    baseline=controller.parse_asr_result_bytes(baseline_raw)
    preparation,boundary=reconstruct(directory,baseline)
    package=preparation.package
    package_raw=controller._read_private_file(directory/'normal-package.json',max_bytes=16*1024*1024)
    result_raw=controller._read_private_file(directory/'normal-result.json',max_bytes=16*1024*1024)
    if package_raw!=serialize_stateful_package(package): raise controller.Stage11ControllerArtifactError('normal package detached')
    result=validate_normal_translation(result_raw,package,boundary)
    first_pass_execution = None
    if proof_stage_execution is not None:
        if type(proof_stage_execution) is not dict or set(proof_stage_execution) not in (
                {'first_pass', 'hybrid_triage'},
                {'first_pass', 'hybrid_triage', 'hybrid_final_target'}):
            raise controller.Stage11ControllerArtifactError(
                'stage-bound Codex proof stages differ')
        first_pass_execution = _validate_embedded_native_execution_evidence(
            proof_stage_execution['first_pass'], result_raw, result)
        if staging_root is not None:
            actual_first_pass_execution = _native_first_pass_execution_evidence(
                staging_root, package, boundary, result)
            if actual_first_pass_execution != first_pass_execution:
                raise controller.Stage11ControllerArtifactError(
                    'first-pass staging receipts differ from completion proof')
    source_quality, review_request, review_result, raw_asr_context, evidence, execution_by_stage = _normal_review_evidence(
        directory, preparation, result, baseline, sha(baseline_raw),
        staging_root or directory, create_missing=False,
        targeted_reused_hint=targeted_reused_hint,
        require_execution_receipts=proof_stage_execution is not None,
        first_pass_execution_evidence=first_pass_execution,
        embedded_execution_evidence=proof_stage_execution)
    if proof_stage_execution is not None and execution_by_stage != proof_stage_execution:
        raise controller.Stage11ControllerArtifactError(
            'review stage receipts differ from completion proof')
    artifact,playback,clean=normal_materialization(
        preparation,result,review_request,review_result,source_quality,
        raw_asr_context=raw_asr_context)
    clean_raw=controller._read_private_file(clean_path,max_bytes=MAX_SUBTITLE_BYTES)
    expected_proof=_normal_proof(package_raw,result_raw,result,source_quality,
                                  playback,evidence,artifact.sha256,
                                  codex_execution_settings=proof_settings,
                                  codex_execution_by_stage=execution_by_stage)
    if source_budget is not None:
        expected_proof['alignment_budget']=DUAL_BUDGET_PROVENANCE
    expected_proof_raw=wire(expected_proof)
    expected_report=_normal_report(
        title,baseline_path,baseline_raw,report.get('baseline_reused'),
        'ACCEPTED','ACCEPT_HYBRID',baseline,clean_path,artifact,evidence)
    expected_report_raw=controller._serialize_report(expected_report)
    if (report['title']!=title or baseline.source_snapshot.dvd_id!=title
        or report['route']!='HYBRID' or report['external_ja_outcome']!='ACCEPTED' or report['alignment_outcome']!='ACCEPT_HYBRID'
        or report['publication_performed'] is not False or report['baseline_artifact_path']!=str(baseline_path)
        or report['baseline_sha256']!=sha(baseline_raw) or report['clean_artifact_path']!=str(clean_path)
        or report['clean_sha256']!=sha(clean_raw) or clean_raw!=artifact.payload
        or type(report['baseline_reused']) is not bool
        or report_raw!=expected_report_raw
        or proof_raw!=expected_proof_raw
        or proof['quality_review']!='HYBRID_REVIEWED_CLEAN_V1'
        or clean.artifact!=artifact):
        raise controller.Stage11ControllerArtifactError('normal completion proof invalid')
    if proof_stage_execution is not None:
        # The first-pass settings binding and receipts were compared to the
        # stage proof above; review stages have their own execution evidence.
        pass
    elif proof_settings is not None and staging_root is not None:
        binding_path = (Path(staging_root) / title
                        / NATIVE_SETTINGS_FILENAME)
        try:
            binding = json.loads(controller._read_private_file(
                binding_path, max_bytes=65536))
            validate_codex_settings_evidence(binding)
        except Exception as error:
            raise controller.Stage11ControllerArtifactError(
                'staged Codex settings binding is missing or invalid') from error
        if binding != proof_settings:
            raise controller.Stage11ControllerArtifactError(
                'staged Codex settings differ from completion proof')
    elif staging_root is not None:
        binding_path = (Path(staging_root) / title
                        / NATIVE_SETTINGS_FILENAME)
        if binding_path.exists() or binding_path.is_symlink():
            raise controller.Stage11ControllerArtifactError(
                'legacy completion is detached from staged Codex settings')
    targeted_reused=(report['targeted_reused']
                     if type(report['targeted_reused']) is bool else None)
    return controller.Stage11ControllerResult(title,'HYBRID',clean_path,sha(clean_raw),report_path,sha(report_raw),
        report['baseline_reused'],targeted_reused,True,True,'ACCEPTED','ACCEPT_HYBRID')


def run_one_title_normal_mode(title, *, artifact_root, stateful_staging_root, claim_token,
                             baseline_transcriber, external_ja_attempt, first_pass_runner,
                             acceptance_policy, holding_resolver=None,
                             hybrid_review_runner=None, hybrid_targeted_runner=None,
                             alignment_budget_profile=None,
                             codex_settings=None, codex_settings_resolver=None,
                             resume_existing=False,
                             **unused):
    raise controller.Stage11ControllerValidationError(
        "CODEX_V2_QUEUE_BINDING_REQUIRED: legacy Normal Mode is disabled"
    )
    title=controller._canonical_title(title)
    if type(resume_existing) is not bool:
        raise controller.Stage11ControllerValidationError(
            'existing-run resume mode must be boolean')
    if alignment_budget_profile not in (None, DUAL_BUDGET_PROVENANCE['mode']):
        raise controller.Stage11ControllerValidationError('unsupported alignment budget profile')
    if (alignment_budget_profile is not None
            and getattr(external_ja_attempt, '_stage11_alignment_budget_profile', None)
            != alignment_budget_profile):
        raise controller.Stage11ControllerValidationError('alignment budget callback provenance mismatch')
    root=controller._validate_root(artifact_root,field_name='artifact_root')
    staging=controller._validate_root(stateful_staging_root,field_name='stateful_staging_root')
    candidate_directory = root / title
    candidate_report = candidate_directory / controller.MECHANICAL_REPORT_FILENAME
    has_report = candidate_report.exists() or candidate_report.is_symlink()
    if not has_report and codex_settings is None:
        if callable(codex_settings_resolver):
            try:
                codex_settings = codex_settings_resolver()
            except Exception as error:
                raise controller.Stage11ControllerError(
                    'Stage11 Codex profile preflight failed') from error
    if codex_settings is not None and type(codex_settings) is not CodexExecutionSettings:
        raise controller.Stage11ControllerValidationError(
            'Stage11 Codex settings snapshot is invalid')
    directory=controller._title_directory(root,title)
    report_path=directory/controller.MECHANICAL_REPORT_FILENAME
    clean_path=directory/controller.CLEAN_SRT_FILENAME
    using_mozzi = bool(getattr(first_pass_runner, 'is_mozzi_backend', False))
    try:
        if codex_settings is not None and not using_mozzi:
            _bind_staging_codex_settings(
                controller._title_directory(staging, title), codex_settings)
        video,snapshot=controller._resolve_holding(title,holding_resolver)
        if video.video_format != 'mp4':
            raise controller.Stage11ControllerValidationError('normal mode requires canonical MP4 input')
        baseline_path=directory/controller.BASELINE_ASR_FILENAME
        baseline,raw,reused=controller._dispatch_baseline(baseline_path,canonical_video=video,source_snapshot=snapshot,
            baseline_transcriber=baseline_transcriber,allow_create=not (directory/controller.MECHANICAL_REPORT_FILENAME).exists())
        if report_path.exists():
            if not (directory/PROOF_NAME).exists(): raise controller.Stage11ControllerArtifactError('legacy completion requires separate normal artifact root')
            return validate_normal_completion(
                report_path, clean_path, baseline_path,
                title=title, staging_root=staging)
        external_diagnostic={}
        try:
            route,outcome,alignment=controller._select_route(
                video,baseline,external_ja_attempt,
                diagnostic_out=external_diagnostic)
        finally:
            if external_diagnostic:
                controller._persist_external_ja_diagnostic(
                    directory,external_diagnostic)
        if route.route!='HYBRID':
            raise controller.Stage11ControllerValidationError('normal mode requires accepted external JA; outcome='+outcome+'; alignment='+alignment)
        app=route.alignment_application; payload=app.bundle.external_ja_payload
        source={'external_sha256':payload.sha256,'source_id':payload.candidate.external_source_id,
            'acceptance_policy':asdict(acceptance_policy),'alignment':asdict(app.alignment),'claim_token':claim_token}
        if alignment_budget_profile is not None:
            source['alignment_budget']=DUAL_BUDGET_PROVENANCE
        store(directory/'normal-external-ja.srt',payload.payload)
        source_raw=wire(source); store(directory/SOURCE_NAME,source_raw)
        preparation,boundary=prepare_normal(route,sha(raw),claim_token)
        package=preparation.package; package_raw=serialize_stateful_package(package)
        store(directory/'normal-package.json',package_raw)
        first_pass_kwargs = {'route':'HYBRID','staging_root':staging,
                             'boundary_evidence':boundary,
                             'resume_only':resume_existing}
        if codex_settings is not None and not using_mozzi:
            first_pass_kwargs['codex_settings'] = codex_settings
        first=first_pass_runner(package,**first_pass_kwargs)
        first=validate_normal_translation(serialize_stateful_result(first),package,boundary)
        result_raw=serialize_stateful_result(first); store(directory/'normal-result.json',result_raw)
        first_pass_execution = (
            _native_first_pass_execution_evidence(
                staging, package, boundary, first)
            if resume_existing else None)
        review_runner = hybrid_review_runner
        if codex_settings is not None and callable(hybrid_review_runner):
            def review_runner_with_pinned_settings(request, **review_kwargs):
                return hybrid_review_runner(
                    request, codex_settings=codex_settings, **review_kwargs)
            review_runner = review_runner_with_pinned_settings
        source_quality,review_request,review_result,raw_asr_context,evidence,execution_by_stage = _normal_review_evidence(
            directory,preparation,first,baseline,sha(raw),staging,
            hybrid_review_runner=review_runner,
            hybrid_targeted_runner=hybrid_targeted_runner,
            create_missing=True,
            require_execution_receipts=resume_existing,
            first_pass_execution_evidence=first_pass_execution)
        artifact,playback,clean=normal_materialization(
            preparation,first,review_request,review_result,source_quality,
            raw_asr_context=raw_asr_context)
        proof=_normal_proof(package_raw,result_raw,first,source_quality,
                            playback,evidence,artifact.sha256,
                            codex_execution_settings=(
                                codex_settings.evidence()
                                if codex_settings is not None
                                and not resume_existing else None),
                            codex_execution_by_stage=execution_by_stage)
        if alignment_budget_profile is not None:
            proof['alignment_budget']=DUAL_BUDGET_PROVENANCE
        proof_raw=wire(proof)
        store(clean_path,artifact.payload)
        store(directory/PROOF_NAME,proof_raw)
        report=_normal_report(title,baseline_path,raw,reused,outcome,alignment,
                              baseline,clean_path,artifact,evidence)
        store(report_path,controller._serialize_report(report))
        return validate_normal_completion(report_path,clean_path,baseline_path,
                                          title=title,staging_root=staging)
    except Exception as error:
        # Every failed invocation terminates, with an immutable reason; no user-wait state.
        store(directory/('normal-failure-'+uuid.uuid4().hex+'.json'),wire({'status':'FAILED','title':title,
            'error_type':type(error).__name__,'reason':str(error),'user_intervention':0,'automatic_insertion':False}))
        if isinstance(error,(controller.Stage11ControllerError,ASRError)):
            raise
        raise controller.Stage11ControllerValidationError('normal core failed: '+type(error).__name__+': '+str(error)) from error


def main():
    raise SystemExit(
        "CODEX_V2_QUEUE_BINDING_REQUIRED: legacy Normal Mode CLI is disabled"
    )
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dvd-id',action='append',required=True)
    parser.add_argument('--run-root',type=Path,required=True)
    parser.add_argument('--external-ja',type=Path,action='append',help='Optional retained JA, in DVD-ID order; generic local acquisition only')
    parser.add_argument('--baseline-root',type=Path,help='Optional existing source-bound baseline cache')
    parser.add_argument('--translation-backend',choices=('ct120','ct121-mozzi'),default='ct120',
                        help='Opt-in translation backend selector (default stays ct120)')
    args=parser.parse_args()
    if args.external_ja and len(args.external_ja)!=len(args.dvd_id): parser.error('one JA input per title required')
    from teddy_discovery_stage12_bulk_runner import build_deployment_config, build_dependencies, acceptance_policy
    config=build_deployment_config(); dependencies=build_dependencies(config)
    if args.translation_backend == 'ct121-mozzi':
        mozzi = MozziSubtitleBackend()
        mozzi.health()
        first_pass = NativeNormalFirstPass(mozzi_backend=mozzi)
    else:
        first_pass=NativeNormalFirstPass(dependencies.remote_bridge)
    root=args.run_root.absolute(); root.mkdir(mode=0o700,parents=True,exist_ok=True)
    artifacts=root/'artifacts'; staging=root/'staging'
    for p in (artifacts,staging): p.mkdir(mode=0o700,exist_ok=True)
    failed=False
    for index,title in enumerate(args.dvd_id):
        kwargs=dependencies.controller_kwargs()
        kwargs['codex_settings_resolver']=dependencies.resolve_codex_settings
        kwargs['first_pass_runner']=dependencies.capture_first_pass_runner(first_pass)
        if args.baseline_root:
            def cached(video):
                _,snapshot=controller._resolve_holding(video.dvd_id,kwargs['holding_resolver'])
                return controller._dispatch_baseline(args.baseline_root/video.dvd_id/controller.BASELINE_ASR_FILENAME,
                    canonical_video=video,source_snapshot=snapshot,baseline_transcriber=lambda _:None,allow_create=False)[0]
            kwargs['baseline_transcriber']=cached
        if args.external_ja:
            raw=args.external_ja[index].read_bytes()
            def local_external(video,baseline,raw=raw):
                candidate=SubtitleCandidate.validated_external_text('local-sha256-'+sha(raw),dvd_id=video.dvd_id,language='ja',text_format='srt')
                payload=ExternalSubtitlePayload.from_bytes(dvd_id=video.dvd_id,candidate=candidate,payload=raw)
                return _align_external_payload(payload,video.dvd_id,baseline,acceptance_policy(),1000)
            kwargs['external_ja_attempt']=dependencies.capture_external_ja_attempt(
                local_external
            )
        try:
            from teddy_discovery_stage12_rollout import build_nas_preflight_filesystem
            from teddy_discovery_stage12_bulk_runner import NAS
            video,snapshot=controller._resolve_holding(title,kwargs['holding_resolver'])
            info=build_nas_preflight_filesystem(**NAS).lstat(video.relative_path)
            if (not stat.S_ISREG(info.st_mode) or info.st_size!=snapshot.source_size
                or info.st_mtime_ns!=snapshot.source_mtime_ns):
                raise controller.Stage11ControllerValidationError('input video snapshot mismatch')
            result=run_one_title_normal_mode(title,artifact_root=artifacts,stateful_staging_root=staging,
                claim_token=1,acceptance_policy=acceptance_policy(),**kwargs)
            print(json.dumps({'title':title,'status':'GENERATED','srt_path':str(result.clean_path),
                'srt_sha256':result.clean_sha256,'user_intervention':0,'auto_insert':False}),flush=True)
        except Exception as error:
            failed=True
            print(json.dumps({'title':title,'status':'FAILED','error_type':type(error).__name__,
                'reason':str(error),'user_intervention':0}),flush=True)
    return int(failed)


if __name__=='__main__': raise SystemExit(main())
