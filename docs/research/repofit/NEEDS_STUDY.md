# RepoFit Unmet-Need and Incident Study

Status: protocol frozen for Section 0 desk research; no interviews completed

Date frozen: 2026-08-23

## Decision and falsifiable claim

This study asks whether repository owners repeatedly face a costly, poorly
served need to preserve justified trust when a model or behavior-relevant AI
dependency changes. It does not ask whether people like the RepoFit idea.

The claim is supported for a bounded method pilot only if independent evidence
shows all of the following:

1. at least three non-duplicate change or failure episodes across at least two
   source families;
2. at least two episodes with a concrete decision, service, safety, or person-
   time consequence rather than a generic statement that evaluation is useful;
3. local evidence of at least two materially different model-facing surface
   types whose obligations are not captured by a model ID alone;
4. an owner/maintainer can name the approval decision and acceptable evidence;
5. existing tests and tools leave at least one material evidence gap that the
   proposed method can test without building a general runner.

This threshold justifies only a controlled method experiment. A standalone
compiler additionally requires independent operator/buyer evidence and the
Section 2 reviewer-economics gate.

## Disconfirmation and stop rule

Issue `STOP_REPOFIT` or `REDIRECT_METHOD_ONLY` rather than enlarging scope when
any of these is true after the planned evidence round:

- fewer than three non-duplicate concrete episodes survive source review;
- affected teams are satisfied with repository tests, ModelPort, PromptPex,
  Promptfoo, Inspect AI, or ordinary migration review;
- no owner can distinguish business invariants from incumbent workarounds;
- no repeatable approval decision or evidence gap can be named;
- the dominant need is generic model ranking, generic red teaming, or execution
  infrastructure already served by existing tools;
- sensitive data or missing independent roles make the pilot unsafe;
- likely compiler value cannot plausibly exceed review and integration cost.

Absence of interviews cannot be converted into willingness-to-pay evidence.
Public documentation proves that migrations and behavior changes occur; it does
not prove prevalence, budget, buyer urgency, or RepoFit demand.

## Evidence streams

### A. Local portfolio census

Inspect only metadata in the root project and bounded nested repositories in
`/Volumes/WS4TB/NewM`. Stratify by:

- prompt plus parser;
- structured output or provider fallback;
- tool or side effect;
- multi-turn or agent workflow;
- mature benchmark;
- privacy or safety critical;
- local open-model or MLX path;
- Python, TypeScript, and Swift where present.

Selection is exhaustive for accessible Git roots in this workspace when fewer
than the target 10–15 repositories exist. Record the resulting sample shortfall
as a limitation; do not import adjacent private repositories merely to satisfy a
number. Record path identity, revision/dirty state, language, surface evidence,
tests, controls, receipts, data class, authority, and evidence gaps. Never copy
prompt, incident, trace, credential, customer, PHI, or genomic payloads.

### B. Public incident and migration search

Use current primary sources: provider compatibility/deprecation notices,
maintainer-authored issue reports with reproduction evidence, project release
notes, and original research/tool documentation. Search combinations of model
upgrade, deprecation, prompt behavior, structured output, tool calling, parser,
guardrail, migration, regression, and revalidation.

For every candidate source:

1. save the direct source reference, source date if visible, and access date;
2. separate observed failure from author interpretation and product claims;
3. capture only the minimum summary needed for the research question;
4. label concrete primary evidence `confirmed`, incomplete/reproduction-only
   evidence `partial`, and vendor or market positioning `claim_only`;
5. group reposts, derived articles, duplicate issues, and provider pages from one
   event into one source family;
6. record evidence that existing tools already solve the problem as
   `disconfirming: true`.

Search-engine snippets and unattributed summaries are discovery aids, not
ledger evidence. A provider warning that behavior may change is a need signal,
not a measured customer incident.

### C. Optional independent interviews

Interview cohorts remain separate from desk research:

- 5–6 maintainers/operators who completed, delayed, or abandoned a migration;
- 3–4 approval owners in platform, security, compliance, or application roles;
- 3–5 budget owners or service providers who pay for or perform re-vetting.

Start with the last real incident without naming RepoFit. Ask what changed,
frequency, severity, person-time, elapsed delay, current workaround, data
boundary, decision authority, acceptable evidence, budget, willingness to pay,
and reasons not to adopt another tool. Record role and organization category,
not name or contact details, in the research ledger. Consent, interview notes,
and any identifiers require a separately approved private store; none belongs
in Section 0 artifacts.

## Required record fields

Every ledger row records evidence ID/class, source, observation time, need
category, incident summary, affected role, decision/cost consequence, current
workaround, data boundary, confidence, and whether it is disconfirming. When a
source supports them, also record frequency, severity, person-time, elapsed
time, decision authority, budget owner, willingness to pay, source date, and
limitations. `unknown` is valid; invented precision is not.

## Current desk-research boundary

The initial ledger contains provider statements, maintainer issue evidence, and
adjacent-tool capabilities. It contains no operator interview, buyer evidence,
production access, private repository payload, paid inference, or measured
RepoFit outcome. It can establish that dependency change is real and that
generic execution/test generation is already competitive. It cannot establish a
standalone market or SOTA claim.
