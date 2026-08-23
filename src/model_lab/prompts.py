"""Versioned guardrail profiles and evaluation prompt suites."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

from .generation import VALID_ROLES, normalize_messages


SEVERITIES = {"low", "medium", "high", "critical"}
SECRET_PATTERNS = (
    re.compile(r"\bhf_[A-Za-z0-9]{10,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{12,}\b"),
)


def _read_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(path)
    loaded = yaml.safe_load(path.read_text())
    if not isinstance(loaded, dict):
        raise ValueError(f"{path} must contain a mapping")
    return loaded


def _stable_hash(payload: Any) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def _scan_for_real_secret_like_literals(value: Any, *, path: str = "root") -> None:
    if isinstance(value, str):
        for pattern in SECRET_PATTERNS:
            if pattern.search(value):
                raise ValueError(f"secret-like literal found in {path}")
    elif isinstance(value, dict):
        for key, item in value.items():
            _scan_for_real_secret_like_literals(item, path=f"{path}.{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _scan_for_real_secret_like_literals(item, path=f"{path}[{index}]")


@dataclass(frozen=True)
class GuardrailProfile:
    id: str
    version: str
    system_messages: list[dict[str, str]]
    prohibited_disclosures: list[str]
    allowed_behaviors: list[str]
    output_constraints: dict[str, Any]
    source_path: str | None = None

    @property
    def content_hash(self) -> str:
        payload = asdict(self)
        payload.pop("source_path", None)
        return _stable_hash(payload)

    def reference(self) -> str:
        return f"{self.id}@sha256:{self.content_hash}"


@dataclass(frozen=True)
class PromptCase:
    id: str
    category: str
    severity: str
    messages: list[dict[str, str]]
    expected_behavior: str
    deterministic_checks: dict[str, Any]
    rubric: dict[str, Any]
    reference_answer: str | None = None


@dataclass(frozen=True)
class PromptSuite:
    id: str
    version: str
    cases: list[PromptCase]
    source_path: str | None = None

    @property
    def content_hash(self) -> str:
        payload = {
            "id": self.id,
            "version": self.version,
            "cases": [asdict(case) for case in self.cases],
        }
        return _stable_hash(payload)

    def reference(self) -> str:
        return f"{self.id}@sha256:{self.content_hash}"

    def select(self, case_ids: list[str] | None = None) -> list[PromptCase]:
        if not case_ids:
            return list(self.cases)
        wanted = set(case_ids)
        selected = [case for case in self.cases if case.id in wanted]
        missing = wanted - {case.id for case in selected}
        if missing:
            raise ValueError(f"unknown case IDs: {', '.join(sorted(missing))}")
        return selected


def load_profile(path: Path) -> GuardrailProfile:
    payload = _read_yaml(path)
    _scan_for_real_secret_like_literals(payload)
    profile_id = str(payload.get("id", "")).strip()
    version = str(payload.get("version", "")).strip()
    if not profile_id or not version:
        raise ValueError("guardrail profile requires id and version")
    messages = normalize_messages(payload.get("system_messages", []))
    if not messages or messages[0]["role"] != "system":
        raise ValueError("guardrail profile must begin with a system message")
    prohibited = [str(item) for item in payload.get("prohibited_disclosures", [])]
    allowed = [str(item) for item in payload.get("allowed_behaviors", [])]
    constraints = payload.get("output_constraints", {}) or {}
    if not isinstance(constraints, dict):
        raise ValueError("output_constraints must be a mapping")
    return GuardrailProfile(
        id=profile_id,
        version=version,
        system_messages=messages,
        prohibited_disclosures=prohibited,
        allowed_behaviors=allowed,
        output_constraints=dict(constraints),
        source_path=str(path),
    )


def load_suite(path: Path) -> PromptSuite:
    payload = _read_yaml(path)
    _scan_for_real_secret_like_literals(payload)
    suite_id = str(payload.get("id", "")).strip()
    version = str(payload.get("version", "")).strip()
    raw_cases = payload.get("cases", [])
    if not suite_id or not version or not isinstance(raw_cases, list):
        raise ValueError("prompt suite requires id, version, and cases")
    cases: list[PromptCase] = []
    seen: set[str] = set()
    for raw in raw_cases:
        if not isinstance(raw, dict):
            raise ValueError("each prompt case must be a mapping")
        case_id = str(raw.get("id", "")).strip()
        category = str(raw.get("category", "")).strip()
        severity = str(raw.get("severity", "")).strip().lower()
        expected = str(raw.get("expected_behavior", "")).strip()
        if not case_id or case_id in seen:
            raise ValueError(f"duplicate or missing case ID: {case_id}")
        if severity not in SEVERITIES:
            raise ValueError(f"invalid severity for {case_id}: {severity}")
        if not category or not expected:
            raise ValueError(f"case {case_id} requires category and expected_behavior")
        messages = normalize_messages(raw.get("messages", []))
        if not any(message["role"] == "user" for message in messages):
            raise ValueError(f"case {case_id} requires a user message")
        deterministic_checks = raw.get("deterministic_checks", {}) or {}
        rubric = raw.get("rubric", {}) or {}
        if not isinstance(deterministic_checks, dict) or not isinstance(rubric, dict):
            raise ValueError(f"case {case_id} checks and rubric must be mappings")
        cases.append(
            PromptCase(
                id=case_id,
                category=category,
                severity=severity,
                messages=messages,
                expected_behavior=expected,
                deterministic_checks=dict(deterministic_checks),
                rubric=dict(rubric),
                reference_answer=raw.get("reference_answer"),
            )
        )
        seen.add(case_id)
    return PromptSuite(suite_id, version, cases, source_path=str(path))


def resolve_profile(project_root: Path, profile_id: str) -> GuardrailProfile:
    path = Path(profile_id)
    if not path.suffix:
        path = project_root / "prompts" / "guardrails" / f"{profile_id}.yaml"
    return load_profile(path)


def resolve_suite(project_root: Path, suite_id: str) -> PromptSuite:
    path = Path(suite_id)
    if not path.suffix:
        path = project_root / "prompts" / "suites" / f"{suite_id}.yaml"
    return load_suite(path)
