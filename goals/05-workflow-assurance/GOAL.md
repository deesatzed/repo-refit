# Successor Goal — RepoFit Section 5: Workflow Assurance and Mature Control

Status: NON-AUTHORIZING SUCCESSOR OUTLINE

Activation prerequisite: Section 4 records `PROCEED_TO_GOAL_5`, project truth
files are synchronized, and the root `GOAL.md` is replaced with an active
version of this contract.

OUTCOME:

Determine whether RepoFit remains sound and useful for multi-turn, tool-using,
dynamically routed, and already well-evaluated systems, including whether its
Change Impact Graph supports safe incremental reassurance.

End with exactly one verdict: `PROCEED_TO_GOAL_6`,
`LIMIT_TO_STATIC_CALLSITES`, `STOP_REPOFIT`, or `BLOCKED`.

PROOF OF DONE:

- A frozen workflow-assurance protocol distinguishes model-unit,
  component/integration, trajectory, and end-to-end business outcomes.
- At least one multi-turn and one tool-using public or synthetic workflow has
  owner-reviewed contracts, validated hidden challenges, executable oracles,
  exact deployment specimens, and sandboxed side effects.
- Dynamic routing, retries, memory/state, tool schemas, tool permissions,
  validators, and terminal outcomes are represented without pretending every
  trace is a single static call site.
- Multi-level tests establish where failures are attributable and where only a
  system-level disposition is supportable.
- Optional redacted dynamic evidence is compared against static analysis under
  a pre-registered incremental-value rule; sampled traces are never called full
  runtime coverage.
- Controlled mutations to model, prompt, router, state transition, tool schema,
  permission, validator, guardrail, oracle, and dependency versions verify that
  the Change Impact Graph selects all required and no unjustified reruns within
  the frozen soundness criterion.
- Cached evidence expires or invalidates predictably when any content-bound
  dependency changes.
- Tool approval, sandboxing, network/filesystem boundaries, timeout, budget,
  cancellation, and side-effect receipts fail closed.
- CAM_CAM is run as a pre-registered mature-benchmark negative control only
  under repository/data authority; its materiality threshold and independent
  adjudication are fixed before observing results.
- A result showing no material benefit on CAM_CAM is preserved as valid scope
  evidence and cannot be reframed as a product success.
- Reviewer effort, evidence gaps, false promotion, invalidation soundness,
  runtime cost, and decision impact are reported by workflow level.
- Raw artifacts and hashes are retained in `artifacts/repofit/section-5/`, an
  independent safety/method audit is adjudicated, and one verdict is recorded.

SCOPE:

- Public or synthetic multi-turn/tool workflows, controlled mutations, optional
  redacted telemetry, and CAM_CAM only under explicit read-only authority.
- Bounded extensions to contracts, specimens, receipts, runners, impact graph,
  and reports required by dynamic workflows.
- Local sandbox execution without production side effects.

CONSTRAINTS:

- No production agent operation, consequential actions, unapproved network or
  filesystem writes, private trace export, or autonomous repository mutation.
- No claim that trace sampling proves complete behavior coverage.
- No model-only disposition when routing, tools, memory, or validators are
  inseparable causes; use the smallest supportable system boundary.
- No post-hoc negative-control materiality rule or workflow success threshold.
- No broad observability platform or generic agent framework.
- Static-call-site limitation is an acceptable terminal scope, not a failure to
  hide by adding more architecture.

SAFETY / PROVENANCE:

- Every tool capability has an explicit allowlist, mock/sandbox mode, side-effect
  classification, approval boundary, and receipt.
- Redaction and data minimization precede any trace import; raw private traces
  stay local and are excluded unless separately authorized.
- Preserve full workflow configuration, state-machine version, tool schemas,
  runtime dependencies, seeds where supported, and evidence labels.
- External safety and authorization controls remain active during all
  model-facing ablations.

ITERATION:

1. Freeze workflow levels, targets, mutations, materiality, and safety controls.
2. Extend canonical objects only where static contracts cannot express a proven
   requirement.
3. Run multi-turn/tool fixture validation and impact-graph mutation tests.
4. Measure optional dynamic-evidence value and run the authorized CAM_CAM
   negative control.
5. Audit attribution, safety, effort, and scope; issue one exact verdict.

If workflow representation fails, minimize the counterexample before changing a
schema. New fields require versioning, migration, regression tests, and replay of
affected evidence.

STOP:

- Stop for consequential side effects, missing sandbox/data/repository
  authority, private trace exposure, production execution, legal/compliance
  uncertainty, destructive action, or unbounded costs.
- Stop after three consecutive failed mitigations for the same blocker.
- Choose `LIMIT_TO_STATIC_CALLSITES` if dynamic attribution or incremental
  invalidation cannot meet the frozen soundness and reviewer-value criteria.
- Stop if the mature negative control shows harmful duplication without an
  independently demonstrated need elsewhere.

COMPLETE:

Section 5 is complete only when workflow-level experiments, change-impact
mutations, safety proofs, the authorized negative control, independent audit,
limitations, and one exact verdict are recorded. High-stakes validation remains
unauthorized until `PROCEED_TO_GOAL_6` and root-goal synchronization.
