# RepoFit Section 0 Data Policy

Status: frozen for Section 0

Date: 2026-08-23

## Default rule

RepoFit uses **deny-by-default export** and minimum-necessary collection. A path,
field, or successful secret scan is never sufficient authority to read, retain,
send, or publish content. When metadata answers the research question, payloads
remain unread.

Section 0 permits public sources, local repository metadata, and verified
synthetic fixtures. It prohibits private traces, credentials, customer data,
PHI, genomic data, and consequential tool execution.

## Data classes

| Class | Meaning | Section 0 handling | Default export |
|---|---|---|---|
| Public | Lawfully accessible source material and project metadata whose source terms permit the use | Store direct references and minimum summaries with access date | Allowlisted fields only |
| Synthetic | Artificial fixture with no copied real person, secret, customer, incident, prompt, or sensitive payload | Store locally with a synthetic label and review provenance | Allowed after review |
| Internal | Repository metadata such as relative paths, revisions, languages, and dirty state | Store only when decision-relevant; avoid usernames and absolute paths in public exports | Denied unless explicitly allowlisted |
| Private | Non-public prompt, trace, incident, code payload, customer record, or interview note | Not collected in Section 0 | Prohibited |
| Sensitive | Data whose disclosure could cause harm, including identity, security, health, financial, location, or confidential business data | Not collected; stop and quarantine on accidental encounter | Prohibited |
| Restricted | Material requiring separate contractual, legal, compliance, owner, or ethics authorization | Out of scope even if technically accessible | Prohibited |
| Prohibited | Secrets, credentials, private keys, PHI, genomic data, customer data, exploit payloads, or consequential tool inputs/outputs | Do not read, copy, transform, hash as content, or retain | Prohibited |
| Derived | A summary, count, schema, score, or conclusion made from another class | Inherits the most restrictive source class unless a reviewed declassification event proves otherwise | Denied unless source lineage and release basis are recorded |

`Exportable` is a decision state, not a source class. A record becomes exportable
only when every field is on an explicit allowlist, source authority is recorded,
and an authorized reviewer approves the release. Redaction does not automatically
make private or restricted evidence exportable.

## Collection and transformation

- Record source authority, retrieval/access date, evidence class, and content
  hash only where hashing itself is lawful and does not expose a sensitive value.
- Use repository-relative identifiers in public artifacts. Absolute local paths
  remain internal unless already intentionally public and needed for replay.
- Store public-source summaries, not copied articles or long quotations.
- Label fixture, synthetic, historical, smoke, live, shadow, and production
  evidence exactly. Transformations cannot upgrade an evidence class.
- Generated cases are proposals until independent review and a real oracle
  validate them.
- Do not send repository content to a model, hosted service, telemetry endpoint,
  or collaborator during Section 0.

## Access

The root Git worktree may contain only public, internal-metadata, synthetic, and
derived-public Section 0 artifacts. Local filesystem permissions and Git review
are the current access boundary. No hosted database, analytics service, remote
trace collector, or shared private evidence store is authorized.

If a later section admits private evidence, it requires a separate encrypted
store, named access roles, audit trail, key management, incident response, and
approved export process. This policy does not pre-authorize that store.

## Retention and deletion

- Public references, schemas, governance decisions, synthetic fixtures, and
  integrity manifests are retained with project history while they remain
  relevant. Superseded artifacts are marked, not silently rewritten.
- Internal metadata is reviewed at each section verdict and deleted from active
  projections when no longer needed; Git-history removal requires a separate
  destructive-action and disclosure assessment.
- Private, sensitive, restricted, and prohibited data have a Section 0 retention
  period of zero. On accidental collection: stop processing, do not print or
  commit the content, record a content-free incident note, remove the artifact
  through an approved recoverable process, rotate any secret, and verify the
  affected history and logs.
- A source owner may request removal of copied public metadata. Preserve only the
  minimum decision record when lawful and necessary, and record the deletion
  event without retaining the removed payload.

## Secret and sensitive-data handling

Never place secrets in prompts, logs, reports, fixtures, shell output, or model
artifacts. Do not open likely credential files (`.env`, key stores, token caches)
for research. A regex or entropy scan is a secondary defense, not proof that an
export is clean. If output unexpectedly contains a secret, stop, avoid repeating
it, revoke/rotate through the owning system, and assess Git or log exposure.

PHI and genomic data are explicitly prohibited in Section 0, including
de-identified-looking samples whose provenance is unknown. eMedGen or clinical
repositories require a separate scope, legal/compliance review, access approval,
and public/synthetic fixture plan.

## Export decision

Before any export, the reviewer must answer yes to all of these:

1. Is each field public or independently verified synthetic?
2. Is source authority and license/terms handling recorded?
3. Are absolute paths, identities, secrets, payloads, and sensitive metadata
   absent by construction, not merely by regex?
4. Does the output preserve its evidence label and limitations?
5. Has an authorized export reviewer approved the exact content hash?

Any `no`, `unknown`, conflict, or changed hash means export is denied.
