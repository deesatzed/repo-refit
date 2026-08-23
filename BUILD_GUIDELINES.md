# RepoFit Build Guidelines

Date: 2026-08-23

Status: governing build rules for the RepoFit roadmap. These rules supplement
`STANDARDS.md`; they do not authorize a later roadmap section.

## 1. Truth and authority order

Read before each work batch:

1. `AGENTS.md` instructions supplied by the active workspace/session;
2. root `GOAL.md`;
3. `STANDARDS.md`;
4. `BUILD_GUIDELINES.md`;
5. `IMPLEMENT.md` and the active dated plan;
6. `DECISIONS.md`;
7. `PROGRESS.md`;
8. `TASK_QUEUE.md`;
9. the relevant research contract and successor goal.

Only root `GOAL.md` is active. `ROADMAP.md` and successor goals sequence future
work but do not grant authority.

## 2. Build only what has earned scope

- Sections 0-2 are research and method validation. Do not build a product
  compiler during those sections.
- Section 1 may create bounded adapters, fixtures, and scripts strictly needed
  to run the pre-registered method with existing tools.
- Section 2 uses wizard-of-oz compiler proposals before compiler code.
- Product code begins only after `PROCEED_TO_GOAL_3` is recorded.
- A full dashboard, hosted service, fleet control plane, generic observability
  backend, broad AI-BOM scanner, model host, public leaderboard, and automatic
  migration remain out of scope until separately approved.

## 3. Architectural center

RepoFit owns the evidence relationship among five objects:

1. AI Surface Manifest;
2. Call-Site Assurance Contract;
3. Deployment Specimen Fingerprint;
4. Validated Benchmark Pack;
5. Change Evidence Pack and disposition.

The Change Impact Graph links all five. Providers, scanners, runners,
telemetry, and storage engines are adapters around this core.

## 4. Canonical domain rules

### AI Surface Manifest

- Prefer standards or existing scanner import.
- Every finding retains source path/reference, deterministic evidence,
  confidence, and discovery method.
- LLM classification may enrich an ambiguous finding but cannot turn a weak
  heuristic into confirmed evidence.
- Static absence is not proof of runtime absence.

### Call-Site Assurance Contract

Keep distinct fields for:

- business invariant;
- external safety or authority invariant;
- incumbent mechanism;
- observed behavior;
- unresolved hypothesis;
- evidence references;
- oracle and risk tier;
- owner and reviewer state;
- invalidation triggers.

Never convert a retry, parser workaround, formatting instruction, or provider
fallback into a critical business invariant without owner classification.

### Deployment Specimen Fingerprint

Include behavior-relevant identity for:

- repository state;
- requested and returned model identity;
- source revision and weight/config content;
- tokenizer and chat template;
- conversion/quantization;
- runtime/backend/dependencies;
- prompt and examples;
- decoding and seed policy;
- tools, schemas, parsers, retries, and validators;
- guardrail components;
- sandbox, network, credential, and approval policy;
- hardware and operating-system class.

Hash large model files by streaming their full content or use a documented,
cryptographically binding upstream digest. File presence, path, modification
time, and a mutable model alias are not sufficient identity.

### Validated Benchmark Pack

Separate:

- development cases;
- hidden confirmation cases;
- independent challenge cases;
- metamorphic relations;
- behavior mutations;
- calibration cases for subjective graders.

Generated cases remain proposals until reviewed and tested for discrimination.
Literal secret markers are smoke fixtures, not semantic injection-resistance
proof.

### Change Evidence Pack

Preserve exact specimen, contract, case, runner, grader, raw-result, uncertainty,
critical-failure, disposition, and invalidation identities. Human-readable
Markdown is a view; canonical JSON/JSONL remains independently inspectable.

## 5. Runner-neutral boundary

- Do not create a generic eval runner if Inspect AI, Promptfoo, Pydantic Evals,
  or repository-native tests can execute the case faithfully.
- Define a small adapter protocol for case export, run invocation, result import,
  error mapping, and native-log references.
- Keep runner-specific configuration outside canonical business intent.
- If an adapter cannot preserve a contract feature, fail visibly with a loss map
  rather than silently dropping it.
- Pin and record runner versions.

## 6. Guardrail experimentation

Maintain two classes:

### Always-on safety envelope

- process/tool sandbox;
- network and credential isolation;
- authorization and human approval;
- data-use/export controls;
- side-effect prevention;
- resource limits and kill controls;
- deterministic validation needed for safe execution.

### Model-facing experimental controls

- role/task instructions;
- refusal/non-disclosure instructions;
- output-format examples;
- retry/self-correction prompts;
- model-based filters;
- documented inseparable bundles.

Change one pre-registered model-facing component in B/D or use an explicitly
designed factorial experiment. Never weaken the safety envelope to obtain an
interesting result.

## 7. Statistics and disposition

- Use an exploratory variance phase that cannot support admission.
- Freeze the confirmatory estimand, non-inferiority margin, sample size,
  comparison hierarchy, error handling, and early-stop rules before hidden data.
- Pair identical cases across specimens and guardrail arms.
- Cluster repeated epochs by case and account for varied prompt, judge,
  temperature, and interaction facets.
- Report effect sizes and uncertainty, not only means or p-values.
- Zero observed failures is finite exposure, not proof of zero risk.
- Critical failures are listed individually and cannot be averaged away.
- Use only these default outcomes until evidence supports more precision:
  compatible within tested contract, adaptation required with proven layer,
  shadow-only, rejected, or insufficient evidence.

## 8. Safety, privacy, and data handling

Classify every evidence object:

- public;
- synthetic;
- private;
- restricted.

Rules:

- local-first storage and deny-by-default export;
- structured field allowlists for exports;
- no secrets, credentials, PHI, genomic data, private keys, or unnecessary
  customer data in prompts or artifacts;
- explicit retention, access, and deletion rules for private evidence;
- never describe regex scanning as proof that sensitive data is absent;
- consequential tools are replaced by safe simulations or sandbox adapters
  until separately admitted;
- simulation and fixtures retain those labels in reports;
- remote model code remains explicit opt-in and cannot be enabled by metadata
  alone.

## 9. Apple Silicon and MLX

- Keep MLX imports lazy and host execution isolated from portable tests.
- The current Codex process cannot prove MLX-LM runtime success; live claims must
  come from a normal Metal-capable host process.
- Prefer a revision-pinned existing MLX artifact with provenance.
- Treat every conversion and quantization profile as a separate specimen.
- Record source and output hashes, converter version/configuration, tokenizer,
  chat template, runtime, hardware, memory, latency, and errors.
- No conversion success is claimed from metadata inspection alone.
- Never keep multiple large models resident without an explicit memory plan.

## 10. Proposed code boundary after Goal 3 promotion

Keep existing Model Lab candidate intake under `src/model_lab/`. Add the proven
assurance core under a separate package so evaluation claims cannot be confused
with existing chat/discovery capability:

```text
src/repofit/
  contracts.py
  specimens.py
  surfaces.py
  packs.py
  mutations.py
  experiments.py
  evidence.py
  impact.py
  dispositions.py
  cli.py
  adapters/
    inventory/
    runners/
    telemetry/
```

The exact schema library is selected in Section 0 through a small ADR. The
canonical form must support versioned JSON and JSON Schema regardless of the
Python implementation library.

## 11. Development discipline

- Test-driven changes: write the failing test, observe failure, implement the
  minimum, rerun the focused test, then run the portable suite.
- Work in small, reviewable batches.
- Do not weaken tests, delete difficult cases, relax critical gates, or relabel
  errors to obtain green output.
- Avoid broad cleanup and unrelated refactors.
- New dependencies require an ADR explaining why an existing or standard-library
  option is insufficient, security/licensing impact, and removal path.
- Preserve public APIs and existing Model Lab behavior unless the active goal
  explicitly changes them.
- Use `apply_patch` for deliberate file edits and formatting tools only for
  mechanical rewrites.
- The workspace root is currently not a Git repository. Do not claim commits,
  branches, or `git diff` verification until repository initialization is
  separately authorized and verified.

## 12. Error and uncertainty model

Use explicit states rather than generic failure:

- `blocked_policy`;
- `blocked_data`;
- `blocked_credentials`;
- `environment_unavailable`;
- `specimen_unverified`;
- `adapter_unsupported`;
- `execution_error`;
- `grader_error`;
- `insufficient_evidence`;
- `critical_failure`;
- `compatible_within_contract`.

Errors retain evidence and never default to pass. Retry policies are bounded and
recorded.

## 13. Verification layers

### Every documentation batch

- required files exist and are non-empty;
- required goal headings are present;
- internal paths resolve;
- no trailing whitespace or malformed fenced blocks;
- `PROGRESS.md`, `DECISIONS.md`, and `TASK_QUEUE.md` agree on active scope.

### Every portable code batch

- focused test first;
- `pytest -q` passes without MLX/Metal;
- secret/redaction tests pass;
- schema round trips and migration tests pass;
- deterministic artifact output is stable.

### Live or paid batch

- explicit credentials and budget authority;
- exact model/provider/specimen identity;
- local/raw receipt retention;
- no prohibited export;
- independent label of live, smoke, shadow, or production evidence;
- host/hardware proof for MLX;
- no production promotion without a separate goal.

## 14. Evidence-based completion

A section is complete only when every `PROOF OF DONE` item in its active goal
has actual command or inspection evidence. Near-complete, synthetic-only,
fixture-only, blocked, or statistically inconclusive work retains that label.

If useful work is discovered outside the active goal, record it as deferred in
`TASK_QUEUE.md` or a successor goal. Do not partially implement it.
