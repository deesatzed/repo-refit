"""Local model artifacts, manifests, and redaction helpers."""

from __future__ import annotations

import hashlib
import importlib.metadata
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .config import Settings
from .schemas import ModelCandidate


class ArtifactError(RuntimeError):
    """Raised when an artifact is unsafe or incomplete."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def safe_repo_component(repo_id: str) -> str:
    """Convert a Hub repo ID into a safe local path component."""

    if not repo_id or repo_id.startswith(("/", "\\")):
        raise ArtifactError("invalid model repository ID")
    pieces = repo_id.replace("\\", "/").split("/")
    if any(piece in {"", ".", ".."} for piece in pieces):
        raise ArtifactError("invalid model repository ID")
    if any(char in repo_id for char in ("\x00", "\n", "\r")):
        raise ArtifactError("invalid model repository ID")
    return "--".join(pieces)


def safe_revision(revision: str) -> str:
    if not revision or revision in {".", ".."} or "/" in revision or "\\" in revision:
        raise ArtifactError("invalid model revision")
    return revision.replace("\x00", "")[:128]


def _sha256(path: Path, max_bytes: int = 64 * 1024 * 1024) -> str | None:
    if path.stat().st_size > max_bytes:
        return None
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def file_manifest(root: Path) -> list[dict[str, Any]]:
    files: list[dict[str, Any]] = []
    if not root.exists():
        return files
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root).as_posix()
        if relative in {"manifest.json", ".DS_Store"}:
            continue
        entry: dict[str, Any] = {"path": relative, "size": path.stat().st_size}
        digest = _sha256(path)
        if digest:
            entry["sha256"] = digest
        files.append(entry)
    return files


def tool_versions() -> dict[str, str]:
    versions: dict[str, str] = {}
    for package in ("model-lab", "huggingface-hub", "mlx", "mlx-lm"):
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            continue
    return versions


class ArtifactStore:
    def __init__(self, settings: Settings):
        self.settings = settings
        settings.ensure_dirs()

    def directory(
        self,
        repo_id: str,
        revision: str,
        *,
        kind: str = "hub",
        profile: str | None = None,
    ) -> Path:
        if kind not in {"hub", "mlx", "run", "report"}:
            raise ArtifactError(f"unsupported artifact kind: {kind}")
        root = {
            "hub": self.settings.hub_cache,
            "mlx": self.settings.mlx_cache,
            "run": self.settings.run_root,
            "report": self.settings.report_root,
        }[kind]
        component = f"{safe_repo_component(repo_id)}--{safe_revision(revision)}"
        if profile:
            component += f"--{safe_repo_component(profile)}"
        return root / component

    def write_manifest(self, directory: Path, manifest: dict[str, Any]) -> Path:
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / "manifest.json"
        target.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        return target

    def make_manifest(
        self,
        directory: Path,
        *,
        candidate: ModelCandidate,
        kind: str,
        profile: str | None = None,
        status: str = "complete",
        extra: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        manifest: dict[str, Any] = {
            "schema_version": 1,
            "status": status,
            "kind": kind,
            "source": {
                "repo_id": candidate.repo_id,
                "revision": candidate.revision,
                "source_card_url": candidate.source_card_url,
            },
            "profile": profile,
            "created_at": _now(),
            "tool_versions": tool_versions(),
            "files": file_manifest(directory),
        }
        if extra:
            manifest.update(extra)
        return manifest

    def read_manifest(self, directory: Path) -> dict[str, Any]:
        target = directory / "manifest.json"
        if not target.is_file():
            raise ArtifactError(f"artifact manifest missing: {target}")
        try:
            payload = json.loads(target.read_text())
        except json.JSONDecodeError as exc:
            raise ArtifactError(f"invalid artifact manifest: {target}") from exc
        if not isinstance(payload, dict):
            raise ArtifactError("artifact manifest must be an object")
        return payload

    def verify_complete(self, directory: Path) -> dict[str, Any]:
        manifest = self.read_manifest(directory)
        if manifest.get("status") != "complete":
            raise ArtifactError(f"artifact is not complete: {directory}")
        missing = [
            entry["path"]
            for entry in manifest.get("files", [])
            if not (directory / entry["path"]).is_file()
        ]
        if missing:
            raise ArtifactError(f"artifact files missing: {', '.join(missing[:5])}")
        return manifest

    def download_snapshot(
        self,
        candidate: ModelCandidate,
        *,
        allow_patterns: list[str] | None = None,
        local_files_only: bool = False,
    ) -> Path:
        if not candidate.revision:
            raise ArtifactError("a revision is required for a pinned download")
        target = self.directory(candidate.repo_id, candidate.revision, kind="hub")
        from huggingface_hub import snapshot_download

        snapshot_download(
            repo_id=candidate.repo_id,
            revision=candidate.revision,
            cache_dir=str(self.settings.hub_cache),
            local_dir=str(target),
            allow_patterns=allow_patterns,
            local_files_only=local_files_only,
            token=self.settings.hf_token,
        )
        manifest = self.make_manifest(
            target,
            candidate=candidate,
            kind="hub",
            status="complete",
            extra={"download": {"local_files_only": local_files_only}},
        )
        self.write_manifest(target, manifest)
        return target


_REDACTIONS = (
    (re.compile(r"\bhf_[A-Za-z0-9]{10,}\b"), "[REDACTED_HF_TOKEN]"),
    (re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]+"), "Bearer [REDACTED]"),
    (re.compile(r"\bAKIA[0-9A-Z]{12,}\b"), "[REDACTED_AWS_KEY]"),
    (
        re.compile(r"(?i)\b(api[_-]?key|access[_-]?token|password)\s*[:=]\s*[^\s,;]+"),
        r"\1=[REDACTED]",
    ),
)


def redact_text(value: str) -> str:
    result = value
    for pattern, replacement in _REDACTIONS:
        result = pattern.sub(replacement, result)
    return result


def redact(value: Any) -> Any:
    if isinstance(value, str):
        return redact_text(value)
    if isinstance(value, dict):
        return {str(key): redact(item) for key, item in value.items()}
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, tuple):
        return [redact(item) for item in value]
    return value
