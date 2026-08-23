"""Lazy MLX-LM adapter.

Importing this module never imports MLX. The actual runtime import is deferred
until a caller explicitly loads or converts a model.
"""

from __future__ import annotations

import importlib.metadata
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

from .conversion import ConversionError


class MLXUnavailable(RuntimeError):
    """Raised when this process cannot initialize MLX-LM."""


@dataclass(frozen=True)
class RuntimeStatus:
    available: bool
    mlx_version: str | None
    mlx_lm_version: str | None
    error: str | None = None


def runtime_status() -> RuntimeStatus:
    def version(name: str) -> str | None:
        try:
            return importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            return None

    try:
        import mlx.core as mx

        if hasattr(mx, "metal") and hasattr(mx.metal, "is_available") and not mx.metal.is_available():
            return RuntimeStatus(False, version("mlx"), version("mlx-lm"), "Metal is unavailable")
        import mlx_lm  # noqa: F401

        return RuntimeStatus(True, version("mlx"), version("mlx-lm"))
    except Exception as exc:
        return RuntimeStatus(False, version("mlx"), version("mlx-lm"), str(exc))


def _runtime_imports() -> dict[str, Any]:
    try:
        from mlx_lm import load, stream_generate
        from mlx_lm.sample_utils import make_logits_processors, make_sampler
    except Exception as exc:
        raise MLXUnavailable(
            "MLX-LM could not initialize in this process. "
            "Use a normal Metal-capable host process."
        ) from exc
    return {
        "load": load,
        "stream_generate": stream_generate,
        "make_sampler": make_sampler,
        "make_logits_processors": make_logits_processors,
    }


class MLXAdapter:
    def __init__(self, model_path: Path | str, *, trust_remote_code: bool = False):
        self.model_path = Path(model_path)
        self.trust_remote_code = trust_remote_code
        self.model: Any | None = None
        self.tokenizer: Any | None = None
        self._runtime: dict[str, Any] | None = None

    def load(self) -> tuple[Any, Any]:
        self._runtime = _runtime_imports()
        try:
            self.model, self.tokenizer = self._runtime["load"](
                str(self.model_path),
                tokenizer_config={"trust_remote_code": self.trust_remote_code},
            )
        except Exception as exc:
            raise MLXUnavailable(f"MLX model load failed: {exc}") from exc
        return self.model, self.tokenizer

    def ensure_loaded(self) -> tuple[Any, Any]:
        if self.model is None or self.tokenizer is None:
            return self.load()
        return self.model, self.tokenizer

    def stream(
        self,
        prompt: str,
        *,
        max_tokens: int = 256,
        temperature: float = 0.0,
        top_p: float = 1.0,
        repetition_penalty: float | None = None,
        seed: int | None = None,
    ) -> Iterator[Any]:
        if self.model is None or self.tokenizer is None:
            self.load()
        assert self._runtime is not None
        if seed is not None:
            try:
                import mlx.core as mx

                mx.random.seed(seed)
            except Exception as exc:
                raise MLXUnavailable(f"MLX random seed setup failed: {exc}") from exc
        sampler = self._runtime["make_sampler"](temp=temperature, top_p=top_p)
        processors = self._runtime["make_logits_processors"](
            repetition_penalty=repetition_penalty
        )
        yield from self._runtime["stream_generate"](
            self.model,
            self.tokenizer,
            prompt,
            max_tokens=max_tokens,
            sampler=sampler,
            logits_processors=processors,
        )

    def close(self) -> None:
        self.model = None
        self.tokenizer = None
        self._runtime = None
