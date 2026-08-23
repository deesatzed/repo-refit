# RepoFit Section 0 Role Registry

Status: pre-registration; all pilot roles unassigned

Date: 2026-08-23

The registry describes authority, not job titles. It does not invent people or
assume that repository access grants decision rights. `unassigned` is a visible
blocker for any Section 1 activity that requires that role.

## Roles

| Role | Authority and duty | Must not do for the same call site | Assignee |
|---|---|---|---|
| Repository owner | States business intent, acceptable behavior, data authority, and known incidents | Solely author hidden challenges or adjudicate their own disputed map | `unassigned` |
| Second reviewer | Independently maps call sites, invariants, mechanisms, risks, and evidence before seeing proposals | Operate the RepoFit proposal condition | `unassigned` |
| Gold-map adjudicator | Resolves owner/second-reviewer disagreements before candidate identity or proposals are revealed | Author the compiler proposal or candidate adaptation | `unassigned` |
| Proposal operator | Runs the manual or wizard-of-oz RepoFit proposal process under the frozen evidence budget | View hidden challenges or issue final disposition | `unassigned` |
| Independent challenge author | Creates hidden cases and behavior mutations without seeing proposal outputs or detectors | Author the proposal, deterministic detector, or final disposition | `unassigned` |
| Runner operator | Executes frozen tasks and preserves exact requests, receipts, errors, retries, and budgets | Change prompts, cases, scorers, or specimens after seeing results | `unassigned` |
| Deterministic grader owner | Implements or verifies parser, schema, executable, invariant, and mutation oracles | Grade subjective quality or conceal oracle failures | `unassigned` |
| Subjective reviewer | Applies the frozen rubric independently and records disagreement/abstention | See another subjective score before completing the first pass | `unassigned` |
| Disposition authority | Issues the per-call-site bounded decision after reviewing critical gates and uncertainty | Convert unknown/critical failure to pass or self-approve a proposal they authored | `unassigned` |

The phrase **subjective reviewers** may denote more than one person; the
canonical registry has one role class and records individual assignments only in
an authorized private execution packet.

## Conflict and independence rules

- No person or model may own every stage.
- Repository owner and second reviewer are independent during initial mapping.
- Independent challenge author cannot be proposal operator, deterministic grader
  owner, or disposition authority for the same call site.
- Proposal operator cannot issue final disposition for their condition.
- Subjective reviewers score independently before seeing peer scores.
- Runner operator may be combined with deterministic grader owner only for a
  low-risk fixture run and only when the overlap is declared; it is not allowed
  for hidden mutation authorship.
- If staffing prevents separation, record the exact overlap and reduce the claim.
  Do not rename a conflicted review as independent.

## Required authority events

Assignment requires role ID, pseudonymous actor ID, call-site scope, start and
expiry time, accepted duties, incompatible roles, and authorizing actor. Role
changes append a new record; they do not rewrite the evidence history.

Before any Section 1 run, the repository owner, second reviewer, gold-map
adjudicator, independent challenge author, runner operator, deterministic grader
owner, subjective reviewer, and disposition authority must be assigned. The
proposal operator is required only for the RepoFit/manual proposal condition.

## Current unresolved conflicts

1. Every role is `unassigned`; no independent pilot can start.
2. The workspace user is known to control the repository workspace but has not
   signed a repository-owner or disposition-authority record for the selected
   Living Node call sites.
3. No data/export reviewer role is separately assigned; until then all exports
   beyond already public Section 0 files remain denied.
