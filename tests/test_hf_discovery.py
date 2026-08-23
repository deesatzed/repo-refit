from __future__ import annotations

import json
from pathlib import Path

from model_lab.catalog import Catalog
from model_lab.config import Settings
from model_lab.hf_discovery import HuggingFaceDiscovery
from model_lab.schemas import ModelCandidate


class FakeApi:
    def __init__(self, payloads):
        self.payloads = payloads
        self.calls = []

    def list_models(self, **kwargs):
        self.calls.append(kwargs)
        return self.payloads


def test_model_candidate_extracts_metadata_and_flags():
    payload = json.loads(Path("tests/fixtures/hf_model_info.json").read_text())
    candidate = ModelCandidate.from_hf_info(payload)

    assert candidate.repo_id == "example/Orchid-7B-Instruct"
    assert candidate.revision == "abc123def456"
    assert candidate.parameter_count == 7_000_000_000
    assert "remote_code_possible" in candidate.risk_flags
    assert "config.json" in candidate.files


def test_discovery_filters_gated_and_persists_new_state(tmp_path: Path):
    good = json.loads(Path("tests/fixtures/hf_model_info.json").read_text())
    gated = dict(good, id="example/Gated", sha="gated-sha", gated=True)
    api = FakeApi([gated, good])
    settings = Settings.from_env(tmp_path)
    catalog = Catalog(":memory:")
    try:
        discovery = HuggingFaceDiscovery(settings, catalog, api=api)
        first = discovery.discover(limit=10, new_only=True)
        second = discovery.discover(limit=10, new_only=True)
    finally:
        catalog.close()

    assert [item.repo_id for item in first] == ["example/Orchid-7B-Instruct"]
    assert second == []
    assert api.calls[0]["pipeline_tag"] == "text-generation"
    assert api.calls[0]["sort"] == "createdAt"


def test_discovery_applies_since_and_license(tmp_path: Path):
    payload = json.loads(Path("tests/fixtures/hf_model_info.json").read_text())
    api = FakeApi([payload])
    catalog = Catalog(":memory:")
    try:
        results = HuggingFaceDiscovery(Settings.from_env(tmp_path), catalog, api=api).discover(
            since="2026-08-23T00:00:00+00:00", license_name="apache-2.0"
        )
    finally:
        catalog.close()
    assert len(results) == 1


def test_catalog_round_trips_candidates(tmp_path: Path):
    catalog = Catalog(tmp_path / "catalog.sqlite3")
    candidate = ModelCandidate(repo_id="org/model", revision="sha")
    try:
        catalog.upsert(candidate)
        assert catalog.has_revision("org/model", "sha") is True
        assert catalog.list_candidates()[0].repo_id == "org/model"
    finally:
        catalog.close()
