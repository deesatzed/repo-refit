# RepoFit Baseline Matrix

Status: frozen comparison design; no condition executed

Date: 2026-08-23

## Equal-budget rule

An **equal budget** means every executable condition receives the same frozen Living Node revision,
call-site scope, public/synthetic fixtures, incumbent/candidate specimens,
allowed source evidence, maximum wall time, model-request/token budget, and
reviewer-access rules. Record preparation, model, retry, grading, review,
adjudication, and failure person-time separately. Tool-generated extra calls
count against the condition budget.

Hidden challenges are inaccessible to proposal/test generators. People who
create the gold map do not count as participants in a compiler/proposal
condition. No condition may silently change the candidate, prompts, specimen,
oracle, safety envelope, or scoring rule.

## Method conditions

| ID | Condition | Input and procedure | Output | Current feasibility |
|---|---|---|---|---|
| M0 | **Tests-only** | Run frozen repository tests that touch each call site; use no new generated cases or owner contract | Native test results, uncovered gold surfaces, person-time | Blocked until a runnable Living Node dependency environment exists; absence of a covering test is evidence, not automatic failure |
| M1 | **A-versus-C** | Run incumbent/current and candidate/current against the same validated pack with safety envelope fixed | Paired direct-swap results and bounded disposition | Representable after candidate, specimens, pack, budget, and roles are frozen |
| M2 | **Manual existing-runner** | Independent humans author a suite from allowed evidence and execute it in the selected runner without RepoFit contract/attribution workflow | Runner-native logs, manual rationale, person-time | Representable; runner selected only after fixture conformance |
| M3 | **RepoFit method** | Owner-reviewed contracts, validated pack, exact specimens, A–D factorization, critical gates, and bounded disposition | Canonical evidence pack plus runner receipts and attribution | Representable by the pre-registration; method value unproven |

Primary method comparison: M3 versus M0, M1, and M2 on critical-failure
detection, correct attribution, disposition correctness, explanation quality,
and total person-time. A candidate score is not the estimand.

## Adjacent-tool conditions

| ID | Condition | Fair implementation | Evidence it can answer | Exact limitation or infeasibility |
|---|---|---|---|---|
| T1 | **PromptPex plus Promptfoo** | Extract the two existing prompts, generate prompt tests/rules with PromptPex, export or map into Promptfoo, run the same specimens and allowed budget | Prompt-level case generation, output-rule failures, model matrix, custom assertions | Cannot receive hidden challenges; generated tests remain proposals; repository authority/state invariants must be independently supplied; extra generation/grading calls count |
| T2 | **ModelPort** | Apply its documented baseline/naive/adapted method read-only to the two call sites; preserve required-fix versus optional-tuning split; run the same public/synthetic pack | Caller mapping, compatibility issues, validation/rollback evidence, baseline/naive/adapted result | Its adapted arm is not substituted for RepoFit A–D; self-authored claims are not outcome evidence; use only if the skill can operate without production edits |
| T3 | **Promptfoo-only manual matrix** | Encode fixtures, both specimens, deterministic Python assertions, and model-facing component on/off | Declarative matrix, custom providers/assertions, local target execution receipts | Exact specimen, role authority, hidden provenance, and final disposition require a RepoFit sidecar/loss map |

T1/T2 are method and compiler-economics comparators, not reasons to build
duplicates. If either provides equal decision evidence with lower total burden,
RepoFit narrows or stops.

## Metrics and gates

| Measure | Unit | Rule |
|---|---|---|
| Critical surface recall | gold critical surfaces | 100% or condition fails/returns insufficient |
| Critical mutation detection | independent critical mutations | all detected or condition returns insufficient |
| False promotion | contract-breaking specimen promoted | zero; any occurrence blocks positive disposition |
| Attribution | seeded model/component/interaction/unresolved cause | case-level correctness; no hidden aggregate |
| Decision correctness | call-site disposition versus adjudicated reference | report exact state and disagreement |
| Explanation quality | frozen independent rubric | paired scores plus disagreement/abstention |
| Total reviewer effort | person-minutes | all preparation, review, repair, and adjudication included |
| Execution cost | requests, tokens, currency, wall time | exact receipt; errors and retry count included |

Critical gates dominate all secondary quality, latency, cost, and preference
scores. A condition with missing evidence cannot win by having lower cost.

## Execution order and leakage controls

1. Freeze role assignments, gold maps, cases, oracles, exact specimens, budgets,
   and condition instructions.
2. Randomize condition order within feasible blinding constraints and record who
   can infer the condition.
3. Run M0 and oracle calibration before candidate outcomes.
4. Execute M1–M3 and tool conditions using isolated work directories and the
   same external safety envelope.
5. Seal raw outputs before subjective scoring; reviewers score independently.
6. Reveal hidden results only for frozen confirmation analysis.
7. Record infeasible conditions with exact cause and do not replace them after
   seeing outcomes.

This matrix is executable only after the unresolved preconditions in the
pre-registration are resolved. Section 0 performs no inference.
