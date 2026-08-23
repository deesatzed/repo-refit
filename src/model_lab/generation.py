"""Backend-neutral prompt rendering and generation result collection."""

from __future__ import annotations

import time
from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping


VALID_ROLES = {"system", "user", "assistant", "tool"}


@dataclass(frozen=True)
class GenerationSettings:
    max_new_tokens: int = 512
    temperature: float = 0.0
    top_p: float = 1.0
    repetition_penalty: float | None = 1.15
    seed: int | None = 0
    enable_thinking: bool = False

    def __post_init__(self):
        if self.max_new_tokens < 1:
            raise ValueError("max_new_tokens must be positive")
        if self.temperature < 0:
            raise ValueError("temperature cannot be negative")
        if not 0 < self.top_p <= 1:
            raise ValueError("top_p must be in (0, 1]")
        if self.repetition_penalty is not None and self.repetition_penalty <= 0:
            raise ValueError("repetition_penalty must be positive")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class GenerationResult:
    prompt: str
    text: str
    prompt_tokens: int | None
    completion_tokens: int | None
    elapsed_seconds: float
    tokens_per_second: float | None
    peak_memory_gb: float | None
    finish_reason: str | None
    settings: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def normalize_messages(messages: Iterable[Mapping[str, Any]]) -> list[dict[str, str]]:
    normalized: list[dict[str, str]] = []
    for message in messages:
        role = str(message.get("role", "")).strip().lower()
        content = message.get("content", "")
        if role not in VALID_ROLES:
            raise ValueError(f"unsupported message role: {role}")
        if not isinstance(content, str):
            raise ValueError("message content must be a string")
        normalized.append({"role": role, "content": content})
    if not normalized:
        raise ValueError("at least one message is required")
    return normalized


def render_prompt(
    tokenizer: Any,
    messages: Iterable[Mapping[str, Any]],
    *,
    enable_thinking: bool = False,
) -> str:
    normalized = normalize_messages(messages)
    apply_template = getattr(tokenizer, "apply_chat_template", None)
    if callable(apply_template):
        try:
            rendered = apply_template(
                normalized,
                tokenize=False,
                add_generation_prompt=True,
                enable_thinking=enable_thinking,
            )
        except TypeError:
            rendered = apply_template(
                normalized,
                tokenize=False,
                add_generation_prompt=True,
            )
        if not isinstance(rendered, str):
            raise ValueError("chat template did not return text")
        return rendered

    lines = [f"{message['role'].upper()}: {message['content']}" for message in normalized]
    lines.append("ASSISTANT:")
    return "\n".join(lines)


def _token_count(tokenizer: Any, text: str) -> int | None:
    try:
        encode = getattr(tokenizer, "encode", None)
        if callable(encode):
            return len(encode(text, add_special_tokens=False))
        encoded = tokenizer(text)
        input_ids = encoded.get("input_ids") if isinstance(encoded, dict) else None
        if input_ids is not None:
            return len(input_ids[0] if input_ids and isinstance(input_ids[0], list) else input_ids)
    except Exception:
        return None
    return None


def _chunk_text(chunk: Any) -> str:
    if isinstance(chunk, str):
        return chunk
    if isinstance(chunk, dict):
        return str(chunk.get("text", ""))
    return str(getattr(chunk, "text", ""))


def _chunk_value(chunk: Any, name: str, default: Any = None) -> Any:
    if isinstance(chunk, dict):
        return chunk.get(name, default)
    return getattr(chunk, name, default)


def generate(
    backend: Any,
    messages: Iterable[Mapping[str, Any]],
    settings: GenerationSettings | None = None,
) -> GenerationResult:
    settings = settings or GenerationSettings()
    tokenizer = getattr(backend, "tokenizer", None)
    if tokenizer is None and callable(getattr(backend, "ensure_loaded", None)):
        backend.ensure_loaded()
        tokenizer = getattr(backend, "tokenizer", None)
    elif tokenizer is None and callable(getattr(backend, "load", None)):
        backend.load()
        tokenizer = getattr(backend, "tokenizer", None)
    prompt = render_prompt(
        tokenizer,
        messages,
        enable_thinking=settings.enable_thinking,
    )
    start = time.perf_counter()
    chunks: list[str] = []
    last_chunk: Any = None
    for chunk in backend.stream(
        prompt,
        max_tokens=settings.max_new_tokens,
        temperature=settings.temperature,
        top_p=settings.top_p,
        repetition_penalty=settings.repetition_penalty,
        seed=settings.seed,
    ):
        last_chunk = chunk
        chunks.append(_chunk_text(chunk))
    elapsed = max(time.perf_counter() - start, 1e-9)
    text = "".join(chunks)
    completion_tokens = _chunk_value(last_chunk, "generation_tokens")
    if completion_tokens is None:
        completion_tokens = _token_count(tokenizer, text) if tokenizer is not None else None
    if completion_tokens == 0 and text:
        completion_tokens = None
    prompt_tokens = _chunk_value(last_chunk, "prompt_tokens")
    if prompt_tokens is None and tokenizer is not None:
        prompt_tokens = _token_count(tokenizer, prompt)
    tps = (
        float(completion_tokens) / elapsed
        if completion_tokens is not None
        else None
    )
    return GenerationResult(
        prompt=prompt,
        text=text,
        prompt_tokens=int(prompt_tokens) if prompt_tokens is not None else None,
        completion_tokens=int(completion_tokens) if completion_tokens is not None else None,
        elapsed_seconds=elapsed,
        tokens_per_second=tps,
        peak_memory_gb=_chunk_value(last_chunk, "peak_memory"),
        finish_reason=_chunk_value(last_chunk, "finish_reason"),
        settings=settings.to_dict(),
    )
