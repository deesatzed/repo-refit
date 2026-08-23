# Progress

## Verified

- The workspace initially contained only `obl.md` and `pystf.md` plus the
  implementation plan.
- `obl.md` provides a Transformers baseline for
  `OBLITERATUS/Qwen3.8-27B-OBLITERATED`.
- `pystf.md` records a prior successful MLX run for
  `osxest/Huihui-Ornith-1.5-9B-abliterated-mlx-6Bit`.
- The host is an Apple M4 Pro with Metal support. In the Codex sandbox,
  `mlx.core` sees `Device(gpu, 0)`, but `mlx_lm` import-time access to
  `mx.random.state` cannot initialize the device.

## Completed

- Task 1 bootstrap: package metadata, configuration, CLI skeleton, project truth
  files, and headless-safe import seams.
- Task 2 discovery/catalog: revision-aware Hugging Face discovery, filters,
  model-card metadata extraction, risk flags, and SQLite seen-state.
- Task 3 artifacts/safety: pinned artifact paths, manifests, partial-artifact
  rejection, token redaction, and explicit remote-code/gated-model decisions.
- Task 4 MLX preparation: compatibility inspection, float16/4bit/6bit/8bit
  conversion profiles, provenance manifests, and lazy MLX runtime adapter.
- Task 5 generation/chat: chat-template fallback, generation metrics,
  ephemeral chat sessions, slash commands, and CLI prepare/chat wiring.
- Task 6 prompt suites: versioned guardrail profiles, smoke/regression cases,
  stable content hashes, validation, and synthetic-secret fixtures.
- Portable verification: `13 passed`.
- Current portable verification: `28 passed`.
- Live read-only Hugging Face verification: `model-lab discover --new --limit 1`
  returned `rhombus18/rhododendron-professor` at revision
  `ec41cd97bf65cc74427f46ecc54a4c5c8612a213`.

## Current batch

- Tasks 1–6 are complete. Task 7 (grading) is next.
- This workspace is not a Git repository, so planned commit steps were not
  executed.

## Portfolio reconnaissance

- Assessed the root Model Lab plus `DocCloak`, `SiliconScope`, `altersend`,
  and `hackerterm-console` as independent projects.
- Verified that all four nested repositories are clean and tracking their
  configured remotes.
- Re-ran Model Lab portable verification: `28 passed`.
- Ran the hackerterm capability doctor: fake-demo 10/10 ready and real-data
  10/10 ready.
- Recorded repository boundaries, method adaptations, license risks, and five
  first-principles application ideas in `REPO_MAP.md`, `RISK_NOTES.md`, and
  `FIRST_PRINCIPLES_REVIEW.md`.
- No application code was changed during brainstorming.

## Expanded-fodder reconnaissance

- Re-inventoried the workspace after new material was added. It now contains
  seven clean nested Git repositories: the four previously assessed projects
  plus `Living_Node_Swarm`, `My_OR_Bench`, and `mimi-prompts`.
- Added the newly discovered owned methods to the map: version-bound candidate
  approval and evidence contracts; live new-model raw-output benchmarking; and
  bounded workflow-state method selection with explicit feedback.
- Corrected the ownership framing. DocCloak, SiliconScope, and AlterSend are
  third-party reference repositories; their presence does not make their code
  part of an owned portfolio. DocCloak documents its web app as AGPL-3.0 and
  its separate `@doccloak/core` dependency as Apache-2.0.
- Fresh MiniPromptLib verification: `python3 -m unittest discover -s tests -q`
  ran 140 tests and passed.
- Fresh My_OR_Bench safe local subset: 26 tests passed and one paid live-bench
  test skipped. Network catalog and paid completion tests were not rerun.
- Living Node Swarm fresh collection could not start in the available Python
  environments: system Python lacks pytest; the root virtual environment lacks
  Pydantic and FastAPI. This is an environment/setup gap, not a passing or
  failing product result. Historical repository evidence remains historical.
- Ran a bounded read-only Claude second-opinion review. Accepted: ownership
  correction, task-anchored validation, reshaping a decision twin into an
  assumption auditor, and rejecting a generic Signal Atlas. Rejected: its
  reconstruction of Agent Airlock as TLS/payload interception; the intended
  idea is an evidence-bound model authority passport. Needs investigation:
  authoritative live-source terms, task validity, and whether fresh tasks
  change a real model-use decision.
- Replaced the original five repository-combination ideas with five need-first
  directions in `FIRST_PRINCIPLES_REVIEW.md`. No application code was changed.

## Repository-specific model compatibility clarification

- The user identified the core asset as expensive prior model vetting embedded
  in repositories, including model-specific prompts, parsers, tests, failure
  handling, and guardrails.
- Inspected concrete model surfaces in Model Lab, Living Node Swarm,
  My_OR_Bench, and MiniPromptLib. Verified examples include versioned guardrail
  profiles and suites, strict JSON/provider fallback behavior, untrusted-source
  separation, executable generated-code checks, and bounded workflow-state
  selection.
- Reframed the product around per-call-site Model Behavior Contracts and
  repository benchmark packs rather than one benchmark or one model score per
  repository.
- Defined a controlled guardrail-transfer comparison: incumbent/current,
  incumbent/minimal, candidate/current, candidate/minimal, followed by a
  separately identified candidate/adapted arm only after the transfer baseline
  is preserved.
- Updated `FIRST_PRINCIPLES_REVIEW.md` with compiler-first, replay-first, and
  AI-miner-first alternatives. No implementation or live model calls occurred.

## Not yet verified

- Authenticated/private Hugging Face discovery and token-redaction behavior in a
  full live run.
- Live MLX loading/conversion from a normal host process.
- Guardrail grading against a real model.

## RepoFit research preservation and initial scout

- Saved the product thesis in `IDEA_REPOFIT.md` and linked a dated research
  dossier under `docs/research/`.
- Inspected a stratified owned-repository sample. Living Node Swarm has two
  direct model call sites with JSON fallback, parser, proposal-state,
  untrusted-input, and approval concerns. CAM_CAM already has a mature model
  tournament with frozen prompts, receipts, budgets, returned-model checks, and
  held-out scoring. eMedGen has designed privacy-bounded model admission and
  public-only replay gates.
- Searched current evaluation, migration, tracing, model-discovery, MLX,
  behavioral-testing, prompt-transfer, judge-bias, NIST, and OWASP sources.
- Identified ModelPort and Microsoft PromptPex as the closest prior art. This
  materially raises the differentiation burden; the research plan now treats
  them as baselines rather than ignoring them.
- Proposed Living Node Swarm as the first public pilot, CAM_CAM as the mature
  benchmark challenge, and eMedGen as a later high-stakes validation case.
- Defined a falsifiable evaluation contract centered on critical-surface
  recall, failure detection, false promotion, authoring effort, guardrail
  attribution, privacy leakage, and reproducibility.
- GitHub authenticated code search reached its quota during the broad pass.
  The representative local findings are verified; the portfolio census remains
  incomplete.
- No application code, live model calls, paid benchmarks, MLX conversions, or
  repository migration changes occurred.

## RepoFit thorough review and SOTA revision

- Re-read the project truth files, the saved RepoFit idea, all four initial
  research documents, and the current Model Lab source and tests.
- Expanded current prior-art research to AI-BOM inventory, standards, eval
  runners, agent simulations, benchmark validation, guardrail evaluation,
  statistical uncertainty, human-calibrated judges, and quantization safety.
- Verified that Cisco AI BOM and other current scanners materially weaken basic
  model/call-site discovery as differentiation. The revised plan imports existing
  inventories and competes on behavior and change evidence.
- Identified the correct evaluated object as a full call-site Deployment
  Specimen rather than a model ID plus prompt or guardrail.
- Separated business intent from incumbent mechanisms to prevent existing
  workarounds from becoming false compatibility requirements.
- Replaced undefined minimal-guardrail controls with a factorized model-by-control
  experiment that retains an always-on safety envelope.
- Added benchmark validation with independent hidden challenges, behavior
  mutations, metamorphic relations, and multi-turn simulation where required.
- Added a two-stage statistical plan, simple evidence-bounded dispositions,
  exact specimen identity, and a Change Impact Graph for incremental reruns.
- Reframed the strategy as method/plugin first, compiler only after separate
  method and reviewer-economics proof, and no full platform before external pull.
- Added `LOOPHOLE_REVIEW.md` and
  `docs/research/2026-08-23-repofit-sota-review.md`; substantially revised the
  saved idea, first-principles review, research plan, landscape, evaluation
  contract, and pilot shortlist.
- Ran one bounded read-only Claude second-opinion review. Accepted its findings
  on guardrail factorization, scar tissue, benchmark independence, statistics,
  specimen binding, review burden, incremental invalidation, sandboxing, and
  buyer sampling. Rejected its conclusion that the broader compiler is already
  disproven; the revised research treats that scope as a separate falsifiable
  hypothesis. Detailed adjudication is in `LOOPHOLE_REVIEW.md`.
- No application code, live model calls, paid benchmarks, MLX conversion,
  production deployment, or repository migration change occurred in this pass.

## RepoFit roadmap and goal contracts — 2026-08-23

- Converted the approved method-first design into `ROADMAP.md`, with one active
  research-readiness section and six verdict-gated successors.
- Added `BUILD_GUIDELINES.md` to fix authority, object boundaries, runner
  neutrality, benchmark admission, factorized guardrail experiments, specimen
  identity, evidence labels, statistics, privacy, MLX handling, testing, error
  behavior, and proposed future package boundaries.
- Added the approved design basis at
  `docs/plans/2026-08-23-repofit-program-design.md` and a task-by-task Section 0
  plan at `docs/plans/2026-08-23-repofit-section-0-plan.md`.
- Replaced the root goal with the active Section 0 research contract and added
  non-authorizing goals for method proof, compiler economics, compiler alpha,
  runtime interoperability, workflow assurance, and bounded high-stakes release
  readiness.
- Archived the original Model Lab goal without marking its remaining grading,
  orchestration, reporting, comparison, or normal-Metal-host proof complete.
- Updated `IMPLEMENT.md`, `TASK_QUEUE.md`, `STANDARDS.md`, and `DECISIONS.md` so
  project authority and sequencing agree.
- Assumption made from the approved design: “each section” means the seven gated
  roadmap sections, with Section 0 at root and Sections 1–6 as successor goal
  contracts. This prevents parallel active goals and preserves falsifiability.
- No RepoFit product code, model execution, paid call, MLX conversion, private
  data access, nested-repository edit, publication, or deployment occurred.
- Final document verification found exactly seven RepoFit goal contracts: one
  active root and six non-authorizing successors, each with all eight required
  goal sections. Every roadmap verdict token and required control document was
  present, Markdown fences were balanced, and no trailing whitespace was found.
- Corrected one pre-verification drift: the active goal now names the same five
  Section 0 schemas as the execution plan (contract, specimen, benchmark pack,
  evidence pack, and impact graph).
- Fresh portable verification after the roadmap update: `28 passed in 0.80s`.
- Reconfirmed that `/Volumes/WS4TB/NewM` is not a Git worktree; no commit or diff
  claim was made.

## RepoFit landing page — 2026-08-23

- Added the approved landing-page design and implementation plans under
  `docs/plans/`.
- Built a dependency-free static page in `site/` with a repository-evidence
  hero, unmet-need framing, six-step assurance method, factorized A-D/E
  guardrail experiment, verified/active/gated status split, seven-stage roadmap,
  evidence principles, and repository calls to action.
- Kept public claims bounded: the page states that Section 0 is active, the
  Living Node method experiment has not yet run, and the RepoFit compiler is not
  implemented.
- Added progressive mobile navigation, optional content reveals, reduced-motion
  handling, semantic landmarks, visible focus, local-only runtime assets, and
  no forms, analytics, cookies, external fonts, remote scripts, or API calls.
- Added a GitHub Pages workflow that uploads only `site/` using official GitHub
  actions.
- Added nine portable landing-page contract tests. Focused verification:
  `9 passed in 0.02s`.
- Full portable verification after implementation: `37 passed in 1.01s`.
- JavaScript syntax and Git whitespace checks passed. A bounded local HTTP
  server returned 200 for `/`, `/styles.css`, and `/script.js`, then was stopped.
- The workspace root is now a Git worktree on `main`, tracking `origin/main`,
  following the prior initial repository publication.
- Initial Pages run `32660460109` failed at `Configure GitHub Pages` because the
  new repository had not yet enabled Pages. No site source was changed. After
  enabling Actions workflow mode, rerunning the identical commit completed all
  checkout, configure, upload, and deployment steps successfully in 13 seconds.
- Public deployment is verified at `https://deesatzed.github.io/repo-refit/`:
  the page, `styles.css`, and `script.js` each returned HTTP 200, and the served
  HTML contained the RepoFit title, primary headline, and Section 0 status.
