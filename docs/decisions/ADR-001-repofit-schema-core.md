# ADR-001 — RepoFit Canonical Schema Core

Status: accepted for Section 0 draft contracts

Date: 2026-08-23

## Decision

Use JSON Schema Draft 2020-12 as RepoFit's canonical interchange contract. In
Section 0, schemas and synthetic JSON fixtures are authoritative; no runtime
model library or generated class tree is added. Python standard-library parsing
provides portable structural tests, and an available independent validator may
be used as a verification tool without becoming the product boundary.

The five initial canonical projections are:

1. Call-Site Assurance Contract;
2. Deployment Specimen Fingerprint;
3. Validated Benchmark Pack;
4. Change Evidence Pack;
5. Change Impact Graph.

The append-only event envelope selected by the SOTAppR Phase 2 architecture is
not added as a sixth Section 0 core object. These five are current-state
projections whose fields preserve source IDs, status, and invalidation facts.
The event envelope must be specified and tested in an authorized method or
compiler goal before any software treats it as canonical history.

## Context

RepoFit must preserve business intent, deployment identity, test provenance,
change evidence, and future invalidation across different languages and eval
runners. The current phase must establish boundaries without building product
code or forcing every future implementation into one Python object system.

Important constraints are:

- schemas must be human-reviewable and runner-neutral;
- missing evidence and conflict must be representable without coercing a pass;
- version negotiation and migrations must be explicit;
- synthetic fixtures must be parseable without MLX, network, private data, or
  paid services;
- a future local compiler may use richer typed models, but those models cannot
  redefine the public contract silently.

## Options considered

### Option A — standard-library dataclasses plus explicit JSON Schema

- Versioning: schema version remains external and explicit.
- Dependency weight: zero runtime dependency for basic parsing, but validation
  and dataclass/schema synchronization would be hand-maintained.
- Runner interoperability: strong at the JSON boundary.
- Migration support: explicit transforms are possible but must be written.
- Validation errors: weak without a standards validator.
- Removal path: dataclasses are easy to delete; JSON Schema persists.

Verdict: retain standard-library parsing for portable checks, but do not create
dataclasses in Section 0 because that would be product code and a second source
of truth.

### Option B — Pydantic v2 models that emit JSON Schema

- Versioning: model code tends to become primary, with emitted schema coupled to
  library behavior.
- Dependency weight: moderate Python runtime dependency.
- Runner interoperability: good JSON output, but non-Python users consume a
  generated artifact.
- Migration support: validators and discriminated unions are useful.
- Validation errors: strong and ergonomic.
- Removal path: medium; Pydantic semantics can spread through business logic.

Verdict: rejected for Section 0. Reconsider only when authorized runtime code
has at least three concrete parsing/validation consumers and measured error-
reporting needs.

### Option C — schema-first generated models

- Versioning: canonical schema is explicit.
- Dependency weight: generator, templates, and generated-language runtimes.
- Runner interoperability: potentially broad.
- Migration support: depends heavily on generator stability and supported
  language features.
- Validation errors: vary by generated target.
- Removal path: expensive once generated code is imported broadly.

Verdict: rejected until real Python, TypeScript, and Swift consumers require the
same objects. Generating code for hypothetical consumers violates the current
complexity budget.

### Option D — runner-native configuration as canonical

- Versioning and validation are delegated to Inspect, Promptfoo, Pydantic Evals,
  or repository-native tests.
- Dependency and migration costs follow the selected runner.
- Cross-runner semantics need lossy translation.

Verdict: rejected as canonical. Runner formats remain adapter targets with
explicit loss maps.

## Object boundaries

- Call-Site Assurance Contract separates business invariants, external safety
  and authority, incumbent mechanisms, observations, unresolved hypotheses,
  evidence, oracles, risks, owner review, and invalidation triggers.
- Deployment Specimen records repository state, requested/resolved model and
  artifact, tokenizer, chat template, conversion/quantization, runtime,
  generation, prompts, tools, validators, guardrails, sandbox/approvals, and
  hardware. An alias-bound hosted specimen cannot claim revision reproduction.
- Validated Benchmark Pack separates development, hidden, independent challenge,
  metamorphic, mutation, and calibration cases. Generated cases remain
  proposals until validation summary and role evidence permit promotion.
- Change Evidence Pack binds one contract, exact incumbent/candidate specimens,
  one benchmark pack, a frozen experiment-plan hash, raw result references,
  critical gates, uncertainty, and a bounded human disposition.
- Change Impact Graph contains content-bound nodes/edges, an explicit change set,
  invalidated evidence, and the minimum justified response. `unknown` widens the
  response; it never preserves approval by default.

## Versioning and migration

The initial namespace is `repofit/v0.1-draft`. A consumer must reject unknown
major versions and may accept a known minor version only when it understands all
required fields and state semantics. Schema evolution follows:

1. additive optional field: new minor draft with fixture coverage;
2. new required field, enum meaning, or state transition: new major version or
   explicit migration with old/new hashes;
3. renamed/removed field: retain a reader for the old version and generate a
   migration receipt;
4. lossy runner export: preserve the canonical object and a machine-readable
   loss map; never overwrite it with the runner representation.

## Consequences

- The boundary is portable, inspectable, and independent of MLX or a runner.
- Section 0 can verify structure without adding product runtime code.
- Full user-friendly validation errors are deferred.
- The draft schemas are intentionally verbose because omission of specimen or
  evidence facets can create false equivalence.
- Schema validity and fixture conformance do not prove the method, data quality,
  oracle correctness, or market need.

## Reversal cost and path

Reversal cost is medium for serialization and high if external evidence begins
to rely on field meanings. To migrate to Protobuf, typed models, or another
serialization, retain these schemas and fixtures, define bidirectional mappings,
publish semantic loss tests, dual-write during one schema generation, and keep
the original JSON evidence readable. No migration may silently convert
`unknown`, `conflict`, `stale`, or `insufficient` to a successful state.
