# Successor Goal — RepoFit Section 6: High-Stakes Bounded Release Readiness

Status: NON-AUTHORIZING SUCCESSOR OUTLINE

Activation prerequisite: Section 5 records `PROCEED_TO_GOAL_6`, project truth
files are synchronized, and the root `GOAL.md` is replaced with an active
version of this contract.

OUTCOME:

Determine whether the proven RepoFit method and bounded product are ready for a
limited release after controlled high-stakes validation, without overstating
privacy, provider identity, benchmark coverage, rare-failure detection, or
domain competence.

End with exactly one terminal verdict: `RELEASE_CANDIDATE`,
`METHOD_RELEASE_ONLY`, `RESEARCH_COMPLETE_NO_RELEASE`, or `BLOCKED`.

PROOF OF DONE:

- A release claim is written before final review and names supported users,
  repository types, runners, specimens, evidence classes, dispositions, and
  explicit non-goals.
- eMedGen or an equivalent high-stakes target uses only public or synthetic
  fixtures unless separate legal/compliance, repository-owner, and data
  authorization is documented before access.
- No clinical, genomic, legal, treatment, diagnosis, or other domain logic is
  invented by the RepoFit team; authoritative existing oracles and domain-owner
  review bound every high-stakes claim.
- The high-stakes protocol includes independent benchmark authorship,
  mutation/challenge validation, rare-critical-failure stress, uncertainty,
  false-promotion gates, abstention, and explicit non-covered behavior.
- Privacy review covers local storage, logs, traces, artifacts, exports,
  deletion, backups, secrets, subprocesses, and delegated review boundaries.
- Security review covers dependency and artifact integrity, remote code,
  deserialization, prompt/data injection, tool sandboxing, path handling,
  provider trust, denial of service, and supply-chain provenance.
- Reproducible clean-environment verification exercises install, schema
  migration, fixture run, report generation, upgrade, rollback, and uninstall
  without relying on the developer workspace.
- Supported normal-Metal-host MLX behavior and non-Metal portable behavior are
  both verified and documented without conflation.
- Release documentation includes quick start, concepts, data policy, model and
  runner support, error recovery, evidence interpretation, limitations,
  security reporting, upgrade, rollback, and evidence export.
- Every release artifact has a version, content hash, dependency manifest,
  license/notice review, and provenance record.
- Independent domain, benchmark, statistical, privacy, security, accessibility,
  documentation, and release-readiness reviews are adjudicated.
- Final claims match the evidence; unresolved critical findings prevent a
  `RELEASE_CANDIDATE` verdict.
- One terminal verdict and its exact evidence are stored in
  `artifacts/repofit/section-6/VERDICT.md` and synchronized across project truth.

SCOPE:

- Public/synthetic high-stakes validation, release hardening, documentation,
  packaging, clean-environment proof, and independent review.
- Fixes required to satisfy already approved contracts and release claims.
- A limited local-first release candidate or method-only publication; no broad
  enterprise control plane.

CONSTRAINTS:

- No private eMedGen data, PHI, genomic records, clinical operation, treatment
  recommendation, production deployment, or user-data migration without a new
  separately authorized contract.
- No expansion of product claims to rescue a failed release gate.
- No fixture, synthetic, smoke, shadow, or sampled-trace result may be called
  production efficacy or general high-stakes safety.
- No aggregate quality score can override a rare critical failure or privacy or
  security gate.
- No automatic publishing, package release, external announcement, or
  production deployment without explicit user approval after the verdict.
- Unverifiable hosted-provider identity remains a release limitation.

SAFETY / PROVENANCE:

- Local-first and minimum-data operation are defaults; export is explicit,
  inspectable, redacted, and deny-by-default.
- Build and test inputs are revision-pinned or content-hashed, including models,
  MLX conversions, prompts, guardrails, tools, schemas, oracles, and runners.
- Security and privacy findings retain severity, evidence, owner, mitigation,
  retest, and residual-risk acceptance state.
- Domain experts control authoritative high-stakes interpretation; model judges
  cannot substitute for them.

ITERATION:

1. Freeze limited release claims and the high-stakes validation protocol.
2. Run authorized public/synthetic domain validation and critical-failure
   challenges.
3. Complete privacy, security, provenance, packaging, and documentation gates.
4. Verify clean install, fixture replay, upgrade, rollback, uninstall, and Metal
   versus portable behavior.
5. Obtain independent reviews, remediate bounded findings, and issue one
   terminal verdict.

Every release-blocking defect gets a reproduction, owner, bounded fix, focused
retest, full regression, and residual-risk record. Claims shrink when evidence
does not support them.

STOP:

- Stop for any unauthorized sensitive data, PHI/genomic exposure, domain logic
  invention, production impact, destructive action, missing legal/compliance
  authority, critical security/privacy defect, or release/publishing action not
  explicitly approved.
- Stop after three consecutive failed mitigations for the same blocker and
  record `BLOCKED`.
- Choose `METHOD_RELEASE_ONLY` when the method is publishable but product or
  operations evidence is insufficient.
- Choose `RESEARCH_COMPLETE_NO_RELEASE` when results are useful but neither a
  method nor product release claim survives review.

COMPLETE:

The RepoFit roadmap is complete when the high-stakes evidence, clean-environment
proof, independent reviews, synchronized truth files, and exactly one terminal
verdict are present. `RELEASE_CANDIDATE` means ready for a separate user-approved
release action; it is not itself authority to publish or deploy.
