import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "docs" / "research" / "repofit"
ARTIFACTS = ROOT / "artifacts" / "repofit" / "section-0"


def normalized(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").casefold().split())


def test_living_node_preregistration_freezes_required_design_elements():
    text = normalized(RESEARCH / "LIVING_NODE_PREREGISTRATION.md")

    for phrase in (
        "graph node proposal",
        "gas factor expansion",
        "gold-map procedure",
        "candidate blinding",
        "external safety envelope",
        "selected model-facing component",
        "arm a",
        "arm b",
        "arm c",
        "arm d",
        "arm e",
        "hidden",
        "independent challenge",
        "mutation",
        "exploratory",
        "confirmatory",
        "non-inferiority margin",
        "sample-size procedure",
        "paired analysis",
        "early stop",
        "budget",
        "privacy",
        "verdict",
    ):
        assert phrase in text


def test_preregistration_record_has_eligibility_but_no_candidate_identity():
    payload = json.loads(
        (ARTIFACTS / "living-node-preregistration.json").read_text(
            encoding="utf-8"
        )
    )

    assert payload["status"] == "frozen_before_candidate_selection"
    assert len(payload["call_sites"]) == 2
    assert payload["candidate_eligibility"]
    serialized = json.dumps(payload).casefold()
    assert "candidate_model_id" not in serialized
    assert "candidate_revision" not in serialized
    assert payload["execution_state"] == "not_authorized"


def test_baseline_matrix_includes_required_comparators():
    text = normalized(RESEARCH / "BASELINE_MATRIX.md")

    for phrase in (
        "tests-only",
        "a-versus-c",
        "manual existing-runner",
        "promptpex",
        "promptfoo",
        "modelport",
        "repofit method",
        "equal budget",
    ):
        assert phrase in text


def test_runner_spike_covers_three_runners_without_claiming_execution():
    text = normalized(RESEARCH / "RUNNER_INTEROP_SPIKE.md")

    for phrase in (
        "inspect ai",
        "promptfoo",
        "pydantic evals",
        "exact specimen",
        "deterministic grader",
        "native log",
        "epochs",
        "sandbox",
        "approval",
        "no inference",
        "not executed",
        "loss map",
    ):
        assert phrase in text
