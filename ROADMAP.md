# RepoFit Roadmap

Date: 2026-08-23

Status: program roadmap. Only the root `GOAL.md` is active. Every later
`goals/*/GOAL.md` file is a non-authorizing successor contract until promoted
by the preceding section's recorded verdict.

## Program outcome

Determine, with evidence, whether RepoFit should become:

1. no product;
2. a guardrail-attribution and benchmark-validation method/plugin;
3. a repository-owned AI dependency assurance compiler with existing-runner
   adapters; or
4. eventually, a broader assurance control plane after independent demand.

The roadmap is gate-driven rather than date-driven. A later section cannot
repair a failed earlier hypothesis by adding more product scope.

## Authority model

- Active contract: `GOAL.md`.
- Successor contracts: `goals/01-*` through `goals/06-*`.
- A successor becomes active only when the prior section writes its exact
  promotion verdict into `DECISIONS.md`, updates `PROGRESS.md` and
  `TASK_QUEUE.md`, and replaces or explicitly redirects the root `GOAL.md`.
- Running a successor goal directly before promotion is out of scope.
- `ROADMAP.md` sequences work but does not itself authorize implementation,
  paid inference, production changes, private-data use, or deployment.

## Section map

| Section | Contract | Purpose | Product code? | Promotion evidence |
|---|---|---|---|---|
| 0 | `GOAL.md` | Freeze research governance, need evidence, schemas, data rules, and Living Node pre-registration | No | `PROCEED_TO_GOAL_1`, `REDIRECT_METHOD_ONLY`, `STOP_REPOFIT`, or `BLOCKED` |
| 1 | `goals/01-method-proof/GOAL.md` | Prove or falsify the factorized assurance method on two Living Node call sites | Only test adapters/fixtures needed to run existing tools | `PROCEED_TO_GOAL_2`, `REDIRECT_METHOD_ONLY`, `STOP_REPOFIT`, or `BLOCKED` |
| 2 | `goals/02-compiler-economics/GOAL.md` | Test contract-compilation value, reviewer economics, scar-tissue rate, and 20-plus-surface scaling | No production compiler; wizard-of-oz allowed | `PROCEED_TO_GOAL_3`, `SHIP_METHOD_ONLY`, `STOP_REPOFIT`, or `BLOCKED` |
| 3 | `goals/03-compiler-alpha/GOAL.md` | Build the minimal local compiler and evidence core only after both hypotheses pass | Yes, bounded alpha | `PROCEED_TO_GOAL_4`, `REDIRECT_TO_LIBRARY`, `STOP_REPOFIT`, or `BLOCKED` |
| 4 | `goals/04-runtime-interop/GOAL.md` | Add standards, runner, Hugging Face, hosted, and MLX deployment-specimen interoperability | Yes | `PROCEED_TO_GOAL_5`, `LIMIT_TO_SINGLE_RUNNER`, `STOP_REPOFIT`, or `BLOCKED` |
| 5 | `goals/05-workflow-assurance/GOAL.md` | Validate dynamic traces, multi-turn/tool workflows, incremental invalidation, and CAM_CAM negative control | Yes, if prior gates pass | `PROCEED_TO_GOAL_6`, `LIMIT_TO_STATIC_CALLSITES`, `STOP_REPOFIT`, or `BLOCKED` |
| 6 | `goals/06-high-stakes-release/GOAL.md` | Run controlled high-stakes/public-fixture validation and independent release-readiness review | No clinical logic; release hardening only | `RELEASE_CANDIDATE`, `METHOD_RELEASE_ONLY`, `RESEARCH_COMPLETE_NO_RELEASE`, or `BLOCKED` |

## Dependency flow

```text
Section 0: need + governance + pre-registration
    |
    v
Section 1: assurance method proof
    |---------------------------> method-only release path
    v
Section 2: compiler value + reviewer economics
    |---------------------------> stop or method-only path
    v
Section 3: compiler alpha
    v
Section 4: runner + HF/MLX + standards interoperability
    v
Section 5: dynamic workflows + change impact + mature control
    v
Section 6: high-stakes bounded validation + independent release review
```

## Section 0 — Research readiness and need gate

### Question

Is there enough repository, incident, market, and operator evidence to justify a
controlled method experiment, and can that experiment be pre-registered without
unsafe data or circular proof?

### Required outputs

- stratified local portfolio census;
- public incident and migration evidence ledger;
- buyer/operator research protocol and any available interviews clearly
  separated from desk research;
- data classification and export policy;
- role-separation registry;
- draft canonical schemas for Call-Site Assurance Contract and Deployment
  Specimen Fingerprint;
- frozen Living Node gold-map, challenge-set, baseline, guardrail-factor, and
  statistical protocols;
- one exact section verdict.

### Forbidden shortcuts

- no RepoFit product code;
- no candidate model selection before the invariant and analysis plan freeze;
- no live/paid inference;
- no private traces or eMedGen data;
- no novelty claim from a feature conjunction.

## Section 1 — Method-first proof

### Question

Does a validated private benchmark plus a factorized model-by-control experiment
change or materially explain a real migration decision beyond tests-only and
incumbent-versus-candidate comparison?

### Required proof

- all critical gold surfaces found;
- independent critical behavior mutations detected or honestly returned as
  insufficient evidence;
- safety envelope fixed in A-D;
- one selected model-facing control altered consistently in B/D;
- exact incumbent/candidate specimen receipts;
- frozen paired uncertainty analysis;
- no false promotion;
- one section verdict.

## Section 2 — Compiler economics and scaling

### Question

Can a compiler proposal recover business intent without fossilizing incumbent
mechanisms, and does it improve decision quality or total reviewer effort?

### Required proof

- equal-budget comparison against manual, PromptPex/eval-runner, ModelPort, and
  tests-only baselines;
- independent participants who did not author the gold map;
- critical-invariant recall, proposal precision, scar-tissue rate, and total
  person-time;
- one small repository and one 20-plus-surface scaling target;
- controlled change-impact selection test;
- one section verdict.

## Section 3 — Minimal compiler alpha

### Question

Can the proven method be implemented as a small, local, runner-neutral compiler
without rebuilding inventory, observability, or generic eval platforms?

### Minimum product slice

- AI inventory import plus deterministic evidence gaps;
- Call-Site Assurance Contract schema and review state;
- content-bound Deployment Specimen Fingerprint;
- validated benchmark-pack schema;
- A-D/E experiment specification;
- evidence receipts and bounded dispositions;
- Change Impact Graph;
- one existing-runner adapter;
- local CLI/library interface;
- portable tests and explicit error states.

## Section 4 — Runtime and standards interoperability

### Question

Can one canonical assurance contract drive more than one existing runner and
represent hosted and local/MLX specimens without loss or false equivalence?

### Required integrations

- CycloneDX/SPDX AI inventory import/export or a documented loss map;
- Inspect AI adapter as the leading complex-runner candidate;
- Promptfoo or Pydantic Evals secondary adapter;
- OpenTelemetry/OpenInference evidence import under explicit data policy;
- Hugging Face new-model intake;
- revision-pinned MLX artifact or conversion path on a normal Metal host;
- content verification of large weights and converted artifacts;
- requested/returned hosted-model identity where available.

## Section 5 — Workflow assurance and mature control

### Question

Does RepoFit remain useful for multi-turn, tool-using, dynamically routed, and
already well-evaluated systems?

### Required proof

- multi-level unit/component/end-to-end workflow cases;
- sandboxed tool approval and side-effect controls;
- optional redacted dynamic evidence with measured incremental value;
- sound change-impact invalidation under controlled mutations;
- CAM_CAM result under a pre-registered materiality rule and independent
  adjudication;
- no claim that sampled traces establish full runtime coverage.

## Section 6 — High-stakes bounded validation and release readiness

### Question

Is the method and product evidence strong enough for a limited release, while
remaining honest about privacy, provider opacity, rare failures, and non-covered
high-stakes behavior?

### Required proof

- eMedGen or equivalent uses public/synthetic fixtures only unless separate
  legal/compliance and data authorization exists;
- no clinical, genomic, legal, or treatment logic is invented;
- independent security, privacy, provenance, benchmark, and release review;
- install/upgrade/rollback documentation;
- reproducible clean-environment verification;
- an explicit limited release claim or no-release verdict.

## Cross-section invariants

- Local-first and deny-by-default export.
- Exact evidence labels: fixture, synthetic, smoke, live, shadow, or production.
- Deterministic and executable oracles before model judges.
- No aggregate score can override a critical gate.
- No AI-generated case becomes admission truth without independent validation.
- No external safety, authorization, data, or side-effect control is ablated.
- Quantization, tokenizer, runtime, prompt, guardrail, and tool changes create
  distinct behavior-relevant specimens or explicit invalidation events.
- Current Model Lab is a reusable candidate-intake substrate, not proof that the
  RepoFit compiler or evaluation engine exists.
- Dirty worktrees and missing live proof remain visible.
- No later section may relabel a failed earlier result as success.

## Promotion procedure

At the end of each section:

1. run every goal proof command;
2. write raw outputs and hashes into the section artifact directory;
3. update `PROGRESS.md` with verified, blocked, and unverified results;
4. append the exact verdict and its evidence to `DECISIONS.md`;
5. update `TASK_QUEUE.md` so only one section is active;
6. promote exactly one successor or choose a narrow/stop path;
7. update root `GOAL.md` before any successor work begins.

## Roadmap completion

The program is complete when it reaches one evidence-supported terminal state:

- `STOP_REPOFIT`;
- `METHOD_RELEASE_ONLY`;
- `RESEARCH_COMPLETE_NO_RELEASE`; or
- a bounded `RELEASE_CANDIDATE` whose claims match the proof actually run.
