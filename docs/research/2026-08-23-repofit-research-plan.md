# RepoFit Research Plan

Status: revised research plan for review. Product design and implementation are
not approved.

Date: 2026-08-23

## Decision this research must support

Decide among four outcomes:

1. stop;
2. publish or ship only a guardrail-attribution and benchmark-validation method;
3. build a repository-owned assurance compiler that interoperates with existing
   scanners and eval runners;
4. defer a full assurance platform until external demand proves that a shared
   control plane is necessary.

The research must not assume that the compiler or standalone product is already
the answer.

## Revised claim under test

Repository-specific AI dependency changes can be admitted more safely or with
less defensible review effort when teams use:

- owner-approved business invariants separated from incumbent mechanisms;
- an exact deployment-specimen fingerprint;
- a benchmark pack validated against hidden and mutated failures;
- a factorized model-by-guardrail experiment with safety controls held fixed;
- a change-impact graph and portable evidence receipts.

This claim contains separable hypotheses. Each must be measured separately.

## Research questions

### Need and buyer

1. How often do teams change models, prompts, guardrails, runtimes,
   quantization, or tool schemas in ways that require re-vetting?
2. What was the last expensive incident or migration, what evidence was missing,
   and what did it cost in time, delay, risk, or outside expertise?
3. Is the primary job selection, migration safety, audit evidence, local privacy,
   change impact, or knowledge retention?
4. Who performs the work, who approves it, and who owns the budget?
5. Are current tests, ModelPort, Promptfoo, Inspect, observability platforms, or
   consulting already good enough?

### Method

6. Can owners distinguish business invariants from incumbent scar tissue
   reliably enough to prevent compatibility from becoming imitation?
7. Does factorized guardrail attribution change or materially explain a
   migration decision beyond incumbent-versus-candidate comparison?
8. Can a repository-specific pack detect independently authored critical
   behavior mutations and hidden cases?
9. Does the full deployment-specimen identity prevent a false equivalence or
   correct a diagnosis?
10. Which tasks require multi-turn simulation or dynamic traces rather than
    static call-site cases?

### Product and maintenance

11. Does compiler-assisted contract proposal improve decision quality or total
    person-time versus the best manual/tool baseline?
12. Does review effort amortize across similar call sites and repositories?
13. Can a sound change-impact graph reduce reruns without skipping critical
    evidence?
14. Can private packs remain local and still interoperate with existing runners,
    AI-BOM formats, and telemetry conventions?
15. Does RepoFit add material evidence in a repository that already has a mature
    benchmark?

## Research governance before any model runs

Create and freeze:

- allowed repositories and evidence classes;
- source revisions or content manifests;
- data classification, retention, access, and deletion policy;
- roles for owner, gold-map reviewer, compiler operator, challenge author,
  runner, grader, and adjudicator;
- candidate eligibility rules and spend limits;
- deployment-specimen schema;
- factorized guardrail component selected for the pilot;
- exploratory versus confirmatory data split;
- success, narrow, and stop rules from the evaluation contract.

The candidate identity remains hidden until the invariant core, challenge
construction protocol, and analysis plan are frozen.

## Workstreams

### 1. Buyer and incident discovery

Interview 12-15 participants across four groups:

- maintainers who completed or abandoned a model migration;
- maintainers of AI applications who have not migrated;
- platform, security, compliance, or application leaders who approve changes;
- consultants or internal experts who currently perform re-vetting.

Reconstruct the last real incident before describing RepoFit. Record frequency,
severity, elapsed and person-time, data constraints, approval evidence, current
tools, budget owner, willingness to pay, and explicit reasons not to buy.

Pre-register stop signals, such as no repeated incident pattern, no identifiable
budget, or satisfaction with existing tools. Do not infer market prevalence from
participants selected only because they migrated.

Output: jobs-to-be-done ranking, actor/buyer map, current workaround matrix,
price and adoption evidence, and disconfirmation log.

### 2. Portfolio need census

Select 10-15 owned repositories using a stratified sample:

- simple prompt and parser;
- structured output and provider fallback;
- tool calling or side effects;
- multi-turn or agent workflow;
- mature benchmark;
- privacy or safety critical;
- local open-model or MLX deployment;
- at least one TypeScript and one Swift surface if available.

Ingest metadata from existing AI-BOM tools where practical, then perform a
bounded deterministic gap scan. Record call sites, workflow edges, prompts,
parsers, schemas, retries, tools, authority, tests, incidents, receipts,
guardrails, model/runtime configuration, and dynamic evidence availability.

Do not copy private payloads into the dossier.

Output: model/AI-dependency census, source coverage, recurring-needs taxonomy,
and static-evidence blind spots.

### 3. Independent intent maps

For three repositories, two independent reviewers create a hidden reference:

- call sites and workflow edges;
- business invariants;
- safety and authority invariants;
- incumbent mechanisms and likely scar tissue;
- known critical failures;
- acceptable evidence and data classes;
- risk tiers and invalidation triggers.

Adjudicate disagreements before revealing compiler proposals or candidate
identity. Measure reviewer agreement as evidence about whether the contract
concept itself is stable.

Output: independent gold map, agreement, unresolved intent, and a protected
holdout set.

### 4. Method-first Living Node experiment

Use the two bounded Living Node Swarm call sites. Before any compiler build:

1. fingerprint the incumbent deployment specimen;
2. create 20-30 public development cases;
3. have an independent reviewer author hidden challenge cases and behavior
   mutations;
4. validate deterministic oracles and mutation detection;
5. factor one model-facing guardrail component;
6. retain the external safety envelope in all arms;
7. run A-D on one incumbent and one eligible candidate using an existing runner;
8. allow Arm E only after A-D results and analysis are sealed;
9. compare the explanation and disposition with tests-only and A-versus-C.

This phase tests the method. Contract proposals may be manually simulated so the
study does not require building the product whose value is being tested.

Output: first validated pack, factorized attribution result, specimen receipts,
uncertainty report, and method go/stop decision.

### 5. Compiler-value experiment

Only if the method phase passes, compare five conditions under equal evidence,
participant availability, and time budget:

1. repository tests only;
2. manual contract and suite authoring;
3. PromptPex plus Promptfoo, Inspect, or equivalent;
4. ModelPort's migration and benchmark method;
5. a wizard-of-oz RepoFit compiler proposal.

Use independent participants who did not build the gold map. Record all
person-time, rejected proposals, adjudication, missing critical requirements,
decision confidence, and false assurance. Run on one small repository and one
repository with at least 20 model-dependent surfaces to expose scaling cost.

Output: incremental decision value, critical recall, reviewer burden curve,
and whether a compiler is justified.

### 6. Mature-benchmark negative control

Before inspecting CAM_CAM, pre-register:

- the evidence categories RepoFit claims can add;
- a materiality rule;
- an adjudicator independent of the proposal;
- the result that counts as duplication.

Use a frozen commit plus a separate content manifest for any allowed working-tree
state. Research stays read-only and does not disturb user changes.

Output: standalone-product support or a formal narrowing result.

### 7. New-model and MLX specimen path

Query recently created or updated Hugging Face text-generation models using the
Hub API. Apply eligibility before quality testing:

- architecture and tokenizer/chat-template compatibility;
- declared license and gated status;
- remote-code requirement;
- parameter count and memory estimate for the M4 host;
- exact source revision and artifact files;
- existing MLX artifact provenance or conversion feasibility;
- model-card limitations and available safety information.

Prefer a revision-pinned existing MLX artifact. Otherwise use the official
MLX-LM conversion path in a normal Metal-capable host process. Fingerprint the
source and converted artifacts, converter/runtime versions, quantization, chat
template, decoding, and hardware. Treat each quantization profile as a separate
specimen and run the same affected contract pack.

The current Codex process cannot establish live MLX proof.

Output: reproducible candidate-intake receipt and at least one host-run specimen
comparison if separately authorized.

### 8. Dynamic and multi-turn evidence

After static public proof, test whether optional redacted traces, issue history,
or incidents add material requirements or cases. For agents, compare component
evals with end-to-end simulations that inspect tool choices, intermediate state,
approval, and recovery behavior.

Output: measured value and privacy cost of dynamic evidence, not a default
requirement for continuous surveillance.

### 9. Later high-stakes validation

Use eMedGen only after the public method, privacy controls, and pack-validation
gates pass. Start with public or synthetic fixtures. No personal, clinical, or
genomic data enters the pilot without a separate scope and legal/compliance
review.

Output: evidence about high-stakes usefulness without treating a synthetic or
public-fixture run as clinical validation.

## Recommended technology strategy

| Need | Preferred approach | Build or reuse |
|---|---|---|
| AI inventory | Import CycloneDX/SPDX and existing AI-BOM output; deterministic gap scan | Reuse first |
| Contract schema | Intent/mechanism/evidence/risk/oracle/invalidation graph | Build only if method passes |
| Eval execution | Inspect AI for complex tasks; Promptfoo and Pydantic adapters; native tests | Reuse |
| Agent simulation | Inspect tasks or LangWatch/LangSmith scenario adapters | Reuse |
| Security probing | garak/NeMo and repository-specific challenge packs | Reuse plus custom cases |
| Benchmark validation | hidden cases, mutation tests, metamorphic relations | Build protocol and adapters |
| Statistics | paired non-inferiority, clustered intervals, interaction analysis | Use mature statistical libraries |
| Runtime evidence | optional OpenTelemetry GenAI/OpenInference spans | Reuse selectively |
| New models | `huggingface_hub.HfApi` plus policy filters | Reuse current Model Lab |
| Apple Silicon | MLX-LM artifact or conversion in host process | Reuse current seams, strengthen identity |
| Receipts | canonical JSON/JSONL plus runner-native logs and Markdown | Build thin provenance layer |
| Standards export | CycloneDX/SPDX, Promptfoo/Inspect/Pydantic adapters | Build adapters only |

## Decision tree

### Method passes, compiler passes

Build the compiler-plus-interoperability product. Keep execution external and
make the change-impact graph part of the first product slice.

### Method passes, compiler fails

Ship the factorized guardrail and benchmark-validation protocol as an extension,
skill, or contribution to an existing runner or migration tool.

### Method fails, compiler appears useful

Narrow to intent recovery, specimen attestation, or change-impact evidence only;
do not claim guardrail attribution.

### Both fail

Stop RepoFit as a product and preserve the research artifacts as reusable
methods for Model Lab or existing repositories.

## Go, narrow, and stop gates

Advance the method only if:

- every gold critical call site in the small pilot is found;
- every independent critical behavior mutation is blocked or the pack is
  explicitly declared insufficient;
- the guardrail experiment correctly distinguishes seeded interactions and
  seeded non-interactions under the frozen safety envelope;
- privacy export checks find no prohibited field;
- the result is reproducible from exact specimen and runner configuration;
- attribution changes or materially explains at least one decision.

Advance the compiler only if:

- critical business-invariant recall is at least the pre-registered threshold;
- accepted-proposal precision and total reviewer time beat the best baseline or
  decision quality improves by a pre-registered material amount;
- incumbent-artifact proposals stay below the stop threshold;
- reviewer effort amortizes or remains acceptable at 20-plus call sites;
- the change-impact graph reduces reruns without missing seeded affected cases;
- CAM_CAM yields material new evidence under the pre-registered rule.

Stop or narrow if:

- independent mutations expose weak pack discrimination;
- owners cannot agree on business intent;
- factorized attribution adds cost without changing explanation or disposition;
- mature existing tools reproduce the result with less setup;
- privacy controls exclude the evidence buyers actually need;
- there is no repeated buyer incident, budget owner, or willingness to pay.

Exact numerical thresholds are defined in the frozen evaluation contract after
the exploratory variance and reviewer pilot. They must not be invented after
seeing candidate results.

## First sequence

1. Freeze roles, data policy, specimen schema, and evaluation contract.
2. Run buyer discovery and the stratified portfolio census in parallel.
3. Create the independent Living Node intent map and challenge set.
4. Execute the method-first experiment using an existing runner.
5. Stop, narrow, or proceed to the compiler-value experiment.
6. Use CAM_CAM as the pre-registered mature negative control.
7. Add HF/MLX specimen testing in a normal host process if authorized.
8. Test dynamic evidence before any high-stakes private pilot.

## Current limitations

- The broad GitHub code-search quota was exhausted during the initial scout; the
  local representative sample is verified, but the full portfolio census is not.
- Product and repository claims in the landscape are not independent validation.
- CodeAssay and several 2026 method papers are recent research, and at least one
  is a preprint; they support methods, not product guarantees.
- The current Model Lab has candidate intake and local generation foundations,
  but not the RepoFit compiler, runner orchestration, grading, sandbox,
  statistics, or change-impact graph.
- No live candidate model, paid benchmark, MLX conversion, or production
  migration was performed in this review.
