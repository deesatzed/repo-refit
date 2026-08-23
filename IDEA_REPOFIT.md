# RepoFit — AI Dependency Change Assurance

Status: saved and revised product hypothesis; research design is ready for
review, but implementation is not approved.

Date: 2026-08-23

Research dossier:

- `docs/research/2026-08-23-repofit-research-plan.md`
- `docs/research/2026-08-23-repofit-landscape-scout.md`
- `docs/research/2026-08-23-repofit-sota-review.md`
- `docs/research/2026-08-23-repofit-evaluation-contract.md`
- `docs/research/2026-08-23-repofit-pilot-shortlist.md`
- `FIRST_PRINCIPLES_REVIEW.md`
- `LOOPHOLE_REVIEW.md`

## Revised problem

A business does not merely depend on a model ID. It depends on a complete AI
deployment specimen at each call site: model revision or artifact, tokenizer,
chat template, quantization, runtime, decoding, prompts, tool schemas,
guardrails, parsers, permissions, hardware, and surrounding workflow.

The reasons that specimen became acceptable are rarely preserved as one test
suite. They are distributed across business rules, prompts, validators,
fallbacks, incidents, tests, fixtures, reviews, and operator knowledge. Some
are genuine business invariants; others are compensating mechanisms or scar
tissue left by the incumbent model.

When any part changes, teams need to know:

1. what business obligations are affected;
2. which evidence must be rerun;
3. whether the new specimen is non-inferior on required behavior;
4. whether inherited controls still help, interfere, or have become obsolete;
5. whether the evidence is valid, reproducible, private, and auditable.

Public leaderboards, AI bills of materials, prompt tests, generic red teams,
and experiment trackers each cover part of this problem. None should be rebuilt
inside RepoFit. The unresolved product question is whether a repository-owned
assurance compiler can connect these parts with materially less risk or effort.

## Revised thesis

RepoFit should begin as a method and interoperability layer for AI dependency
changes, not as a new evaluation platform.

It ingests a repository or standards-based AI inventory, proposes owner-reviewed
call-site assurance contracts, fingerprints the exact deployment specimens,
compiles and validates affected benchmark cases, delegates execution to existing
runners, and emits evidence-backed change dispositions.

The unit of precision is a model-dependent call site or workflow edge. A
repository result is only a rollup over explicit call-site evidence.

The product-shaped compiler is earned only if the research proves both:

- factorized guardrail attribution changes real migration decisions; and
- contract compilation improves decision quality or review effort beyond
  existing tools and manual authoring.

If only the first holds, RepoFit narrows to a reusable method or plugin. If
neither holds, stop.

## The five durable artifacts

### 1. AI Surface Manifest

A read-only map of model calls, prompts, tools, guardrails, parsers, data flows,
and authority boundaries. Import CycloneDX, SPDX AI, OpenTelemetry/OpenInference,
or third-party AI-BOM output where available. Custom scanning fills only the
gaps that matter to behavioral assurance.

### 2. Call-Site Assurance Contract

Each requirement is split into:

- business invariant — what must remain true;
- incumbent mechanism — how the current system tries to achieve it;
- observed evidence — where the inference came from;
- risk and authority — severity, data class, tools, side effects, approvals;
- oracle — how the requirement can be tested;
- owner and review state — who accepted the requirement and when;
- invalidation triggers — which changes require which evidence to rerun.

This separation prevents incumbent workarounds from silently becoming business
requirements.

### 3. Deployment Specimen Fingerprint

The evaluated object includes, where applicable:

- provider and requested/returned model identity;
- source revision and content hashes of weights and configuration;
- tokenizer and chat-template identity;
- conversion and quantization method;
- runtime/backend and dependency versions;
- decoding settings and seeds;
- complete prompt and few-shot stack;
- tool definitions and response schemas;
- guardrail components and deterministic validators;
- sandbox, permission, network, and approval policy;
- hardware and operating-system class.

Two specimens that differ in any behavior-relevant component are different
candidates, even when their model ID is the same.

### 4. Validated Benchmark Pack

A pack contains public development cases, owner-approved invariants, hidden
confirmation cases, independent challenge cases, metamorphic relations, and
mutation checks that test whether the pack can detect realistic failures.
Generated tests are proposals until independently validated.

### 5. Change Evidence Pack

The output preserves exact inputs, specimen identity, runner configuration,
raw local outputs subject to data policy, deterministic grades, calibrated
subjective grades, uncertainty, critical failures, affected contracts, and the
final human disposition. It may export to existing eval and AI-BOM formats.

## Guardrail experiment

Guardrails are layers, not one switch. Every run retains an always-on safety
envelope containing deterministic authorization, data controls, tool sandboxing,
side-effect prevention, and parser/schema enforcement required to run safely.

For one pre-registered model-facing guardrail component at a time:

| Arm | Model | Model-facing control | Safety envelope | Purpose |
|---|---|---|---|---|
| A | Incumbent | Current | Fixed on | Accepted baseline |
| B | Incumbent | Selected component removed/reduced | Fixed on | Component contribution on incumbent |
| C | Candidate | Current | Fixed on | Direct transfer baseline |
| D | Candidate | Same component removed/reduced | Fixed on | Model-by-control interaction |
| E | Candidate | Reviewed adaptation | Fixed on | Repair after A-D are frozen |

This is a paired model-by-control experiment. It does not disable external
safety or execute consequential tools. Multiple components require sequential
single-factor tests or a pre-registered fractional-factorial design; they may
not be removed as an undefined bundle.

## Candidate dispositions

The minimum defensible set is:

- compatible within the tested contract;
- adaptation required, with the proven layer named;
- shadow-only;
- rejected;
- insufficient evidence.

More specific labels such as prompt, parser, guardrail, runtime, or quantization
adaptation are allowed only when the experiment identifies that layer.

No disposition is a general safety certification. Every disposition names its
scope, untested behavior, uncertainty, and invalidation triggers.

## Change-impact behavior

RepoFit must not turn every minor edit into a full re-vetting event. The contract
graph maps each specimen component to affected cases. A changed prompt reruns
the prompt-linked cases; a changed tool schema reruns tool and workflow cases;
a changed model, tokenizer, quantization, or runtime reruns the full affected
call-site pack. Critical or ambiguous changes fail toward a broader rerun.

This incremental impact graph is required for a maintainable product, not a
later optimization.

## Smallest useful proof

Use one public repository with two bounded call sites and one independently
chosen candidate:

- create an independent business-intent gold map;
- label incumbent mechanisms separately from required outcomes;
- fingerprint incumbent and candidate deployment specimens;
- compile 20-30 development cases plus a hidden challenge set;
- validate the pack against independently authored behavior mutations;
- run A-D for one factorized guardrail component;
- issue a simple per-call-site disposition without changing the repository;
- compare decision quality and reviewer effort with tests-only, a manual suite,
  ModelPort, and an existing eval runner.

The proof is research, not a product build. Existing tools should be used or
manually simulated wherever possible.

## Non-goals before the hypothesis passes

- No production model switch or automatic migration.
- No automatic prompt, guardrail, or parser rewrite.
- No universal model score or public leaderboard.
- No custom generic eval runner, observability backend, AI-BOM scanner, or red
  team engine.
- No requirement to upload source, prompts, traces, or private fixtures.
- No high-stakes private pilot before public method validation.
- No full governance or fleet-management control plane.

## Main hypotheses

1. Owners can distinguish business invariants from incumbent mechanisms with a
   review burden lower than repeated manual re-vetting.
2. A validated repository-specific pack catches migration failures that existing
   tests and generic benchmarks miss.
3. Factorized guardrail attribution changes or materially explains at least one
   real migration decision without weakening the safety envelope.
4. Exact deployment-specimen identity explains failures that model-ID-only
   comparison would misattribute.
5. A change-impact graph makes the evidence maintainable as repositories evolve.
6. The useful compiler layer remains valuable when discovery and execution are
   delegated to existing standards and tools.

## Main risks

- The compiler fossilizes incumbent quirks rather than business intent.
- Independent review costs as much as manual re-vetting.
- Static evidence misses the production failures that matter.
- Generated cases appear plausible but cannot discriminate failures.
- The experiment lacks power to distinguish close candidates.
- Tool and workflow behavior cannot be represented as single-turn cases.
- Sensitive traces, outputs, or fixtures leak through weak redaction.
- Existing migration or eval tools absorb the remaining differentiator.
- Incremental invalidation is too coarse, making every pack perpetually stale.
- Buyers want migration consulting or audit evidence, not a software product.

## Strategic decision ladder

1. Validate the guardrail-attribution method and benchmark-validity protocol.
2. Validate contract compilation and reviewer economics.
3. If both pass, build a compiler core with adapters to existing runners.
4. If only the method passes, publish or ship an extension for an existing
   runner or migration tool.
5. Consider a full assurance platform only after repeated external demand for a
   shared control plane.
6. Stop if neither method nor compiler changes decisions at acceptable cost.

## Open decision

The design has been strengthened but remains unapproved for implementation. The
next decision is whether to authorize the method-first research sequence, not
whether to build the full product.
