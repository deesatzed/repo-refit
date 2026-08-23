# RepoFit Section 0 Research Index

Status: terminally blocked research-readiness workspace; no successor promoted

This directory contains the privacy-bounded evidence and pre-registration needed
to decide whether RepoFit's two-call-site method experiment is justified. It is
not proof that RepoFit works, and it does not authorize product code, model
selection, inference, weight downloads, MLX conversion, or Section 1.

## Authority and governing sources

- `GOAL.md` — sole active authority for Section 0.
- `ROADMAP.md` — gated program order and promotion verdicts.
- `BUILD_GUIDELINES.md` — evidence, privacy, architecture, and test rules.
- `docs/research/2026-08-23-repofit-sota-review.md` — current method and
  technology review; research synthesis, not validation.
- `LOOPHOLE_REVIEW.md` — adversarial design review; review evidence.
- `docs/research/2026-08-23-repofit-evaluation-contract.md` — proposed
  evaluation contract and anti-leakage boundaries.
- `docs/research/2026-08-23-repofit-sotappr-reactor.md` — SOTAppR architecture
  decisions and phase evidence.

Files under `goals/01-*` through `goals/06-*` are non-authorizing successor
contracts. They cannot be executed unless the exact prior verdict is recorded,
the root goal is replaced or redirected, and a fresh implementation plan is
approved.

## Section 0 outputs

| Output | Evidence class | Purpose |
|---|---|---|
| `NEEDS_STUDY.md` | pre-registered research protocol | Defines how repeated unmet need is sought and falsified |
| `PORTFOLIO_CENSUS.md` | local metadata observation | Records bounded model-facing surface evidence and sampling limits |
| `DATA_POLICY.md` | governance contract | Defines data classes, export, access, retention, and deletion |
| `ROLE_REGISTRY.md` | governance record | Makes authority, independence, and unassigned roles explicit |
| `LIVING_NODE_PREREGISTRATION.md` | pre-registration | Freezes method-proof design before candidate outcomes exist |
| `BASELINE_MATRIX.md` | comparison protocol | Defines equal-budget baselines and infeasibility handling |
| `RUNNER_INTEROP_SPIKE.md` | fixture/documentation evidence | Tests representability without installing or running a model |
| `SECTION_0_AUDIT.md` | failed independent-review attempts plus Codex self-audit | Records the unavailable independence proof, loopholes, and Accepted/Needs Investigation outcomes |
| `docs/decisions/ADR-001-repofit-schema-core.md` | architecture decision | Freezes canonical Section 0 object boundaries |
| `schemas/repofit/*.schema.json` | draft machine contract | Defines five canonical research object shapes |
| `artifacts/repofit/section-0/VERDICT.md` | bounded decision | Records exactly one allowed Section 0 verdict and its evidence |

## Raw and derived evidence

- Raw public-source and local-metadata records:
  `artifacts/repofit/section-0/*.jsonl` and explicitly named source references.
- Canonical structured research artifacts:
  `artifacts/repofit/section-0/*.json`.
- Draft schemas: `schemas/repofit/` and schema files colocated with Section 0
  research ledgers where the plan requires them.
- Synthetic conformance fixtures: `tests/fixtures/repofit/schemas/`.
- Derived human-readable synthesis: this directory.
- Integrity proof: `artifacts/repofit/section-0/changed-files.txt`.

Public, local metadata, synthetic, fixture, historical, interview, and market
claim evidence remain separately labeled. Derived summaries do not upgrade the
evidence class of their sources. Private or restricted payloads are prohibited
from this workspace during Section 0.

## Allowed terminal verdicts

Exactly one of these may appear as the final Section 0 verdict:

- `PROCEED_TO_GOAL_1`
- `REDIRECT_METHOD_ONLY`
- `STOP_REPOFIT`
- `BLOCKED`

`PROCEED_TO_GOAL_1` permits preparation of a fresh Section 1 plan only. It does
not itself authorize model execution.
