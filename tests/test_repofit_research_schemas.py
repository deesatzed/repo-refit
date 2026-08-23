import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SECTION_ZERO = ROOT / "artifacts" / "repofit" / "section-0"
SCHEMAS = ROOT / "schemas" / "repofit"
SCHEMA_FIXTURES = ROOT / "tests" / "fixtures" / "repofit" / "schemas"

CORE_SCHEMAS = {
    "callsite-assurance-contract": {
        "business_invariants",
        "external_safety_and_authority",
        "incumbent_mechanisms",
        "observations",
        "unresolved_hypotheses",
        "evidence",
        "oracles",
        "risks",
        "owner_review",
        "invalidation_triggers",
    },
    "deployment-specimen": {
        "repository_state",
        "model_artifact",
        "tokenizer",
        "chat_template",
        "conversion_quantization",
        "runtime",
        "generation",
        "prompts",
        "tools",
        "validators",
        "guardrails",
        "sandbox_approvals",
        "hardware",
    },
    "validated-benchmark-pack": {
        "development_cases",
        "hidden_cases",
        "independent_challenge_cases",
        "metamorphic_cases",
        "mutation_cases",
        "calibration_cases",
        "validation_summary",
    },
    "change-evidence-pack": {
        "contract_id",
        "incumbent_specimen_id",
        "candidate_specimen_id",
        "benchmark_pack_id",
        "experiment_plan_hash",
        "results",
        "critical_gates",
        "uncertainty",
        "disposition",
    },
    "change-impact-graph": {
        "nodes",
        "edges",
        "change_set",
        "impacted_evidence",
        "minimum_response",
    },
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_needs_evidence_schema_is_structured():
    payload = load_json(SECTION_ZERO / "needs-evidence.schema.json")

    assert payload["$schema"].endswith("2020-12/schema")
    assert payload["$id"]
    assert payload["title"]
    assert payload["type"] == "object"
    assert payload["additionalProperties"] is False


def test_needs_evidence_schema_requires_decision_relevant_fields():
    payload = load_json(SECTION_ZERO / "needs-evidence.schema.json")

    expected = {
        "evidence_id",
        "evidence_class",
        "source_reference",
        "observed_at",
        "need_category",
        "incident_summary",
        "affected_role",
        "decision_or_cost_consequence",
        "current_workaround",
        "data_boundary",
        "confidence",
        "disconfirming",
    }
    assert set(payload["required"]) == expected
    assert expected <= set(payload["properties"])


def test_portfolio_census_schema_and_record_are_structured():
    schema = load_json(SECTION_ZERO / "portfolio-census.schema.json")
    census = load_json(SECTION_ZERO / "portfolio-census.json")

    assert schema["$schema"].endswith("2020-12/schema")
    assert schema["$id"]
    assert schema["title"]
    assert schema["type"] == "object"
    assert schema["additionalProperties"] is False
    assert census["sample_size"] == len(census["repositories"])
    assert census["available_git_roots"] == len(census["repositories"])
    assert census["target_sample_minimum"] == 10
    assert census["sample_shortfall"] == 2
    assert census["limitations"]


def test_portfolio_census_keeps_evidence_strength_and_metadata_only():
    census = load_json(SECTION_ZERO / "portfolio-census.json")
    required = {
        "repository_id",
        "relative_path",
        "revision",
        "dirty_state",
        "languages",
        "surface_strata",
        "surface_evidence",
        "tests_evidence",
        "guardrail_evidence",
        "runtime_evidence",
        "data_class",
        "authority",
        "evidence_strength",
        "known_gaps",
    }

    assert census["repositories"]
    for repository in census["repositories"]:
        assert required <= set(repository)
        assert repository["evidence_strength"] in {
            "confirmed",
            "partial",
            "claim_only",
        }
        assert repository["data_class"] == "local_metadata_only"
        assert repository["known_gaps"]


def test_core_schemas_preserve_required_domain_boundaries():
    for name, domain_fields in CORE_SCHEMAS.items():
        schema = load_json(SCHEMAS / f"{name}.schema.json")

        assert schema["$schema"].endswith("2020-12/schema")
        assert schema["$id"]
        assert schema["title"]
        assert schema["type"] == "object"
        assert schema["additionalProperties"] is False
        assert {"schema_version", "object_id", "status"} <= set(
            schema["required"]
        )
        assert domain_fields <= set(schema["properties"])


def test_core_schema_examples_round_trip_and_fit_top_level_contracts():
    for name in CORE_SCHEMAS:
        schema = load_json(SCHEMAS / f"{name}.schema.json")
        fixture_path = SCHEMA_FIXTURES / f"{name}.example.json"
        fixture = load_json(fixture_path)

        assert json.loads(json.dumps(fixture, sort_keys=True)) == fixture
        assert set(schema["required"]) <= set(fixture)
        assert set(fixture) <= set(schema["properties"])
        assert fixture["schema_version"] == "repofit/v0.1-draft"
        assert fixture["status"] in schema["properties"]["status"]["enum"]


def test_benchmark_example_separates_case_provenance_classes():
    fixture = load_json(
        SCHEMA_FIXTURES / "validated-benchmark-pack.example.json"
    )

    case_ids = []
    for case_class in (
        "development_cases",
        "hidden_cases",
        "independent_challenge_cases",
        "metamorphic_cases",
        "mutation_cases",
        "calibration_cases",
    ):
        assert fixture[case_class]
        case_ids.extend(case["case_id"] for case in fixture[case_class])
    assert len(case_ids) == len(set(case_ids))


def test_core_schemas_define_fail_closed_state_guards():
    for name in CORE_SCHEMAS:
        schema = load_json(SCHEMAS / f"{name}.schema.json")
        assert schema["allOf"], name

    benchmark = load_json(SCHEMAS / "validated-benchmark-pack.schema.json")
    summary = benchmark["properties"]["validation_summary"]
    assert "all_critical_mutations_detected" in summary["required"]
    assert summary["properties"]["all_critical_mutations_detected"]["type"] == "boolean"


def test_needs_ledger_rows_match_required_shape_and_have_unique_ids():
    schema = load_json(SECTION_ZERO / "needs-evidence.schema.json")
    ledger = SECTION_ZERO / "needs-evidence.jsonl"
    rows = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()]

    assert rows
    assert len({row["evidence_id"] for row in rows}) == len(rows)
    for row in rows:
        assert set(schema["required"]) <= set(row)
        assert set(row) <= set(schema["properties"])
        assert row["evidence_class"] in schema["properties"]["evidence_class"]["enum"]
        assert row["confidence"] in schema["properties"]["confidence"]["enum"]
        assert isinstance(row["disconfirming"], bool)
