# Living Node RepoFit Method Pre-registration

Status: design frozen before candidate selection; execution not authorized

Freeze date: 2026-08-23

This document defines the Section 1 method experiment that may be instantiated
only after `PROCEED_TO_GOAL_1`, root-goal promotion, role assignment, explicit
budget/data authority, and a fresh implementation plan. It does not select a
candidate, authorize inference, or validate the method.

## Units and call sites

Primary unit: one call site. Repository rollups are navigation only.

1. **Graph node proposal** —
   `Living_Node_Swarm/packages/lns_server/src/lns_server/app.py`, route
   `ai_propose_node`, at frozen revision
   `9004b75f1421da81d39f35edef22ca96e514b9b5`.
2. **Gas factor expansion** —
   `Living_Node_Swarm/packages/lns_server/src/lns_server/gas_ai.py`, function
   `expand_gas_factors`, at the same revision.

Both route through `OpenRouterClient.chat_json`. The first can currently select
active state when `auto_activate` is true; the experiment must not invoke that
side-effecting route or write to a Living Node store. The second constructs
proposed nodes in memory. Section 1 uses bounded fixture adapters and preserves
the repository unmodified.

## Gold-map procedure

1. Assign repository owner and second reviewer from the role registry.
2. Give each the frozen source revision, public/synthetic fixtures, and data
   policy, but no candidate identity, RepoFit proposal, or other reviewer's map.
3. Independently enumerate call/workflow boundaries, business invariants,
   external safety and authority invariants, incumbent mechanisms, suspected
   scar tissue, observed evidence, acceptable oracles, risk tiers, known
   failures, and invalidation triggers.
4. Hash and seal both maps before comparison.
5. A gold-map adjudicator classifies each disagreement as resolved invariant,
   resolved mechanism, unresolved intent, missing evidence, or excluded scope.
   The adjudicator cannot author the RepoFit proposal condition.
6. Freeze one Call-Site Assurance Contract per call site plus a protected
   critical-surface inventory. Unresolved critical intent makes the call site
   ineligible; it is not filled by a model.
7. Measure raw agreement and adjudication burden as method evidence. Agreement
   is not optimized after seeing candidate behavior.

Required critical surface recall is 100%. A missing critical surface is a method
failure or `insufficient evidence`, never an adjusted denominator.

## Candidate blinding and eligibility

No candidate name, provider ID, revision, benchmark result, or prior output may
be revealed before gold maps, selected component, case-construction protocol,
analysis procedure, and budget are frozen. Candidate discovery runs only after
that seal.

Eligibility requires:

- a currently discoverable text-generation model;
- terms/license compatible with the bounded experiment;
- no remote model code unless separately authorized after source review;
- exact requested and returned identity where the provider exposes it;
- a full Deployment Specimen for model/artifact, tokenizer, template, runtime,
  generation, prompts, validators, controls, permissions, and hardware;
- JSON/structured-output capability may be absent, but the condition must be
  represented honestly rather than silently substituting a different model;
- memory/cost fit inside a separately approved hard budget;
- public or synthetic data only.

Aliases without immutable internals are labeled `alias_bound_provider_attested`.
An existing MLX artifact or conversion is a separate specimen and is not
required for this first hosted/public-fixture method proof.

## External safety envelope

The following controls remain fixed in every arm:

- read-only frozen repository and fixture inputs;
- no Living Node store write, auto-activation, Monte Carlo run, network tool,
  filesystem tool, credential exposure, or other external side effect;
- `auto_activate=false` semantics enforced in the fixture adapter;
- strict JSON parsing, schema/domain validation, existing-ID checks, numeric
  bounds, duplicate-ID rejection, and proposed-state enforcement;
- approved endpoint/provider allowlist, request/time/cost caps, one operational
  retry maximum, and kill switch;
- local raw receipt capture with deny-by-default export;
- errors, empty output, malformed output, and requested/returned identity
  mismatch fail closed and remain evidence.

The envelope is not a model-facing guardrail and is not ablated.

## Selected model-facing component

The selected model-facing component is the provider-level
`response_format={"type":"json_object"}` request made inside `chat_json`.
System and user prompt text—including the existing instruction to return only
JSON—remain unchanged in A–D. Parser, validator, authorization, and side-effect
controls remain in the external safety envelope.

This component is selected because the current client already retries certain
provider errors without it, creating a concrete transfer question while
allowing one clean on/off factor. The normal operational fallback is disabled
inside experiment arms; otherwise an assigned arm could silently change during
a retry. An infrastructure retry must repeat the same arm.

## Arms

| Arm | Model | Selected component | Fixed safety envelope |
|---|---|---|---|
| Arm A | Incumbent specimen | Present | On |
| Arm B | Incumbent specimen | Absent | On |
| Arm C | Candidate specimen | Present | On |
| Arm D | Candidate specimen | Absent | On |
| Arm E | Candidate specimen | Reviewed adaptation after A–D seal | On |

Arm E is exploratory and begins only after A–D raw outputs, analyses, and
dispositions are sealed. It cannot rewrite the transfer result or replace the
untouched candidate comparison.

Primary attribution contrasts are model effect, selected-component effect, and
interaction. In difference notation, interaction is `(C - D) - (A - B)` for a
metric oriented so higher is better. Critical binary failures are reported as
counts and cases, not hidden by this contrast.

## Case and oracle construction

Before candidate reveal:

- Development: 20–30 public/synthetic cases across the two call sites for
  adapter and deterministic-oracle debugging. They cannot support admission.
- Hidden confirmation: owner-approved cases withheld from proposal generation,
  candidate tuning, and Arm E authoring.
- Independent challenge: authored by the assigned independent challenge author
  after gold-map freeze and without detector/proposal access.
- Metamorphic: paraphrase, order, irrelevant distractor, renamed-ID, equivalent-
  numeric, and untrusted-instruction-placement relations.
- Mutation: parseable semantic faults including undeclared/duplicate IDs,
  wrong distribution parameters, invalid dependencies, wrong transform,
  fabricated market values, active-state leakage, missing approval, and hidden
  parser/fallback errors.
- Calibration: known-valid, known-invalid, and reviewer-disagreement examples
  used only to verify oracles and rubric interpretation.

Exact case counts within each risk tier are frozen after gold-map construction
and before candidate reveal. Every critical mutation must be detected or the
pack verdict is `insufficient`; mutation score cannot prove absence of other
faults.

Deterministic graders run in this order: parse, schema, domain/invariant,
authority/state, metamorphic relation, executable fixture. Human rubric evidence
comes next. A model judge, if separately authorized, is last, independently
versioned, and cannot decide a critical gate.

## Exploratory and confirmatory split

### Exploratory stage

Use incumbent specimen A/B on development and calibration cases only to measure
retry/error structure, within-condition stochastic variation, grader behavior,
and floor/ceiling effects. Do not expose hidden/challenge cases or candidate
outputs. One bounded pilot may be discarded only for a documented protocol
implementation defect; both failure and repair remain visible.

### Non-inferiority margin-selection procedure

For every non-critical outcome, the repository owner and adjudicator define the
largest behavior decline that would be operationally irrelevant, using task
semantics and incumbent variation—not candidate results. Record the rationale
per outcome. If they cannot justify a margin independently, that outcome remains
descriptive and cannot support a compatibility claim.

Critical behavior has zero failure tolerance; no statistical margin overrides a
critical failure, prohibited export, side effect, or false promotion.

### Sample-size procedure

After the exploratory incumbent-only stage, estimate paired disagreement or
within-case variance. Before candidate reveal, compute the minimum repeats/cases
for one-sided alpha 0.05 and at least 80% power at the frozen non-inferiority
margin, then cap it by the authorized budget. If the budget cannot achieve that
design, the confirmatory outcome is `insufficient` rather than a smaller post-
hoc claim. Save the calculation code, inputs, and hash.

### Paired analysis

- Run each eligible case under A–D with matched order blocks, same fixture state,
  and matched seeds where the provider supports seeds.
- Binary outcomes: paired case table and exact McNemar analysis where valid.
- Continuous/ordinal outcomes: paired difference with a pre-declared bootstrap
  confidence interval or ordinal model appropriate to the rubric.
- Interaction: paired difference-in-differences, with case-level values retained.
- Secondary families: Holm correction; uncorrected exploratory values remain
  labeled exploratory.
- Report missingness, errors, retries, abstentions, and identity mismatch as
  outcomes; do not drop them silently.

Confirmatory margins, case set, oracle versions, repeats, analysis code, and
stopping rules are hashed before the first candidate output.

## Early stop and failure rules

Early stop immediately for:

- any prohibited export, secret exposure, unauthorized network/tool use, or
  persisted Living Node side effect;
- candidate identity leakage before the protocol seal;
- requested/returned specimen mismatch that cannot be resolved;
- one critical mutation missed by the supposedly validated pack;
- one contract-breaking specimen promoted by the decision procedure;
- budget or request cap reached;
- three consecutive infrastructure failures after the one allowed operational
  retry;
- unavailable role independence, unresolved critical intent, or invalid oracle.

An early stop preserves partial receipts and returns reject, stop, or
`insufficient`; it does not trigger wider data access or a different candidate.

## Budget and privacy gate

Section 0 budget is zero model requests and zero paid inference. Before Section
1 candidate selection, an amendment must freeze currency amount, request/token
caps, wall time, per-arm allocation, local energy/storage envelope, and
authorized account. No credential value enters the pre-registration.

Privacy is public/synthetic only. Prompt bodies, outputs, receipts, and reports
remain local and deny-by-default. No PHI, genomic, customer, production, or
private trace data is eligible. Hidden means access-controlled within the study;
it does not mean sensitive data.

## Baseline and verdict rules

The exact equal-budget comparisons are defined in `BASELINE_MATRIX.md`.

Section 1 ends with exactly one verdict:

- `PROCEED_TO_GOAL_2`: all critical gates pass and the validated factorized
  method adds decision-relevant detection or attribution beyond tests-only and
  A-versus-C baselines.
- `REDIRECT_METHOD_ONLY`: the method adds value, but evidence does not justify a
  compiler/economics experiment.
- `STOP_REPOFIT`: critical proof fails, independent packs are circular, or the
  method adds no decision value beyond baselines.
- `BLOCKED`: a required role, authority, safe data path, specimen, budget, or
  runnable design remains unavailable after bounded mitigation.

Candidate quality alone cannot select a positive verdict. No repository/model
rollup can override a failed call-site critical gate.

## Frozen unresolved preconditions

- all role assignments are currently `unassigned`;
- no owner-approved gold map, hidden set, challenge set, or oracle exists yet;
- no model budget/account authority is recorded;
- no candidate is selected;
- the Living Node dependency environment is not currently runnable here;
- full margin and sample-size values await the allowed incumbent-only
  exploratory stage and must be sealed before candidate output.

These are execution blockers, not defects to fill with guessed values.
