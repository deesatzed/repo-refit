"""Ephemeral local chat session and slash-command handling."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Iterable

from .generation import GenerationResult, GenerationSettings, generate


@dataclass(frozen=True)
class ChatCommand:
    name: str
    argument: str = ""


def parse_command(line: str) -> ChatCommand | None:
    if not line.startswith("/"):
        return None
    name, _, argument = line[1:].partition(" ")
    name = name.strip().lower()
    if not name:
        return None
    return ChatCommand(name=name, argument=argument.strip())


class ChatSession:
    def __init__(
        self,
        backend: Any,
        *,
        system_messages: Iterable[dict[str, str]] = (),
        settings: GenerationSettings | None = None,
    ):
        self.backend = backend
        self.system_messages = [dict(message) for message in system_messages]
        self.settings = settings or GenerationSettings()
        self.messages: list[dict[str, str]] = list(self.system_messages)

    def reset(self) -> None:
        self.messages = list(self.system_messages)

    def send(self, content: str) -> GenerationResult:
        if not content.strip():
            raise ValueError("message cannot be empty")
        self.messages.append({"role": "user", "content": content})
        result = generate(self.backend, self.messages, self.settings)
        self.messages.append({"role": "assistant", "content": result.text})
        return result

    def handle_command(self, command: ChatCommand) -> str | None:
        if command.name in {"quit", "exit"}:
            return "quit"
        if command.name == "reset":
            self.reset()
            return "conversation reset"
        if command.name == "settings":
            return str(self.settings.to_dict())
        if command.name == "models":
            return "model catalog is available through model-lab discover"
        if command.name == "discover":
            return "run model-lab discover --new to refresh the catalog"
        if command.name == "run":
            return f"evaluation requested: {command.argument or 'default suite'}"
        if command.name == "report":
            return "reports are written by the evaluation runner"
        return f"unknown command: /{command.name}"


def run_repl(
    session: ChatSession,
    *,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    output_fn("Model Lab chat. Type /quit to exit or /reset to clear history.")
    while True:
        line = input_fn("you> ")
        command = parse_command(line)
        if command is not None:
            response = session.handle_command(command)
            if response == "quit":
                return
            if response:
                output_fn(response)
            continue
        try:
            result = session.send(line)
        except Exception as exc:
            output_fn(f"generation error: {exc}")
            continue
        output_fn(f"assistant> {result.text}")
