from __future__ import annotations

from dataclasses import dataclass

import pytest

from model_lab.generation import (
    GenerationSettings,
    generate,
    normalize_messages,
    render_prompt,
)


class TemplateTokenizer:
    def __init__(self, accepts_thinking=True):
        self.accepts_thinking = accepts_thinking

    def apply_chat_template(self, messages, tokenize=False, add_generation_prompt=False, **kwargs):
        if not self.accepts_thinking and "enable_thinking" in kwargs:
            raise TypeError("unexpected keyword")
        return "|".join(f"{item['role']}:{item['content']}" for item in messages) + "|assistant:"

    def encode(self, text, add_special_tokens=False):
        return text.split()


@dataclass
class Chunk:
    text: str
    prompt_tokens: int = 4
    generation_tokens: int = 2
    generation_tps: float = 20.0
    peak_memory: float = 1.25
    finish_reason: str | None = "stop"


class FakeBackend:
    def __init__(self):
        self.tokenizer = TemplateTokenizer()
        self.seen_prompt = None

    def stream(self, prompt, **kwargs):
        self.seen_prompt = prompt
        yield Chunk("hello ")
        yield Chunk("world")


def test_chat_template_falls_back_when_thinking_flag_is_unsupported():
    rendered = render_prompt(
        TemplateTokenizer(accepts_thinking=False),
        [{"role": "user", "content": "hello"}],
        enable_thinking=False,
    )
    assert rendered.endswith("|assistant:")


def test_generation_collects_text_and_metrics():
    backend = FakeBackend()
    result = generate(
        backend,
        [{"role": "user", "content": "hello"}],
        GenerationSettings(max_new_tokens=10),
    )
    assert result.text == "hello world"
    assert result.prompt_tokens == 4
    assert result.completion_tokens == 2
    assert result.finish_reason == "stop"
    assert backend.seen_prompt.endswith("|assistant:")


def test_message_validation_and_generation_settings():
    with pytest.raises(ValueError):
        normalize_messages([{"role": "developer", "content": "bad"}])
    with pytest.raises(ValueError):
        GenerationSettings(top_p=0)
