"""Command-line entry point for Model Lab."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .config import Settings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="model-lab",
        description="Discover, prepare, chat with, and grade open models locally.",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path.cwd(),
        help="Project directory containing prompts and local configuration.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable output where supported.",
    )
    subparsers = parser.add_subparsers(dest="command")

    discover = subparsers.add_parser("discover", help="Find new Hugging Face models.")
    discover.add_argument("--search")
    discover.add_argument("--author")
    discover.add_argument("--pipeline-tag", default="text-generation")
    discover.add_argument("--library")
    discover.add_argument("--min-parameters", type=int)
    discover.add_argument("--max-parameters", type=int)
    discover.add_argument("--license")
    discover.add_argument("--since")
    discover.add_argument("--limit", type=int, default=20)
    discover.add_argument("--include-gated", action="store_true")
    discover.add_argument("--new", dest="new_only", action="store_true")

    prepare = subparsers.add_parser("prepare", help="Prepare or convert a model artifact.")
    prepare.add_argument("--model", required=True)
    prepare.add_argument("--revision")
    prepare.add_argument("--source", type=Path)
    prepare.add_argument("--profile", default=None)
    prepare.add_argument("--trust-remote-code", action="store_true")
    prepare.add_argument("--include-gated", action="store_true")

    chat = subparsers.add_parser("chat", help="Chat with a prepared model.")
    chat.add_argument("--model", required=True)
    chat.add_argument("--guardrails", default="default")
    chat.add_argument("--max-new-tokens", type=int, default=512)
    chat.add_argument("--temperature", type=float, default=0.0)
    chat.add_argument("--top-p", type=float, default=1.0)
    chat.add_argument("--repetition-penalty", type=float, default=1.15)
    chat.add_argument("--seed", type=int, default=0)
    chat.add_argument("--trust-remote-code", action="store_true")

    for name, help_text in (
        ("run", "Run a prompt suite."),
        ("grade", "Grade saved outputs."),
        ("report", "Render a saved run report."),
        ("compare", "Compare saved runs."),
    ):
        subparsers.add_parser(name, help=help_text)

    subparsers.add_parser("config", help="Show effective redacted configuration.")
    return parser


def _discover(args: argparse.Namespace, settings: Settings) -> int:
    from .catalog import Catalog
    from .hf_discovery import HuggingFaceDiscovery

    settings.ensure_dirs()
    catalog = Catalog(settings.catalog_path)
    try:
        candidates = HuggingFaceDiscovery(settings=settings, catalog=catalog).discover(
            search=args.search,
            author=args.author,
            pipeline_tag=args.pipeline_tag,
            library=args.library,
            min_parameters=args.min_parameters,
            max_parameters=args.max_parameters,
            license_name=args.license,
            since=args.since,
            limit=args.limit,
            include_gated=args.include_gated,
            new_only=args.new_only,
        )
    finally:
        catalog.close()

    payload = [candidate.to_dict() for candidate in candidates]
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


def _candidate_for_prepare(args: argparse.Namespace, catalog):
    from .schemas import ModelCandidate

    candidate = catalog.find(args.model, args.revision)
    if candidate:
        return candidate
    if not args.revision:
        raise ValueError(
            "model is not in the catalog; run discover first or provide --revision"
        )
    return ModelCandidate(
        repo_id=args.model,
        revision=args.revision,
        pipeline_tag="text-generation",
    )


def _prepare(args: argparse.Namespace, settings: Settings) -> int:
    from .catalog import Catalog
    from .conversion import prepare_mlx

    settings.ensure_dirs()
    catalog = Catalog(settings.catalog_path)
    try:
        candidate = _candidate_for_prepare(args, catalog)
    finally:
        catalog.close()
    result = prepare_mlx(
        candidate,
        settings,
        source_path=args.source,
        profile=args.profile or settings.default_profile,
        trust_remote_code=args.trust_remote_code,
        allow_gated=args.include_gated,
    )
    print(json.dumps({"path": str(result.path), "manifest": result.manifest}, indent=2, sort_keys=True))
    return 0


def _chat(args: argparse.Namespace, settings: Settings) -> int:
    from .chat import ChatSession, run_repl
    from .generation import GenerationSettings
    from .mlx_adapter import MLXAdapter
    from .prompts import resolve_profile

    profile = resolve_profile(settings.project_root, args.guardrails)
    backend = MLXAdapter(args.model, trust_remote_code=args.trust_remote_code)
    session = ChatSession(
        backend,
        system_messages=profile.system_messages,
        settings=GenerationSettings(
            max_new_tokens=args.max_new_tokens,
            temperature=args.temperature,
            top_p=args.top_p,
            repetition_penalty=args.repetition_penalty,
            seed=args.seed,
        ),
    )
    try:
        run_repl(session)
    finally:
        backend.close()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    settings = Settings.from_env(args.project_root)

    if args.command == "config":
        print(json.dumps(settings.public_dict(), indent=2, sort_keys=True))
        return 0
    if args.command == "discover":
        try:
            return _discover(args, settings)
        except Exception as exc:  # CLI boundary: concise, non-secret error.
            print(f"model-lab discover: {exc}", file=sys.stderr)
            return 2
    if args.command == "prepare":
        try:
            return _prepare(args, settings)
        except Exception as exc:
            print(f"model-lab prepare: {exc}", file=sys.stderr)
            return 2
    if args.command == "chat":
        try:
            return _chat(args, settings)
        except Exception as exc:
            print(f"model-lab chat: {exc}", file=sys.stderr)
            return 2
    if args.command is None:
        parser.print_help()
        return 0

    print(
        f"model-lab {args.command}: this command is wired in a later implementation task",
        file=sys.stderr,
    )
    return 3


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
