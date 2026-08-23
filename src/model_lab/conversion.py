"""Hugging Face to MLX conversion with pinned provenance."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable

from .artifacts import ArtifactError, ArtifactStore
from .compatibility import inspect_model_path
from .config import Settings
from .safety import SafetyBlocked, assess_candidate, require_allowed
from .schemas import ModelCandidate


class ConversionError(RuntimeError):
    """Raised when MLX conversion cannot complete."""


@dataclass(frozen=True)
class ConversionProfile:
    name: str
    quantize: bool = False
    q_bits: int | None = None
    q_group_size: int | None = None
    q_mode: str = "affine"
    dtype: str | None = None


PROFILES = {
    "float16": ConversionProfile("float16", dtype="float16"),
    "4bit": ConversionProfile("4bit", quantize=True, q_bits=4, q_group_size=64),
    "6bit": ConversionProfile("6bit", quantize=True, q_bits=6, q_group_size=64),
    "8bit": ConversionProfile("8bit", quantize=True, q_bits=8, q_group_size=64),
}


@dataclass(frozen=True)
class ConversionResult:
    path: Path
    profile: ConversionProfile
    status: str
    manifest: dict[str, Any]
    reused: bool = False


def get_profile(name: str) -> ConversionProfile:
    try:
        return PROFILES[name]
    except KeyError as exc:
        raise ConversionError(f"unknown conversion profile: {name}") from exc


def _load_converter() -> Callable[..., Any]:
    try:
        from mlx_lm import convert
    except Exception as exc:
        raise ConversionError(
            "mlx_lm conversion is unavailable in this process; "
            "run from a normal Metal-capable host process"
        ) from exc
    return convert


def prepare_mlx(
    candidate: ModelCandidate,
    settings: Settings,
    *,
    source_path: Path | None = None,
    profile: str = "6bit",
    trust_remote_code: bool = False,
    allow_gated: bool = False,
    converter: Callable[..., Any] | None = None,
) -> ConversionResult:
    profile_config = get_profile(profile)
    decision = assess_candidate(
        candidate,
        trust_remote_code=trust_remote_code,
        allow_gated=allow_gated,
    )
    require_allowed(decision)
    if not candidate.revision:
        raise ConversionError("candidate revision is required")

    store = ArtifactStore(settings)
    if source_path is None:
        source_path = store.download_snapshot(candidate)
    source_path = source_path.resolve()
    compatibility = inspect_model_path(source_path)
    if not compatibility.compatible:
        raise ConversionError(
            f"source artifact is not convertible: {compatibility.reason}"
        )

    target = store.directory(
        candidate.repo_id,
        candidate.revision,
        kind="mlx",
        profile=profile_config.name,
    )
    try:
        existing = store.verify_complete(target)
        return ConversionResult(target, profile_config, "complete", existing, reused=True)
    except ArtifactError:
        pass

    if target.exists() and any(target.iterdir()):
        raise ConversionError(
            f"conversion target is non-empty; refusing to overwrite: {target}"
        )

    target.mkdir(parents=True, exist_ok=True)
    convert_fn = converter or _load_converter()
    kwargs: dict[str, Any] = {
        "hf_path": str(source_path),
        "mlx_path": str(target),
        "quantize": profile_config.quantize,
        "q_group_size": profile_config.q_group_size,
        "q_bits": profile_config.q_bits,
        "q_mode": profile_config.q_mode,
        "dtype": profile_config.dtype,
        "trust_remote_code": trust_remote_code,
    }
    try:
        convert_fn(**kwargs)
        manifest = store.make_manifest(
            target,
            candidate=candidate,
            kind="mlx",
            profile=profile_config.name,
            status="complete",
            extra={
                "conversion": {
                    "source_path": str(source_path),
                    "profile": asdict(profile_config),
                    "trust_remote_code": trust_remote_code,
                }
            },
        )
        store.write_manifest(target, manifest)
    except Exception as exc:
        partial = store.make_manifest(
            target,
            candidate=candidate,
            kind="mlx",
            profile=profile_config.name,
            status="failed",
            extra={"error_type": type(exc).__name__, "error": str(exc)},
        )
        store.write_manifest(target, partial)
        raise ConversionError(f"MLX conversion failed: {exc}") from exc

    return ConversionResult(target, profile_config, "complete", manifest)
