# Repository Map

## Workspace truth

The workspace contains one root RepoFit/Model Lab Git repository and seven
independent nested Git repositories. Root truth files govern the root project;
nested repository truth and history remain separate. Several nested repositories
are third-party reference implementations, not code owned by this workspace;
product ideas must distinguish owned methods from borrowed methods or
dependencies.

## Root Model Lab

- Surface: Python CLI for Hugging Face discovery, model preparation, local chat, prompts, and planned grading.
- Methods: revision pinning, compatibility gates, lazy MLX loading, prompt hashes, and artifact provenance.
- License: no root license found.
- Verified: 28 portable tests passed and CLI help works.
- Unverified: run, grade, report, and compare are placeholders; live MLX is unavailable inside the current sandbox.
- Metal boundary: the host is an Apple M4-class Mac with Metal. The Codex execution sandbox is the constraint; its MLX-LM import-time device initialization fails. This does not imply that the physical Mac lacks Metal.

## DocCloak

- Surface: browser-local document anonymization and restoration.
- Methods: reversible placeholders, consent-first processing, worker isolation, and local-only document handling.
- License: AGPL-3.0.
- Verification: source and architecture inspected; dependencies absent, so tests and build were not run.

## SiliconScope

- Surface: native Apple Silicon telemetry and AI workload monitoring.
- Methods: capability sensing, memory-fit estimation, energy and thermal measurement, fleet discovery, and session replay.
- License: MIT.
- Verification: source and docs inspected; build artifacts absent, so tests and build were not run.

## AlterSend

- Surface: accountless encrypted peer-to-peer file transfer.
- Methods: join capabilities, encrypted discovery, resumable chunks, paired-device trust, and transport-independent state.
- License: Apache-2.0.
- Verification: source and architecture inspected; dependencies absent, so tests and build were not run.

## hackerterm-console

- Surface: capability-aware local telemetry console.
- Methods: doctor-before-launch, graceful degradation, explicit real-versus-synthetic modes, and idempotent launch.
- License: no license found.
- Verification: doctor reported fake-demo 10/10 ready and real-data 10/10 ready.

## Living Node Swarm

- Surface: localhost probabilistic authoring workspace with explicit targets, evidence claims, dependency graphs, Monte Carlo runs, and human-approved candidate revisions.
- Methods: resolution contracts, claim-level provenance, active-versus-candidate separation, version-bound approval, uncertainty propagation, sensitivity and ablation, and honest forecast-versus-scenario labels.
- Ownership/license: user repository; no license found.
- Verification: repository clean. Historical project evidence reports Gates 0-3 complete and Gate 4 fixture-first. Fresh test collection is currently blocked because this workspace has no installed Pydantic/FastAPI environment; do not relabel historical results as current verification.

## My_OR_Bench

- Surface: live OpenRouter discovery and raw-output benchmark for newly listed text and vision models.
- Methods: current-catalog discovery, real task artifacts, no replayed completions, agent-session judging, executable coding checks, and explicit paid-live boundaries.
- Ownership/license: user repository; no license found.
- Verification: repository clean. A fresh safe local subset passed 26 tests with one paid live-bench test skipped. Network/catalog and paid completion tests were deliberately not rerun.

## MiniPromptLib

- Surface: offline workflow-state prompt navigator with a small-choice interface.
- Methods: bounded context, deterministic state classification, relevance before frequency, explicit selection feedback, reversible nesting/composition, reviewed prompt harvesting, and atomic local storage.
- Ownership/license: user repository; MIT.
- Verification: repository clean; fresh full offline unit suite passed 140 tests.

## Additional reference material

- `sites2Eval.md` is a 50-site bookmark/fodder list spanning live Earth systems, maps, archives, public data, culture, science, and visual storytelling. It is not itself a validated source catalog; source terms, API availability, authority, and reproducibility must be checked before use.
- The root reasoning-skills artifact contains reusable thinking procedures. It is reference material, not proof that a method improves outcomes.

## Cross-repository method inventory

1. Make authority earned and scoped: candidate changes or actors remain inactive until exact evidence-bound approval.
2. Turn live reality into resolvable tests: snapshot authoritative current data, declare the answer contract, and preserve the receipt.
3. Distinguish claims from evidence: separate source facts, model inference, user assumptions, synthetic fixtures, and unknowns.
4. Select the next method from workflow state: relevance dominates habit, choices stay small, and outcomes feed back explicitly.
5. Test models on the user's real tasks: retain raw outputs, executable checks, fixed rubrics, revisions, and machine context.
6. Protect meaning while transforming sensitive payloads through reversible masking.
7. Measure suitability in context through memory, power, heat, throughput, and capability sensing.
8. Move only what is necessary through encrypted, resumable, capability-based transfer.
9. Refuse false readiness through preflight checks and measured-versus-simulated labels.

## Boundaries

- Treat DocCloak, SiliconScope, and AlterSend as third-party references. Their presence in this folder does not confer ownership; use documented dependencies or clean method adaptation under their actual licenses.
- DocCloak's web app is AGPL-3.0, while its separately published `@doccloak/core` engine is documented as Apache-2.0. Verify the exact package and version before dependency use.
- Adapt methods before reusing code because other repositories have incompatible or absent licenses.
- A local claim must cover inputs, temporary files, derived artifacts, logs, and network behavior, not only inference.
- A benchmark score is evidence for a declared suite, not a universal model-quality claim.
- Telemetry can expose paths, process names, repository names, and network metadata.
- Model redistribution depends on each model's license and gating terms.

## Smallest safe next step

Validate one need using existing capabilities and manual artifacts before designing a product. The cheapest high-information test is a fresh, task-anchored comparison of two models or two methods with blind repeat judging and no aggregate winner score.
