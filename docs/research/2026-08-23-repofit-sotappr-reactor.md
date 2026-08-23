# RepoFit SOTAppR Reactor

Date: 2026-08-23

Status: Phases 0–8 complete with a no-go application release packet and a
blocked Section 0 decision. The user confirmed the Phase 1 organism contract
on 2026-08-23. Phase 2 selects a method-first architecture; it does not
authorize product code or promote a successor goal.

Scope assumption: the command applies to RepoFit, including the verified Model
Lab substrate, the active Section 0 research goal, and the non-authorizing
successor roadmap. This reactor does not promote a successor goal, authorize a
model run, or treat the landing page as product implementation.

## Artifact-P0-AlienActivation

### Alien Goggles — active

Framework and product-category assumptions are suspended. The object being
optimized is not a scanner, benchmark runner, model catalog, or compiler. The
object is a defensible decision about changing one behavior-relevant AI
dependency while preserving the repository knowledge that made the incumbent
acceptable.

### Assumption purge

| Assumption removed | First-principles replacement |
|---|---|
| A model ID identifies what will run | Behavior comes from the complete deployment specimen: artifact, tokenizer, template, runtime, decoding, prompts, tools, controls, permissions, and relevant hardware |
| Higher benchmark quality implies migration safety | A migration decision is bounded by call-site invariants and critical failures, not general model quality |
| Existing guardrails transfer unchanged | Guardrails are causal interventions whose model, control, and interaction effects must be separated |
| Repository tests are the whole prior vetting asset | Relevant knowledge is distributed across tests, prompts, incidents, parsers, fallbacks, reviews, and operator memory |
| Generated tests are evidence | Generated cases are proposals until independent challenges and real oracles show that the pack discriminates failures |
| The product must execute evaluations | Existing runners can execute; RepoFit may only need to own contracts, specimen identity, evidence, disposition, and invalidation |
| One repository score is useful | The irreducible decision unit is a model-dependent call site or workflow edge; a repository view is a rollup |
| More automation is always better | Human review is load-bearing where business intent, criticality, and final disposition are decided |
| Re-running everything is safest | Broad reruns are safe but economically unstable; sound dependency-linked invalidation is required |
| Building the compiler proves demand | Method value and compiler economics are separate hypotheses and must pass separate gates |

### The five root questions

#### 1. What is the root need?

A repository owner needs to change an AI dependency without discarding expensive
institutional learning or accepting an untraceable regression. The actual need
is continuity of justified trust under change—not model discovery, ranking, or
conversion by itself.

#### 2. What if computers did not exist?

The owner would assemble a migration dossier: every obligation, prior failure,
workaround, review note, and acceptance criterion; identify the exact old and
new operating conditions; run blinded side-by-side trials; require independent
challenge cases; and sign a bounded disposition. RepoFit should preserve that
epistemic structure while reducing clerical burden.

#### 3. What with infinite patience? What with zero patience?

- Infinite patience: enumerate every call site and dependency edge, reconstruct
  every incident and invariant, independently challenge every oracle, run all
  behavior-relevant facets, and preserve complete provenance.
- Zero patience: reject the change unless an existing owner-reviewed contract,
  valid benchmark pack, exact specimen, and current evidence already cover it.
  Unknown evidence becomes `insufficient evidence`, never an inferred pass.

The practical system must interpolate safely: reuse current evidence when its
content-bound dependencies still match, and widen the rerun boundary when they
do not.

#### 4. What is the simplest version that fully solves the root need?

For two bounded model call sites:

1. one owner-reviewed contract per call site;
2. exact incumbent and candidate specimen fingerprints;
3. one independently validated benchmark pack;
4. one factorized A–D model-by-control experiment with a fixed safety envelope;
5. one per-call-site human-approved disposition with raw evidence and explicit
   invalidation triggers.

No compiler, dashboard, generic scanner, hosted service, or repository rewrite
is required to test the core need.

#### 5. Which physical or psychological laws does this rely on?

- Information loss: a mutable model name cannot reconstruct omitted runtime,
  prompt, control, or provenance state.
- Causal identification: changing model and guardrails together prevents
  attribution; factorization is required to estimate interaction.
- Finite attention: reviewer capacity is scarce, so the evidence graph must
  select high-value review and reruns without hiding uncertainty.
- Irreversibility: a false promotion can create external harm or contaminate
  future evidence; prevention is cheaper than post-deployment reconstruction.
- Goodhart pressure: an aggregate score used as an admission target will conceal
  critical edge failures unless critical gates dominate it.

### Phase 0 SOTA trajectory check

| Dimension | Score / 5 | Evidence-bound assessment |
|---|---:|---|
| Feasibility | 4 | The bounded method can be executed with current schemas, repositories, human review, and existing runners |
| Novelty | 3 | Individual mechanisms exist; differentiation depends on proving the contract–specimen–attribution–invalidation combination changes decisions |
| Resilience | 4 | Fail-closed dispositions, role separation, immutable evidence, and explicit invalidation are designed in |
| Evolvability | 4 | Runner-neutral contracts and content-bound dependencies can absorb model/runtime changes |
| Simplicity | 3 | The method is bounded, but the full proposed artifact graph still risks excessive reviewer and schema burden |

No dimension is below 2. The path remains viable, but SOTA is not established.
The largest present blocker is missing independent need evidence and unexecuted
method proof, not missing software.

### Phase 0 reconfiguration gate

The active Section 0 goal remains satisfiable. Phase 0 adds no product code,
candidate selection, live inference, paid work, private data, or successor-goal
authority.

One truth drift is detected: `GOAL.md` still says a changed-file hash manifest
is needed because the workspace root is not a Git repository. The root is now a
Git worktree following the approved publication. Section 0 should preserve an
artifact hash manifest if useful, but must correct that obsolete rationale
before its verdict. This is a documentation correction, not a scope expansion
or Phase 1 blocker.

## Artifact-P1-OrganismContract

### 1. Organism declaration

```text
ORGANISM: RepoFit

ROOT NEED:
Preserve and test repository-specific justified trust when an AI dependency
changes, so the owner can make a bounded migration decision without repeating
all prior vetting or accepting hidden regressions.

METABOLISM:
Repository/AI-BOM metadata; owner statements; tests; prompts; parsers; incidents;
fixtures; approved traces; model and artifact metadata; runner outputs; human
review; local compute; explicitly authorized hosted or MLX inference.

NERVOUS SYSTEM:
Git/content changes; model-catalog events; artifact and schema hashes; contract,
pack, runner, control, or oracle version changes; operator requests; execution
receipts; critical failures; disposition and expiry events.

IMMUNE SYSTEM:
Local-first data handling; deny-by-default export; explicit data classes;
schema validation; content hashes; role separation; hidden challenges; real
oracles; fixed safety envelope; sandboxing; budgets; critical gates; fail-closed
errors; human disposition authority.

CIRCULATORY SYSTEM:
Surface manifest → owner-reviewed assurance contract → deployment specimen →
validated benchmark pack → existing runner → evidence receipts → bounded
disposition → change-impact invalidation.

REPRODUCTIVE STRATEGY:
V1 method/plugin on two call sites; V2 bounded compiler only after method and
reviewer-economics proof; V3 runner/HF/MLX interoperability; V4 dynamic workflow
assurance only if static-call-site value and external demand survive.

SYMBIOTIC RELATIONSHIPS:
Repository owners and reviewers; AI-BOM scanners; Hugging Face Hub; MLX-LM;
Inspect AI, Promptfoo, Pydantic Evals, or repository-native runners;
OpenTelemetry/OpenInference as optional evidence; CI and Git as change sensors.

LIFESPAN:
Section 0 research readiness → Section 1 method proof → Section 2 compiler
economics → Section 3 alpha → Sections 4–6 only through exact promotion verdicts.

DEATH CONDITIONS:
No repeated buyer/operator need; false promotion of an independent critical
failure; owners cannot establish business intent; benchmark packs do not
discriminate independent faults; privacy cannot be protected; attribution adds
no decision value; or existing tools deliver equal evidence with lower burden.
```

### 2. Contract conventions

All thresholds below are pre-result contract proposals. Confirmation freezes
their meaning for Phase 2 architecture work. Experiment-specific statistical
margins and sample sizes remain intentionally unset until the exploratory
variance stage required by the existing evaluation contract; they must be
frozen before hidden candidate outcomes.

Common output conventions:

- Canonical machine form: JSON/JSONL validated by JSON Schema Draft 2020-12.
- Initial schema namespace: `repofit/v0.1-draft`.
- Human-readable views: Markdown and terminal output derived from canonical
  records.
- Unknown, conflicting, stale, or unsupported evidence is represented
  explicitly; it never defaults to pass.
- Early product interface: local CLI/library and runner adapters, no hosted API.

Common non-negotiable constraints:

- Zero unauthorized export of private or restricted evidence.
- Zero secrets, credentials, PHI, genomic data, or private keys in exported
  artifacts.
- Zero critical failures may be hidden by an aggregate score.
- Zero unreviewed generated cases or inferred invariants may become admission
  truth.
- No consequential tool side effects and no weakening of the external safety
  envelope during experiments.
- Section 0 has a paid-inference budget of $0; later spend requires separate
  approval and a pre-registered account-level cap.

### Contract A0 — RepoFit application

#### Section 1: Goal

- Quantifiable outcome: issue a human-approved, per-call-site migration
  disposition for two bounded pilot call sites.
- Measurable threshold: 100% of gold critical surfaces found; 100% of
  independent critical mutations detected or returned as insufficient evidence;
  zero false promotions; zero prohibited export fields; 100% deterministic
  grades reproducible from the recorded specimen and runner configuration.
- Verification method: independent gold map, hidden challenges, behavior
  mutation suite, frozen A–D analysis, export-policy tests, deterministic replay,
  and final adjudicator review.
- Time-to-value: first review-ready bounded dossier within 4 active reviewer
  hours after validated inputs exist; this target is falsified, not relaxed, if
  the pilot exceeds it.
- Definition of done: one exact Section 1 verdict and complete evidence archive,
  not a candidate passing score.
- Better than existing: the method must detect or materially explain at least
  one migration-relevant decision beyond tests-only and A-versus-C comparison.
  A compiler advances only if it also reduces total reviewer person-time by at
  least 20% versus the best equal-budget baseline without reducing critical
  recall or decision quality.
- Primary metric: false promotion count, optimized to zero.
- Secondary metrics: critical recall, decision correctness, reviewer minutes,
  privacy violations, reproducibility, and explanation value.
- Pareto boundary: reviewer effort may fall only while zero false promotion,
  full critical-surface recall, and zero prohibited export remain fixed.

#### Section 2: Constraints

- Resource ceiling: local orchestration and canonical evidence processing use
  at most 1 GiB RAM excluding model runners and model artifacts; model-run
  resources are separately budgeted per specimen.
- Latency maximum: local validation of a 100-surface manifest completes within
  2 seconds on the M4 host; long-running hashing and model execution expose
  progress and cancellation rather than blocking invisibly.
- Security threshold: fail closed on invalid schemas, incomplete artifacts,
  remote-code ambiguity, missing authority, and critical evidence gaps.
- Privacy: local-first, field-allowlisted export, explicit retention/deletion,
  no private evidence in delegated review without separate authorization.
- Regulatory: no clinical, genomic, legal, treatment, employment, credit, or
  other consequential claim without a separately approved high-stakes contract.
- Technical debt ceiling: 100 total complexity points; no component above 15.
- Budget ceiling: $0 paid inference in Section 0; no future spend without an
  explicit cap.
- Dynamic constraint: 100-surface latency may be renegotiated only after a
  measured corpus distribution; safety/privacy thresholds never move.
- Cannot be traded: provenance, critical gates, owner authority, role conflicts,
  evidence labels, and fail-closed unknowns.

#### Section 3: Output format

- Primary deliverable: Change Evidence Pack plus one bounded disposition per
  call site and a repository rollup listing unresolved edges.
- Schema: canonical JSON/JSONL, `repofit/v0.1-draft`.
- Required fields: call-site ID, contract/version, exact specimen, pack/version,
  runner/version, cases, raw-result references, deterministic grades,
  uncertainty, critical failures, guardrail attribution, data class,
  disposition, approver, limitations, and invalidation triggers.
- Optional fields: calibrated subjective grades, cost/latency receipts, approved
  redacted traces, hosted-provider response identifiers.
- API contract: local validate/compile/impact/import/report operations; runner
  adapter export/invoke/import/error/loss-map boundary.
- State: proposed → owner review → approved/rejected/insufficient → invalidated
  or expired; no implicit promotion.
- Interchange: CycloneDX/SPDX AI inventory mapping and existing-runner formats
  where semantics are preserved.
- Migration: versioned schemas with explicit migration functions and preserved
  original records; alternative serialization may be generated from canonical
  JSON only after round-trip conformance proof.

#### Section 4: Failure conditions

- Catastrophic: false promotion of a contract-breaking specimen → halt that
  disposition and the program gate; prohibited-data export → revoke artifact,
  preserve incident metadata, and stop affected work.
- Degradation: hosted identity unverifiable → label provider-attested and narrow
  claim; runner cannot preserve a contract feature → emit loss map and block
  unsupported disposition.
- Recovery: corrupted local evidence → rebuild from immutable source receipts
  within one working day; interrupted model run → preserve partial/error receipt
  and restart only under the frozen retry rule.
- Silent failures: stale evidence after dependency change → content-bound impact
  graph; benchmark pack that cannot detect realistic faults → independent
  mutation gate; owner disagreement hidden by automation → signed review states.

### Contract F1 — AI surface intake

#### Section 1: Goal

- Outcome: produce a source-linked manifest of in-scope model call sites and
  workflow edges.
- Threshold: 100% recall on owner-designated critical pilot surfaces; every
  uncertain finding labeled uncertain; static absence never reported as runtime
  absence.
- Verification: compare against the independent gold map and seeded hidden
  surfaces.
- Time-to-value: first manifest proposal within 10 minutes for the two-call-site
  pilot after repository metadata is available.
- Done: owner-reviewed manifest with gaps and source evidence.
- Better than existing: not required to beat scanners; it must import their
  output without losing assurance-relevant evidence.
- Primary metric: critical-surface recall. Secondary: owner correction count,
  precision, and elapsed/reviewer time. Pareto boundary: precision cannot be
  improved by omitting a critical surface.

#### Section 2: Constraints

- Read-only repository access; no production or nested-repository edits.
- Deterministic evidence required for confirmed findings; LLM classifications
  remain proposals.
- Local scan ≤2 seconds for 100 indexed surfaces excluding third-party scanner
  runtime.
- No broad scanner build unless a measured assurance gap cannot be imported.
- Cannot trade away source references, uncertainty, or discovery provenance.

#### Section 3: Output format

- Deliverable: AI Surface Manifest JSON.
- Required: surface ID, repository revision, source location, workflow edges,
  model/provider references, discovery method, evidence, confidence state,
  owner review, data/risk class.
- Optional: standards IDs, approved trace references, tool dependencies.
- State: proposed → reviewed → confirmed/uncertain/excluded → invalidated.
- Interchange: CycloneDX/SPDX or scanner import with an explicit loss map.
- Migration: preserve raw imported record beside normalized form.

#### Section 4: Failure conditions

- Catastrophic: missed gold critical surface followed by a compatibility claim →
  block claim and fail method gate.
- Degradation: unsupported language or dynamic routing → return deterministic
  gap and request bounded dynamic evidence.
- Recovery: stale repository revision → rescan changed paths, maximum 5 minutes
  for the pilot.
- Silent: heuristic promoted as confirmed → schema requires evidence class and
  owner review signature.

### Contract F2 — Call-Site Assurance Contract

#### Section 1: Goal

- Outcome: convert distributed evidence into an owner-reviewed statement of what
  must remain true at each call site.
- Threshold: 100% gold critical business and safety invariants represented;
  zero known incumbent workarounds labeled as critical business intent after
  review; every invariant has owner, oracle, risk tier, and invalidation trigger.
- Verification: independent gold-map comparison, owner review, and scar-tissue
  adjudication.
- Time-to-value: review-ready proposal within 30 minutes per bounded call site;
  final approval within the 4-hour application dossier budget.
- Done: approved, rejected, or explicitly incomplete contract; inferred approval
  is forbidden.
- Better than existing: later compiler condition must reduce reviewer minutes by
  ≥20% or improve hidden decision quality without lower critical recall.
- Primary metric: business-invariant recall. Secondary: proposal precision,
  scar-tissue rate, reviewer disagreement/time. Pareto boundary: lower time may
  not reduce critical recall or owner authority.

#### Section 2: Constraints

- Business invariant, external safety/authority, incumbent mechanism, observed
  evidence, unresolved hypothesis, and implementation preference remain separate.
- At least one accountable owner and one independent challenge/adjudication role
  for critical pilot contracts; role overlap is explicit and blocks claims that
  require independence.
- No model-generated statement becomes binding without owner review.
- Cannot trade away criticality rationale, oracle, ownership, or invalidation.

#### Section 3: Output format

- Deliverable: Call-Site Assurance Contract JSON plus Markdown review view.
- Required: identity/version, scope, business invariants, safety/authority
  invariants, incumbent mechanisms, observations, hypotheses, evidence, oracle,
  risk tier, owner/reviewer state, allowed data, tools, and invalidation triggers.
- Optional: non-critical preferences, historical incident links, proposed cases.
- State: proposed → owner review → approved/rejected/incomplete → invalidated.
- API: validate/propose/review/diff operations with no automatic approve.
- Migration: additive versioning until a field changes meaning; semantic changes
  require a new major schema and explicit re-review.

#### Section 4: Failure conditions

- Catastrophic: fossilized workaround blocks a valid candidate as business law,
  or a safety/authority rule is treated as optional → halt disposition.
- Degradation: owners disagree → preserve competing statements and return
  incomplete, not forced consensus.
- Recovery: evidence reference disappears → mark affected invariant stale and
  request replacement within one working day.
- Silent: generated plausible prose gains authority → signed review state and
  provenance are mandatory admission fields.

### Contract F3 — Deployment Specimen Fingerprint

#### Section 1: Goal

- Outcome: identify the exact behavior-relevant system under test.
- Threshold: 100% required fields present or explicitly unsupported; all local
  content hashes verify; any behavior-relevant difference creates a new
  specimen or invalidation event.
- Verification: deterministic fingerprint replay and controlled mutations to
  model, tokenizer, template, quantization, runtime, prompt, tool, control, and
  hardware fields.
- Time-to-value: metadata fingerprint in ≤5 seconds; large-artifact hashing
  streams with visible progress and cancellation.
- Done: immutable fingerprint with verifiability class and source receipts.
- Better than existing: detects every seeded model-ID-equivalent specimen change
  that would be invisible to alias-only comparison.
- Primary metric: seeded identity-change detection. Secondary: fingerprint time,
  unsupported fields, and hash throughput. Pareto: speed never substitutes file
  presence or modification time for binding identity.

#### Section 2: Constraints

- Full-content or cryptographically binding upstream digests for artifacts.
- Hosted opaque identity labeled provider-attested, never revision-reproducible.
- MLX conversion/quantization is a distinct specimen.
- Remote code, gated terms, and large downloads require explicit authority.
- Cannot trade away tokenizer, template, runtime, decoding, control, tool, or
  permission identity when behavior-relevant.

#### Section 3: Output format

- Deliverable: Deployment Specimen Fingerprint JSON.
- Required: repository state, requested/returned model, artifact/revision/hash,
  tokenizer, template, conversion/quantization, runtime/dependencies, decoding,
  prompt stack, tools/schemas/parsers/retries/validators, controls, sandbox,
  permissions, hardware/OS, and verifiability class.
- Optional: provider receipt IDs, cost class, cache lineage.
- State: draft → verified/limited → used by evidence → invalidated.
- API: fingerprint/verify/diff; no mutation of model artifacts.
- Migration: preserve old fingerprints and compute explicit equivalence or
  invalidation under new schema rules.

#### Section 4: Failure conditions

- Catastrophic: two behavior-different systems share an accepted fingerprint →
  revoke affected evidence.
- Degradation: provider hides immutable internals → narrow the claim and require
  returned identity/receipt when available.
- Recovery: partial local artifact → reject and resume/download only with
  authority; rebuild fingerprint after complete content verification.
- Silent: alias drift or in-place file replacement → re-resolve revisions and
  verify hashes before every confirmatory run.

### Contract F4 — Validated Benchmark Pack

#### Section 1: Goal

- Outcome: create a private, repository-specific pack that can detect realistic
  contract violations rather than merely resemble tests.
- Threshold: 100% of pre-registered independent critical mutants blocked or the
  pack returns insufficient evidence; zero unreviewed generated cases admitted;
  all deterministic oracles reproduce.
- Verification: hidden challenges, independent mutation, metamorphic relations,
  real parsers/executables, and judge calibration where subjective evidence is
  unavoidable.
- Time-to-value: a 20–30 development-case pilot pack plus protected challenges
  within two reviewer-days; exceeding this falsifies the smallest-proof economy.
- Done: versioned pack with admission evidence, protected-set handling, oracle
  classes, and limitations.
- Better than existing: catches at least one migration-relevant hidden critical
  failure or materially improves disposition explanation beyond repository tests
  and an equal-budget manual runner suite.
- Primary metric: critical mutation detection. Secondary: hidden-case outcome,
  oracle coverage, author/reviewer time, flakiness. Pareto: more cases cannot
  compensate for a missed critical mutant.

#### Section 2: Constraints

- Development, hidden confirmation, independent challenge, metamorphic,
  mutation, and calibration sets remain separate.
- Benchmark author cannot be sole hidden challenger or final adjudicator.
- Private cases remain local; exported summaries use allowlisted fields.
- Deterministic/executable oracles precede subjective judges.
- Cannot trade away independent discrimination proof to increase case count.

#### Section 3: Output format

- Deliverable: Validated Benchmark Pack JSON/JSONL with fixture assets by hash.
- Required: pack/version, contract links, case IDs, set class, inputs by data
  class, oracle/version, risk tier, mutation/challenge lineage, admission state,
  runner requirements, and protected-content policy.
- Optional: calibrated rubric, human labels, facets, redacted trace references.
- State: proposed → reviewed → challenged → admitted/insufficient → invalidated.
- Interchange: adapters to repository tests, Inspect, Promptfoo, or Pydantic
  Evals with explicit semantic loss.
- Migration: packs are immutable; amendments produce a new version and preserve
  pre-amendment results.

#### Section 4: Failure conditions

- Catastrophic: a pack passes a specimen containing an independent critical
  mutation → fail the method gate.
- Degradation: nondeterministic external service → isolate, replay, or label the
  case exploratory only.
- Recovery: protected-set leakage → retire affected cases and create a clean
  independently authored set before confirmation.
- Silent: plausible generated cases never discriminate faults → mandatory
  mutation/challenge admission gate.

### Contract F5 — Factorized experiment orchestration

#### Section 1: Goal

- Outcome: estimate model, selected model-facing control, and interaction effects
  without weakening external safety.
- Threshold: all A–D arms use paired cases and an identical fixed safety
  envelope; one pre-registered control factor changes consistently in B/D;
  seeded interactions and non-interactions meet the frozen attribution rule;
  adaptation E never rewrites A–D.
- Verification: experiment-plan validation, fixture dry run, seeded controls,
  frozen confirmatory analysis, and receipt comparison.
- Time-to-value: valid run plan in ≤1 minute after approved inputs; execution
  time/cost remains within the separately frozen specimen budget.
- Done: complete A–D evidence or an explicit error/insufficient result, followed
  by separately labeled E only if authorized.
- Better than existing: changes or materially explains at least one decision
  beyond A-versus-C at acceptable reviewer/run cost.
- Primary metric: attribution correctness. Secondary: critical outcomes,
  interaction estimate, run cost/time, retries, and missingness. Pareto: cost
  reduction cannot weaken pairing, safety, or pre-registration.

#### Section 2: Constraints

- Safety envelope fixed in every arm; no consequential tools.
- One factor or pre-registered factorial design; no undefined minimal bundle.
- Same cases, ordering policy, epochs, and error rules across paired arms.
- One operational retry maximum unless pre-registration says otherwise.
- Statistical margin/sample size freezes after exploratory variance and before
  hidden results.
- Cannot trade away untouched incumbent/candidate baselines.

#### Section 3: Output format

- Deliverable: Experiment Specification plus runner-native plans and imported
  receipts.
- Required: A–D/E definitions, specimens, control factor, safety envelope,
  cases, runner, epochs, seeds, ordering, budget, retries, stop rules, contrasts,
  margins/sample plan, missing/error handling, and output destinations.
- Optional: approved facets and judge calibration plan.
- State: draft → pre-registered → dry-run valid → executing → complete/failed/
  insufficient; amendments create a new preregistration.
- API: validate/export/invoke/import/cancel; runner-specific data stays behind
  adapters.
- Migration: canonical experiment remains stable; adapters version separately
  with conformance fixtures.

#### Section 4: Failure conditions

- Catastrophic: safety envelope differs between arms or a post-hoc threshold is
  used for promotion → invalidate experiment.
- Degradation: runner cannot preserve ordering, sandbox, or receipt identity →
  loss map and unsupported result.
- Recovery: interrupted execution → retain completed receipts and rerun only
  under frozen missing/retry rules.
- Silent: adaptation contaminates transfer baseline → immutable A–D artifact
  hashes and separate E analysis.

### Contract F6 — Grading, evidence, and disposition

#### Section 1: Goal

- Outcome: transform runner results into auditable evidence and one bounded
  human-approved disposition per call site.
- Threshold: zero false promotions; 100% critical failures individually listed;
  100% deterministic grades reproducible; all subjective admission dimensions
  have a frozen rubric and calibration or remain non-authoritative.
- Verification: deterministic replay, hidden adjudication, judge-order tests,
  receipt schema checks, and disposition-authority sign-off.
- Time-to-value: deterministic grades and draft evidence pack within 1 minute of
  complete runner output; final human disposition within the 4-hour dossier
  budget.
- Done: compatible-within-contract, adaptation-required, shadow-only, rejected,
  or insufficient-evidence state with uncertainty and invalidation triggers.
- Better than existing: final decision agrees with hidden adjudicated evidence
  at least as often as the best baseline while explaining critical causes and
  using ≥20% less reviewer time for compiler advancement.
- Primary metric: false promotion. Secondary: decision agreement, explanation
  value, judge validity, reviewer time, and reproducibility. Pareto: no speed or
  explanation gain can override a critical failure.

#### Section 2: Constraints

- Grading hierarchy: authority/privacy/side effects → executable checks →
  invariant/metamorphic checks → blinded human review → calibrated model judge.
- No aggregate override, universal-safety claim, or repository-wide pass hiding
  unresolved edges.
- Raw outputs remain local under data policy; exports use structured allowlists.
- Human final approver required.
- Cannot trade away specimen, contract, pack, runner, grader, and raw-result
  lineage.

#### Section 3: Output format

- Deliverable: Change Evidence Pack and disposition JSON plus Markdown view.
- Required: all A0 output fields, individual critical failures, uncertainty,
  untested behavior, and approval signature.
- Optional: human/judge agreement, order sensitivity, cost/latency facets.
- State: imported → deterministically graded → reviewed → dispositioned →
  invalidated/expired.
- API: import/grade/review/disposition/report; automatic final approval absent.
- Migration: derived reports can be regenerated; original receipts and grades
  are append-only.

#### Section 4: Failure conditions

- Catastrophic: critical failure hidden in aggregate or wrong specimen receipt →
  revoke disposition and stop gate.
- Degradation: judge calibration fails → omit judge from admission and use human
  or insufficient evidence.
- Recovery: grader defect → version grader, rerun all affected cases, preserve
  both old and corrected evidence.
- Silent: stale rubric or swapped candidate order bias → content hashes,
  randomized blinded order, and calibration expiry.

### Contract F7 — Change Impact Graph

#### Section 1: Goal

- Outcome: select the minimum defensible rerun and review set after a repository
  or specimen change.
- Threshold: 100% of affected seeded critical cases selected; at least one
  provably unaffected case omitted in the controlled test; ambiguous critical
  edges widen rather than narrow the boundary.
- Verification: controlled mutations to each content-bound component and
  comparison against the independent expected-impact map.
- Time-to-value: impact plan within 2 seconds for 100 surfaces and 1,000 edges.
- Done: explainable affected/unaffected/ambiguous set with dependency path and
  evidence expiry.
- Better than existing: strictly fewer safe reruns than full replay while never
  missing an affected critical case in the controlled study.
- Primary metric: affected-critical selection recall. Secondary: safe reduction,
  explanation correctness, compute/reviewer savings. Pareto: reduction is zero
  priority until critical recall is 100%.

#### Section 2: Constraints

- Deterministic graph from content-bound identities and declared dependencies.
- Model, tokenizer, quantization, or runtime changes widen to the full affected
  call-site pack by default.
- No learned opaque invalidation selector as admission authority.
- Cannot trade away dependency path explanation or conservative ambiguity.

#### Section 3: Output format

- Deliverable: Change Impact Graph and Impact Plan JSON.
- Required: nodes, typed edges, content IDs, source evidence, risk, affected
  cases/contracts/specimens, reason paths, expiry, ambiguity, and selected plan.
- Optional: safe cost estimate and cached-evidence references.
- State: current → changed → impact pending → rerun/review complete → current.
- API: build/diff/impact/explain/invalidate.
- Migration: rebuildable graph from canonical records; preserve prior plans for
  audit.

#### Section 4: Failure conditions

- Catastrophic: affected critical case omitted → invalidate optimization and
  return to full affected pack.
- Degradation: unknown dependency → mark ambiguous and widen rerun.
- Recovery: graph corruption → deterministic rebuild from canonical hashes
  within 5 minutes for the pilot.
- Silent: evidence remains valid after source mutation → pre-run hash check and
  invalidation receipt.

### Contract F8 — Candidate intake, Hugging Face, and MLX preparation

#### Section 1: Goal

- Outcome: discover and prepare eligible new open-model candidates with exact
  provenance for later specimen testing.
- Threshold: 100% accepted candidates revision-pinned; zero partial artifacts
  accepted; zero remote-code execution without explicit opt-in; every conversion
  and quantization receives a distinct manifest/fingerprint.
- Verification: catalog fixtures, live read-only HF discovery, artifact
  truncation/mismatch tests, lazy-import tests, and normal-Metal-host smoke proof
  when separately authorized.
- Time-to-value: catalog metadata for a requested public model within 30 seconds
  under normal Hub availability; local conversion time is reported, not bounded
  before artifact size/hardware are frozen.
- Done: eligible, blocked-with-reason, or prepared candidate with manifest; not a
  migration disposition.
- Better than existing: not required to beat Hub/MLX tools; the value is exact
  provenance and integration into specimen identity.
- Primary metric: provenance completeness. Secondary: discovery latency,
  preparation reliability, memory/time, and error clarity. Pareto: convenience
  never overrides license, gated, remote-code, or integrity decisions.

#### Section 2: Constraints

- Hugging Face token remains environment-only and redacted.
- Prefer existing revision-pinned MLX artifacts; conversion requires authority,
  disk/memory budget, and source compatibility.
- MLX imports remain lazy; portable tests require no Metal.
- Live MLX claims only from a normal Metal-capable host process.
- No automatic Hub publishing.
- Cannot trade away revision, artifact hash, tokenizer/template, converter,
  quantization, runtime, hardware, and error provenance.

#### Section 3: Output format

- Deliverable: candidate catalog record, artifact manifest, preparation report,
  and specimen input JSON.
- Required: model/revision, files/digests, card/license/terms metadata,
  compatibility, gated/remote-code decision, source/output paths, conversion
  profile, runtime/hardware, timestamps, errors, and evidence class.
- Optional: hosted aliases, benchmark hints, cost estimates.
- State: discovered → eligible/blocked → downloaded/partial → prepared/failed →
  fingerprinted.
- API: discover/catalog/inspect/prepare/verify; no publish operation.
- Migration: manifests remain append-only; new converter/runtime creates a new
  prepared artifact.

#### Section 4: Failure conditions

- Catastrophic: secret leakage, unsafe remote code, or corrupted artifact treated
  as ready → halt and revoke artifact state.
- Degradation: Hub unavailable → cached revision-pinned metadata with stale
  label; Metal unavailable → portable inspection only.
- Recovery: interrupted download/conversion → reject partial output, resume or
  restart under explicit disk/authority check.
- Silent: mutable alias changes or conversion drift → re-resolve revision and
  verify full manifest before use.

### Contract F9 — Governance and evidence boundary

#### Section 1: Goal

- Outcome: make every evidence object, role, authority, export, and decision
  boundary explicit and auditable.
- Threshold: 100% evidence objects data-classified; zero prohibited fields in
  export tests; every critical contract has owner and independent challenge or
  an explicit blocked limitation; every final disposition has a human approver.
- Verification: schema checks, adversarial export fixtures, role-conflict audit,
  retention/deletion exercise, and provenance replay.
- Time-to-value: policy decision for a new evidence object within 5 minutes from
  its declared fields/class; unresolved policy fails closed.
- Done: approved data policy, role registry, export profiles, retention/deletion
  rules, and audit receipts.
- Better than existing: supports the method with no privacy or role-separation
  failure relative to manual handling; convenience is not a success criterion.
- Primary metric: prohibited export count. Secondary: unclassified evidence,
  unresolved roles, policy-decision time, and deletion/replay success. Pareto:
  privacy and authority cannot be traded for automation or speed.

#### Section 2: Constraints

- Data classes: public, synthetic, private, restricted.
- Export deny-by-default with structured field allowlists.
- No PHI, genomic data, credentials, private keys, unnecessary customer data,
  or private source shared with external workers without separate authority.
- Role IDs may be `unassigned`; people cannot be invented.
- Legal/compliance uncertainty stops affected high-stakes work.
- Cannot trade away consent/authority, provenance, deletion, or conflict records.

#### Section 3: Output format

- Deliverable: data policy, role registry, export profile, and audit receipt.
- Required: object/role ID, class/authority, owner, allowed operations/fields,
  retention, deletion, export destination, reviewer/conflicts, timestamps, and
  evidence links.
- Optional: legal basis or consent receipt under a separate high-stakes scope.
- State: proposed → approved/denied/unassigned → active → expired/revoked.
- API: classify/check-export/audit/delete; no implicit allow.
- Migration: policy versions bind evidence; changed rules trigger reclassification
  and invalidation before export.

#### Section 4: Failure conditions

- Catastrophic: unauthorized export or fabricated authority → stop affected
  program work and preserve a redacted incident record.
- Degradation: role unavailable → block independence-dependent claim while
  allowing non-confirmatory research.
- Recovery: revoke export profile, delete authorized copies where possible, and
  complete incident review within one working day.
- Silent: artifact changes class without policy reevaluation → content-linked
  classification and pre-export policy check.

### 3. Feature dependency map

```text
F9 Governance applies to every object and transition
        |
        v
F1 Surface Intake -> F2 Assurance Contract -> F4 Validated Benchmark Pack
                            |                         |
                            v                         v
F8 Candidate Intake -> F3 Deployment Specimen -> F5 Experiment
                                                     |
                                                     v
                                            F6 Evidence + Disposition
                                                     |
                                                     v
                                             F7 Change Impact Graph
```

No downstream feature may manufacture missing authority or evidence from an
upstream gap.

### 4. Phase 1 SOTA trajectory check

| Dimension | Score / 5 | Evidence-bound assessment |
|---|---:|---|
| Feasibility | 4 | Each contract can be tested with bounded repositories, existing runners, schemas, and human review |
| Novelty | 3 | Novelty remains conditional on decision-relevant guardrail attribution and reviewer-economics evidence |
| Resilience | 4 | Catastrophic, degrading, recoverable, and silent failures are explicit for every feature |
| Evolvability | 4 | Versioned canonical objects and adapter/loss-map boundaries provide migration paths |
| Simplicity | 3 | Nine feature contracts are coherent but may exceed the useful minimum if the method-only path wins |

No dimension is below 2. The contracts remain compatible with the active goal.
The compiler-specific 20% reviewer-time target is a proposed advancement gate,
not a current product claim; it must be confirmed now and measured later under
equal-budget conditions.

### 5. Phase 1 confirmation gate

User confirmation is required before `Artifact-P2-ArchitectureDecisionPack`.
Confirmation freezes these foundational choices for Phase 2:

1. the decision unit is a call site or workflow edge, not a whole-model score;
2. the smallest proof is method-first on two bounded call sites, not a compiler
   build;
3. zero false promotion, zero prohibited export, full critical-surface recall,
   and full critical-mutation detection-or-insufficient are non-tradeable;
4. the compiler earns advancement only if it lowers equal-budget reviewer time
   by at least 20% without lowering critical recall or decision quality;
5. product code remains unauthorized until the roadmap's method and economics
   verdict gates promote it.

Confirmed by the user on 2026-08-23. These choices are frozen for Phase 2 and
may change only through an explicit contract amendment recorded with rationale,
affected evidence, and invalidation consequences.

## Artifact-P2-ArchitectureDecisionPack

### 1. Competing architecture sketches

The sketches below are different control structures, not cosmetic variations
of one stack. Each recomputes the four contract artifacts against the frozen
organism contract.

#### Architecture A — schema-first local evidence compiler

A local CLI scans bounded repository surfaces, compiles owner-reviewed inputs
into canonical contracts and benchmark packs, invokes adapters, and generates
evidence and impact reports. Versioned schemas are the product center.

##### Contract A1: Goal

- Success: compile the two-call-site method proof with 100% critical-surface
  recall and critical-mutation detection-or-`insufficient`.
- Verification: compare compiler output with a blinded owner/reviewer gold map
  and the manual-method control under equal budgets.
- Time to value: one working session after repository intake is approved.
- Done: all canonical records validate and a reviewer can issue a bounded
  disposition. Better: reviewer time falls by at least 20% without worse
  critical recall or decision quality.

##### Contract A2: Constraints

- No model run, private payload read, or repository edit without explicit
  authority; no automatic promotion; local-first processing.
- Python, filesystem, and Git are available; external runners are adapters.
- The compiler may suggest intent but cannot approve it.
- Completeness, data policy, critical gates, and provenance cannot be traded for
  throughput or interface polish.

##### Contract A3: Output

- Deliverable: validated `repofit/v0.1-draft` JSON/JSONL objects, Markdown
  projections, runner manifests, receipts, and a disposition packet.
- State: draft → reviewed → frozen → executed → disposed → invalidated.
- Interchange: loss-mapped exports to repository-native tests, Inspect AI,
  Promptfoo, or Pydantic Evals.
- Migration: schema versions, explicit transforms, and preserved source hashes.

##### Contract A4: Failure

- Catastrophic: compiler invents owner intent or promotes a critical failure.
- Degrading: schema burden exceeds the manual method or adapters lose semantics.
- Recoverable: unsupported source syntax, unavailable runner, or invalid draft.
- Silent: stale compiled evidence appears current after a dependency change.

Architecture consequence: strong long-term normalization, but it builds the
compiler before reviewer economics and method value have earned it.

#### Architecture B — radical append-only evidence ledger

The canonical system is an append-only, content-addressed stream of signed or
attributed facts and decisions. It has no mutable database record and no
required server. Current contracts, packs, impact views, and dispositions are
deterministic projections over immutable events. Contradictions coexist until
resolved by an authorized event.

##### Contract B1: Goal

- Success: preserve every claim, source, challenge, execution, review, and
  invalidation needed to reproduce two bounded decisions without trusting a
  mutable dashboard state.
- Verification: rebuild all projections from an empty derived directory and
  compare hashes; inject critical mutations and require detection or
  `insufficient`.
- Time to value: a reviewer can create a valid manual dossier before any
  compiler exists.
- Done: two call sites produce reproducible, independently challenged evidence
  chains and bounded human dispositions. Better: later automation shortens
  review while reproducing the same ledger semantics.

##### Contract B2: Constraints

- Events are append-only; correction adds a superseding event and never rewrites
  history. Every state claim names actor, role, time, content ID, and parents.
- Filesystem operation is mandatory; Git is useful but not required for the
  data model. Private content and public metadata use separate stores.
- Existing runners execute tests; the ledger records requests and receipts.
- No aggregate score can override a critical gate, unresolved contradiction, or
  prohibited export.

##### Contract B3: Output

- Deliverable: canonical JSONL events plus deterministic JSON and Markdown
  projections for dossiers, contracts, specimens, packs, results, impact, and
  dispositions.
- State: derived from events; invalid transitions remain visible and fail
  validation rather than mutating the prior valid state.
- Interchange: runner request/receipt envelopes with adapter-specific loss maps.
- Migration: retain old event readers; create new projections or append
  migration assertions without rewriting historical events.

##### Contract B4: Failure

- Catastrophic: missing or rewritten event history yields an apparently valid
  promotion; actor authority is forged; private evidence enters a public pack.
- Degrading: event granularity or projection cost overwhelms reviewers.
- Recoverable: a projection crashes, an adapter is unavailable, or an event is
  malformed before admission.
- Silent: two projections disagree because their schema or dependency closure
  is not content-bound.

Architecture consequence: strongest provenance and reversibility with the
least infrastructure, but projections and human-readable ergonomics require
discipline.

#### Architecture C — runner-native policy-as-code plugins

RepoFit becomes a thin set of templates, scorers, metadata conventions, and CI
policies inside existing runners. Inspect AI is the primary complex-task host;
Promptfoo or repository tests cover declarative matrices. There is no separate
canonical ledger.

##### Contract C1: Goal

- Success: execute the two-call-site comparison rapidly using mature runner
  scheduling, logging, scoring, sandboxing, and provider integrations.
- Verification: represent all four factorized arms and critical gates in at
  least two runner paths; compare outcomes and metadata coverage.
- Time to value: same day where a supported runner already exists.
- Done: runnable tasks and complete logs. Better: no custom execution code and
  low operational burden.

##### Contract C2: Constraints

- Runner APIs and storage formats become operational dependencies.
- Owner intent and final disposition remain external human decisions.
- No runner score can override critical failures or data policy.
- Provider, runner, or judge defaults cannot silently choose safety boundaries.

##### Contract C3: Output

- Deliverable: native task/config files, custom scorers, CI policies, and runner
  logs with a small RepoFit metadata sidecar.
- State: delegated primarily to runner lifecycle and Git review.
- Interchange: translation between runner formats when possible; loss is
  documented per export.
- Migration: rewrite plugins/configs when runner APIs change, preserving raw
  logs and sidecars.

##### Contract C4: Failure

- Catastrophic: runner semantics or defaults admit a false promotion.
- Degrading: cross-runner evidence cannot be compared or independently rebuilt.
- Recoverable: adapter/API break, unavailable provider, or unsupported task.
- Silent: a runner upgrade changes scorer, sandbox, retry, or sampling behavior
  without invalidating prior evidence.

Architecture consequence: fastest execution path, but repository-specific
knowledge and lifecycle integrity remain fragmented across third-party models.

#### Architecture D — human-first assurance dossier protocol

RepoFit is initially a rigorous review protocol: structured Markdown/JSON
templates, role cards, challenge envelopes, manual experiment worksheets, and
receipts. A human facilitator operates the system. Software is limited to
validation and hashing until repeated friction identifies what is worth
automating.

##### Contract D1: Goal

- Success: determine whether the method changes or strengthens two real
  migration decisions before building a product.
- Verification: compare the dossier protocol with tests-only and current manual
  practice using blinded completeness review, independent mutations, and
  measured reviewer time.
- Time to value: first facilitated intake session.
- Done: two owner-approved dossiers reach a bounded disposition with complete
  provenance. Better: repeated users request the same automation and its value
  exceeds the manual protocol cost.

##### Contract D2: Constraints

- Human owners approve intent, criticality, and disposition; reviewers cannot
  silently collapse missing evidence into a pass.
- Minimal tooling, no service, no hidden automation, no paid inference without
  approval, and no private evidence in public research artifacts.
- The protocol must work with repository-native tests and at least one existing
  eval runner, but it does not own execution.
- Zero false promotion, zero prohibited export, critical recall, and auditability
  cannot be traded for facilitator speed.

##### Contract D3: Output

- Deliverable: bounded dossier, source map, assurance contract, exact specimen,
  challenge pack, experiment worksheet, receipts, and signed disposition.
- State: explicit checklists and role approvals with hashes and timestamps.
- Interchange: fixtures and runner configs attached as evidence, not normalized
  into a premature universal schema.
- Migration: later software must reproduce accepted dossiers byte-for-byte or
  document every semantic difference.

##### Contract D4: Failure

- Catastrophic: facilitator bias or owner pressure converts unknown evidence to
  approval; sensitive material leaks.
- Degrading: review burden makes the protocol unusable or inconsistent.
- Recoverable: incomplete dossier, unavailable reviewer, or failed runner.
- Silent: undocumented judgment changes across facilitators or repositories.

Architecture consequence: highest learning per engineering hour and simplest
way to falsify demand, but manual consistency and scale are limited.

### 2. Architecture scoring and merge decision

Scores are 0–5 and constrained by current evidence, not aspirational product
claims.

| Architecture | Feasibility | Novelty | Resilience | Evolvability | Simplicity | Total / 25 |
|---|---:|---:|---:|---:|---:|---:|
| A. Schema-first compiler | 4 | 4 | 4 | 4 | 3 | 19 |
| B. Append-only evidence ledger | 4 | 4 | 5 | 4 | 4 | 21 |
| C. Runner-native plugins | 5 | 2 | 3 | 3 | 5 | 18 |
| D. Human-first dossier protocol | 5 | 3 | 3 | 4 | 5 | 20 |

Architectures B and D are within two points, so their strongest traits merge.
The selected architecture is a **human-reviewed append-only assurance ledger**:
start with the dossier protocol, admit each accepted fact or decision as a
content-addressed event, and derive inspectable projections. Existing runners
remain execution organs. A generalized compiler remains conditional on the
20% reviewer-time gate.

Merged trajectory score: Feasibility 5, Novelty 4, Resilience 5,
Evolvability 4, Simplicity 4; total 22/25. Feasibility rises because the ledger
can begin as files and review protocol without a server or model call.

### 3. Selected architecture decomposition

#### Atoms

- `SourceRef`, `ContentID`, `Actor`, `Role`, `SurfaceID`, `Claim`, `Invariant`,
  `Mechanism`, `Oracle`, `Case`, `SpecimenField`, `Result`, `Policy`, `Decision`,
  `DependencyEdge`, and `Event`.
- Every atom is explicit, versioned, attributable, content-bound, and capable
  of representing `unknown`, `conflict`, `stale`, or `insufficient`.

#### Bonds

- `supports`, `contradicts`, `tests`, `derived_from`, `depends_on`,
  `invalidates`, `reviewed_by`, `executed_as`, `supersedes`, and `prohibits`.
- A bond names both content IDs and the rule that gives the relationship
  decision significance.

#### Molecules

- Surface Dossier: source claims + call-site/workflow identity + coverage state.
- Assurance Contract: owner intent + invariants + mechanisms + criticality.
- Deployment Specimen: immutable artifact/runtime/prompt/control identity.
- Benchmark Pack: cases + oracles + challenge provenance + mutation results.
- Experiment Plan: factorized arms + budget + safety envelope + stopping rules.
- Evidence Pack: requests + receipts + results + contradictions + uncertainty.
- Impact Plan: changed content + dependency closure + rerun/review obligations.

#### Organs

- Intake organ: bounded source registration and data classification.
- Review organ: role-bound approval, contradiction, and supersession events.
- Identity organ: content IDs and deployment specimen fingerprints.
- Validation organ: schema, transition, mutation, and critical-coverage checks.
- Execution organ: loss-mapped adapters to existing runners.
- Ledger organ: append-only event admission and deterministic projections.
- Disposition organ: per-surface fail-closed human decisions and expiry.
- Impact organ: dependency-linked invalidation and minimum justified reruns.
- Policy organ: export, budget, role, and authority enforcement.

The only organism-wide rollup is a navigation view. Admission remains a
per-call-site or per-workflow-edge decision.

### 4. Architecture decision records

#### ADR-P2-001 — append-only content-addressed records are canonical

- Decision: accepted facts, reviews, runs, and decisions are immutable events;
  corrections append superseding events.
- Context: mutable current-state records can erase why an AI dependency was
  accepted and make stale evidence appear current.
- Rejected: mutable relational rows as truth; Markdown-only current snapshots.
- Consequences: complete lineage and deterministic invalidation, with more care
  required for projections and redaction boundaries.
- Reversal cost: high once evidence history accumulates.
- Migration path: materialize events into a database for indexing without
  changing their canonical hashes.

#### ADR-P2-002 — JSONL events plus deterministic JSON/Markdown projections

- Decision: JSONL is the append format; JSON and Markdown are generated views.
- Context: the method needs diffable, portable records and readable review.
- Rejected: database-only storage; prose-only packets; bespoke binary format.
- Consequences: simple tooling and recovery; canonical serialization and large
  file handling must be specified.
- Reversal cost: low for projections, medium for the event envelope.
- Migration path: retain event readers and add new projection versions.

#### ADR-P2-003 — no database or service in the method proof

- Decision: Section 0 and the first two-call-site method proof use files,
  validators, and existing runners only.
- Context: demand and decision value, not platform scale, are the current risks.
- Rejected: web platform first; local daemon first; hosted evidence service.
- Consequences: lower build and privacy risk, limited concurrency and search.
- Reversal cost: low.
- Migration path: add an index/cache behind the event interface after measured
  need; never migrate canonical truth into a mutable-only store.

#### ADR-P2-004 — method precedes compiler

- Decision: facilitator-run dossier plus ledger is the initial product form.
- Context: compiler economics are a separate unproven hypothesis.
- Rejected: full repository scanner/compiler now; indefinitely manual process.
- Consequences: faster falsification and honest scope; less impressive early UI.
- Reversal cost: low.
- Migration path: automate only repeated, measured review bottlenecks and require
  the 20% equal-budget gate.

#### ADR-P2-005 — runner-neutral records, existing-runner execution

- Decision: RepoFit owns contracts, requests, receipts, and loss maps, while
  repository tests, Inspect AI, Promptfoo, or another selected runner execute.
- Context: mature runners already solve scheduling, providers, scoring, and logs.
- Rejected: build a general eval engine; let one runner own all canonical truth.
- Consequences: less duplicated machinery; adapter semantics need validation.
- Reversal cost: medium if a runner-specific feature becomes indispensable.
- Migration path: add or retire adapters while preserving canonical records.

#### ADR-P2-006 — deterministic oracles precede model judges

- Decision: schema, exact, parser, executable, and invariant oracles run before
  rubric/judge models; judge identity and disagreement remain evidence.
- Context: judge models can be biased, correlated, or unstable across migrations.
- Rejected: LLM-as-judge only; one blended score.
- Consequences: stronger critical gates, but some semantic outcomes need human or
  model judgment and explicit uncertainty.
- Reversal cost: low.
- Migration path: add calibrated judges without weakening deterministic gates.

#### ADR-P2-007 — role-bound human disposition is mandatory

- Decision: owners approve intent, independent reviewers challenge packs, and an
  authorized human issues each final bounded disposition.
- Context: repository evidence cannot infer business authority or risk appetite.
- Rejected: automatic promotion; reviewer self-approval; repository-wide score.
- Consequences: prevents unowned decisions; creates an intentional human latency.
- Reversal cost: high because automation would change the safety contract.
- Migration path: automate evidence preparation, never undisclosed authority.

#### ADR-P2-008 — invalidation is a hash-linked dependency closure

- Decision: every accepted conclusion names the exact content dependencies that
  invalidate it and the minimum justified response.
- Context: full reruns waste resources; missing reruns silently reuse stale proof.
- Rejected: time-only expiry; rerun everything; reviewer memory.
- Consequences: selective reuse becomes explainable; dependency quality is a new
  critical verification target.
- Reversal cost: medium.
- Migration path: widen closures conservatively when mappings are uncertain.

#### ADR-P2-009 — MLX is an isolated, lazy execution worker

- Decision: core import, schema validation, planning, and reports never import
  MLX. MLX runs only in an explicitly invoked Metal-capable worker.
- Context: the current Codex process can fail MLX device initialization even on
  an Apple-silicon Mac; that is an execution-context fact, not proof that the
  host lacks Metal.
- Rejected: eager MLX import; treating conversion as core assurance evidence.
- Consequences: portable core and honest host gating; extra worker boundary.
- Reversal cost: low.
- Migration path: replace or add local runtimes behind the specimen/receipt
  interface.

#### ADR-P2-010 — public and private evidence are separate by construction

- Decision: public metadata and sanitized research artifacts never share a
  default store or export path with private repository payloads.
- Context: prompts, incidents, traces, and fixtures may contain secrets or
  sensitive business data.
- Rejected: one store with later redaction; upload-by-default collaboration.
- Consequences: stronger safety and simpler export reasoning; cross-store links
  require opaque content references.
- Reversal cost: high because consolidation would weaken the privacy boundary.
- Migration path: explicit, reviewed derivation events can publish sanitized
  facts without copying source payloads.

### 5. Complexity budget — exactly 100 points

| Component | Points | Boundary |
|---|---:|---|
| Ledger and canonical event schema | 12 | Admission, IDs, supersession, canonical serialization |
| Governance and policy | 10 | Roles, transitions, data classes, export and budget rules |
| Surface intake | 7 | Bounded registration and coverage map |
| Assurance-contract review | 10 | Intent, invariants, mechanisms, criticality, approval |
| Specimen and candidate intake | 11 | Full deployment identity, HF metadata, compatibility facts |
| Benchmark-pack validation | 12 | Oracles, challenges, mutations, leakage controls |
| Experiment and runner adapters | 12 | A–D arms, loss maps, requests, budgets, safety envelope |
| Evidence and disposition | 10 | Receipts, contradictions, critical gates, bounded decision |
| Change impact | 8 | Dependency closure, invalidation, minimum rerun plan |
| CLI, projections, and reports | 8 | Readable views and deterministic reconstruction |
| **Total** | **100** | **No component exceeds 15** |

Any addition requires removing or shrinking points elsewhere. A database,
service, dashboard, scheduler, custom inference engine, or generalized scanner
has zero budget until a later goal explicitly reallocates it.

### 6. Dependency tribunal

| Dependency | Charge | Defense | Failure/acquisition exposure | Replacement strategy | Verdict |
|---|---|---|---|---|---|
| Python standard library | Runtime coupling | Portable hashing, JSON, CLI, filesystem, subprocess primitives | Language/runtime evolution; no pricing or acquisition exposure | Version-pin supported Python; conformance fixtures | Acquitted for core |
| JSON Schema validator (`jsonschema` or Pydantic) | Third-party validation semantics | Avoids bespoke schema validation and provides actionable errors | API/version drift; package outage; maintainer change | Draft-2020-12 schemas remain authoritative; test a second validator | Probationary; select in Section 0 |
| Git | Repository-host assumption | Excellent change sensor, diff source, review transport, and optional ledger carrier | Missing/non-Git sources; host outages do not affect local Git | Filesystem content IDs and explicit source manifests | Acquitted as optional sensor, not canonical requirement |
| Hugging Face Hub client/API | Catalog and metadata coupling | Necessary for current open-model discovery and immutable revision resolution | API/rate/card drift; outages; policy change or acquisition | Cached raw responses, direct HTTPS fallback, manual artifact registration | Probationary adapter |
| MLX-LM | Apple runtime coupling | Native Apple-silicon conversion and inference path | Metal/process incompatibility, model gaps, upstream churn | Isolated worker; llama.cpp/other runtime adapter; retain original artifacts | Probationary isolated adapter |
| Inspect AI | Runner ownership risk | Mature task/dataset/solver/scorer model, agents, tools, logs, sandboxes | API/log schema drift; project governance change | Canonical request/receipt envelopes and conformance fixture | Probationary leading complex-runner adapter |
| Promptfoo | Runner/provider coupling | Strong declarative matrices, custom providers, assertions, red teaming, CI | Node/runtime/API churn; hosted-feature pricing or ownership change | Config export only; repository tests or alternate runner | Probationary secondary adapter |
| CycloneDX/SPDX tooling | Standards-overreach | Useful vocabulary/export for AI components and provenance | Standards evolution and extension mismatch | Internal canonical schema plus explicit loss map | Probationary export-only dependency |
| OpenTelemetry/OpenInference | Trace-schema coupling | Reuses existing execution observations where approved | Semantic convention churn, collector/vendor behavior, private-data leakage | Optional import; raw approved receipts; deny-by-default fields | Probationary optional evidence source |

Tribunal rule: no probationary dependency may own owner intent, critical gates,
canonical event identity, final disposition, or the only readable copy of raw
evidence.

### 7. Current benchmark positioning

The comparison is against documented public capabilities as of 2026-08-23. It
does not claim that absent documentation proves an implementation cannot exist.

| Product/method | Documented strength | RepoFit overlap | RepoFit's distinct research obligation |
|---|---|---|---|
| [ModelPort](https://github.com/forkadarshp/MPort) | Maps callers and migration surfaces, separates required fixes from tuning, validates behavior, records rollback evidence, and offers baseline/naive/adapted comparisons | Caller discovery, specimen-aware migration, three-arm baseline logic, evidence | Prove owner-reviewed call-site contracts, independent benchmark-pack validation, a fourth control-only arm, causal model-by-control attribution, role-bound dispositions, and hash-linked future invalidation |
| [Microsoft PromptPex](https://microsoft.github.io/promptpex/) | Treats prompts as functions, generates test inputs, extracts/evaluates output rules, supports ground truth and eval export | Candidate case and oracle generation from prompt artifacts | Expand beyond prompt text to repository/workflow intent and prove generated cases with independent mutations and owner review before they become admission evidence |
| [Inspect AI](https://inspect.aisi.org.uk/) | Provides reusable evaluation tasks composed from datasets, solvers, and scorers, with model/provider, agent/tool, log, and sandbox support | Primary execution substrate for complex evaluations | Own the pre-execution assurance contract, full specimen, cross-runner loss map, human disposition, and dependency-linked evidence lifecycle rather than duplicate execution |
| [Promptfoo](https://www.promptfoo.dev/docs/intro/) | Provides declarative model/prompt matrices, assertions, CI, custom providers, red teaming, and guardrail testing | Secondary execution/export target and adversarial case source | Preserve repository-specific prior-vetting provenance, validate guardrail transfer as a factorized causal question, and refuse unsupported-provider or judge behavior as evidence |

The architectural differentiation is sufficiently concrete to justify a
bounded research method: none of these documented scopes is the selected
human-reviewed, append-only chain from repository intent through exact specimen,
independently challenged pack, factorized control attribution, bounded human
disposition, and future invalidation. That is a research hypothesis—not a SOTA,
market-value, or implementation claim. Section 0 must still search for contrary
prior art and the two-call-site pilot must show that the combination changes
decision quality or review economics. Failure converts the path to
`NO-GO / NO-PRODUCT`; it cannot be rescued by building more software.

### 8. Phase 2 reconfiguration and SOTA trajectory check

The Phase 1 contracts remain satisfiable under the selected architecture. Their
canonical outputs become ledger projections, while human authority and existing
runner execution stay explicit. The selected path also obeys the active Section
0 goal: architecture research and documentation are allowed; product code,
candidate selection, live inference, paid calls, private payload access, and
successor promotion remain unauthorized.

| Dimension | Score / 5 | Evidence-bound assessment |
|---|---:|---|
| Feasibility | 5 | The first proof needs files, review roles, validation, and existing runners rather than a service or new eval engine |
| Novelty | 4 | The documented combination is differentiated, but empirical novelty and usefulness remain unproven |
| Resilience | 5 | Append-only lineage, fail-closed transitions, role separation, critical gates, and private/public separation are structural |
| Evolvability | 4 | Projections and adapters can change while canonical events and content IDs persist |
| Simplicity | 4 | Method-first removes premature platform machinery, though disciplined review remains irreducible |

No dimension is below 2. The critical blocker has not changed: independent need
evidence and a real two-call-site method proof are still missing. Phase 3 may
implement only artifacts explicitly authorized by the active Section 0 goal.
No product architecture or successor goal is promoted by this decision pack.

## Artifact-P3-ImplementationCheckpoint

### 1. Authorized implementation boundary

Phase 3 implements the active Section 0 **research package**, not the future
RepoFit application. `GOAL.md` prohibits product code, candidate selection,
model calls, weights, MLX conversion, production integration, and successor
promotion. A compliant checkpoint therefore consists of machine contracts,
synthetic fixtures, deterministic checks, governance records, and an auditable
decision—not a service-shaped imitation of the later organism.

This is working research infrastructure. It is not a working RepoFit product.

### 2. Growth-layer checkpoints

| Layer | Authorized Section 0 implementation | Verification and checkpoint result |
|---|---|---|
| 1. Skeleton | Five Draft 2020-12 schemas define call-site contracts, deployment specimens, validated benchmark packs, change evidence packs, and change-impact graphs; one synthetic fixture exists for each. | **Pass for research scope.** Python structural tests pass; strict Ajv 2020 compilation succeeds for all five. Shapes remain draft and versioned `repofit/v0.1-draft`. |
| 2. Nervous system | Conditional schema guards encode fail-closed promotion transitions. The selected append-only event ledger remains an architecture hypothesis because event storage/replay is not authorized. | **Pass for schema state only.** Six contradictory mutations are rejected. There is no claim that append, replay, concurrency, supersession, or conflict resolution is implemented. |
| 3. Muscle | The unmet-need protocol, census, A–D/E pre-registration, baseline matrix, runner loss maps, role rules, and data policy encode the research decision procedure. | **Pass for protocol logic; product logic absent by design.** Portable tests check preregistration, policy, IDs, field boundaries, and contradiction guards. No model or runner behavior was exercised. |
| 4. Skin | A Markdown index routes a reviewer to authority, evidence, schemas, fixtures, audit, and verdict. No API, GUI, or runtime surface is authorized. | **Pass for reviewer surface.** The index was corrected so a failed independent-review attempt cannot be mistaken for independent findings. Product integration and accessibility are untested. |
| 5. Immune | Deny-by-default export, prohibited-data classes, unassigned-role blockers, `additionalProperties: false`, bounded public narrative fields, relative-path constraints, and fail-closed promotion conditions. | **Pass for tested artifact boundaries.** Absolute/traversal paths are rejected or prohibited; public records contain no absolute volume path. No authentication, rate limiting, process sandbox, or production boundary exists. |
| 6. Sensory | `PROGRESS.md`, the audit, raw JSON/JSONL artifacts, test output, and the final hash manifest make state and failures inspectable. | **Pass for research traceability after final manifest verification.** These are file records, not production logs, metrics, traces, or alerts. |

### 3. Checkpoint invariant report

- Phase 1 contracts remain satisfiable as a future method, but no success metric
  is claimed as achieved.
- The Phase 2 complexity allocation remains exactly 100/100; Phase 3 added no
  new application component and no product dependency.
- Ajv was used as an environment-provided independent schema compiler; it was
  not added to the package dependency graph. Portable `pytest` remains the
  repository gate.
- Applicable record-transition failures have fail-closed behavior. Runtime,
  network, inference, sandbox, and production failures remain outside the
  implemented surface and cannot be claimed handled.
- A new reviewer can start at the Section 0 index and find the active authority,
  evidence classes, unknowns, and stop decision without reading nested repos.

### 4. Verification evidence

- Focused schema and policy tests: `13 passed`, followed by `7 passed` after
  path and timestamp boundary additions.
- Strict Ajv Draft 2020-12 compile: five of five core schemas and both Section 0
  ledger/census schemas compiled.
- Instance validation: the census record and all six need-evidence records
  validate against their schemas.
- Mutation result: six of six contradictory promotion or response states are
  rejected.

### 5. Phase 3 reconfiguration gate

| Dimension | Score / 5 | Assessment |
|---|---:|---|
| Feasibility | 5 | The authorized package is files, schemas, and tests with no device or paid-call dependency |
| Novelty | 3 | The record conjunction is differentiated as a hypothesis; schemas and pre-registration are established techniques |
| Resilience | 4 | Fail-closed states, explicit unknowns, role blocks, and content evidence reduce silent promotion |
| Evolvability | 4 | Draft versions and runner-neutral records permit controlled revision |
| Simplicity | 4 | No service, database, custom runner, or product code was added |

No trajectory dimension is below 2. Phase 3 is complete for the only authorized
scope. The missing independent review and unassigned roles prevent interpreting
this checkpoint as permission to run the method or build the application.

## Artifact-P4-VibeAutopsy

### 1. First impression

| Dimension | Assessment |
|---|---|
| Emotional signature | Careful and usefully paranoid, with a real risk of becoming documentation-heavy |
| Developer psychology | Ambitious architecture constrained by deliberate refusal to fake evidence |
| Social metaphor | A meticulous auditor at a party labeling every drink, then declining to claim anyone enjoyed it |
| Technical depression index | **3/10** — coherent and alive, but the amount of design prose could become ballast |

### 2. Structural discomfort scan

- **File-organization anxiety:** authority is split across a large reactor,
  active goal, roadmap, plan, and Section 0 index. The index is essential.
- **Complexity hotspot:** the 1,300-plus-line architecture reactor can obscure
  the much smaller executable truth surface.
- **Clever-to-clear ratio:** `0:100`; the schemas and tests are plain. The risk
  is volume, not clever code.
- **TODO density:** no hidden TODO markers in the Section 0 surface. Explicit
  unassigned roles and not-run gates are legitimate unresolved work.
- **Comment authenticity:** rationale explains why; there is no code-comment
  theater.
- **Naming dissonance:** “runner interoperability spike” and “independent audit”
  could imply execution or reviewer findings that do not exist.
- **Copy-paste strata:** no unexplained copied implementation was found. JSON
  Schema patterns are small and locally testable.

### 3. Archaeological layers

| Layer | Finding | Keep/kill decision |
|---|---|---|
| Bedrock | Five canonical object boundaries, evidence labels, and external authority | **Keep.** They are the minimum coherent research substrate. |
| Panic patches | Cross-field state guards were added after adversarial review | **Keep.** They close demonstrated fail-open defects and have negative proof. |
| Resume padding | A service, dashboard, database, custom runner, and generalized scanner are absent | **Keep absent.** They would be architecture theater before method proof. |
| Copy-paste strata | No opaque framework or generated product layer exists | **Keep absent.** |
| Show-off zone | The full biological/architecture vocabulary is longer than the current evidence package | **Freeze.** Preserve it as decision history; add no more architecture prose unless evidence changes a decision. |

### 4. Kill review

1. **Mass-delete trigger:** any product code that appears before a lawful goal
   promotion, especially a custom runner, database, dashboard, or automatic
   model-admission path.
2. **Principal-engineer laugh point:** calling fixture representability
   “interoperability validation,” or calling three failed reviewer invocations
   “independent review.” Both labels are now corrected at the index and audit.
3. **Onboarding failure:** reading roadmap successors before the root goal.
   `docs/research/repofit/README.md` now routes authority first.
4. **Built for desire rather than need:** the broad compiler/application vision.
   It remains gated; Section 0 built only the research evidence needed to decide
   whether it deserves to exist.

### 5. Findings and completed remediations

| Finding | Decision | Remediation |
|---|---|---|
| Schemas allowed internally contradictory promotion states | Keep schemas; kill fail-open transitions | Added conditional guards and six negative mutations |
| Public census exposed an absolute host path | Kill unnecessary topology | Replaced it with `.` and added policy tests |
| Relative paths could admit traversal and public narratives were unbounded | Kill permissive public-record edges | Added a bounded path pattern, narrative limits, and tests |
| Index overstated the independent-audit artifact | Kill the misleading label | Index now says failed attempts plus Codex self-audit |
| Runner and ledger language could outrun implementation | Keep designs; kill present-tense product implication | Every relevant artifact says fixture-only, not executed, or architecture hypothesis |
| Design corpus is large | Keep auditable history; kill further speculative expansion | Phase 5 onward evaluates the bounded Section 0 package and ends in no-go if gates remain unmet |

All implementation and labeling issues found in this autopsy were remediated
before Phase 5. Missing people, evidence, and authority are external proof
conditions; the only honest remediation is to stop promotion, not rewrite them
as passes.

### 6. Phase 4 reconfiguration gate

The four Phase 1 contract classes remain internally consistent. Scores are
feasibility 5, novelty 3, resilience 4, evolvability 4, and simplicity 4. No
dimension is below 2. The trajectory remains valid as a research method, while
application release remains unsupported.

## Artifact-P5-AdversarialValidation

### 1. Independent self-verification questions

Each question was answered from a fresh inspection of the named evidence rather
than by assuming the previous answer.

1. **Can a schema-valid record claim promotion while its critical review or
   gates are unresolved?** No for the six challenged transitions: all were
   rejected by a strict Ajv validator after the Phase 3 repair.
2. **Can the public census carry an absolute or traversal path?** No for the
   tested `/private/repo` and `../../private` mutations; the schema and portable
   tests reject them, and current public JSON/JSONL contains no `/Volumes/` path.
3. **Can missing role independence look assigned?** The current registry cannot:
   all nine assignees are literally `unassigned`, the conflict is explicit, and
   benchmark status cannot become `validated` while independence is unassigned.
4. **Can fixture representation be read as a successful runner test?** The
   runner artifact says “documentation and fixture representation only; not
   executed” at its status boundary and repeats the no-inference limitation.
5. **Can the package support a SOTA/product promotion from current evidence?**
   No. There is no independent review output, owner/operator evidence, role
   assignment, model run, runner run, or measured method outcome.

The answers expose no new repairable schema flaw. They reinforce the terminal
promotion blocker.

### 2. Edge-case gauntlet

The executed Ajv gauntlet first validated all five core synthetic fixtures,
then rejected 11 negative cases.

| Category | Executed or reasoned case | Outcome |
|---|---|---|
| Empty | Empty contract object | **Rejected:** required fields fail closed |
| Boundary | Public incident narrative at 4,097 characters | **Rejected:** limit is 4,096 |
| Boundary | Relative root `.` and ordinary nested-repo names | **Accepted:** intended bounded values remain valid |
| Malformed | Unexpected top-level field | **Rejected:** core schemas deny additional properties |
| Malicious path | Absolute `/private/repo` and traversal `../../private` | **Rejected** by census schema and Python regex assertions |
| Contradictory state | Frozen/unreviewed, complete/unresolved, validated/unindependent, positive/failed, all-pass/false-promotion, partial/no-response | **Rejected:** six of six |
| Temporal | Census and need-evidence observation timestamps | **Pass for current records:** portable tests parse them and require timezone information. Full schema format assertion still needs a validator format plugin before runtime admission. |
| Data | Unicode, RTL, emoji, or HTML-like text | **Inert but not semantically scrubbed:** records are data files, not rendered HTML or executed code. Future renderers must escape by context. |
| Concurrent | Two writers append or supersede simultaneously | **Not implemented.** The selected append-only ledger has no writer, locking, or conflict-resolution code. No concurrency claim is made. |
| Network | Offline, DNS, dropped request, certificate expiry | **Not applicable to Section 0 execution.** Public references are saved as strings; no network runtime exists. Future adapters must preserve errors as receipts. |
| Browser state | refresh, duplicate tab, stale cache, CSRF | **Not applicable.** Section 0 has no application UI or state-changing HTTP surface. |
| Injection | SQL, shell, prompt, and tool injection | **No execution sink exists.** Strings remain inert data. A later database, shell adapter, renderer, model call, or tool runner must add sink-specific tests. |
| Oversized corpus / rapid fire | 100× records or request rate | **Not proven.** The file package has no service or throughput target; future admission needs explicit record/byte budgets. |

Coverage is intentionally claim-bounded. “Not applicable” means the attack
surface does not exist in Section 0; “not implemented” is a delivery failure for
the future application, not a pass.

### 3. Chaos playbooks

#### Scenario A — canonical artifact store unavailable for 60 seconds

- **Detection:** filesystem read/write or hash verification fails immediately.
- **User impact:** no new review, validation, or disposition can be recorded;
  fail closed rather than buffer an unaudited decision.
- **Automated response:** none exists in Section 0. Read-only copies already in
  memory may be inspected but not promoted.
- **Manual escalation:** restore the repository/artifact volume, verify hashes,
  and inspect concurrent changes.
- **Recovery:** rerun schema validation, manifest verification, and the full
  portable suite before accepting new evidence.
- **Post-mortem hook:** preserve the I/O error and affected content IDs. The
  future ledger must add atomic append/replay before claiming recovery time.

#### Scenario B — validator or runner ships a breaking change

- **Detection:** strict schema compile, fixture validation, or native receipt
  conformance fails in the smallest compatibility job.
- **User impact:** affected validation/runner path becomes unavailable; no
  fallback result is interpreted as a pass.
- **Automated response:** portable structural tests continue; the incompatible
  adapter is quarantined.
- **Manual escalation:** pin the prior version, compare native logs against the
  canonical loss map, and approve an adapter change through an ADR.
- **Recovery:** replacement validator/runner must compile every schema, validate
  every fixture, reject the negative pack, and reproduce canonical receipts.
- **Post-mortem hook:** save dependency version, error, input hash, output, and
  loss-map diff.

#### Scenario C — evidence intake spikes 100× in 30 seconds

- **Detection:** future byte/record budget or queue-depth threshold; no such
  runtime monitor exists today.
- **User impact:** Section 0 offers no shared service, so local review slows. A
  future service must reject new intake before dropping, truncating, or silently
  sampling evidence.
- **Automated response:** none implemented; bounded research uses explicit
  sample rules and refuses scope widening.
- **Manual escalation:** stop intake, stratify and deduplicate sources, then
  approve a revised research sample without altering prior records.
- **Recovery:** replay accepted records and verify aggregate projections.
- **Post-mortem hook:** rejected counts, sizes, classes, duplicate IDs, and the
  sampling decision belong in append-only events.

### 4. Phase 5 reconfiguration gate

Feasibility 5, novelty 3, resilience 4, evolvability 4, simplicity 4. No score is
below 2. The artifact surface rejects the tested dangerous states, but the chaos
analysis confirms there is no operational organism to release. The appropriate
path is an evidence packet with a no-promotion verdict.

## Artifact-P6-FutureProofMap

### 1. Ranked blind spots

| Rank | Blind spot | Current impact | Impact if removed | Removal difficulty |
|---:|---|---|---|---|
| 1 | No independent owner/operator need evidence or substantive independent readiness review | Prevents a justified promotion and leaves the buyer/authority problem untested | Would determine whether the method deserves a pilot at all | Medium: consent, role recruitment, and bounded private handling—not more code |
| 2 | No measured two-call-site method result | Leaves critical-surface recall, mutation detection, false promotion, attribution, and review economics unknown | Would turn the architecture from prose into falsifiable performance evidence | High: requires frozen roles, oracles, specimens, budget, and safe execution |
| 3 | Standards and runners are absorbing more AI inventory, evaluation, and provenance capability | Weakens discovery/BOM/runner features as differentiation | Forces RepoFit to prove decision quality and evidence lifecycle rather than feature conjunction | Medium: conformance exports and recurring competitive checks |

The first blind spot is addressed for this delivery by an explicit stop: the
package records `BLOCKED`, names the exact independent evidence/role recovery
conditions, and refuses product or successor release. It is not falsely
“resolved” by Codex self-review.

### 2. Six-month horizon scan

- **Regulatory drift:** as of 2 August 2026, EU AI Act enforcement and Article
  50 transparency obligations are active for covered systems; high-risk
  timelines and guidance continue to evolve. RepoFit must classify its actual
  provider/deployer role and use case before claiming applicability or
  compliance. The current records support traceability but are not a legal
  determination. See the [European Commission AI Act overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
  and [Article 50 FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act).
- **Risk-framework drift:** NIST says AI RMF 1.0 is being revised, while its
  Generative AI Profile remains a current cross-sectoral resource. Governance
  fields should map by version and never hard-code one framework as timeless.
  See [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework).
- **Standards shift:** SPDX 3.0.1 has an AI Profile for packages, models, and
  datasets, while CycloneDX 1.7 can represent ML models, provenance, and
  attestations. This makes generic AI inventory a weaker moat and strengthens
  the decision to use explicit import/export loss maps. See the
  [SPDX AI Profile](https://spdx.github.io/spdx-spec/v3.0.1/model/AI/AI/) and
  [CycloneDX ML-BOM](https://cyclonedx.org/capabilities/mlbom/).
- **Model and catalog drift:** Hugging Face names and tags can move, but resolved
  commits are immutable. Candidate intake should cache raw discovery facts and
  bind every specimen to a resolved commit. See
  [Hugging Face cache/revision guidance](https://huggingface.co/docs/huggingface_hub/guides/manage-cache).
- **Local-runtime drift:** MLX-LM conversion already exposes multiple dtypes,
  quantization modes, recipes, tokenizer remote-code controls, and an evolving
  CLI. Every conversion profile must remain a new specimen, with the original
  artifact retained and runtime imports isolated to a Metal-capable worker. See
  [MLX-LM conversion source](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/convert.py)
  and [Apple's MLX-LM overview](https://developer.apple.com/videos/play/wwdc2025/298/).
- **Runner movement:** Inspect AI, Promptfoo, and Pydantic Evals can expand
  canonical metadata, sandboxing, or experiment controls. Recheck their native
  capability before implementing any adapter; delete RepoFit fields that become
  losslessly standardized, but retain owner intent and final authority outside
  runner ownership.
- **Hardware shifts:** Apple generations, memory sizes, and Metal/runtime
  compatibility will change faster than the method. Hardware and runtime remain
  specimen fields, not global assumptions. A host with Metal does not guarantee
  that a sandboxed process can initialize MLX.
- **Economic shifts:** model prices, rate limits, local energy/memory costs, and
  review labor can invert the best execution route. Admission budgets are
  account-level and pre-registered; cost cannot silently choose a weaker gate.
- **Social acceptance:** maintainers may reject source/traces leaving their
  environment or automated “approval” language. Local-first evidence,
  revocable authority, visible abstention, and human disposition remain the
  default.

### 3. Evolution readiness score

This scores the selected **architecture**, not implementation maturity.

| Component | Weight | Score / 5 | Rationale |
|---|---:|---:|---|
| Canonical schemas and versioned records | 15 | 4 | Additive versions and fixtures make change explicit |
| Append-only ledger hypothesis | 15 | 3 | Replayable design, but no concurrency or migration proof exists |
| Governance/data boundaries | 15 | 4 | Roles, conflicts, authority, and export are first-class |
| Runner adapters and loss maps | 15 | 4 | Canonical truth stays runner-neutral |
| Specimen/HF/MLX adapters | 15 | 4 | Exact identity and isolated runtime make replacement feasible |
| Benchmark validation method | 20 | 3 | Extensible but expensive, people-dependent, and empirically unproven |
| Projections and reviewer reports | 5 | 4 | Deterministic views can be replaced without owning truth |
| **Weighted average** | **100** | **3.65** | Meets the 3.5 design threshold; no component is below 3 |

### 4. Migration playbooks

#### Canonical JSON/JSONL to a transactional store

- **Trigger:** measured concurrency, dataset size, or atomicity failures that
  file append/replay cannot satisfy.
- **Effort:** estimated one to three weeks only after a working ledger exists.
- **Data migration:** replay canonical versioned events into the new store and
  compare deterministic projections and content IDs.
- **Rollback:** export canonical JSONL, verify hashes, and return readers to the
  file projection.
- **Parallel run:** yes; dual-read comparison before writer cutover.

#### Internal specimen vocabulary to SPDX/CycloneDX export

- **Trigger:** a current standard can represent fields losslessly or a buyer
  requires a standard artifact.
- **Effort:** days for an export-only adapter; longer if standard semantics
  conflict with call-site evidence.
- **Data migration:** no canonical migration; emit a versioned projection and a
  machine-readable loss map.
- **Rollback:** stop emitting the projection; canonical records are unchanged.
- **Parallel run:** yes.

#### Inspect/Promptfoo/Pydantic runner replacement

- **Trigger:** breaking API/log changes, abandonment, pricing, missing sandbox,
  or a second runner demonstrably preserves more canonical evidence.
- **Effort:** days to two weeks per adapter after conformance fixtures exist.
- **Data migration:** retain native logs; normalize new receipts into the same
  evidence schema with adapter/version IDs.
- **Rollback:** pin and re-enable the prior adapter for already supported tasks.
- **Parallel run:** yes on synthetic conformance cases before real evidence.

#### MLX-LM replacement or multi-runtime support

- **Trigger:** unsupported architecture, Metal/process incompatibility,
  unacceptable behavior drift, or a better Apple-silicon runtime.
- **Effort:** days for a compatible adapter, weeks for new specimen semantics.
- **Data migration:** none for original artifacts; create a new deployment
  specimen and rerun the same validated pack.
- **Rollback:** return to the prior content-addressed conversion/runtime.
- **Parallel run:** yes, because runtimes are distinct specimens.

### 5. Phase 6 reconfiguration gate

Feasibility 4, novelty 3, resilience 4, evolvability 4, simplicity 4. No
dimension is below 2. Standards evolution makes the method narrower and better:
inventory and execution should be borrowed; justified human change decisions
remain the hypothesis to prove.

## Artifact-P7-GovernanceGuardrails

### 1. Ethical audit

| Dimension | Assessment | Mitigation / release implication |
|---|---|---|
| Data privacy | Repository prompts, traces, incidents, outputs, credentials, PHI, customer data, and genomic data may be highly sensitive | Section 0 permits public/local metadata only; private, restricted, and prohibited classes are deny-by-default with no public export |
| Bias | Benchmarks and owners can encode dominant-language, cultural, accessibility, or organizational preferences as “correctness” | Separate business invariants from mechanisms; require challenge authors, disaggregated cases where relevant, disagreement, abstention, and limitations |
| Transparency | A score or “compatible” label can conceal missed critical behavior and model/control interactions | Preserve per-gate evidence, exact specimen, uncertainty, failed mutations, loss maps, and a bounded human disposition |
| Consent | Repository access does not imply permission to inspect/export prompts, traces, or incidents | Require source authority and explicit scoped role assignment; no private interview store or trace collection exists in Section 0 |
| Data ownership | Owners may need deletion while evidence lineage must remain auditable | Keep source payloads in owner-controlled stores; publish only reviewed derivations and preserve tombstone/invalidation metadata rather than prohibited content |
| Provenance | Generated cases, model judges, and transformed records can become circular proof | Content IDs, source class, authorship, transformation, hidden-case separation, and real deterministic oracles precede admission |
| Misuse potential | The system could rubber-stamp unsafe migrations, extract proprietary prompts, rank employees, or automate consequential changes | Zero false-promotion/prohibited-export gates, external safety envelope, non-consequential fixtures, human authority, and stop on unknown critical evidence |
| Accessibility | Markdown is inspectable, but the future application has no tested keyboard, screen-reader, contrast, cognitive-load, or nonvisual workflow | No WCAG claim. Any future UI must meet the then-current applicable WCAG baseline and preserve a machine-readable/CLI path before release |

### 2. Data governance

- **Classification:** public, synthetic, internal/local metadata, private,
  sensitive, restricted, prohibited, and derived/exportable records are
  distinct; the detailed policy is `DATA_POLICY.md`.
- **Retention:** prohibited/private payload retention in Section 0 is zero.
  Public research records persist with source dates and invalidation notes.
  Future private stores require purpose-specific retention and verified deletion.
- **Access:** public artifacts are readable; all other export is denied until a
  data authority is assigned. Secrets and credentials are never evidence.
- **Audit trail:** current files, hashes, schema versions, source labels, audit,
  and Git history provide research traceability. A future ledger must append
  role and disposition events rather than overwrite them.

### 3. Decision governance

- Automation may propose surfaces, contracts, cases, scores, impacted evidence,
  and rerun plans.
- Humans own business intent, conflicts, hidden challenge independence,
  subjective judgment, exception authority, and final disposition.
- Critical unknown, mutation miss, false promotion, prohibited export, identity
  mismatch, or role conflict cannot be averaged into a pass.
- Appeal means append a challenge, evidence, reviewer, and adjudication event;
  prior decisions remain visible and may be superseded, not erased.
- Every model, tokenizer, template, quantization, runtime, prompt/control, tool,
  or safety-boundary change creates or invalidates a specimen/evidence edge and
  triggers the minimum justified rerun.

### 4. Compliance and standards mapping

| Source | Current relevance | Boundary |
|---|---|---|
| EU AI Act | Traceability, documentation, transparency, human oversight, and provider/deployer duties may affect future deployments | Applicability depends on jurisdiction/use case; this packet is not legal advice or a conformity assessment |
| NIST AI RMF / GAI Profile | Govern-map-measure-manage provides a useful voluntary lifecycle map | A mapping is evidence organization, not certification |
| SPDX 3.0.1 AI Profile | Standard exchange for AI packages, models, datasets, and relationships | Export candidate only; does not own business intent or admission |
| CycloneDX 1.7 ML-BOM | Model/dataset/configuration/provenance inventory and attestations | Import/export candidate with a loss map; inventory is not behavior proof |
| Existing eval runners | Execution, logs, scorers, sandboxes, and matrices | Native receipts remain evidence; runner defaults never become authority |

### 5. Unmitigated governance blockers

The package has two high-risk blockers that policy alone cannot mitigate:

1. no substantive independent readiness review exists; and
2. all pilot roles are unassigned.

Independent owner/operator need evidence is also absent. Therefore the ethical
release action is to issue no promotion and no product claim.

### 6. Phase 7 reconfiguration gate

Feasibility 4, novelty 3, resilience 4, evolvability 4, simplicity 4. No
trajectory dimension is below 2, but governance does not pass application
release. Phase 8 may package only a blocked research decision and replay
evidence; it may not call the organism released.

## Artifact-P8-ReleasePacket

### 1. Final artifact checklist

This is a release checklist for the proposed application. A failed item remains
a failure; passing research-package checks cannot be used as a synonym for a
working product.

| Check | Result | Evidence-bound reason |
|---|---|---|
| All Phase 1 contracts satisfied by tests | **Fail** | Contracts are frozen future success criteria; no two-call-site method, model, runner, or disposition was executed |
| Architecture average at least 3.5/5 | **Pass as design** | Phase 2 score is 22/25; empirical differentiation remains unproven |
| ADRs and high-reversal migration paths documented | **Pass** | Ten Phase 2 ADRs, ADR-001, dependency tribunal, and Phase 6 migrations exist |
| All six Phase 3 application layers implemented | **Fail** | Only the authorized research schema/protocol surface exists; no operational nervous system, product muscle, API/UI, or production observability exists |
| Phase 4 artifact issues remediated | **Pass** | Contradictory states, path exposure/traversal, unbounded narratives, and misleading labels were repaired |
| Phase 5 verification questions reveal no flaw | **Pass for artifact scope** | Five questions and 11 negative cases support the bounded record claim |
| Phase 5 user/runtime edge cases covered | **Fail for application** | Concurrency, network, browser, auth, rate, inference, and operational chaos surfaces do not exist |
| Phase 6 components at least 3 and average at least 3.5 | **Pass as design** | Lowest score 3; weighted average 3.65 |
| Phase 7 has no unmitigated high-risk finding | **Fail** | Independent review unavailable and all pilot roles unassigned |
| README covers product use, contribution, and deployment | **Fail for application** | The Section 0 index covers research review only; no product may be run or deployed |
| No secrets or unsafe environment assumptions | **Pass for new public artifacts** | Data policy denies secrets/private payloads; paths are relative; no runtime secret is present |
| Performance threshold passes | **Fail / not measured** | No application, workload, throughput target, or latency run exists |
| Accessibility passes applicable WCAG baseline | **Fail / not audited** | No RepoFit application UI exists; the previously published explanatory site is outside this Section 0 audit |
| Production observability is diagnostic | **Fail / not implemented** | Audit files and hashes are research traceability, not logs, metrics, traces, or alerts |

### 2. Organism health card

| Field | Result |
|---|---|
| Application | RepoFit Section 0 research-readiness packet |
| SOTA confidence | **3/10** — differentiated architecture hypothesis, zero measured method/product superiority |
| Architecture score | **22/25** |
| Evolution readiness | **3.65/5** design score |
| Complexity budget | **100/100 allocated** to the future architecture; no product implementation claimed |
| Ethical risk | **Medium as research; high if misused for admission** because authority and independent proof are absent |
| Strongest organ | Immune system: explicit evidence classes, role blocks, fail-closed state transitions, and prohibited-export boundary |
| Weakest organ | Human nervous system: no independent reviewer output, assigned roles, or owner/operator need evidence |
| Biggest risk | Paper assurance—mistaking complete-looking records for justified trust |
| Biggest blind spot | Independent human need/authority evidence; **addressed by refusing release, not resolved** |
| Recommended first iteration | Obtain independent review and role/need authority before writing product code |
| Kill criteria | Stop or narrow the product if independent need, mutation detection, decision quality, or review economics fail their frozen gates |

### 3. Experience replay archive

#### Replay A — model tester to change-assurance decision

- **Context:** the initial request centered on discovering new Hugging Face
  models, converting them to MLX, rerunning guardrails, and grading results.
- **Options considered:** generic model lab, repository scanner, benchmark
  generator, migration compiler, runner plugins, dossier protocol, and ledger.
- **Reasoning:** expensive prior vetting lives at model call sites in prompts,
  parsers, validators, authority, tools, and failure handling—not in a model ID.
- **What we learned:** the scarce output is a defensible change decision, while
  discovery, conversion, and execution are replaceable adapters.
- **Transferable insight:** define the decision unit and evidence authority
  before selecting infrastructure.

#### Replay B — schema prose to machine-enforced invariants

- **Context:** five clean schemas and fixtures appeared structurally complete.
- **Options considered:** accept field-level shape tests or challenge
  cross-field promotion states.
- **Reasoning:** assurance fails at state combinations, not only missing keys.
- **What we learned:** every positive status needs explicit preconditions;
  otherwise machine-valid evidence can be logically impossible.
- **Transferable insight:** mutation-test state machines, even when they are
  represented only in JSON Schema.

#### Replay C — independent review fails operationally

- **Context:** the goal required an independent bounded review and Codex
  adjudication.
- **Options considered:** retry with narrower tools/files, treat an older review
  as sufficient, or use Codex self-review as a substitute.
- **Reasoning:** three fresh bounded attempts returned no report; source and
  scope had changed since prior design review.
- **What we learned:** independence is an evidence property, not a prompt label.
- **Transferable insight:** a failed reviewer is a legitimate terminal blocker;
  never convert tool invocation into review evidence.

#### Replay D — standards and runners as symbionts

- **Context:** generic AI inventory and eval execution initially looked like
  core product features.
- **Options considered:** own the stack or use standards/runners with loss maps.
- **Reasoning:** SPDX, CycloneDX, Inspect, Promptfoo, Pydantic Evals, HF, and MLX
  evolve quickly and already own substantial infrastructure.
- **What we learned:** canonical owner intent, exact specimen binding, critical
  evidence, and human disposition can remain stable while adapters churn.
- **Transferable insight:** keep differentiated authority inside; put commodity
  execution at replaceable edges.

### 4. Final release decision

**NO-GO for application or method execution.** The allowed Section 0 decision
is stored exactly once in `artifacts/repofit/section-0/VERDICT.md`. The packet is
released only as an auditable record of a blocked research decision. The packet
itself authorizes no model, MLX conversion, candidate selection, successor goal,
deployment, commit, or push; repository publication requires a separate explicit
user instruction.

### 5. Phase 8 trajectory and replay archive gate

The research design remains feasible 4, novel 3, resilient 4, evolvable 4, and
simple 4; no trajectory score is below 2. The application cannot currently meet
the SOTAppR release checklist or substantiate SOTA. The minimum recovery is
people and evidence: one substantive bounded independent review, authorized
non-conflicting roles, and independent owner/operator need evidence. Building
more software would not repair any of those gates.
