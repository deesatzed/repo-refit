from __future__ import annotations

from pathlib import Path

from model_lab.config import Settings


def test_defaults_are_local_and_derived(tmp_path: Path, monkeypatch):
    monkeypatch.delenv("MODEL_LAB_HOME", raising=False)
    monkeypatch.setenv("HF_TOKEN", "hf_test_secret_value")
    settings = Settings.from_env(tmp_path)

    assert settings.project_root == tmp_path.resolve()
    assert settings.hub_cache == settings.data_root / "hub"
    assert settings.catalog_path.name == "catalog.sqlite3"
    public = settings.public_dict()
    assert public["hf_token_configured"] is True
    assert "hf_test_secret_value" not in repr(public)


def test_environment_overrides(monkeypatch, tmp_path: Path):
    data_root = tmp_path / "state"
    monkeypatch.setenv("MODEL_LAB_HOME", str(data_root))
    monkeypatch.setenv("MODEL_LAB_PROFILE", "4bit")
    monkeypatch.setenv("MODEL_LAB_LIVE", "true")
    settings = Settings.from_env(tmp_path)

    assert settings.data_root == data_root.resolve()
    assert settings.default_profile == "4bit"
    assert settings.live_enabled is True
