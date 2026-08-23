# RepoFit Section 0 Research Readiness Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: Use `@executing-plans` to implement this plan task-by-task.

**Goal:** Produce the frozen, privacy-bounded, independently reviewable research package needed to decide whether the Living Node method experiment should run, without building RepoFit product code or executing candidate models.

**Architecture:** Section 0 is a documentation, schema, and evidence-governance build. It converts the approved RepoFit design into canonical research artifacts: need evidence, portfolio census, role separation, data policy, deployment/contract schemas, baselines, Living Node pre-registration, and one promotion verdict. Later product sections remain non-authorizing and receive their own dated implementation plan only after promotion.

**Tech Stack:** Markdown; JSON and JSON Schema Draft 2020-12; YAML only where an existing prompt or runner format requires it; Python 3.12+ for deterministic schema/format verification; pytest for non-regression of the existing Model Lab substrate; ripgrep for contract checks.

---

## Authority notice

This plan implements only root `GOAL.md` / Roadmap Section 0. It must not:

- run `goals/01-*` or any later successor goal;
- add `src/repofit/` product code;
- select or run the candidate model;
- perform paid inference or MLX conversion;
- use private traces, PHI, genomic data, or consequential tools;
- change Living Node, CAM_CAM, or eMedGen;
- relabel planning artifacts as a validated method or product.

The root workspace is currently not a Git repository. Skip commit commands and
write a changed-file manifest instead. If Git is separately initialized later,
add ordinary reviewed commits without rewriting the evidence history.

### Task 1: Create the Section 0 research workspace and index

**Files:**

- Create: `docs/research/repofit/README.md`
- Create: `artifacts/repofit/section-0/.gitkeep`
- Modify: `PROGRESS.md`

**Step 1: Write the failing structure check**

Run:

```bash
test -s docs/research/repofit/README.md
```

Expected: non-zero because the index does not exist.

**Step 2: Create the index**

The index must name:

- active root goal;
- governing roadmap, guidelines, SOTA review, loophole review, and evaluation
  contract;
- every Section 0 output and its evidence class;
- raw-versus-derived artifact locations;
- non-authorizing successor goals;
- the allowed verdicts.

**Step 3: Create the artifact directory marker**

Use `apply_patch`; do not create model outputs or copied private payloads.

**Step 4: Verify**

Run:

```bash
test -s docs/research/repofit/README.md
rg -n "GOAL.md|ROADMAP.md|PROCEED_TO_GOAL_1|STOP_REPOFIT" docs/research/repofit/README.md
```

Expected: both commands exit 0.

**Step 5: Record progress**

Add only verified creation facts to `PROGRESS.md`.

### Task 2: Build the needs and incident evidence protocol

**Files:**

- Create: `docs/research/repofit/NEEDS_STUDY.md`
- Create: `artifacts/repofit/section-0/needs-evidence.schema.json`
- Create after research: `artifacts/repofit/section-0/needs-evidence.jsonl`
- Test: `tests/test_repofit_research_schemas.py`

**Step 1: Write the failing schema test**

Add a portable test that loads every JSON schema in
`artifacts/repofit/section-0/` and verifies it is valid JSON with
`$schema`, `$id`, `title`, `type`, and `additionalProperties` fields.

Example test shape:

```python
import json
from pathlib import Path


def test_section_zero_schemas_are_structured():
    root = Path("artifacts/repofit/section-0")
    for path in root.glob("*.schema.json"):
        payload = json.loads(path.read_text())
        assert payload["$schema"].endswith("2020-12/schema")
        assert payload["$id"]
        assert payload["title"]
        assert payload["type"] == "object"
        assert "additionalProperties" in payload
```

**Step 2: Run the focused test**

Run:

```bash
pytest -q tests/test_repofit_research_schemas.py
```

Expected: FAIL because the schema does not exist or lacks required fields.

**Step 3: Define the study protocol**

`NEEDS_STUDY.md` must define:

- local portfolio strata and selection rule;
- primary-source public incident search protocol;
- separate optional maintainer, approver, and budget-owner interview cohorts;
- no-solution-pitch incident reconstruction first;
- frequency, severity, person-time, elapsed time, current workaround, data
  boundary, decision authority, budget, willingness-to-pay, and disconfirming
  evidence fields;
- duplicate/weak-source handling;
- a stop rule for insufficient repeated need.

**Step 4: Define the evidence schema**

Required fields:

```json
{
  "evidence_id": "string",
  "evidence_class": "local_repo|public_primary|interview|market_claim",
  "source_reference": "string",
  "observed_at": "date-time",
  "need_category": "string",
  "incident_summary": "string",
  "affected_role": "string",
  "decision_or_cost_consequence": "string",
  "current_workaround": "string",
  "data_boundary": "string",
  "confidence": "confirmed|partial|claim_only",
  "disconfirming": false
}
```

Do not place interview PII or private payloads in the ledger.

**Step 5: Run the test**

Expected: PASS.

### Task 3: Produce the stratified portfolio census

**Files:**

- Create: `docs/research/repofit/PORTFOLIO_CENSUS.md`
- Create: `artifacts/repofit/section-0/portfolio-census.schema.json`
- Create: `artifacts/repofit/section-0/portfolio-census.json`
- Modify: `PROGRESS.md`

**Step 1: Freeze the sample rule**

Select 10-15 owned repositories spanning simple prompt/parser, structured
output, tool/side-effect, multi-turn/agent, mature benchmark, privacy-critical,
local MLX, TypeScript, and Swift surfaces where present.

**Step 2: Inspect read-only**

Record metadata only: repository/path identity, current revision/dirty state,
language, AI surface counts, providers, prompts, parsers, tools, authority,
tests, guardrails, receipts, runtime/model configuration, dynamic evidence
availability, data class, and known gaps.

**Step 3: Separate evidence strength**

Every finding is `confirmed`, `partial`, or `claim_only`. A README or filename
alone cannot confirm runtime behavior.

**Step 4: Validate JSON**

Run:

```bash
python -m json.tool artifacts/repofit/section-0/portfolio-census.json >/dev/null
pytest -q tests/test_repofit_research_schemas.py
```

Expected: PASS.

**Step 5: Record limitations**

Keep GitHub search quota, inaccessible environments, dirty worktrees, and
unverified live behavior explicit.

### Task 4: Freeze data policy and role separation

**Files:**

- Create: `docs/research/repofit/DATA_POLICY.md`
- Create: `docs/research/repofit/ROLE_REGISTRY.md`
- Create: `artifacts/repofit/section-0/role-registry.json`
- Test: `tests/test_repofit_research_policy.py`

**Step 1: Write policy checks**

Test that `DATA_POLICY.md` names `public`, `synthetic`, `private`, `restricted`,
deny-by-default export, retention, access, deletion, secret handling, and the
prohibition on PHI/genomic data in Section 0.

Test that `ROLE_REGISTRY.md` names owner, second reviewer, adjudicator, proposal
operator, independent challenge author, runner operator, deterministic grader,
subjective reviewers, and disposition authority.

**Step 2: Run the focused test**

Expected: FAIL before the documents exist.

**Step 3: Write the documents**

The role registry may use role IDs or `unassigned`; it must not invent people.
An unassigned role becomes a visible Section 1 blocker if independence requires
it.

**Step 4: Run the focused test**

Expected: PASS.

### Task 5: Select and draft the canonical schemas

**Files:**

- Create: `docs/decisions/ADR-001-repofit-schema-core.md`
- Create: `schemas/repofit/callsite-assurance-contract.schema.json`
- Create: `schemas/repofit/deployment-specimen.schema.json`
- Create: `schemas/repofit/validated-benchmark-pack.schema.json`
- Create: `schemas/repofit/change-evidence-pack.schema.json`
- Create: `schemas/repofit/change-impact-graph.schema.json`
- Test: `tests/test_repofit_research_schemas.py`

**Step 1: Compare implementation options**

ADR-001 compares standard-library dataclasses plus explicit JSON Schema,
Pydantic v2 JSON Schema, and schema-first generated models. Evaluate schema
versioning, dependency weight, runner interoperability, migration support,
validation errors, and removal path.

**Step 2: Choose only the schema representation**

Section 0 may select the canonical JSON/JSON Schema contract. It must not add a
runtime dependency or implement `src/repofit/`.

**Step 3: Draft required fields**

The call-site schema must keep business invariant, external safety/authority,
incumbent mechanism, observation, unresolved hypothesis, evidence, oracle,
risk, owner/review, and invalidation separate.

The specimen schema must cover repository state, model/artifact, tokenizer,
chat template, conversion/quantization, runtime, generation, prompts, tools,
validators, guardrails, sandbox/approvals, and hardware.

The benchmark schema must distinguish development, hidden, independent
challenge, metamorphic, mutation, and calibration cases.

**Step 4: Add minimal valid examples**

Create one synthetic example per schema under
`tests/fixtures/repofit/schemas/`. Do not use real prompts or sensitive data.

**Step 5: Run tests**

Run:

```bash
pytest -q tests/test_repofit_research_schemas.py
```

Expected: PASS with round-trip JSON parsing for all examples.

### Task 6: Freeze the Living Node method pre-registration

**Files:**

- Create: `docs/research/repofit/LIVING_NODE_PREREGISTRATION.md`
- Create: `docs/research/repofit/BASELINE_MATRIX.md`
- Create: `docs/research/repofit/RUNNER_INTEROP_SPIKE.md`
- Create: `artifacts/repofit/section-0/living-node-preregistration.json`
- Test: `tests/test_repofit_preregistration.py`

**Step 1: Write required-section tests**

Check for both Living Node call sites, gold-map procedure, candidate blinding,
external safety envelope, selected model-facing component, A-D/E definitions,
hidden/challenge/mutation construction, exploratory/confirmatory split,
non-inferiority margin-selection procedure, sample-size procedure, paired
analysis, early stop, budget, privacy, and verdict rules.

**Step 2: Run the focused test**

Expected: FAIL before the files exist.

**Step 3: Draft the pre-registration without candidate identity**

Do not insert a candidate model name. Record eligibility criteria only.

**Step 4: Compare baselines**

`BASELINE_MATRIX.md` must specify tests-only, A-versus-C, manual existing-runner,
PromptPex/Promptfoo or equivalent, ModelPort, and RepoFit-method conditions.

**Step 5: Run a no-inference interoperability spike**

Compare whether Inspect AI, Promptfoo, and Pydantic Evals can represent the two
call sites, guardrail arms, exact specimen references, deterministic graders,
native logs, epochs, and sandbox/approval rules. Do not install dependencies in
Section 0 unless separately approved; documentation/API inspection is enough.

**Step 6: Run tests**

Expected: PASS.

### Task 7: Conduct an independent loophole and readiness audit

**Files:**

- Create: `docs/research/repofit/SECTION_0_AUDIT.md`
- Create: `artifacts/repofit/section-0/changed-files.txt`
- Modify: `LOOPHOLE_REVIEW.md` only if new evidence changes a finding

**Step 1: Assign a bounded reviewer**

Use a read-only second opinion if available. Provide exact allowed files,
forbidden edits, acceptance criteria, and structured output. Do not share
secrets or private content.

**Step 2: Adjudicate every recommendation**

Classify as Accepted, Rejected, or Needs Investigation with rationale. Codex
retains final authority.

**Step 3: Write the changed-file manifest**

Because the root is not a Git repository, list every created/modified file and
its SHA-256 instead of claiming a Git diff.

**Step 4: Run full portable verification**

Run:

```bash
pytest -q
```

Expected: all existing and new portable tests pass without MLX import.

### Task 8: Issue the Section 0 verdict and synchronize truth

**Files:**

- Create: `artifacts/repofit/section-0/VERDICT.md`
- Modify: `DECISIONS.md`
- Modify: `PROGRESS.md`
- Modify: `TASK_QUEUE.md`
- Modify: `GOAL.md` only if promoting or terminating

**Step 1: Evaluate gates without post-hoc repair**

Choose exactly one:

- `PROCEED_TO_GOAL_1`;
- `REDIRECT_METHOD_ONLY`;
- `STOP_REPOFIT`;
- `BLOCKED`.

**Step 2: Cite actual evidence**

The verdict names unmet-need evidence, unresolved roles/data, schema status,
pre-registration completeness, baseline feasibility, privacy limits, and every
failed gate.

**Step 3: Synchronize project truth**

Only one queue section may be active. A successor remains non-authorizing until
root `GOAL.md` is updated.

**Step 4: Verify goal and roadmap consistency**

Run:

```bash
rg -n "^OUTCOME:|^PROOF OF DONE:|^SCOPE:|^CONSTRAINTS:|^ITERATION:|^STOP:|^COMPLETE:" GOAL.md
rg -n "PROCEED_TO_GOAL_1|REDIRECT_METHOD_ONLY|STOP_REPOFIT|BLOCKED" artifacts/repofit/section-0/VERDICT.md
pytest -q
```

Expected: required sections found, exactly one verdict present, and all tests
pass.

## Section 0 completion handoff

Do not begin Section 1 automatically. Report:

- verdict;
- proof commands and outputs;
- created artifact index;
- unverified or blocked items;
- data and cost authority still needed;
- exact successor goal path if promoted.

If the verdict is `PROCEED_TO_GOAL_1`, create a fresh dated Section 1
implementation plan from `goals/01-method-proof/GOAL.md` and the now-frozen
pre-registration before executing any model calls.
