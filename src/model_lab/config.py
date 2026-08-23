"""Configuration for the local model lab.

This module deliberately contains no MLX imports so the CLI and tests can run
in a headless or sandboxed process.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    """Runtime settings with safe defaults for a single local user."""

    project_root: Path
    data_root: Path
    hf_endpoint: str = "https://huggingface.co"
    hf_token: str | None = None
    default_profile: str = "6bit"
    request_timeout: float = 30.0
    worker_timeout: float = 900.0
    live_enabled: bool = False

    @property
    def hub_cache(self) -> Path:
        return self.data_root / "hub"

    @property
    def mlx_cache(self) -> Path:
        return self.data_root / "mlx"

    @property
    def run_root(self) -> Path:
        return self.data_root / "runs"

    @property
    def report_root(self) -> Path:
        return self.data_root / "reports"

    @property
    def catalog_path(self) -> Path:
        return self.data_root / "catalog.sqlite3"

    @classmethod
    def from_env(cls, project_root: Path | None = None) -> "Settings":
        root = (project_root or Path.cwd()).expanduser().resolve()
        configured_root = os.environ.get("MODEL_LAB_HOME")
        data_root = (
            Path(configured_root).expanduser().resolve()
            if configured_root
            else Path.home() / "Library" / "Application Support" / "ModelLab"
        )
        return cls(
            project_root=root,
            data_root=data_root,
            hf_endpoint=os.environ.get("HF_ENDPOINT", "https://huggingface.co"),
            hf_token=os.environ.get("HF_TOKEN"),
            default_profile=os.environ.get("MODEL_LAB_PROFILE", "6bit"),
            request_timeout=float(os.environ.get("MODEL_LAB_REQUEST_TIMEOUT", "30")),
            worker_timeout=float(os.environ.get("MODEL_LAB_WORKER_TIMEOUT", "900")),
            live_enabled=_env_bool("MODEL_LAB_LIVE", False),
        )

    def ensure_dirs(self) -> None:
        for path in (
            self.data_root,
            self.hub_cache,
            self.mlx_cache,
            self.run_root,
            self.report_root,
        ):
            path.mkdir(parents=True, exist_ok=True)

    def public_dict(self) -> dict[str, object]:
        """Return display-safe settings; never expose the HF token."""

        return {
            "project_root": str(self.project_root),
            "data_root": str(self.data_root),
            "hub_cache": str(self.hub_cache),
            "mlx_cache": str(self.mlx_cache),
            "run_root": str(self.run_root),
            "report_root": str(self.report_root),
            "catalog_path": str(self.catalog_path),
            "hf_endpoint": self.hf_endpoint,
            "hf_token_configured": bool(self.hf_token),
            "default_profile": self.default_profile,
            "request_timeout": self.request_timeout,
            "worker_timeout": self.worker_timeout,
            "live_enabled": self.live_enabled,
        }
