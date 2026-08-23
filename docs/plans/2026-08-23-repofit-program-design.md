# RepoFit Program Design

Date: 2026-08-23

Status: approved design basis for roadmap and goal-contract planning. This file
does not authorize product implementation.

## Design decision

RepoFit is designed as an AI dependency change-assurance method first and a
runner-neutral compiler only after separate method and reviewer-economics gates.
It is not designed as a generic model leaderboard, scanner, eval runner,
observability platform, or automatic migration system.

## Approaches considered

### Method/plugin first — selected starting point

Use existing runners to test benchmark validation, deployment-specimen identity,
and factorized guardrail attribution on two bounded call sites. This is the
cheapest way to falsify the most distinctive method.

### Compiler plus adapters — conditional product

Build the contract/specimen/benchmark/evidence/change-impact compiler only if a
wizard-of-oz study proves critical-intent recall and acceptable reviewer
economics at small and 20-plus-surface scales.

### Full assurance platform — deferred

Discovery, execution, observability, policy, and fleet management in one system
has theoretical value but overlaps mature categories and creates maximum scope
before the core hypotheses pass.

## Target architecture

The stable core represents:

1. AI surfaces and workflow edges;
2. owner-approved intent separated from incumbent mechanisms;
3. the full deployment specimen;
4. validated benchmark packs;
5. run evidence, uncertainty, dispositions, and invalidation triggers.

Existing AI-BOM formats feed surface inventory. Existing eval runners execute
cases. Hugging Face and Model Lab supply candidate intake. MLX-LM supplies local
conversion/inference. Telemetry is optional evidence. RepoFit owns the evidence
graph and change decision, not the surrounding commodity infrastructure.

## Data flow

```text
Repository / AI-BOM / optional traces
              |
              v
       AI Surface Manifest
              |
              v
 Call-Site Assurance Contract <--- owner/reviewer
              |
              +----> Validated Benchmark Pack
              |            |
Candidate ----+            v
metadata -> Deployment Specimen -> existing runner(s)
                                   |
                                   v
                      raw logs + deterministic grades
                                   |
                                   v
                    Change Evidence Pack + disposition
                                   |
                                   v
                         Change Impact Graph update
```

## Safety design

All experiments retain a non-ablated safety envelope for data, credentials,
network, tools, authorization, side effects, and resource limits. Guardrail
experiments alter only pre-registered model-facing components. Private evidence
is local and deny-by-default for export.

## Testing design

The pack is tested before the candidate is admitted. Development cases are
separate from hidden confirmation, independent challenge, metamorphic, mutation,
and judge-calibration cases. Deterministic and executable oracles precede
subjective grading. Confirmatory statistics are frozen after an exploratory
variance phase and before hidden results.

## Maintenance design

Every source and specimen field links to affected contracts and cases. Known
low-risk changes select a bounded rerun; critical or ambiguous changes widen the
invalidation boundary. This Change Impact Graph is part of the product core,
not a future optimization.

## Approved sequencing

One active research-readiness goal is followed by gated method, compiler-value,
compiler-alpha, interoperability, workflow, and high-stakes/release goals. Later
goals are non-authorizing until promoted.
