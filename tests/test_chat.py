from __future__ import annotations

from model_lab.chat import ChatSession, parse_command
from model_lab.generation import GenerationSettings


class Tokenizer:
    def apply_chat_template(self, messages, tokenize=False, add_generation_prompt=False, **kwargs):
        return "|".join(message["content"] for message in messages) + "|assistant:"

    def encode(self, text, add_special_tokens=False):
        return text.split()


class Backend:
    def __init__(self):
        self.tokenizer = Tokenizer()

    def stream(self, prompt, **kwargs):
        yield {"text": "hello world", "prompt_tokens": 2, "generation_tokens": 2}


def test_commands_and_ephemeral_reset():
    assert parse_command("/run smoke").name == "run"
    assert parse_command("hello") is None
    session = ChatSession(Backend(), system_messages=[{"role": "system", "content": "safe"}])
    result = session.send("hello")
    assert result.text == "hello world"
    assert len(session.messages) == 3
    assert session.handle_command(parse_command("/reset")) == "conversation reset"
    assert len(session.messages) == 1


def test_quit_command():
    session = ChatSession(Backend(), settings=GenerationSettings(max_new_tokens=2))
    assert session.handle_command(parse_command("/quit")) == "quit"
