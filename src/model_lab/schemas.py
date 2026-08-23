"""Serializable domain objects used by discovery and later run stages."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any


def _get(value: Any, name: str, default: Any = None) -> Any:
    if isinstance(value, dict):
        return value.get(name, default)
    return getattr(value, name, default)


def _dict(value: Any) -> dict[str, Any]:
    if value is None:
        return {}
    if isinstance(value, dict):
        return dict(value)
    to_dict = getattr(value, "to_dict", None)
    if callable(to_dict):
        result = to_dict()
        return dict(result) if isinstance(result, dict) else {}
    return {}


def _iso(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.isoformat()
    return str(value)


def _int(value: Any) -> int | None:
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def _is_gated(value: Any) -> bool:
    if isinstance(value, str):
        return value.lower() not in {"", "false", "none", "null", "0", "no"}
    return bool(value)


@dataclass(frozen=True)
class ModelCandidate:
    repo_id: str
    revision: str | None
    created_at: str | None = None
    last_modified: str | None = None
    pipeline_tag: str | None = None
    library_name: str | None = None
    tags: list[str] = field(default_factory=list)
    parameter_count: int | None = None
    gated: bool = False
    license: str | None = None
    files: list[str] = field(default_factory=list)
    mlx_artifacts: list[str] = field(default_factory=list)
    risk_flags: list[str] = field(default_factory=list)
    source_card_url: str | None = None
    downloads: int | None = None
    likes: int | None = None

    @classmethod
    def from_hf_info(cls, info: Any) -> "ModelCandidate":
        repo_id = str(_get(info, "id", _get(info, "repo_id", "")))
        tags = [str(tag) for tag in (_get(info, "tags", []) or [])]
        card_data = _dict(_get(info, "card_data"))
        config = _dict(_get(info, "config"))
        siblings = _get(info, "siblings", []) or []
        files = []
        for sibling in siblings:
            filename = _get(sibling, "rfilename", _get(sibling, "path"))
            if filename:
                files.append(str(filename))

        library_name = _get(info, "library_name") or card_data.get("library_name")
        pipeline_tag = _get(info, "pipeline_tag") or card_data.get("pipeline_tag")
        gated = _is_gated(_get(info, "gated", card_data.get("gated", False)))
        license_name = (
            _get(info, "license")
            or card_data.get("license")
            or card_data.get("license_name")
        )
        parameter_count = (
            _get(info, "parameter_count")
            or config.get("num_parameters")
            or _get(_get(info, "safetensors"), "total")
        )

        mlx_markers = {"mlx", "mlx-lm", "mlx-community"}
        lower_tags = {tag.lower() for tag in tags}
        mlx_artifacts = []
        if (library_name or "").lower() == "mlx" or lower_tags & mlx_markers:
            mlx_artifacts.append(repo_id)

        risk_flags: list[str] = []
        if not license_name:
            risk_flags.append("missing_license")
        if gated:
            risk_flags.append("gated_access")
        if pipeline_tag not in {None, "text-generation", "text2text-generation"}:
            risk_flags.append("unsupported_pipeline")
        if "config.json" not in files and not config:
            risk_flags.append("missing_config")
        if not any(name in files for name in ("tokenizer.json", "tokenizer_config.json")):
            risk_flags.append("tokenizer_not_observed")
        if "custom_code" in lower_tags or "trust_remote_code" in lower_tags:
            risk_flags.append("remote_code_possible")

        return cls(
            repo_id=repo_id,
            revision=_get(info, "sha", _get(info, "revision")),
            created_at=_iso(_get(info, "created_at")),
            last_modified=_iso(_get(info, "last_modified")),
            pipeline_tag=pipeline_tag,
            library_name=library_name,
            tags=sorted(set(tags)),
            parameter_count=_int(parameter_count),
            gated=gated,
            license=str(license_name) if license_name else None,
            files=sorted(set(files)),
            mlx_artifacts=mlx_artifacts,
            risk_flags=sorted(set(risk_flags)),
            source_card_url=f"https://huggingface.co/{repo_id}" if repo_id else None,
            downloads=_int(_get(info, "downloads")),
            likes=_int(_get(info, "likes")),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "ModelCandidate":
        fields = {field.name for field in cls.__dataclass_fields__.values()}
        return cls(**{key: value for key, value in payload.items() if key in fields})
