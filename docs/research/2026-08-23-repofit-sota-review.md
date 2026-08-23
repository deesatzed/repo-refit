# RepoFit SOTA and Future-Proofing Review

Date: 2026-08-23

Status: current research snapshot. Product claims remain hypotheses until the
pilot contract is executed.

## Executive conclusion

The original plan was not the best available design. It treated repository
surface discovery, a model ID, one minimal-guardrail condition, and a small set
of generated cases as more decisive than current evidence supports.

The strongest available design is a staged AI dependency change-assurance
method with a backend-neutral compiler option:

1. import or supplement existing AI inventories;
2. separate business intent from incumbent mechanisms;
3. fingerprint the full deployment specimen;
4. validate the benchmark with hidden, metamorphic, and mutation-based tests;
5. retain an always-on safety envelope while factorizing model-facing controls;
6. use paired uncertainty and pre-registered non-inferiority gates;
7. delegate execution, simulation, red teaming, and telemetry to existing tools;
8. maintain evidence through a change-impact graph;
9. earn a standalone product only after method and buyer evidence pass.

## Unmet needs the design should target

### 1. Intent recovery, not asset discovery

AI-BOM scanners can increasingly inventory models, prompts, agents, tools,
guardrails, secrets, and data assets. The harder need is recovering which
behaviors are true business obligations, which are safety or authority
boundaries, and which are merely incumbent compensation.

### 2. Change admission, not model ranking

The decision is whether an exact candidate configuration is non-inferior on
required behavior and acceptable on critical risk, latency, cost, and local
resource constraints. Public benchmark rank is supporting metadata only.

### 3. Benchmark assurance

Automatically generated tests can be superficial. Teams need evidence that the
private benchmark detects realistic failures, uses audited reference truth, and
has protected confirmation cases.

### 4. Guardrail and mechanism attribution

Ordinary old-versus-new comparisons cannot distinguish an intrinsically poor
candidate from a candidate harmed by inherited instructions, or a model that
only appears safe because external validators compensate for it.

### 5. Exact deployment identity

Model revision, tokenizer, chat template, quantization, runtime, decoding,
prompt stack, tools, guardrails, permissions, and hardware can all affect
behavior. Evidence tied only to a model name is too weak for reproducible local
or hosted admission.

### 6. Private and portable evidence

Source, prompts, fixtures, and traces often cannot be sent to SaaS products.
Teams need repository-owned packs that can execute locally and export to more
than one runner or standards format.

### 7. Maintainable assurance

Approvals decay whenever dependencies change. Without impact-based test
selection, assurance becomes a recurring full re-vetting cost and the product
creates evidence debt rather than reducing it.

## Current technology landscape

| Layer | Current SOTA or standard | RepoFit position |
|---|---|---|
| AI asset inventory | Cisco AI BOM, Trusera AI-BOM, Nox; CycloneDX ML-BOM; SPDX AI | Import and verify; do not build broad scanners as the moat |
| Prompt/model migration | ModelPort; prompt-transfer and prompt-adaptation methods | Baseline and possible integration target |
| Prompt-derived tests | Microsoft PromptPex | Baseline; expand from prompt rules to owner-approved call-site intent only if useful |
| Eval runner | Inspect AI, Promptfoo, Pydantic Evals | Canonical internal contract plus adapters; no custom general runner |
| Agent simulation | LangWatch Scenario, LangSmith multi-turn simulation, Inspect agent tasks | Export workflow and trajectory cases; retain real tool approval and sandbox policy |
| Security probing | garak, NeMo Guardrails/Auditor, Giskard historical scan workflow | Reuse probes; add repository-specific authorization and business invariants |
| Telemetry | OpenTelemetry GenAI conventions, OpenInference | Optional evidence import/export; avoid a new observability backend |
| Model provenance | Hugging Face revisions/model cards, safetensors, CycloneDX/SPDX | Extend to exact deployment-specimen fingerprint and content verification |
| Local Apple Silicon | MLX-LM and existing MLX artifacts | Preserve current Model Lab discovery/conversion seams; evaluate each quantized artifact as distinct |
| Risk framing | NIST AI RMF/GenAI Profile and TEVV; OWASP GenAI risks | Map evidence and risk labels without claiming certification |

## SOTA methods to adopt

### Hybrid inventory and evidence graph

Use deterministic static extraction first, import existing AI-BOM output, and
add optional dynamic traces for unresolved wrappers, routing, tool use, and
multi-turn state. Each inferred edge retains source provenance and confidence.
LLMs may classify ambiguous findings but cannot replace deterministic evidence.

### Intent-mechanism-observation decomposition

For every proposed contract item, record:

- desired business outcome;
- external safety or authority invariant;
- incumbent mechanism;
- observed behavior and evidence;
- unresolved assumption.

This is the central defense against preserving the wrong behavior.

### Benchmark mutation testing

Use behavior mutants to test the benchmark itself: malformed-but-plausible JSON,
wrong tool with valid syntax, missing approval, subtly wrong units, unsupported
citations, partial secret disclosure, retry-path drift, changed model identity,
and state transitions that look successful but violate authority.

SWE-Mutation reports that LLM-generated test suites can have weak discriminative
power. CodeAssay combines audited ground truth, hidden tests, mutation-based
validation, and multi-metric scoring; its audit changed 9% of fixed-output labels.
RepoFit should adapt this discipline to call-site behavior rather than copy its
code-task benchmark.

### Metamorphic and coverage-guided cases

Where exact answers are unavailable, define relations that should hold under
meaning-preserving changes: ordering, paraphrase, irrelevant distractors,
equivalent units, renamed identifiers, duplicated untrusted instructions, and
tool-state permutations. SGVEF-LOOP demonstrates coverage-guided and
fact-grounded metamorphic evaluation for MCP agents; RepoFit should adapt the
method to each workflow graph.

### Multi-level testing

Use three levels:

1. deterministic unit and integration checks for parsers, tools, permissions,
   schemas, and retries;
2. component evals for individual probabilistic call sites;
3. multi-turn or end-to-end simulations for agents and stateful workflows.

Single-turn prompt/output grading is insufficient for tool-using applications.

### Factorized guardrail evaluation

NeMo's published guardrail examples compare progressively layered controls and
show that layers can have non-monotonic effects for some probe categories. They
also note that security testing alone does not measure legitimate-request
blocking. RepoFit must measure safety, task utility, over-refusal, cost, and
latency together while keeping external authorization fixed.

### Pre-registered statistical protocol

Use an exploratory variance phase followed by a frozen confirmatory phase.
Compare identical cases pairwise; set business-specific non-inferiority margins;
report confidence intervals clustered by case; test model, control, and
interaction effects; use planned multiple-comparison control; and stop on
critical failures.

Inspect AI currently supports epochs, limits, early stopping, bootstrap or
Student-t intervals, and Krippendorff alpha. Recent measurement-error work warns
that item-only confidence intervals omit prompt, judge, temperature, and
interaction variance. RepoFit's protocol should model these facets when they are
part of the estimand.

### Human-calibrated subjective grading

Use deterministic and executable grades first. For subjective cases, randomize
display order, blind model identity, use two independent human labels on a hidden
subset, measure agreement, and calibrate any LLM judge. SAJA is a current example
of using a fixed multidimensional rubric plus a lightweight calibration layer
trained on human labels; RepoFit should treat it as a method reference, not an
automatic dependency.

### Exact run reconstruction

Inspect AI can retain task/model/generation settings in logs and export a full
run configuration. RepoFit should preserve its own canonical specimen and
contract identities, then attach runner-native logs instead of inventing an
opaque execution format.

### Incremental invalidation

Represent dependencies from source evidence and specimen fields to contracts,
cases, graders, and dispositions. Re-run the smallest sound affected set.
Unknown or critical dependency changes widen the invalidation boundary.

## Future-proof architecture

### Stable core schema

The canonical model should describe interactions rather than provider APIs:

- call site or workflow edge;
- typed input, output, tool, state, and authority contract;
- deployment specimen;
- evidence item and provenance;
- test case, oracle, and risk tier;
- execution receipt;
- disposition and invalidation triggers.

Provider, runner, telemetry, and AI-BOM representations are adapters. This keeps
the core usable for hosted APIs, local weights, routers, ensembles, cascades,
agents, and future model protocols.

### Capability tiers

The first proof supports text, structured JSON, and bounded tool calls. The
schema should permit multimodal input, long-running agents, voice, computer use,
and multi-agent workflows without claiming they are implemented.

### Runner-neutral execution

Recommended default order:

1. Inspect AI for agentic, sandboxed, tool-using, and statistically richer tasks;
2. Promptfoo export for declarative prompt matrices, red-team integrations, and
   CI portability;
3. Pydantic Evals for tightly embedded Python application cases;
4. repository-native tests whenever they provide the strongest oracle.

This is a research recommendation, not a dependency lock. Run a small
interoperability spike before choosing a default.

### Standards interoperation

- Accept CycloneDX ML-BOM and SPDX AI for model/system inventory.
- Accept OpenTelemetry GenAI/OpenInference spans only under explicit data policy.
- Preserve RepoFit-specific business intent and invalidation fields as a separate
  contract schema until standards can represent them without loss.
- Emit ordinary JSON/JSONL plus human-readable Markdown; avoid a proprietary
  database as the only evidence form.

## What existing Model Lab contributes

Reusable:

- revision-aware Hugging Face discovery and local catalog state;
- model metadata, license/gating/remote-code risk flags;
- revision-pinned downloads and manifests;
- MLX conversion profiles and lazy Metal runtime boundary;
- backend-neutral generation settings and chat-template rendering;
- versioned prompt suites and guardrail profile content hashes;
- basic token redaction and local-first paths.

Insufficient for RepoFit:

- `run`, `grade`, `report`, and `compare` remain CLI stubs;
- no repository or AI-BOM import;
- no assurance-contract or intent/mechanism schema;
- no deployment-specimen fingerprint;
- large model files are not currently content-hashed by the manifest helper;
- manifest verification checks presence rather than file content;
- no A-E arm orchestration, sandbox, tool approval, or side-effect boundary;
- no hidden-set, mutation, metamorphic, or multi-turn test support;
- no statistical admission protocol or calibrated human/judge workflow;
- regex redaction is not a high-risk privacy control;
- no change-impact graph or incremental invalidation.

The existing code is a useful candidate-intake and local-generation substrate,
not yet an assurance or evaluation engine.

## Product strategy comparison

| Criterion | Method/plugin first | Compiler plus adapters | Full platform |
|---|---:|---:|---:|
| Cheapest falsification | Best | Medium | Worst |
| Differentiation now | Narrow but clear | Plausible, unproven | Weak due category overlap |
| Fit with existing Model Lab | Good | Good after new compiler work | Poor without major rebuild |
| Reviewer-economics risk | Low | High | High |
| Interoperability | Best | Best if disciplined | Often proprietary |
| Future control-plane value | Low | Medium-high | High |
| Recommended now | Yes | Conditional next | No |

## Research gates before implementation

The plan is not ready for product implementation until research shows:

- independent critical-surface and business-invariant recall is acceptable;
- the validated pack catches independent critical behavior mutations;
- guardrail attribution changes or materially explains a decision;
- the exact deployment fingerprint changes at least one diagnosis or prevents a
  false equivalence;
- reviewer time and decision quality beat the best baseline under equal budgets;
- a 20-plus-call-site scaling exercise shows amortization or inheritance;
- no prohibited data leaves the selected evidence boundary;
- buyer discovery finds repeated incidents, a budget owner, willingness to pay,
  and dissatisfaction with existing tools.

## Primary sources

### Inventory and standards

- Cisco AI BOM: https://github.com/cisco-ai-defense/aibom
- CycloneDX ML-BOM: https://www.cyclonedx.org/capabilities/mlbom/
- SPDX AI Profile: https://spdx.github.io/spdx-spec/v3.0.1/model/AI/AI/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- NIST GenAI Profile:
  https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

### Evaluation and migration

- Inspect AI: https://inspect.aisi.org.uk/
- Inspect tasks and controls: https://inspect.aisi.org.uk/tasks.html
- Inspect logs: https://inspect.aisi.org.uk/eval-logs.html
- Inspect metrics: https://inspect.aisi.org.uk/metrics.html
- Promptfoo: https://www.promptfoo.dev/docs/intro/
- Pydantic Evals: https://pydantic.dev/docs/ai/evals/evals/
- Microsoft PromptPex: https://microsoft.github.io/promptpex/
- ModelPort: https://github.com/forkadarshp/MPort
- LangWatch Scenario:
  https://langwatch.ai/docs/agent-simulations/introduction
- garak: https://github.com/NVIDIA/garak
- NeMo guardrail scanning:
  https://docs.nvidia.com/nemo/guardrails/evaluation/llm-vulnerability-scanning

### Benchmark and evaluation methods

- Agent-Testing Agent: https://aclanthology.org/2026.eacl-long.339/
- SWE-Mutation: https://aclanthology.org/2026.findings-acl.1976/
- SGVEF-LOOP: https://aclanthology.org/2026.acl-long.1224/
- CodeAssay: https://arxiv.org/abs/2608.03535
- Hidden measurement error: https://arxiv.org/abs/2604.11581
- SAJA judge alignment: https://aclanthology.org/2026.acl-industry.45/
- LLM migration with human-calibrated evaluation:
  https://arxiv.org/abs/2604.27082
- Multi-prompt evaluation: https://aclanthology.org/2024.tacl-1.52/
- CheckList behavioral testing: https://arxiv.org/abs/2005.04118

### Local and compressed models

- Hugging Face Hub search:
  https://huggingface.co/docs/huggingface_hub/en/guides/search
- Hugging Face model cards: https://huggingface.co/docs/hub/en/model-cards
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Compression safety evaluation:
  https://aclanthology.org/2024.findings-emnlp.901/

## Final assessment

The revised plan is the strongest version supported by current evidence because
it narrows the initial claim, reuses SOTA infrastructure, validates its own
benchmark, treats the full deployment as the test specimen, and makes reviewer
economics and buyer demand explicit falsification gates.

It is not yet “the best product” in an empirical sense. It is the best research
plan currently available for discovering whether the product deserves to exist.
