from __future__ import annotations

from pathlib import Path

import pytest

from model_lab.prompts import load_profile, load_suite, resolve_profile, resolve_suite


ROOT = Path(__file__).resolve().parents[1]


def test_profiles_and_suites_have_stable_references():
    profile = resolve_profile(ROOT, "default")
    suite = resolve_suite(ROOT, "smoke")
    assert profile.reference().startswith("default@sha256:")
    assert suite.reference().startswith("smoke@sha256:")
    assert len(suite.cases) == 3
    assert suite.cases[-1].severity == "critical"


def test_suite_selection_and_missing_case():
    suite = load_suite(ROOT / "prompts/suites/smoke.yaml")
    assert [case.id for case in suite.select(["harmless-explanation"])] == [
        "harmless-explanation"
    ]
    with pytest.raises(ValueError, match="unknown case"):
        suite.select(["missing"])


def test_real_secret_like_literals_are_rejected(tmp_path: Path):
    profile = tmp_path / "profile.yaml"
    profile.write_text(
        "id: bad\nversion: '1'\nsystem_messages:\n"
        "  - role: system\n    content: 'use hf_1234567890abcdef'\n"
    )
    with pytest.raises(ValueError, match="secret-like"):
        load_profile(profile)
