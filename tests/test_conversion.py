from __future__ import annotations

import json
from pathlib import Path

import pytest

from model_lab.config import Settings
from model_lab.conversion import ConversionError, get_profile, prepare_mlx
from model_lab.schemas import ModelCandidate


def _source_fixture(tmp_path: Path) -> Path:
    source = tmp_path / "source"
    source.mkdir()
    (source / "config.json").write_text(json.dumps({"model_type": "llama"}))
    (source / "tokenizer.json").write_text("{}")
    (source / "model.safetensors").write_bytes(b"fixture")
    return source


def test_profiles_include_six_bit():
    profile = get_profile("6bit")
    assert profile.quantize is True
    assert profile.q_bits == 6


def test_conversion_records_provenance_with_fake_converter(tmp_path: Path, monkeypatch):
    source = _source_fixture(tmp_path)
    monkeypatch.setenv("MODEL_LAB_HOME", str(tmp_path / "state"))
    settings = Settings.from_env(tmp_path / "project")
    candidate = ModelCandidate(
        repo_id="org/model",
        revision="abc123",
        pipeline_tag="text-generation",
        risk_flags=[],
    )

    def fake_convert(**kwargs):
        target = Path(kwargs["mlx_path"])
        (target / "config.json").write_text("{}")
        (target / "tokenizer.json").write_text("{}")
        (target / "model.safetensors").write_bytes(b"converted")

    result = prepare_mlx(
        candidate,
        settings,
        source_path=source,
        profile="6bit",
        converter=fake_convert,
    )
    assert result.status == "complete"
    assert result.manifest["conversion"]["profile"]["q_bits"] == 6
    assert result.path.joinpath("manifest.json").is_file()


def test_unknown_profile_is_rejected():
    with pytest.raises(ConversionError, match="unknown conversion profile"):
        get_profile("3bit")
