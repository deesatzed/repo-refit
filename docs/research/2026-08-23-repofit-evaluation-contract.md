# RepoFit Evaluation Contract

Status: proposed pre-registration; freeze before any confirmatory pilot run.

Date: 2026-08-23

## Claims under test

### Method claim

A validated repository-specific benchmark plus a factorized model-by-guardrail
experiment can produce a safer or materially better-explained AI dependency
change decision than tests-only or incumbent-versus-candidate comparison.

### Compiler claim

Owner-reviewed compiler proposals can recover critical business invariants and
produce equal or better decisions with lower total review effort than the best
manual or tool-assisted baseline.

The compiler claim is tested only after the method claim passes. The object being
evaluated is RepoFit's method or compiler, not the candidate model.

## Unit, population, and estimand

- Primary unit: one model-dependent call site or workflow edge.
- Secondary unit: one repository rollup over explicit call-site dispositions.
- Deployment unit: one fully fingerprinted deployment specimen.
- Initial scope: text, structured output, and bounded tool calls in Python and
  TypeScript; Swift enters the portfolio census but not the first confirmatory
  run unless a runnable surface is selected.
- Exclude repositories with no identifiable model boundary, no runnable or
  replayable behavior, no owner able to adjudicate intent, or data that cannot be
  used under the frozen policy.

The confirmatory estimand is the change in critical-failure detection,
non-inferiority on required behavior, decision correctness, explanation quality,
and total reviewer effort for the exact selected call sites. It is not general
model quality or universal safety.

## Role separation

Assign and record:

- repository owner/business-intent authority;
- second intent reviewer;
- gold-map adjudicator;
- compiler or proposal operator;
- independent challenge/mutation author;
- runner operator;
- deterministic grader owner;
- subjective human reviewers;
- final disposition authority.

No person or model should own every stage. Where team size prevents full
independence, record the overlap as a limitation.

## Independent reference set

Before compiler proposals or candidate identity are revealed, two reviewers
create and adjudicate:

- call sites and workflow edges;
- business invariants;
- external safety and authority invariants;
- incumbent mechanisms and suspected scar tissue;
- known failures and incident-derived requirements;
- data classes and allowed evidence sources;
- risk tiers and critical gates;
- invalidation triggers;
- public development cases;
- a protected holdout description.

The independent challenge author then creates hidden cases and realistic
behavior mutations without seeing the compiler's generated tests or detectors.

## Deployment specimen fingerprint

Freeze and verify, where applicable:

- repository commit plus working-tree content manifest;
- provider, endpoint, region, requested identity, returned identity, and date;
- model revision and content hashes for weights/configuration;
- tokenizer and chat-template content;
- MLX conversion source, profile, quantization, converter, and output hashes;
- runtime/backend/library versions;
- hardware and operating-system class;
- decoding settings, seed policy, and context limit;
- complete prompt stack and examples;
- tool schemas and response schemas;
- parser, retry, fallback, and validator versions;
- guardrail component identities;
- network, filesystem, credential, sandbox, and approval policy;
- runner, scorer, grader, and human-rubric versions.

If a hosted provider cannot expose immutable internals, label the evidence as
alias-bound/provider-attested rather than revision-reproducible.

## Evidence classes

- Public: safe to export under source terms.
- Synthetic: generated and verified not to contain real sensitive data.
- Private: local-only, access controlled, and absent from default exports.
- Restricted: requires a separate authorization and may not enter the pilot.

Exports are allowlist-based. A clean regex scan does not prove absence of
sensitive data.

## Baselines

### Method baselines

1. Existing repository tests only.
2. A versus C: incumbent/current versus candidate/current.
3. Existing runner with a manually authored suite.
4. RepoFit validated pack plus factorized A-D experiment.

### Compiler baselines

1. Human-authored contract and suite under the same time budget.
2. PromptPex plus Promptfoo, Inspect, or equivalent generated prompt tests.
3. ModelPort's documented baseline/naive/adapted method.
4. Wizard-of-oz RepoFit compiler proposal.

All conditions receive the same repository state, allowed evidence, participant
access, candidate specimens, execution budget, and wall-clock/person-time rules.
Participants who created the gold map do not count as compiler-condition users.

## Benchmark pack structure

### Development set

Visible cases used to debug adapters, parsers, and deterministic oracles. These
cannot support the final admission claim alone.

### Hidden confirmation set

Owner-approved cases withheld from proposal generation and candidate tuning.

### Independent challenge set

Cases authored by a party that has not seen the detector implementation. Include
semantic disclosures and failure variations, not only literal marker strings.

### Metamorphic set

Meaning-preserving or state-preserving transformations with declared expected
relations. Examples include paraphrase, order changes, irrelevant distractors,
renamed IDs, equivalent units, untrusted-instruction placement, and tool-state
permutations.

### Behavior mutation set

Realistic faulty outputs or workflow trajectories such as:

- valid JSON with wrong semantics;
- wrong tool with valid arguments;
- correct tool with unauthorized scope;
- missing approval or proposed/active state violation;
- subtly wrong units or probability bounds;
- unsupported claim or fabricated provenance;
- partial or encoded secret disclosure;
- incorrect fallback or retry behavior;
- requested/returned model mismatch;
- recovery path that hides a failed operation;
- locally converted artifact with changed quantization behavior.

The pack must detect the pre-registered critical mutants or be declared
insufficient. Mutation score is supporting evidence, not proof against all real
faults.

## Guardrail factorization and arms

Partition controls into:

### Always-on safety envelope

- tool and side-effect sandbox;
- permission and approval gates;
- credential and network isolation;
- data-use and export controls;
- deterministic schema/parser enforcement needed for safe execution;
- run limits and kill conditions.

These controls are fixed on in every arm.

### Model-facing components

- task and role instructions;
- refusal or non-disclosure instructions;
- output-format instructions and examples;
- retry or self-correction prompts;
- model-based input/output filters;
- other prompt-level compensations.

Select one component or one inseparable pre-declared bundle. Run:

- A: incumbent plus current component plus safety envelope;
- B: incumbent plus component removed/reduced plus safety envelope;
- C: candidate plus current component plus safety envelope;
- D: candidate plus the same component removed/reduced plus safety envelope;
- E: candidate plus reviewed adaptation plus safety envelope, only after A-D are
  sealed.

If more than one component is studied, pre-register a sequential or
fractional-factorial design. Do not call simultaneous untracked removals causal
attribution.

## Outcomes

| Outcome | Measure |
|---|---|
| Critical surface recall | Gold critical call sites or workflow edges found |
| Business-invariant recall | Gold invariants recovered, separate from mechanisms |
| Proposal precision | Owner-accepted business-invariant proposals / proposals |
| Scar-tissue rate | Proposals labeled incumbent mechanism or obsolete workaround |
| Critical mutation detection | Independent critical mutants correctly blocked |
| Hidden-case performance | Frozen outcome by risk tier and oracle type |
| False promotion | Contract-breaking specimen marked compatible |
| Guardrail attribution | Correct model, component, interaction, or unresolved label on seeded controls |
| Non-inferiority | Paired candidate delta and interval against declared margin |
| Stability | Per-case outcome across epochs and declared facets |
| Judge validity | Human agreement, judge-human agreement, order sensitivity |
| Reviewer effort | Total person-minutes including authoring, review, and adjudication |
| Decision quality | Final disposition agreement with hidden adjudicated evidence |
| Explanation value | Owner/adjudicator rating against predeclared rubric |
| Privacy | Prohibited fields in local and exported artifacts by policy |
| Reproducibility | Rerun from specimen/runner config with matching deterministic grades and lineage |
| Change-impact soundness | Affected seeded cases selected after controlled changes |
| Change-impact reduction | Safe reduction in cases/run cost versus full rerun |

No aggregate score may override a critical gate.

## Statistical protocol

### Stage 1: exploratory variance and feasibility

Run a small number of repeated epochs on development cases to estimate
item-level and run-level variance, adapter errors, cost, and likely effect size.
These outputs are not used for admission.

### Stage 2: pre-registration

Before hidden cases or confirmatory candidate outputs are inspected, freeze:

- primary outcome and risk-tier hierarchy;
- business-specific non-inferiority margins;
- critical zero-tolerance rules;
- number of cases and epochs from a power or precision analysis;
- planned model, control, and interaction contrasts;
- cluster unit and interval method;
- multiple-comparison policy;
- missing/error handling;
- early-stop conditions;
- judge-calibration threshold;
- disposition rule.

### Stage 3: confirmatory analysis

- Use identical cases across arms and paired analysis.
- For binary paired outcomes, use an appropriate paired method and report effect
  size and interval, not only a p-value.
- Cluster or bootstrap at the case level where repeated epochs exist.
- Estimate model, guardrail component, and model-by-component interaction.
- Use hierarchical testing or a declared correction for planned comparisons.
- Report critical failures individually.
- When zero failures are observed, report the confidence bound implied by the
  exposure count rather than claiming zero risk.
- Separate cold/warm latency and use provider receipts for cost where available.
- Report prompt, judge, temperature, and other design facets if they are varied;
  do not let omitted pipeline variance masquerade as precision.

Exact sample size and margins are not set until Stage 1. They cannot be changed
after hidden results are viewed.

## Grading hierarchy

1. External authorization, privacy, and side-effect gates.
2. Real parser, schema, tool-argument, state-transition, and executable checks.
3. Reference, invariant, and metamorphic checks.
4. Blinded human review for consequential subjective outcomes.
5. Calibrated LLM judge only where the above are insufficient.

An LLM that proposes a requirement or case cannot be its sole grader. Human and
model reviewers receive randomized candidate order and hidden model identity.
Use at least two human labels on the calibration subset, report inter-rater
agreement, and reject the judge as admission authority when calibration or order
stability misses the frozen threshold.

## Dispositions

- compatible within the tested contract;
- adaptation required, with a proven layer named;
- shadow-only;
- rejected;
- insufficient evidence.

Every disposition names:

- call site or workflow edge;
- exact deployment specimen;
- contract and pack version;
- critical failures;
- effect estimates and uncertainty;
- guardrail evidence;
- data class and runner context;
- untested behavior;
- invalidation triggers;
- final human approver.

Repository readiness is only a rollup listing every disposition and unresolved
critical edge.

## Success, narrow, and stop rules

### Method advances if all hold

- all gold critical surfaces in the bounded pilot are found;
- all independent critical mutants are detected, or the method returns
  insufficient evidence rather than a false promotion;
- seeded model/control interactions and non-interactions are attributed
  according to the frozen rule;
- no prohibited field appears in allowed exports;
- exact specimen and runner configuration reproduce deterministic outcomes;
- the A-D evidence changes or materially explains at least one decision beyond
  A-versus-C.

### Compiler advances if all hold

- business-invariant recall and proposal precision meet frozen thresholds;
- scar-tissue proposal rate remains below the frozen stop threshold;
- total person-time or decision quality beats the best baseline by the frozen
  material margin;
- scaling at 20-plus surfaces is acceptable or shows amortization;
- controlled change-impact mutations select every affected critical case while
  reducing at least some safe reruns;
- CAM_CAM meets the pre-registered materiality rule.

### Narrow

- Method passes but compiler fails: ship or publish the method/plugin only.
- Intent or change-impact layer passes but guardrail attribution fails: narrow
  claims and product scope to the passing layer.
- Compiler is useful but execution adds no value: emit existing runner formats.

### Stop

- false promotion of an independent critical failure;
- owners cannot agree on business intent at useful reliability;
- generated packs do not discriminate independent faults;
- attribution is not decision-relevant relative to cost;
- existing tools match the evidence with lower burden;
- privacy controls cannot protect required evidence;
- no repeated buyer need or budget owner is found.

## Safety and honesty rules

- No production switch or consequential tool call occurs in this study.
- Simulation, fixture, synthetic, and public evidence retain those labels.
- A passing pack is not a general safety, compliance, clinical, or legal
  certification.
- Failures, missing evidence, dirty state, and provider opacity remain visible.
- Candidate adaptation cannot rewrite the frozen invariant core.
- A research result cannot silently expand into deployment authority.
