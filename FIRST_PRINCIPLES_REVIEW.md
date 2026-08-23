# First-Principles Review

Date: 2026-08-23

## Actual goal

Preserve the expensive knowledge that made an AI-enabled repository acceptable,
then use that knowledge to decide whether a change to its model, prompt,
guardrail, quantization, runtime, tool schema, or other AI dependency is safe and
useful for the exact call sites affected.

The goal is reliable change admission, not model ranking.

## Needs before features

1. Recover why the current system is acceptable before the people and incidents
   that shaped it disappear.
2. Separate business obligations from incumbent-specific workarounds.
3. Know the exact deployed configuration that was tested.
4. Build tests that can detect realistic failures, not merely look plausible.
5. Attribute a regression to the model, inherited control, parser, runtime, or
   interaction instead of guessing.
6. Keep source, traces, and sensitive fixtures under repository-owner control.
7. Rerun only the evidence affected by a change while failing broad when impact
   is ambiguous.
8. Produce an audit trail that a maintainer, reviewer, or business owner can
   understand without trusting one aggregate score.

## Basic truths

1. A model ID is not the deployed system.
2. The correct evaluated unit is a call-site deployment specimen.
3. A repository is both a source of business evidence and a record of incumbent
   scar tissue; those are not the same thing.
4. Generic leaderboards cannot establish repository compatibility.
5. AI-BOM discovery, eval execution, red teaming, and observability are already
   active tool categories; basic inventory or runner construction is not a moat.
6. Generated benchmarks are themselves untrusted until their fault-detection
   ability and reference truth are tested.
7. Guardrails are layered interventions. Removing all of them at once destroys
   causal attribution and can create unsafe test conditions.
8. Critical failures are gates, not values to average into a score.
9. Stochastic outputs require uncertainty, repeated trials, and a declared
   decision rule.
10. Human judgment remains necessary for business intent and consequential
    subjective outcomes, so reviewer economics are a first-class product risk.
11. Approval must expire or narrow when a behavior-relevant component changes.
12. Expiry without a change-impact graph creates an unmaintainable evidence
    liability.

## Real constraints

- Repository scanning and execution must not leak source, secrets, prompts,
  customer data, private traces, or proprietary outputs.
- Production traces are optional and require explicit scope, redaction,
  retention, access, and deletion policy.
- Business criticality cannot be inferred reliably from source code alone.
- Candidate execution must be sandboxed, side-effect-free, and separately
  authorized before any production use.
- Local MLX proof must run in a normal Metal-capable host process. The current
  Codex process cannot establish MLX runtime success.
- Hosted models may drift behind stable aliases; requested and returned identity
  must be retained where available.
- Model conversion and quantization can change behavior and therefore create new
  specimens that require evaluation.
- A research pilot must use existing runners and scanners where practical; the
  plan cannot prove value by rebuilding commodity infrastructure.

## Assumptions removed

- One model must replace every model call in a repository.
- Current guardrails express only desired policy.
- Existing unit tests are a sufficient benchmark.
- AI-generated cases are valid because they are plausible.
- A candidate with a higher mean score is admissible.
- Production replay is mandatory for the first proof.
- Static repository discovery is novel or defensible by itself.
- One undefined minimal-guardrail condition can explain all control effects.
- A dirty working tree prevents freezing a reproducible source state.
- More cases automatically produce more trustworthy conclusions.
- A new eval runner is needed.

## Three strategic shapes

| Shape | Description | Strength | Failure mode |
|---|---|---|---|
| Method/plugin first | A factorized guardrail-attribution and benchmark-validation method emitted to an existing runner | Cheapest way to test the most distinctive idea | May be useful but too small for a standalone business |
| Compiler plus interoperability | A repository-owned contract, specimen, change-impact, and disposition compiler with runner and AI-BOM adapters | Best eventual product fit if review economics and decision value pass | Incumbent contamination and reviewer burden can erase the value |
| Full assurance platform | Discovery, execution, observability, policy, fleet control, and admission in one platform | Highest theoretical control-plane value | Rebuilds mature categories, expands scope before proof, and competes on a conjunction of commodity features |

## Recommended path

Use a staged strategy: method/plugin first, compiler second, platform only after
external pull.

The first research proof should validate factorized guardrail attribution,
deployment-specimen identity, and benchmark quality using existing runners. A
separate compiler experiment should then test whether owner-reviewed contract
proposals improve decision quality or review time after business intent is
independently established.

This preserves the larger RepoFit opportunity without assuming it has already
earned standalone-product scope.

## Alien-goggles alternatives

### 1. Change-impact evidence linker

Skip automatic contract generation. Owners enter five critical invariants, and
the system only links repository changes to the smallest evidence set that must
rerun. This may solve maintenance better than authoring.

### 2. Guardrail portability assay

Productize only the model-by-control factorial protocol. It compares candidate
models while retaining an external safety envelope and reports which inherited
control components help or interfere.

### 3. AI dependency attestation generator

Ingest AI-BOM and eval logs, fingerprint the deployment specimen, and emit a
signed, repository-owned admission packet. This serves audit and procurement
needs without claiming to infer business intent.

### 4. Incident-to-regression compiler

Start from one real failure or migration incident, reconstruct the violated
business invariant, produce hidden and metamorphic cases, and attach them to the
affected call site. This is narrower but grounded in evidence rather than static
inference.

### 5. Model portfolio router contract

Treat admissible models as a per-call-site portfolio rather than a winner. The
contract defines which specimens may serve which risk tiers, with fallbacks and
cost/latency constraints. This future-proofs for routers, cascades, and local-plus-
hosted hybrids.

## Smallest useful outcome

For Living Node Swarm's two direct model calls, demonstrate one independently
validated contract pack, two fully fingerprinted deployment specimens, one
factorized guardrail experiment, and a disposition that differs in explanatory
quality from tests-only and old-versus-new baselines. Do not modify production
configuration.

## What to avoid

- Treating source scanners as product differentiation.
- Converting incumbent retry or formatting behavior into business truth without
  owner classification.
- Disabling tool permissions, deterministic validation, or data controls for an
  ablation.
- Letting a test generator author its own hidden challenge set or sole grader.
- Using literal secret-string checks as evidence of semantic non-disclosure.
- Reporting a winner without paired uncertainty and non-inferiority margins.
- Running only single-turn tests on multi-turn or tool-using workflows.
- Treating model-card metadata as sufficient supply-chain or behavioral proof.
- Requiring a full rerun after every change when impact can be resolved safely.
- Building a control plane before buyer and method evidence exists.

## Confidence

No numerical confidence is assigned before pilot evidence. The need for
repository-specific change assurance is well supported by the owned repositories
and prior art. The standalone product and its reviewer economics remain open
hypotheses.

## Remaining unknowns

- How often businesses make model or AI-dependency changes that justify a
  dedicated product rather than consulting or an existing eval extension.
- Whether owners can reliably separate business intent from incumbent scar
  tissue.
- Whether factorized control experiments change enough decisions to justify
  their added run cost.
- Whether optional dynamic traces are required for useful recall.
- Whether a canonical internal schema can map cleanly to Inspect AI, Promptfoo,
  Pydantic Evals, CycloneDX/SPDX, and existing telemetry.
- Whether review time declines through contract templates, inheritance, and
  change-impact reuse at repositories with 20 or more call sites.
- Which party owns the budget: maintainer, application owner, platform team,
  security, compliance, or procurement.
