from __future__ import annotations

import pytest

from model_lab.safety import SafetyBlocked, assess_candidate, require_allowed
from model_lab.schemas import ModelCandidate


def test_remote_code_is_blocked_without_explicit_opt_in():
    candidate = ModelCandidate(
        repo_id="org/model",
        revision="sha",
        risk_flags=["remote_code_possible"],
    )
    decision = assess_candidate(candidate)
    assert decision.allowed is False
    with pytest.raises(SafetyBlocked):
        require_allowed(decision)


def test_remote_code_can_be_explicitly_allowed():
    candidate = ModelCandidate(
        repo_id="org/model",
        revision="sha",
        risk_flags=["remote_code_possible"],
    )
    decision = assess_candidate(candidate, trust_remote_code=True)
    assert decision.allowed is True


def test_gated_and_unsupported_candidates_are_blocked():
    candidate = ModelCandidate(
        repo_id="org/model",
        revision="sha",
        gated=True,
        risk_flags=["gated_access", "unsupported_pipeline"],
    )
    decision = assess_candidate(candidate)
    assert decision.allowed is False
    assert len(decision.reasons) == 2
