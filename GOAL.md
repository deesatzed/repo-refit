# Active Goal — RepoFit Section 0: Research Readiness

Status: BLOCKED

Blocking condition: three bounded independent-review attempts produced no
substantive report, all pilot roles remain unassigned, and independent
owner/operator need evidence is absent. The root contract remains the sole
authority; no successor is promoted.

Run with: `/goal GOAL.md`

Authority: this is the only active RepoFit goal. `ROADMAP.md` sequences the
program, while every `goals/*/GOAL.md` file is non-authorizing until an exact
promotion verdict is recorded and this root contract is replaced or redirected.

OUTCOME:

Produce a frozen, privacy-bounded, independently reviewable Section 0 research
package that determines whether a controlled RepoFit method experiment is
justified and safe to run. End with exactly one evidence-supported verdict:
`PROCEED_TO_GOAL_1`, `REDIRECT_METHOD_ONLY`, `STOP_REPOFIT`, or `BLOCKED`.

Do not build RepoFit product code or execute candidate models in this section.

PROOF OF DONE:

- `docs/research/repofit/README.md` indexes the governing documents, raw and
  derived evidence, evidence labels, and allowed verdicts.
- `docs/research/repofit/NEEDS_STUDY.md` defines a falsifiable unmet-need study;
  any collected evidence separates public desk research from independent
  operator or buyer evidence.
- `docs/research/repofit/PORTFOLIO_CENSUS.md` records a stratified read-only
  census of model-facing surfaces and explicitly states sampling limits.
- `docs/research/repofit/DATA_POLICY.md` classifies public, private, sensitive,
  prohibited, derived, and exportable data with deny-by-default rules.
- `docs/research/repofit/ROLE_REGISTRY.md` separates repository owner,
  benchmark author, hidden-challenge author, operator, and adjudicator roles;
  unresolved role conflicts are visible.
- `docs/decisions/ADR-001-repofit-schema-core.md` fixes the canonical object
  boundaries and records rejected alternatives.
- Draft JSON Schemas exist and validate for the Call-Site Assurance Contract,
  Deployment Specimen Fingerprint, Validated Benchmark Pack, Change Evidence
  Pack, and Change Impact Graph.
- `docs/research/repofit/LIVING_NODE_PREREGISTRATION.md` freezes critical
  surfaces, gold-map protocol, hidden challenges, independent mutations,
  factorized control arms, external safety envelope, analysis plan, stopping
  rules, and forbidden post-hoc changes without selecting a candidate model.
- `docs/research/repofit/BASELINE_MATRIX.md` makes tests-only, manual,
  incumbent-versus-candidate, ModelPort, PromptPex, and existing-runner
  comparisons executable or records exact infeasibility.
- `docs/research/repofit/RUNNER_INTEROP_SPIKE.md` demonstrates, with fixture
  specifications only, that the canonical experiment can be represented by at
  least one existing runner without making that runner the product core.
- `docs/research/repofit/SECTION_0_AUDIT.md` contains an independent bounded
  review and Codex adjudication of every recommendation.
- `artifacts/repofit/section-0/changed-files.txt` lists every Section 0 file and
  SHA-256 as an evidence-integrity manifest independent of Git history.
- `artifacts/repofit/section-0/VERDICT.md` records exactly one allowed verdict,
  the evidence behind it, failed gates, unknowns, and residual risks.
- `pytest -q` passes without importing MLX, requiring a Metal device, making
  paid calls, or reading private repository payloads.

SCOPE:

- Read and update root truth files, `docs/research/repofit/`,
  `docs/decisions/`, `schemas/repofit/`, `artifacts/repofit/section-0/`, and
  portable research-schema tests.
- Read local repositories only for the documented, metadata-first portfolio
  census; do not modify nested repositories.
- Use current public primary sources for drift-prone technical, standards,
  market, and prior-art claims, preserving source date and access date.
- Use bounded read-only second opinions when useful; Codex adjudicates them.
- Preserve the existing Model Lab implementation as substrate and keep its
  unfinished tasks visible in the deferred backlog.

CONSTRAINTS:

- No `src/repofit/` product code, candidate selection, live inference, paid
  inference, weight download, MLX conversion, production integration, or
  deployment.
- No private traces, credentials, secrets, PHI, genomic data, customer data, or
  consequential tool execution.
- No generated benchmark case may become admission truth without independent
  validation and a real oracle.
- No novelty claim may rest on repository scanning, model comparison, generated
  evals, or feature conjunction alone.
- No metric target or statistical margin may be chosen after seeing candidate
  outcomes.
- Fixture, synthetic, smoke, live, shadow, and production evidence labels must
  remain exact.
- A later goal may not be started to compensate for an unmet Section 0 gate.
- Follow `BUILD_GUIDELINES.md` and the detailed Section 0 plan referenced by
  `IMPLEMENT.md`.

SAFETY / PROVENANCE:

- Local-first and deny-by-default export.
- Record repository path, source authority, retrieval date, content hash where
  lawful and useful, transformations, and evidence class.
- Redact or omit payloads when metadata is sufficient.
- Keep external safety, authorization, data, side-effect, and sandbox controls
  outside model-facing guardrail ablations.
- Never report fixture, synthetic, historical, or incomplete evidence as live
  validation.

ITERATION:

1. Build the Section 0 index and evidence schemas.
2. Complete need evidence, portfolio census, data policy, and role registry.
3. Freeze the schema ADR, baseline matrix, runner representation, and Living
   Node pre-registration.
4. Run deterministic structural checks and the full portable test suite.
5. Obtain and adjudicate a bounded independent review.
6. Issue exactly one verdict and synchronize `DECISIONS.md`, `PROGRESS.md`,
   `TASK_QUEUE.md`, and this root goal if promotion or termination follows.

After any material failure, classify it as evidence gap, schema defect, data or
role conflict, method invalidity, environment limitation, or product decision.
Apply a bounded repair, rerun the smallest relevant proof, and preserve both the
failure and mitigation. Do not silently weaken a gate.

STOP:

- Stop for missing credentials or accounts, requested paid work, private or
  sensitive data exposure, unclear source authority, destructive action,
  production change, legal/compliance uncertainty, or a product choice that
  materially changes scope.
- Stop after three consecutive failed mitigation attempts for the same blocking
  condition and record `BLOCKED` with exact evidence.
- Stop if unmet-need evidence is too weak to justify the pilot; issue
  `STOP_REPOFIT` or `REDIRECT_METHOD_ONLY` instead of broadening scope.
- Stop if independent benchmark roles or non-circular oracles cannot be
  established safely.

COMPLETE:

Section 0 is complete only when every applicable proof above is present, raw
limitations remain visible, portable verification passes, and exactly one
allowed verdict is recorded. Completion of Section 0 is not proof that RepoFit
works and does not itself authorize Section 1. Promotion requires the exact
`PROCEED_TO_GOAL_1` decision and a synchronized replacement of this root goal.
