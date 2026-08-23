# Decisions

- Use a Python CLI and local SQLite state for the first product slice.
- Use `huggingface_hub.HfApi` for discovery and revision-pinned metadata.
- Prefer existing MLX artifacts; otherwise convert compatible HF models with
  `mlx_lm`.
- Keep MLX imports inside runtime adapters and worker processes.
- Do not add automatic Hugging Face publishing in the MVP.

## Portfolio exploration boundaries

- Treat `/Volumes/WS4TB/NewM` as a portfolio of independent projects, not a
  monorepo with one shared implementation contract.
- Adapt methods and product ideas before considering code reuse.
- Respect current license boundaries: DocCloak is AGPL-3.0, SiliconScope is
  MIT, AlterSend is Apache-2.0, and the root plus hackerterm-console currently
  have no discovered license.
- Keep this phase implementation-free until one user need and product direction
  are approved.

## Expanded brainstorm decisions

- Treat `Living_Node_Swarm`, `My_OR_Bench`, `mimi-prompts`, Model Lab, and
  hackerterm-console as user-owned method sources, subject to their actual
  license state. Treat DocCloak, SiliconScope, and AlterSend as third-party
  references or dependencies.
- Do not treat `sites2Eval.md` as a validated source catalog. It is idea fodder;
  every selected source still requires authority, API, terms, temporal, and
  reproducibility review.
- Retire CloakBench as the leading recommendation. It remains a useful feature
  pattern but does not exploit the expanded workspace's strongest methods.
- Carry `GroundTruth Live` as the leading differentiated direction for further
  discussion: fresh resolvable real-world tasks for newly discovered HF and
  OpenRouter models, with raw artifacts and evidence contracts.
- Carry `Reality Compiler` as the lower-risk personal-utility alternative:
  compile repository claims into implemented, fixture-only, stale, failed, and
  unproven evidence states.
- These are brainstorming decisions, not approved product design or authority
  to implement.

## Clarified model-migration direction

- Supersede `GroundTruth Live` as the leading direction after the user clarified
  the actual need: preserve expensive repo-specific model vetting and transfer
  it safely to new candidate models.
- Use a model call site as the proposed unit of analysis and admission, with a
  repository-level rollup. This remains subject to user confirmation.
- Carry a compiler-first architecture as the recommendation: discover model
  surfaces and existing evidence read-only, propose a Model Behavior Contract,
  require owner review, then compile an internal benchmark pack.
- Treat existing guardrails as interventions whose transfer must be measured,
  not as automatically portable policy. Preserve untouched incumbent and
  candidate baselines before adapting prompts or guardrails.
- Do not let one aggregate score hide critical failures. Candidate disposition
  is per call site and may be drop-in, compatible only with guardrails,
  adaptation-required, shadow-only, or rejected.
- This is still an exploratory product direction, not an approved design or
  implementation authorization.

## RepoFit research decisions

- Preserve RepoFit as a named, dated idea even if research later falsifies the
  standalone product.
- Treat ModelPort as the closest migration-method baseline and Microsoft
  PromptPex as the closest prompt-to-tests baseline. Do not claim novelty from
  repository scanning, model comparison, or generated evals alone.
- Research differentiation around whole-call-site Model Behavior Contracts,
  incumbent/candidate guardrail ablation, critical-failure gates, read-only
  admission, and local private evidence packs.
- Prefer reuse of existing infrastructure: Hugging Face Hub discovery,
  `mlx-lm`, Pydantic Evals or Promptfoo execution, and OpenTelemetry/OpenInference
  trace conventions. The custom product should be the compiler, provenance,
  attribution, and disposition layer.
- Use Living Node Swarm first, CAM_CAM as an adversarial mature-benchmark test,
  and eMedGen only after public proof and private-data review.
- Keep the current `GOAL.md` and implementation task queue unchanged until the
  research design is reviewed and a product direction is explicitly approved.

## RepoFit SOTA review decisions

- Broaden the evaluated object from a model plus guardrail to a complete
  call-site Deployment Specimen: model/artifact, tokenizer, chat template,
  quantization, runtime, decoding, prompt stack, tools, validators, guardrails,
  permissions, sandbox, and hardware where behavior-relevant.
- Reframe the eventual opportunity as AI dependency change assurance rather
  than model compatibility or model ranking.
- Start with a method/plugin experiment. A standalone compiler is conditional on
  separate evidence that contract proposals improve decision quality or total
  reviewer effort. A full platform is deferred until external demand proves the
  need for a control plane.
- Do not build broad repository AI discovery as product differentiation. Import
  CycloneDX/SPDX or existing AI-BOM output and add deterministic gap evidence
  only where assurance requires it.
- Replace Model Behavior Contracts with Call-Site Assurance Contracts that keep
  business invariant, external safety/authority, incumbent mechanism, observed
  evidence, oracle, owner, and invalidation triggers separate.
- Replace undefined minimal-guardrail arms with a factorized model-by-control
  experiment. Keep an external safety envelope on in every arm and alter one
  pre-registered model-facing component or inseparable bundle at a time.
- Treat generated benchmark cases as untrusted proposals. Require independent
  hidden challenges, behavior mutations, metamorphic relations, and real
  deterministic oracles before a pack can support admission.
- Require a two-stage statistical protocol: exploratory variance first, then
  frozen non-inferiority margins, sample size, paired analysis, interaction
  contrasts, multiple-comparison handling, and disposition rules.
- Make content-bound Deployment Specimen Fingerprints and a Change Impact Graph
  required product primitives. Approval expiry without incremental invalidation
  is considered an unmaintainable evidence liability.
- Prefer existing execution infrastructure. Inspect AI is the leading research
  candidate for agentic/sandboxed work, with Promptfoo and Pydantic Evals as
  adapters rather than hard product dependencies.
- Treat current Model Lab as candidate-intake and local-generation substrate,
  not an implemented evaluation engine. Grading, arm orchestration, repository
  analysis, sandboxing, statistics, privacy controls, and change-impact logic
  remain unimplemented.
- Remove unsupported numerical confidence estimates from the first-principles
  review. Product confidence remains an empirical result of the pilots.
- Keep Living Node Swarm first, but run a method-first experiment before any
  compiler build. Pre-register the CAM_CAM negative-control materiality rule,
  add a later 20-plus-call-site scaling test, and retain eMedGen as a later
  separately scoped high-stakes validation.
- Keep `GOAL.md`, `IMPLEMENT.md`, and `TASK_QUEUE.md` unchanged. This review does
  not authorize replacing the current Model Lab goal or implementing RepoFit.

## RepoFit roadmap and goal hierarchy approval — 2026-08-23

- The user's request to create the updated roadmap, build guideline, and a goal
  for each section supersedes the prior hold on replacing the Model Lab root
  goal and task queue.
- Adopt `ROADMAP.md` as the seven-section, gate-driven program sequence and
  `BUILD_GUIDELINES.md` as its detailed engineering and evidence standard.
- Make RepoFit Section 0 the sole active goal at root `GOAL.md`. It authorizes
  research governance, need evidence, schemas, data rules, role separation,
  runner representation, and Living Node pre-registration only; it does not
  authorize RepoFit product code or model execution.
- Store Sections 1–6 under `goals/` as non-authorizing successor contracts.
  Promotion requires the exact prior verdict, synchronized `DECISIONS.md`,
  `PROGRESS.md`, and `TASK_QUEUE.md`, replacement or redirection of root
  `GOAL.md`, and a fresh dated implementation plan.
- Sequence the program as research readiness, method proof, compiler economics,
  compiler alpha, runtime/standards interoperability, workflow assurance, and
  bounded high-stakes/release readiness.
- Treat method-only, narrow-runner, static-call-site, no-product, and no-release
  outcomes as legitimate terminal results. Later scope cannot rescue a failed
  earlier hypothesis.
- Preserve the original Model Lab goal under
  `docs/archive/GOAL_MODEL_LAB_2026-08-23.md` and keep its unfinished grading,
  orchestration, reporting, comparison, and normal-Metal-host acceptance tasks
  in a deferred substrate backlog.
- The workspace root became a Git repository during the approved publication
  work. Section 0 still uses an explicit changed-file list and SHA-256 manifest
  as evidence-integrity proof independent of Git history.
- This documentation approval does not itself execute Section 0 or authorize
  paid inference, private data, nested-repository edits, publishing, or
  deployment.

## RepoFit public landing page — 2026-08-23

- The user explicitly approved creating, committing, and publishing a RepoFit
  landing page after reviewing its audience, message, visual direction, content
  hierarchy, accessibility, and GitHub Pages approach.
- Use a dependency-free static site under `site/` rather than adding React,
  Vite, Jekyll, runtime APIs, persistence, analytics, external fonts, or remote
  scripts. The page requires no application state or framework supply chain.
- Deploy only `site/` through GitHub's official Pages workflow. Keep the source
  artifact independently inspectable and functional without JavaScript.
- Make education and project explanation the landing page's only function. It
  is not RepoFit compiler code, model-experiment evidence, a dashboard, or
  authority to begin a later roadmap goal.
- Separate three states visibly: verified Model Lab substrate, active Section 0
  research, and gated RepoFit capability. State that the method experiment has
  not yet run and the compiler is not implemented.
- Use an editorial technical visual system with CSS geometry, local system
  fonts, accessible semantic HTML, keyboard-operable navigation, and reduced
  motion. No generated or stock image is necessary for the first release.

## RepoFit Section 0 terminal decision — 2026-08-23

- Accept the SOTAppR-selected direction only as a research architecture: a
  human-reviewed append-only assurance ledger with deterministic projections.
  No append/replay service, compiler, runner, model admission path, or product
  nervous system is implemented in Section 0.
- Accept fail-closed JSON Schema cross-field guards after adversarial review
  demonstrated that independent field schemas allowed contradictory promotion
  states. Preserve the negative mutation pack as required evidence.
- Treat Ajv as an audit-time second validator available in the environment, not
  a new runtime dependency. Portable `pytest` remains the repository gate.
- Record the terminal Section 0 decision as blocked. Three bounded independent
  review attempts produced no substantive report, all nine pilot roles are
  unassigned, and independent owner/operator need evidence is absent.
- Do not substitute Codex self-review for the missing independent review, do not
  invent role assignees, and do not select a candidate or begin a model run to
  manufacture progress.
- Keep the root goal as sole authority and leave every successor goal
  non-authorizing. Recovery requires a substantive bounded independent review,
  non-conflicting authorized roles, and consented independent need evidence,
  followed by a fresh Section 0 verification.
