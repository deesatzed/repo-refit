import json
import hashlib
import re
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "docs" / "research" / "repofit"
ARTIFACTS = ROOT / "artifacts" / "repofit" / "section-0"
ALLOWED_VERDICTS = {
    "PROCEED_TO_GOAL_1",
    "REDIRECT_METHOD_ONLY",
    "STOP_REPOFIT",
    "BLOCKED",
}


def normalized(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").casefold().split())


def test_data_policy_names_required_classes_and_controls():
    policy = normalized(RESEARCH / "DATA_POLICY.md")

    for phrase in (
        "public",
        "synthetic",
        "private",
        "sensitive",
        "restricted",
        "prohibited",
        "derived",
        "deny-by-default export",
        "retention",
        "access",
        "deletion",
        "secret",
        "phi",
        "genomic",
    ):
        assert phrase in policy


def test_role_registry_names_every_required_role_and_conflict_rule():
    registry = normalized(RESEARCH / "ROLE_REGISTRY.md")

    for phrase in (
        "repository owner",
        "second reviewer",
        "adjudicator",
        "proposal operator",
        "independent challenge author",
        "runner operator",
        "deterministic grader",
        "subjective reviewer",
        "disposition authority",
        "conflict",
        "unassigned",
    ):
        assert phrase in registry


def test_role_registry_json_does_not_invent_assignees():
    payload = json.loads(
        (ARTIFACTS / "role-registry.json").read_text(encoding="utf-8")
    )

    assert payload["status"] == "pre_registration"
    assert len(payload["roles"]) == 9
    assert all(role["assignee"] == "unassigned" for role in payload["roles"])
    assert payload["unresolved_conflicts"]


def test_section_zero_public_records_do_not_embed_absolute_volume_paths():
    for path in ARTIFACTS.glob("*.json*"):
        text = path.read_text(encoding="utf-8")
        assert "/Volumes/" not in text, path


def test_portfolio_census_schema_rejects_absolute_and_traversal_paths():
    schema = json.loads(
        (ARTIFACTS / "portfolio-census.schema.json").read_text(encoding="utf-8")
    )

    assert schema["properties"]["workspace_root"] == {"const": "."}
    relative_path = schema["$defs"]["repository"]["properties"]["relative_path"]
    assert relative_path["maxLength"] <= 512
    assert ".." not in relative_path["pattern"]
    assert re.fullmatch(relative_path["pattern"], ".")
    assert re.fullmatch(relative_path["pattern"], "Living_Node_Swarm")
    assert not re.fullmatch(relative_path["pattern"], "../../private")
    assert not re.fullmatch(relative_path["pattern"], "/absolute/private")


def test_needs_schema_bounds_public_narrative_fields():
    schema = json.loads(
        (ARTIFACTS / "needs-evidence.schema.json").read_text(encoding="utf-8")
    )

    for field in (
        "source_reference",
        "incident_summary",
        "decision_or_cost_consequence",
        "current_workaround",
        "data_boundary",
    ):
        assert schema["properties"][field]["maxLength"] <= 4096


def test_public_record_timestamps_are_parseable_and_timezone_bound():
    census = json.loads(
        (ARTIFACTS / "portfolio-census.json").read_text(encoding="utf-8")
    )
    sampled_at = datetime.fromisoformat(census["sampled_at"])
    assert sampled_at.tzinfo is not None

    for line in (ARTIFACTS / "needs-evidence.jsonl").read_text(
        encoding="utf-8"
    ).splitlines():
        observed_at = datetime.fromisoformat(json.loads(line)["observed_at"])
        assert observed_at.tzinfo is not None


def test_terminal_verdict_contains_exactly_one_allowed_decision():
    verdict = (ARTIFACTS / "VERDICT.md").read_text(encoding="utf-8")
    found = [token for token in ALLOWED_VERDICTS if verdict.count(token)]

    assert found == ["BLOCKED"]
    assert verdict.count("BLOCKED") == 1
    assert "independent" in verdict.casefold()
    assert "unassigned" in verdict.casefold()


def test_changed_file_manifest_covers_section_zero_and_matches_content():
    manifest_path = ARTIFACTS / "changed-files.txt"
    entries = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        digest, relative_path = line.split("  ", 1)
        assert re.fullmatch(r"[0-9a-f]{64}", digest)
        entries[relative_path] = digest

    required = {
        str(path.relative_to(ROOT))
        for directory in (
            ROOT / "docs" / "research" / "repofit",
            ROOT / "schemas" / "repofit",
            ROOT / "tests" / "fixtures" / "repofit" / "schemas",
            ARTIFACTS,
        )
        for path in directory.iterdir()
        if path.is_file() and path != manifest_path
    }
    required.update(
        {
            "GOAL.md",
            "DECISIONS.md",
            "PROGRESS.md",
            "TASK_QUEUE.md",
            "docs/decisions/ADR-001-repofit-schema-core.md",
            "docs/research/2026-08-23-repofit-sotappr-reactor.md",
            "tests/test_repofit_preregistration.py",
            "tests/test_repofit_research_policy.py",
            "tests/test_repofit_research_schemas.py",
        }
    )

    assert required <= set(entries)
    for relative_path, expected_digest in entries.items():
        actual_digest = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
        assert actual_digest == expected_digest, relative_path
