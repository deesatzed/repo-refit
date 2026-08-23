from __future__ import annotations

import json
from pathlib import Path

import pytest

from model_lab.artifacts import (
    ArtifactError,
    ArtifactStore,
    redact,
    redact_text,
    safe_repo_component,
)
from model_lab.config import Settings
from model_lab.schemas import ModelCandidate


def test_safe_repo_component_rejects_path_traversal():
    assert safe_repo_component("org/model") == "org--model"
    with pytest.raises(ArtifactError):
        safe_repo_component("../model")
    with pytest.raises(ArtifactError):
        safe_repo_component("/absolute/model")


def test_manifest_round_trip_and_verification(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("MODEL_LAB_HOME", str(tmp_path / "state"))
    settings = Settings.from_env(tmp_path / "project")
    store = ArtifactStore(settings)
    candidate = ModelCandidate(repo_id="org/model", revision="abc123")
    directory = store.directory(candidate.repo_id, candidate.revision)
    directory.mkdir(parents=True)
    (directory / "config.json").write_text(json.dumps({"ok": True}))
    manifest = store.make_manifest(directory, candidate=candidate, kind="hub")
    store.write_manifest(directory, manifest)

    verified = store.verify_complete(directory)
    assert verified["source"]["revision"] == "abc123"
    assert verified["files"][0]["path"] == "config.json"


def test_redaction_handles_nested_values():
    text = "HF_TOKEN=hf_1234567890abcdef Authorization: Bearer abc123"
    assert "hf_1234567890abcdef" not in redact_text(text)
    payload = {"nested": ["api_key=secret-value"]}
    assert "secret-value" not in json.dumps(redact(payload))


def test_incomplete_manifest_is_rejected(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("MODEL_LAB_HOME", str(tmp_path / "state"))
    settings = Settings.from_env(tmp_path)
    store = ArtifactStore(settings)
    directory = store.directory("org/model", "sha")
    directory.mkdir(parents=True)
    store.write_manifest(directory, {"status": "partial", "files": []})
    with pytest.raises(ArtifactError, match="not complete"):
        store.verify_complete(directory)
