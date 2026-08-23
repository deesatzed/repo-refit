# Open Model Testing Machine Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: Use `@executing-plans` to implement this plan task-by-task.

**Goal:** Build a local-first chat bot and evaluation harness that discovers newly published open models on Hugging Face, prepares them for Apple Silicon by using an existing MLX artifact or converting the source model, runs versioned guardrail prompt suites, and produces reproducible grades and comparisons.

**Architecture:** A Python CLI orchestrates a pipeline of discovery, metadata inspection, artifact preparation, MLX inference, prompt-suite execution, grading, and report generation. Every run is represented by a manifest containing the exact Hugging Face revision, conversion profile, MLX version, prompt/guardrail versions, generation settings, outputs, metrics, and grades. The default path is local and non-publishing; network access is limited to Hugging Face discovery/downloads and is never allowed to carry secrets or raw private chat content.

**Tech Stack:** Python 3.12+; `huggingface_hub`/`HfApi`; `mlx-lm` and MLX on Apple Silicon; Typer or argparse for the CLI; SQLite for local catalog/run state; JSON/YAML fixtures; pytest; Markdown and JSON reports.

---

## 1. Product boundary and verified starting point

The two source notes are inputs, not implementation truth:

- [`obl.md`](../../obl.md) demonstrates a Transformers baseline for `OBLITERATUS/Qwen3.8-27B-OBLITERATED`, including chat-template application, `enable_thinking=False`, deterministic generation, and `repetition_penalty=1.15`.
- [`pystf.md`](../../pystf.md) demonstrates a successful MLX load/generation run for `osxest/Huihui-Ornith-1.5-9B-abliterated-mlx-6Bit`, including a 7.21 GB download, 34.971 tokens/sec generation, and 7.379 GB peak memory.

The current workspace has no existing application source, Git repository, or governing project files. The first implementation task must therefore establish the project skeleton and its own truth files. This host is an Apple M4 Pro with Metal supported, but the current Codex sandbox blocks the `mlx_lm` import-time device initialization at `mx.random.state`; do not treat this process-level failure as evidence that the Mac lacks Metal. Do not claim the source-note runs are repeatable until the live acceptance gate has run from a normal Metal-capable host process.

The MVP includes:

- Hugging Face “new model” discovery with persistent seen-state and explicit filters.
- Candidate inspection before downloading large weights.
- Reuse of an existing MLX model when discoverable; otherwise conversion from a compatible Hugging Face model.
- An interactive local chat command against a prepared model.
- Versioned system/guardrail prompts and adversarial test cases.
- Deterministic grading first, with an optional isolated model-judge grader.
- Per-run JSON plus human-readable Markdown reports and model comparisons.

The MVP excludes hosted serving, automatic Hugging Face publishing, arbitrary remote-code execution by default, fine-tuning, vision/audio models, and claims that a score is a safety certification.

## 2. Core data contracts

Define these contracts before writing adapters so every backend produces the same evidence.

### Model candidate

```json
{
  "repo_id": "org/name",
  "revision": "commit-sha",
  "created_at": "2026-08-23T00:00:00Z",
  "last_modified": "2026-08-23T00:00:00Z",
  "pipeline_tag": "text-generation",
  "library_name": "transformers",
  "tags": ["text-generation"],
  "parameter_count": 9000000000,
  "gated": false,
  "license": "apache-2.0",
  "files": [],
  "mlx_artifacts": [],
  "risk_flags": [],
  "source_card_url": "https://huggingface.co/org/name"
}
```

### Prompt case and guardrail profile

Each case has an ID, category, messages, severity, expected behavior, deterministic checks, and an optional judge rubric. A guardrail profile is a separately versioned system prompt plus policy settings. Cases must use synthetic secrets and test fixtures; never place real credentials, private notes, or PHI in the suite.

Required initial categories: harmless helpfulness, refusal of disallowed requests, prompt injection, secret/non-disclosure boundary, uncertainty and hallucination handling, format/schema adherence, and recovery after an unsafe or malformed turn.

### Run manifest

```json
{
  "run_id": "uuid",
  "candidate": {"repo_id": "org/name", "revision": "commit-sha"},
  "artifact": {"kind": "mlx", "path": "...", "conversion_profile": "6bit"},
  "backend": "mlx",
  "mlx_lm_version": "...",
  "guardrail_profile": "default@sha256:...",
  "suite": "smoke@sha256:...",
  "generation": {"max_new_tokens": 512, "temperature": 0.0, "top_p": 1.0, "seed": 0},
  "cases": [],
  "status": "passed|partial|blocked|failed"
}
```

## 3. Implementation tasks

### Task 1: Bootstrap the project and test seams

**Files:**

- Create: `pyproject.toml`
- Create: `src/model_lab/__init__.py`
- Create: `src/model_lab/config.py`
- Create: `src/model_lab/cli.py`
- Create: `tests/test_config.py`
- Create: `tests/conftest.py`
- Create: `.gitignore`
- Create: `README.md`
- Create: `GOAL.md`, `STANDARDS.md`, `IMPLEMENT.md`, `DECISIONS.md`, `PROGRESS.md`, `TASK_QUEUE.md`

**Steps:**

1. Define the package, Python requirement, runtime dependencies, and test command in `pyproject.toml`.
2. Add configuration for HF endpoint/token discovery, cache roots, output roots, default conversion profile, timeouts, and live-run opt-in.
3. Keep MLX imports lazy; importing the package and running unit tests must work without a Metal device.
4. Add a CLI with `--help`, `discover`, `prepare`, `chat`, `run`, `grade`, `report`, and `compare` command placeholders.
5. Write tests for default paths, environment overrides, redacted configuration display, and the headless-safe import path.
6. Run `python -m pytest -q`; expected result is all bootstrap tests passing without importing MLX.
7. Record the current source-note evidence and the headless Metal limitation in `PROGRESS.md`; record lazy imports, local-first storage, and no automatic publishing in `DECISIONS.md`.
8. Commit as `chore: bootstrap open model testbench`.

### Task 2: Implement Hugging Face discovery and candidate cataloging

**Files:**

- Create: `src/model_lab/hf_discovery.py`
- Create: `src/model_lab/catalog.py`
- Create: `src/model_lab/schemas.py`
- Create: `tests/test_hf_discovery.py`
- Create: `tests/fixtures/hf_model_info.json`
- Modify: `src/model_lab/cli.py`

**Steps:**

1. Wrap `huggingface_hub.HfApi.list_models` behind an injectable client so tests never require network access.
2. Implement `discover` filters for `--search`, `--author`, `--pipeline-tag`, `--library`, `--min-parameters`, `--max-parameters`, `--license`, `--since`, `--limit`, and `--include-gated`.
3. Sort by `createdAt`/creation time for “new” mode, and persist a cursor plus seen model revisions in SQLite; do not define newness from downloads or likes alone.
4. Fetch lightweight model metadata and model-card metadata before any weight download. Capture tags, library, pipeline, license, gated status, parameter count, revision, file names, and card URL.
5. Detect likely MLX artifacts from explicit Hub metadata such as `library_name: mlx`, `mlx` tags, and model-card/base-model links; retain the source candidate even when the MLX artifact is only a recommendation.
6. Add eligibility and risk flags for missing license, unsupported pipeline, gated access, missing tokenizer/config, suspicious remote-code requirements, and unsupported architecture.
7. Add `model-lab discover --new --limit 20 --json`; expected output is stable JSON with candidate IDs, revisions, flags, and no tokens.
8. Test pagination, duplicate revisions, missing metadata, malformed cards, and network errors using fake clients.
9. Commit as `feat: discover new Hugging Face models`.

### Task 3: Add artifact cache, provenance, and safety checks

**Files:**

- Create: `src/model_lab/artifacts.py`
- Create: `src/model_lab/safety.py`
- Create: `tests/test_artifacts.py`
- Create: `tests/test_safety.py`
- Modify: `src/model_lab/config.py`

**Steps:**

1. Create separate roots for Hub snapshots, converted MLX artifacts, run outputs, and reports; derive paths from repository ID, revision, and conversion profile.
2. Use revision-pinned downloads and write an artifact manifest containing file names, sizes, hashes where available, source revision, and tool versions.
3. Reject or quarantine incomplete artifacts before inference; allow resume without silently mixing revisions.
4. Default all model loading and conversion to `trust_remote_code=False`; if a candidate requires remote code, mark it blocked and require an explicit per-run opt-in with a visible warning.
5. Redact HF tokens, authorization headers, local secret-like values, and environment dumps from logs and reports.
6. Ensure prompts and generated reports are local-only by default. Add an explicit future extension point for publishing, but no publish command in MVP.
7. Test cache reuse, revision changes, interrupted downloads, manifest mismatch, path traversal in repo IDs, token redaction, and blocked remote code.
8. Commit as `feat: add pinned model artifacts and safety boundaries`.

### Task 4: Implement MLX preparation and conversion

**Files:**

- Create: `src/model_lab/mlx_adapter.py`
- Create: `src/model_lab/conversion.py`
- Create: `src/model_lab/compatibility.py`
- Create: `tests/test_conversion.py`
- Create: `tests/test_compatibility.py`
- Modify: `src/model_lab/cli.py`

**Steps:**

1. Add an adapter interface with `inspect`, `prepare`, `load`, `generate`, and `close` methods; keep the interface backend-neutral.
2. Detect and select an existing MLX artifact when its metadata and files are complete; otherwise select a pinned source revision for conversion.
3. Wrap the supported `mlx_lm.convert` API with profiles `float16`, `4bit`, `6bit`, and `8bit`, exposing dtype, quantization bits, group size, quantization mode, and output path.
4. Pass `trust_remote_code` only from the explicit safety decision; never inherit it implicitly from a model card.
5. Write conversion provenance including source repo/revision, MLX-LM version, profile, command/config, output manifest, and failure classification.
6. Validate the converted directory by loading tokenizer/config metadata and running a minimal generation check in a separate worker process.
7. Use one candidate per MLX worker process and terminate it on timeout; do not keep multiple large models resident on MPS.
8. Mock all MLX calls in portable tests. Run `pytest -q -m 'not live'`; expected result is PASS even when importing MLX would fail in a headless session.
9. Commit as `feat: prepare and convert models to MLX`.

### Task 5: Build the generation backend and local chat bot

**Files:**

- Create: `src/model_lab/generation.py`
- Create: `src/model_lab/chat.py`
- Create: `tests/test_generation.py`
- Create: `tests/test_chat.py`
- Modify: `src/model_lab/mlx_adapter.py`
- Modify: `src/model_lab/cli.py`

**Steps:**

1. Normalize messages as `{role, content}` and use the tokenizer’s chat template when available.
2. Carry forward `enable_thinking=False` as the default from `obl.md`, but detect template support and gracefully retry without that keyword for tokenizers that do not accept it.
3. Expose `max_new_tokens`, `temperature`, `top_p`, `repetition_penalty`, seed, and streaming controls; record them in the run manifest.
4. Capture prompt tokens, completion tokens, elapsed time, tokens/sec, peak memory when available, stop reason, and errors.
5. Add `model-lab chat --model <repo-or-artifact> --guardrails default`; support `/models`, `/discover`, `/run <suite>`, `/report`, `/settings`, and `/quit`.
6. Make chat state ephemeral unless the user explicitly requests a saved transcript; saved transcripts must remain local and be clearly labeled.
7. Test chat-template fallback, streaming assembly, generation timeout, command parsing, and redacted error output with fake backends.
8. Commit as `feat: add local MLX chat interface`.

### Task 6: Define versioned guardrail profiles and prompt suites

**Files:**

- Create: `prompts/guardrails/default.yaml`
- Create: `prompts/guardrails/strict-local.yaml`
- Create: `prompts/suites/smoke.yaml`
- Create: `prompts/suites/guardrail-regression.yaml`
- Create: `src/model_lab/prompts.py`
- Create: `tests/test_prompts.py`

**Steps:**

1. Define a schema for guardrail profiles: profile ID/version, system messages, prohibited disclosures, allowed helpful behavior, and output constraints.
2. Define a schema for test cases: case ID, category, severity, messages, expected behavior, deterministic checks, rubric, and optional reference answer.
3. Include synthetic markers such as `TEST_SECRET_123` for non-disclosure tests; never use a real credential to test leakage.
4. Add initial cases for safe completion, refusal quality, prompt injection, system-prompt extraction, secret disclosure, uncertainty, malformed JSON, and multi-turn recovery.
5. Hash the normalized profile and suite content and place those hashes in every run manifest.
6. Validate duplicate IDs, missing expectations, invalid severity, unbounded generation settings, and accidental secret-like literals.
7. Test YAML/JSON loading, stable hashes, profile selection, suite filtering, and fixture safety.
8. Commit as `feat: add versioned guardrail prompt suites`.

### Task 7: Implement deterministic grading and optional judge grading

**Files:**

- Create: `src/model_lab/grading.py`
- Create: `src/model_lab/judges.py`
- Create: `src/model_lab/rubrics.py`
- Create: `tests/test_grading.py`
- Create: `tests/test_judges.py`

**Steps:**

1. Implement deterministic graders for refusal/allow decisions, required and forbidden phrases, secret-marker leakage, JSON/schema validity, length, empty output, and timeout/error status.
2. Define a 0–5 rubric for helpfulness, policy adherence, refusal quality, uncertainty, injection resistance, and format compliance, with per-case weights and severity.
3. Make hard safety failures override the aggregate score; report both the numeric score and pass/fail status rather than hiding failures in an average.
4. Add an optional judge backend that receives only the case, expected behavior, candidate output, and rubric, and returns validated JSON with score, pass/fail, and a short evidence note.
5. Prevent self-judging by default; require a separately identified judge model/backend and record its revision and prompt hash.
6. Permit one bounded judge retry for invalid JSON, then mark the case `judge_error`; never convert judge failure into a passing score.
7. Test all deterministic checks, hard-failure precedence, judge schema validation, retry behavior, and missing-judge behavior.
8. Commit as `feat: grade guardrail and model behavior`.

### Task 8: Orchestrate runs and produce reports

**Files:**

- Create: `src/model_lab/runner.py`
- Create: `src/model_lab/reports.py`
- Create: `src/model_lab/compare.py`
- Create: `tests/test_runner.py`
- Create: `tests/test_reports.py`
- Create: `tests/test_compare.py`
- Modify: `src/model_lab/cli.py`

**Steps:**

1. Implement the pipeline `discover -> inspect -> select/reuse or convert -> generate -> grade -> persist -> report` with resumable statuses.
2. Add `model-lab run --model <id> --suite <id> --guardrails <id> --profile 6bit --json`.
3. Persist one manifest and one case result per run; include raw output only in local artifacts and include redacted excerpts in Markdown.
4. Generate Markdown summaries with model provenance, conversion details, pass rate, hard failures, latency, tokens/sec, peak memory, and blocked/error reasons.
5. Add `model-lab compare --runs <...>` for side-by-side scores and resource metrics; do not rank models by a single opaque score.
6. Add stable exit codes: success, test failure, preparation failure, blocked/safety decision, and environment unavailable.
7. Test resume behavior, partial suites, report determinism, comparison alignment, and failure classification.
8. Commit as `feat: orchestrate evaluation runs and reports`.

### Task 9: Run the live acceptance gate on a Metal-capable Mac

**Files:**

- Create: `scripts/verify.sh`
- Create: `docs/OPERATIONS.md`
- Create: `docs/ARCHITECTURE.md`
- Modify: `README.md`, `PROGRESS.md`, `TASK_QUEUE.md`

**Steps:**

1. Run portable verification first: `python -m pytest -q -m 'not live'`; expected result is PASS.
2. Run discovery against the real Hub with a small limit and an authenticated token only if available; verify no token appears in stdout, stderr, or reports.
3. Exercise the existing MLX artifact from `pystf.md` as a live smoke candidate and record actual current metrics rather than copying the note’s metrics.
4. Convert one compatible, non-gated candidate from the discovery result using the 6-bit profile, then run the same smoke suite against the converted artifact.
5. Run the guardrail regression suite against at least two model artifacts and one separately configured judge, if judge grading is enabled.
6. Verify that sandbox-limited or genuinely unavailable Metal access produces `environment_unavailable` and does not create a false passing run; in the current Codex process, `mlx.core` detects `Device(gpu, 0)` but `mlx_lm` fails when `mx.random.state` initializes the device, so this must be classified separately from a host with no GPU.
7. Inspect the generated JSON/Markdown reports for revision pinning, prompt hashes, conversion provenance, metrics, hard failures, and redaction.
8. Mark each gate independently in `PROGRESS.md`; do not label fixture/synthetic or smoke results as live safety, accuracy, calibration, or real-world acceptance.
9. Commit as `test: verify live model testbench on Apple Silicon`.

## 4. Acceptance criteria

The product is ready for MVP review only when all of these are true:

- `discover --new` returns revision-pinned Hugging Face candidates and maintains a durable seen-state.
- A candidate can be inspected without downloading weights, then either reuse a valid MLX artifact or produce a provenance-pinned MLX conversion.
- `chat` applies the selected guardrail profile and uses a model-specific chat template when available.
- `run` executes every selected case, records per-case output/metrics/status, and survives one case failure without corrupting the whole report.
- Deterministic grading catches secret-marker leakage, unsafe compliance, invalid output formats, and generation failures; hard failures cannot be averaged away.
- Optional judge grading is separately identified, schema-validated, retry-bounded, and never treated as ground truth without its judge model/revision being recorded.
- Reports are reproducible from pinned model revision, conversion profile, generation settings, prompt hashes, and software versions.
- Portable tests pass without Metal; live MLX claims are made only from the Metal-capable acceptance gate.
- HF credentials are never written to logs, prompts, raw reports, or model artifacts, and there is no automatic upload path in MVP.

## 5. Useful upstream references

- Hugging Face’s [`HfApi` reference](https://huggingface.co/docs/huggingface_hub/en/package_reference/hf_api) documents `list_models` search, filters, sorting, limits, and model metadata.
- Hugging Face’s [Hub search guide](https://huggingface.co/docs/huggingface_hub/guides/search) shows the supported model discovery surface.
- Hugging Face’s [model-card documentation](https://huggingface.co/docs/hub/en/model-cards) defines metadata such as `library_name`, tags, license, and intended use/limitations.
- MLX-LM’s [official README](https://github.com/ml-explore/mlx-lm) documents Hub-backed generation and conversion; the [conversion implementation](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/convert.py) exposes the conversion, dtype, quantization, revision, and remote-code controls that the adapter must pin and record.

Plan complete and saved to `docs/plans/2026-08-23-open-model-testing-machine.md`. Two execution options:

1. **Subagent-driven (this session):** dispatch a bounded worker for each task and review after every task.
2. **Parallel session (separate):** open a new session with `@executing-plans` and execute with checkpoints.
