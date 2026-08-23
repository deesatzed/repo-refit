# RepoFit Landscape Scout

Status: expanded current pass, not an exhaustive market study.

Date: 2026-08-23

## Revised conclusion

The business problem is credible, but several components of the original idea
are already active product or open-source categories. Repository AI-asset
inventory is no longer a defensible center: Cisco AI BOM, Trusera AI-BOM, Nox,
CycloneDX ML-BOM, and SPDX AI cover substantial discovery and documentation
territory. ModelPort directly addresses behavior-preserving model migration.
PromptPex derives tests from prompts. Inspect AI, Promptfoo, Pydantic Evals,
LangSmith, Braintrust, MLflow, and LangWatch cover execution, experiments,
grading, or simulation. garak, NeMo, and Giskard cover broad vulnerability
probing or generated safety tests.

RepoFit remains worth researching around a narrower combination:

- owner-approved business intent separated from incumbent mechanisms;
- exact call-site deployment-specimen identity;
- private benchmark packs whose fault-detection ability is validated;
- factorized model-by-guardrail attribution with safety held fixed;
- change-impact-based evidence maintenance;
- portable call-site dispositions rather than another runner or dashboard.

This is a differentiation hypothesis, not a novelty claim.

## Strongest owned-repository evidence

### Living Node Swarm

The public repository has two direct `chat_json` calls. The surrounding behavior
includes JSON-mode fallback, parser and schema requirements, untrusted source
content, proposed-versus-active state, provider receipts, and approval
boundaries. It is useful precisely because a model response is only one part of
the accepted behavior.

It also exposes the incumbent-scar-tissue risk. A JSON fallback may be a required
compatibility behavior, a provider workaround, or both. The contract must label
the business outcome separately from the current mechanism.

### CAM_CAM

CAM_CAM already freezes prompt hashes and model identity, enforces budgets,
writes resumable receipts, checks returned-model drift, and uses held-out
scoring. It is the strongest local disconfirmation of a generic benchmark
product.

RepoFit may add value only if a pre-registered evaluation shows missing business
intent, specimen components, guardrail interaction, benchmark validation, or
change-impact evidence. “Finding something” is not a pass condition.

### eMedGen

The private repository has designed model-admission, replay, privacy, challenger,
and fail-closed boundaries. It represents the high-value need for defensible
change evidence, but it cannot serve as the first proof. Public/synthetic
fixtures and a dedicated privacy/compliance scope are prerequisites.

## Closest prior art

| System | Existing capability | Consequence for RepoFit |
|---|---|---|
| Cisco AI BOM | Multi-language scanning of models, agents, tools, MCP, datasets, prompts, guardrails, secrets, dependencies; CycloneDX/SPDX/SARIF output | Import this class of inventory; do not treat scanning as the moat |
| Trusera AI-BOM and Nox | Deep/local AI inventory, policy/security findings, callsites, taint, CI formats | Commodity pressure extends beyond one vendor |
| CycloneDX ML-BOM and SPDX AI | Standard model/system/dataset documentation and provenance fields | Use standards for inventory, extend only for behavior contracts and invalidation |
| ModelPort | Repository caller mapping, behavior-preserving migration, baseline/naive/adapted benchmark | Direct migration baseline and likely integration target |
| Microsoft PromptPex | Prompt-as-function test generation, output rules, ground truth, eval export | Whole-call-site intent must beat prompt-only extraction at acceptable review cost |
| Promptfoo | Local model matrices, assertions, custom providers, red teaming, CI | Emit or interoperate; do not build another declarative runner |
| Inspect AI | Dataset/solver/scorer tasks, agents, tools, sandboxes, approvals, limits, epochs, early stopping, logs, metrics | Strong default candidate for complex execution; RepoFit should own contracts and evidence links |
| Pydantic Evals | Typed Python datasets, evaluators, span evaluation | Useful embedded backend for simple Python call sites |
| LangWatch Scenario and LangSmith simulation | Multi-turn user and agent simulation with trajectory checks | Required reference for workflow-level cases |
| LangSmith, Braintrust, MLflow | Trace-derived datasets, experiments, comparisons, scorers, production eval | Do not rebuild experiment management or observability |
| garak and NeMo | Adaptive security probes and layered guardrail/vulnerability assessment | Reuse generic probes; add repository-specific business and authority gates |
| Giskard LLM scan | Historical automatic and business-specific vulnerability probing that could generate reusable test suites | Broad scan-to-suite workflow is prior art, even if current product shape differs |
| Agent-Testing Agent | Static code analysis, developer interrogation, literature mining, adaptive adversarial test generation | Strong research overlap with automatic repository-to-agent tests |

## What is not novel

- finding model calls in repositories;
- comparing incumbent and candidate models;
- generating tests from prompts or code;
- replaying traces;
- versioning prompt/eval datasets;
- running red teams;
- local/private eval execution;
- tracking model, prompt, token, cost, or latency metadata;
- model migration with an adapted candidate arm;
- AI-BOM or model-card generation.

## Differentiation still worth testing

### Intent versus mechanism

An assurance contract explicitly distinguishes the business obligation from the
incumbent implementation that currently supports it. This directly addresses
compatibility tools that otherwise preserve behavior by imitation.

### Benchmark validity as a first-class gate

The pack must prove that it detects independent behavior mutants and hidden
failures. Generated cases cannot become admission truth merely because an owner
finds them plausible.

### Full deployment specimen

Local conversion, quantization, tokenizer, runtime, prompt, validator, and
hardware identity are part of the evaluated object, not auxiliary metadata.

### Factorized guardrail attribution

ModelPort's baseline/naive/adapted comparison does not, in its current documented
method, isolate incumbent and candidate behavior under the same selected
control removal while retaining external safety. This is the clearest current
method gap and must be rechecked before implementation.

### Incremental assurance

A change-impact graph links source/specimen changes to the minimum sound rerun.
This is necessary to prevent approval evidence from becoming constantly stale.

## SOTA evidence supporting the revised method

- SWE-Mutation finds that LLM-generated test suites can be superficial and uses
  mutants to test discrimination.
- CodeAssay combines audited references, hidden tests, mutation validation, and
  multi-metric reporting; auditing changed 9% of fixed-output labels in its
  reported experiment.
- SGVEF-LOOP applies coverage-guided and fact-grounded metamorphic evaluation to
  MCP-agent workflows.
- Agent-Testing Agent combines static code analysis and developer interrogation
  with adaptive adversarial generation, reinforcing both the opportunity and
  the prior-art burden.
- Inspect AI provides a mature task/solver/scorer architecture, sandboxes, tool
  approval, epochs, early stopping, reproducible logs, intervals, and inter-rater
  metrics.
- LangWatch and LangSmith show that multi-turn and trajectory simulation is now
  expected for agents, not an exotic future feature.
- NeMo's layered guardrail examples show that controls can be tested in
  configurations and that security protection alone does not capture utility or
  overblocking.
- Recent evaluation research warns that prompt, judge, temperature, item, and
  interaction variance can reverse conclusions if omitted.
- Compression research shows that quantization and other compression methods can
  change safety and subgroup behavior, supporting specimen-level re-evaluation.

## Sources

### Inventory and standards

- https://github.com/cisco-ai-defense/aibom
- https://github.com/Trusera/ai-bom
- https://github.com/Nox-HQ/nox
- https://www.cyclonedx.org/capabilities/mlbom/
- https://spdx.github.io/spdx-spec/v3.0.1/model/AI/AI/

### Migration, testing, and execution

- https://github.com/forkadarshp/MPort
- https://github.com/forkadarshp/MPort/blob/main/references/benchmarking.md
- https://microsoft.github.io/promptpex/
- https://www.promptfoo.dev/docs/intro/
- https://inspect.aisi.org.uk/
- https://inspect.aisi.org.uk/tasks.html
- https://inspect.aisi.org.uk/eval-logs.html
- https://inspect.aisi.org.uk/metrics.html
- https://pydantic.dev/docs/ai/evals/evals/
- https://langwatch.ai/docs/agent-simulations/introduction
- https://docs.langchain.com/langsmith/multi-turn-simulation
- https://github.com/NVIDIA/garak
- https://docs.nvidia.com/nemo/guardrails/evaluation/llm-vulnerability-scanning
- https://legacy-docs.giskard.ai/en/stable/open_source/scan/scan_llm/index.html

### Research methods

- https://aclanthology.org/2026.eacl-long.339/
- https://aclanthology.org/2026.findings-acl.1976/
- https://aclanthology.org/2026.acl-long.1224/
- https://arxiv.org/abs/2608.03535
- https://arxiv.org/abs/2604.11581
- https://aclanthology.org/2026.acl-industry.45/
- https://arxiv.org/abs/2604.27082
- https://aclanthology.org/2024.tacl-1.52/
- https://arxiv.org/abs/2005.04118
- https://aclanthology.org/2024.findings-emnlp.901/

## What would falsify the standalone product

- Existing tools reproduce the same change decision and evidence with less
  total setup and reviewer time.
- Owners reject or reclassify most compiler proposals as incumbent artifacts.
- Independent mutations pass the generated pack.
- Factorized guardrail arms do not change or explain decisions.
- Review time does not amortize at realistic call-site counts.
- Dynamic evidence is required but cannot be handled within acceptable privacy
  controls.
- The change-impact graph cannot avoid full reruns safely.
- Buyer research finds no repeated budgeted job.

If only factorized attribution survives, RepoFit should become a method or
extension. If intent recovery or change-impact evidence survives without
guardrail attribution, narrow to that product. If none survive, stop.
