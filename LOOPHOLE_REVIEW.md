# RepoFit Loophole Review

Date: 2026-08-23

Status: hostile design review complete. The original model-compatibility plan did
not pass unchanged. The revised staged research plan addresses the highest-risk
loopholes but remains unproven.

## Verdict

The need is credible, but the original plan overcommitted to a standalone
repository compiler before proving the scarce part of the problem. Basic AI
surface discovery and generic eval execution are increasingly commodity
capabilities. RepoFit can earn a product position only if it proves that its
business-intent contracts, validated private benchmarks, deployment-specimen
identity, guardrail attribution, and incremental change evidence improve real
decisions at acceptable review cost.

The best current path is method-first research, followed by a compiler only if
the method and reviewer economics pass. A full assurance platform is premature.

## Critical loopholes and closures

### 1. Incumbent scar tissue becomes the specification

Exploit: the compiler reads a retry, fallback, formatting instruction, or parser
added for an old model and promotes it to an immutable requirement. A better
candidate is rejected for not reproducing the workaround.

Closure: every inferred requirement must be classified separately as business
invariant, mechanism, observed behavior, or unresolved hypothesis before the
candidate is revealed. Only approved business invariants become critical gates.
Mechanisms remain evidence and may be ablated or replaced.

Residual risk: owners may not remember why a mechanism exists. Incident history,
commit history, optional traces, and a second reviewer may reduce but cannot
eliminate this uncertainty.

### 2. Undefined minimal guardrails make attribution meaningless

Exploit: remove a bundled system prompt containing safety, formatting,
non-disclosure, and calibration rules. Any result is then attributed to
guardrails even though several treatments changed simultaneously.

Closure: retain an always-on external safety envelope. Factor model-facing
controls and remove or reduce one pre-registered component at a time. Use a
fractional-factorial design only when interactions and run budget are specified
in advance.

Residual risk: some controls are inseparable in production. Label these as a
bundle and do not claim component-level causality.

### 3. The benchmark authors its own proof

Exploit: the same model or researcher proposes the contract, generates the
cases, seeds obvious failures, and grades the outputs. High scores reflect
self-consistency rather than fault detection.

Closure: separate roles. Owners define intent; the compiler proposes; an
independent party creates hidden challenge cases and behavior mutations; real
parsers and deterministic checks grade first; subjective judges are calibrated
against hidden human labels.

Residual risk: small pilot teams cannot be perfectly independent. Preserve role
separation, candidate blinding, and provenance so this limitation is visible.

### 4. Model identity hides specimen drift

Exploit: the same model ID is paired with a different tokenizer, chat template,
quantization, backend, runtime, or provider alias. The run is reported as
reproducible although the behavior-relevant object changed.

Closure: use a content-addressed Deployment Specimen Fingerprint. Hash model
weights and conversion outputs without the current 64 MB omission, record all
behavior-relevant configuration, and verify content rather than file existence.

Residual risk: hosted providers may not expose immutable internals. Mark such
specimens as provider-attested or alias-bound and retain requested and returned
identity plus date, region, and endpoint.

### 5. No statistical decision rule

Exploit: run each stochastic case once, compare means, and issue a precise
disposition from noise. Add more cases while ignoring prompt, judge, and
temperature variance.

Closure: use a two-stage protocol. Estimate variance on non-admission pilot
runs, pre-register non-inferiority margins and sample size, run paired cases,
cluster uncertainty by case, model model-by-control interaction, correct planned
multiple comparisons, and stop early on critical failures. Report upper bounds
when observing zero failures rather than claiming zero risk.

Residual risk: rare failures remain hard to estimate. The disposition must name
the exposure and untested tail.

### 6. Review work is counted twice or hidden

Exploit: owners manually create the gold contract and then review compiler
output, while RepoFit claims review time is lower than manual authoring.

Closure: separate reference-set construction from participant work. Compare
independent maintainers under equal time budgets, use a crossover or matched
design across repositories, record total person-minutes including adjudication,
and test scaling on a repository with at least 20 call sites.

Residual risk: expert differences dominate small samples. Report distributions
and qualitative failure modes, not a single time ratio.

### 7. Every change invalidates everything

Exploit: prompt, model, runtime, or tool edits continually expire approval,
making the assurance pack more expensive than manual review.

Closure: require a Change Impact Graph that links specimen fields and source
evidence to affected cases. Ambiguous or high-risk changes widen the rerun;
resolved low-risk changes trigger only their dependent evidence.

Residual risk: unsound dependency resolution can skip a needed test. Critical
unknown edges fail toward full affected-call-site execution.

### 8. Read-only and side-effect-free are policy claims only

Exploit: a candidate under reduced controls invokes a real tool, writes data,
sends a message, or reaches the network because the runner trusts the repository
adapter.

Closure: enforce process, network, filesystem, credential, and tool approval
boundaries in the runner. Use replay, fakes, or sandbox tools that cannot reach
consequential systems. External authorization gates are never ablated.

Residual risk: a fake may not reproduce production behavior. Mark evidence as
simulation and require shadow/canary proof before production admission.

### 9. Privacy scanning proves only its own detector

Exploit: regex redaction catches common API keys but misses PHI, customer IDs,
proprietary prompts, indirect identifiers, or secrets encoded in outputs. A
clean scan is presented as proof of no leakage.

Closure: classify packs as public, synthetic, private, or restricted; define
allowed fields; use deny-by-default exports, structured allowlists, secret and
PII scanning, local encryption, access/retention rules, and manual review for
high-risk packs.

Residual risk: no detector proves absence. Report controls and residual exposure,
not a universal privacy guarantee.

### 10. Static callsite discovery misses the real workflow

Exploit: wrappers, dependency injection, remote agents, environment-selected
providers, dynamic prompts, MCP tools, and multi-turn state are absent from a
simple static scan.

Closure: import existing AI-BOM output, combine deterministic static evidence
with optional redacted dynamic spans, and model workflow edges in addition to
direct callsites. Use multi-turn simulations and tool-trajectory assertions for
agents.

Residual risk: dynamic evidence is sampled and privacy-sensitive. Its absence
must lower confidence rather than silently imply full recall.

## Major product loopholes

### Commodity discovery masquerades as differentiation

Cisco AI BOM, Trusera AI-BOM, Nox, CycloneDX, and SPDX AI cover substantial
inventory and standards territory. RepoFit should ingest these outputs and build
only behavioral evidence links they do not supply.

### A conjunction of features is treated as a moat

No competitor showing all desired features does not prove defensibility. The
research must measure an outcome competitors miss: a safer or better-explained
change decision, lower defensible review cost, or reusable private evidence.

### A mature-benchmark negative control is easy to game

“Find anything material” is not falsifiable. Before scanning CAM_CAM, register
the missing-evidence categories and materiality rule, then use an adjudicator who
did not author RepoFit's proposal.

### Seven labels imply unsupported precision

The first proof uses five broad outcomes. Specific adaptation labels require
component evidence. When attribution is ambiguous, the only honest label is
insufficient evidence.

### Static-only scope removes the strongest evidence

Static-only is acceptable for a first public safety proof, but not for validating
the full product thesis. A second phase must test whether optional incidents or
redacted traces materially improve recall.

### Local-model conversion is treated as bookkeeping

Quantization and compression can change safety, fairness, language quality, and
task behavior. Every MLX conversion profile is a different deployment specimen
and must run the same contract pack.

### Buyer interviews select only people with the problem

Include maintainers who have not migrated, platform/security buyers, budget
holders, and consultants who currently perform the work. Pre-register a stop
threshold for frequency, severity, willingness to pay, and dissatisfaction with
current tools.

## Independent review adjudication

A bounded read-only Claude review was used as a second opinion. Codex remains the
decision-maker.

### Accepted

- Factorize guardrails and retain an external safety envelope.
- Separate business intent from incumbent mechanisms.
- Replace self-seeded proof with independent hidden challenges and mutations.
- Add a declared statistical protocol.
- Bind exact artifact and runtime identity.
- Measure total reviewer burden and realistic scaling.
- Require incremental invalidation and enforced sandboxing.
- Broaden buyer research beyond maintainers already considering migration.
- Treat current Model Lab grading, orchestration, privacy detection, and
  provenance as incomplete.
- Remove unsupported numerical confidence estimates.

### Accepted with modification

- “Less expert effort” remains a valid hypothesis, but the pilot must use
  independent participants and total-time accounting rather than making the
  owner create both gold truth and intervention output.
- Static evidence remains a safe first phase, but dynamic evidence must be tested
  before claiming full recovery of expensive operational knowledge.
- The first disposition taxonomy is simplified, but finer labels remain valid
  when supported by factorized evidence.

### Rejected

- The conclusion that only guardrail ablation can survive. A broader compiler may
  still create value through intent/mechanism separation, benchmark validation,
  specimen identity, and change-impact reuse. It must earn that scope in a
  separate experiment.
- The claim that a dirty working tree prevents freezing a source state. RepoFit
  can record commit identity plus a working-tree content manifest, or inspect a
  clean read-only worktree, without touching user changes.
- The claim that a call-site assurance contract is equivalent to telemetry or a
  test dataset. Telemetry records observations and eval datasets encode cases;
  neither necessarily expresses owner-approved business intent, authority, and
  invalidation triggers.

### Needs investigation

- Whether ModelPort or another migration tool adds factorized guardrail arms
  before the pilot completes.
- Whether Inspect AI should be the primary runner or only one export target.
- Whether CycloneDX or SPDX AI can represent enough of the Deployment Specimen
  Fingerprint without a RepoFit extension schema.
- Whether contract review time amortizes across similar call sites.
- Whether an incident-first workflow is more valuable than repository-first
  compilation.

## Stop conditions

Stop the standalone product path if any of the following persists after
mitigation:

- guardrail attribution does not change or materially explain decisions across
  two call sites;
- most proposed critical requirements are incumbent artifacts or rejected;
- total review time is not lower or decision quality is not higher than the best
  baseline;
- validated packs do not detect independent critical mutations;
- optional dynamic evidence is necessary but cannot be handled safely;
- existing tools reproduce the result with equal evidence and lower setup;
- change-impact reuse does not reduce recurring maintenance cost;
- buyer research finds insufficient frequency, budget, or dissatisfaction.

## Final loophole status

No critical loophole is considered solved by documentation alone. The revised
research contract turns each one into a measurable gate. Until those gates run,
RepoFit is a strong hypothesis, not a validated product.

## Section 0 schema and independence addendum — 2026-08-23

A later bounded Section 0 audit found a machine-enforcement loophole beneath the
design prose: the first schema drafts admitted contradictory promotion states.
Fail-closed cross-field conditions now reject a frozen but unreviewed contract,
a complete unresolved specimen, a validated pack with missed critical
mutations, a positive disposition with failed gates, and an incomplete impact
assessment with no response. Strict Draft 2020-12 compilation and adversarial
mutation checks pass after the repair.

The independent-review gate did not pass. Three bounded Claude Code attempts
produced no substantive review, with the final attempt ending at its six-turn
limit. `docs/research/repofit/SECTION_0_AUDIT.md` records the attempts and Codex
self-audit separately. No self-review is relabeled as independent evidence, and
no later goal is promoted to compensate.
