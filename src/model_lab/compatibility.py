"""Model and artifact compatibility checks that do not load model weights."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .schemas import ModelCandidate


SUPPORTED_PIPELINES = {"text-generation", "text2text-generation", None}
WEIGHT_SUFFIXES = {".safetensors", ".npz", ".gguf", ".bin"}


@dataclass(frozen=True)
class CompatibilityReport:
    compatible: bool
    reason: str
    has_config: bool
    has_tokenizer: bool
    has_weights: bool
    architecture: str | None = None
    remote_code_required: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def inspect_model_path(path: Path) -> CompatibilityReport:
    config_path = path / "config.json"
    has_config = config_path.is_file()
    config: dict[str, Any] = {}
    if has_config:
        try:
            loaded = json.loads(config_path.read_text())
            config = loaded if isinstance(loaded, dict) else {}
        except json.JSONDecodeError:
            return CompatibilityReport(False, "invalid config.json", True, False, False)

    has_tokenizer = any(
        (path / filename).is_file()
        for filename in ("tokenizer.json", "tokenizer_config.json", "tokenizer.model")
    )
    has_weights = any(
        item.is_file() and item.suffix.lower() in WEIGHT_SUFFIXES
        for item in path.glob("*")
    )
    architecture = None
    architectures = config.get("architectures")
    if isinstance(architectures, list) and architectures:
        architecture = str(architectures[0])
    elif config.get("model_type"):
        architecture = str(config["model_type"])

    if not has_config:
        reason = "config.json missing"
    elif not has_tokenizer:
        reason = "tokenizer metadata missing"
    elif not has_weights:
        reason = "model weights missing"
    else:
        reason = "compatible metadata and weights observed"
    return CompatibilityReport(
        compatible=has_config and has_tokenizer and has_weights,
        reason=reason,
        has_config=has_config,
        has_tokenizer=has_tokenizer,
        has_weights=has_weights,
        architecture=architecture,
        remote_code_required=False,
    )


def inspect_candidate(candidate: ModelCandidate) -> CompatibilityReport:
    unsupported = candidate.pipeline_tag not in SUPPORTED_PIPELINES
    remote_code = "remote_code_possible" in candidate.risk_flags
    if unsupported:
        return CompatibilityReport(
            compatible=False,
            reason=f"unsupported pipeline: {candidate.pipeline_tag}",
            has_config="missing_config" not in candidate.risk_flags,
            has_tokenizer="tokenizer_not_observed" not in candidate.risk_flags,
            has_weights=any(
                filename.endswith((".safetensors", ".npz", ".bin", ".gguf"))
                for filename in candidate.files
            ),
            remote_code_required=remote_code,
        )
    has_config = "missing_config" not in candidate.risk_flags
    has_tokenizer = "tokenizer_not_observed" not in candidate.risk_flags
    has_weights = any(
        filename.endswith((".safetensors", ".npz", ".bin", ".gguf"))
        for filename in candidate.files
    )
    compatible = has_config and has_tokenizer and has_weights
    return CompatibilityReport(
        compatible=compatible,
        reason="metadata is sufficient for preparation" if compatible else "required files not observed",
        has_config=has_config,
        has_tokenizer=has_tokenizer,
        has_weights=has_weights,
        remote_code_required=remote_code,
    )
