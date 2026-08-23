# RepoFit Section 0 Readiness Audit

Date: 2026-08-23

Status: bounded audit completed; independent-review proof unavailable

Decision under review: whether the Section 0 package is sufficient to issue a
terminal research-readiness verdict and, only if every gate supports it, permit
preparation of a Section 1 method-proof plan.

Pre-audit confidence: **medium-low**. The package had strong governance prose
and clear scope controls, but its machine schemas had not yet been challenged
against contradictory promotion states and no independent reviewer output had
been obtained.

## Evidence boundary

This audit inspected only the root truth files, Section 0 research documents,
the five draft JSON Schemas, their synthetic fixtures, and portable structural
tests. It did not inspect private payloads, execute a model or runner, download
weights, run MLX conversion, change a nested repository, or test a product
implementation. Documentation, synthetic fixtures, and executed checks remain
separate evidence classes.

## Independent review attempt

Claude Code was invoked as a bounded read-only second-opinion reviewer. Codex
retained decision authority and prohibited edits, network use, command
execution, nested-repository inspection, and broad rewrites.

| Attempt | Boundary | Result |
|---|---|---|
| Health check | No tools; return `OK` only | Succeeded |
| Review 1 | Read/Grep/Glob over the bounded Section 0 package | Terminated without a report; `Execution error` |
| Review 2 | Narrower read-only audit prompt | Terminated without a report; `Execution error` |
| Review 3 | Exact allowlist of governing documents, five schemas, and fixtures; six-turn maximum | Exit 1: `Error: Reached max turns (6)` |

All three review attempts produced no substantive recommendation and made no
edits. They therefore cannot be relabeled as an independent review. The third
failure satisfies the active goal's repeated-failure stop rule for this
condition. The required independent bounded review remains unavailable.

## Findings and Codex adjudication

| ID | Severity | Evidence | Consequence | Smallest repair | Adjudication |
|---|---|---|---|---|---|
| S0-A-001 | Critical | The initial five schemas described fields independently but accepted contradictory states, including a frozen contract with an unreviewed owner review, a complete unresolved specimen, a validated benchmark with missed critical mutations, and a positive disposition with failed critical gates. | Invalid evidence could be promoted by a schema-valid record. | Add fail-closed cross-field conditions and negative mutation checks. | **Accepted — remediated.** Every core schema now has conditional state guards; strict Draft 2020-12 compilation succeeds and six adversarial mutations are rejected. |
| S0-A-002 | High | The initial public portfolio record embedded the absolute workspace volume path even though `DATA_POLICY.md` requires data minimization. | Public evidence could disclose unnecessary host topology. | Store a repository-relative root and test public JSON/JSONL records for absolute volume paths. | **Accepted — remediated.** The root is `.` and the portable policy test passes. |
| S0-A-003 | High | This audit's three bounded reviewer attempts returned no review output. `GOAL.md` requires an independent bounded review plus Codex adjudication. | The Section 0 proof-of-done contract is not satisfied. | Obtain a substantive bounded review from an independent reviewer, then adjudicate every recommendation without weakening the gate. | **Needs Investigation — blocking.** Self-review is not substituted for independence. |
| S0-A-004 | High | `ROLE_REGISTRY.md`, “Current unresolved conflicts,” states that every role is unassigned and no independent pilot can start. | Section 1 cannot safely separate mapping, challenge authorship, execution, grading, and disposition. | Assign authorized actors with explicit scope, incompatibilities, and expiry in a private execution packet. | **Accepted — unresolved by design and blocking promotion.** Section 0 must not invent assignees. |
| S0-A-005 | High | `NEEDS_STUDY.md` states that no interviews are complete and that public evidence cannot establish prevalence, budget, urgency, or demand. The initial ledger contains only public evidence. | A standalone product or SOTA market claim would exceed the evidence; the pilot need threshold lacks independent owner/operator confirmation. | Obtain consented, independently sourced owner/operator evidence under an approved private-data protocol, or narrow/stop the thesis. | **Needs Investigation — blocking a positive promotion claim.** |
| S0-A-006 | Medium | `PORTFOLIO_CENSUS.md` records eight accessible Git roots against a target minimum of ten; five have no verified direct model call site. | Portfolio-wide recall and generality cannot be inferred from this sample. | Preserve the shortfall and treat the two Living Node call sites as a bounded method case only. | **Accepted — limitation retained.** Scope will not be widened with unrelated private repositories. |
| S0-A-007 | Medium | `RUNNER_INTEROP_SPIKE.md` is explicitly documentation and fixture representation only; no runner was installed or executed. | Runner compatibility, loss-map correctness, native receipts, sandboxing, and approval behavior are hypotheses. | After lawful promotion, compile one synthetic fixture through the selected runner and test fail-closed losses. | **Accepted — deferred and claim-bounded.** This is allowed by Section 0 but cannot be called interoperability validation. |
| S0-A-008 | High | The SOTAppR architecture selects a human-reviewed append-only assurance ledger, while Section 0 contains schemas and protocols only and forbids product code. | Calling the ledger the current product nervous system would be false. | Label it a selected architecture hypothesis until a later authorized goal implements append-only events, replay, and conflict handling. | **Accepted — presentation corrected.** No implementation was added. |
| S0-A-009 | Medium | `LIVING_NODE_PREREGISTRATION.md` freezes the statistical procedure but defers numerical margins and sample size until incumbent-only exploration and before candidate outputs. | The A–D/E experiment is not executable yet and must not begin with post-outcome choices. | Freeze the values, hashes, roles, and budget after incumbent-only exploration and before candidate access. | **Accepted — intentional pre-analysis dependency.** It blocks execution, not the integrity of this draft protocol. |
| S0-A-010 | Medium | Initial portable tests checked required ledger keys but did not compile the JSON Schemas or challenge promotion transitions. | Structural tests alone could miss invalid schema semantics. | Run strict Ajv compilation, validate fixtures and ledgers, and preserve adversarial negative checks. | **Accepted — remediated for this audit.** Compiler and mutation outputs are recorded below; portable tests retain structural guards. |

No recommendation was rejected. Findings S0-A-003 through S0-A-005 are not
papered over because doing so would change the research claim or invent
authority.

## Executed verification

- Focused portable policy/schema checks: `13 passed`.
- Ajv 2020 strict compilation with `allowUnionTypes: true` and format checking
  disabled: all five core schemas compiled.
- Adversarial mutation gauntlet: six of six contradictory states were rejected.
- Initial mutation harness attempt compiled one schema twice and failed on
  duplicate `$id`; the harness was corrected by compiling one validator per
  schema and rerun successfully. This was a test-harness defect, not evidence
  that a contradictory fixture passed.

The final full-suite and integrity-manifest results belong in `PROGRESS.md` and
the terminal verdict artifact after they run.

## Residual uncertainty

- No independent review recommendation exists to adjudicate.
- No role assignment or independent owner/operator evidence exists.
- No model, runner, candidate, guardrail transfer, paid call, MLX conversion, or
  production workflow was executed.
- The census is a bounded local metadata sample, not a prevalence estimate.
- The schemas are draft research contracts; passing schema checks does not
  prove the method, runner, product, or market need.

Post-audit confidence: **high that the package exposes its current blockers and
fails closed at the tested record transitions; low that it justifies
promotion**.

## Proceed decision

The evidence supports a terminal `BLOCKED` Section 0 verdict. The immediate
blocking conditions are the missing substantive independent review and the
absence of safely assigned independent pilot roles. Independent owner/operator
need evidence is also absent, so a positive product or SOTA claim is not
supported. The root goal remains the authority; no successor goal is promoted.
