# RepoFit Pilot Shortlist

Status: revised method-first order for research; no repository modifications or
production model changes authorized.

Date: 2026-08-23

## Ranked pilots

### 1. Living Node Swarm — first proof

Why:

- public and currently clean;
- exactly two direct `chat_json` call sites provide a bounded first proof;
- JSON-mode fallback creates a candidate-model compatibility concern;
- real parsers, schema constraints, proposed/active state, provider-routing
  receipts, untrusted input, and approval boundaries make the behavior richer
  than prompt text alone;
- low enough data risk to develop the method before touching clinical systems.

First call-site contracts:

1. Graph node proposal in `packages/lns_server/src/lns_server/app.py`.
2. Gas factor expansion in `packages/lns_server/src/lns_server/gas_ai.py`.

Critical questions include strict parseability, use of existing node IDs,
numeric parameter shapes, refusal and empty-output handling, `response_format`
fallback, proposed versus active side effects, and prompt-injected source data.

Research shape:

1. Have two reviewers independently separate business invariants from current
   mechanisms such as JSON mode and fallback behavior.
2. Fingerprint the complete incumbent and candidate deployment specimens.
3. Build a visible development set and an independently authored hidden
   challenge/mutation set.
4. Validate the pack's ability to detect semantically wrong but syntactically
   valid outputs.
5. Factor one model-facing guardrail component while retaining parser,
   authorization, data, sandbox, and side-effect controls in every arm.
6. Run the method through an existing eval runner before building a RepoFit
   compiler.
7. Issue only a scoped disposition; do not modify provider or model settings.

### 2. CAM_CAM — mature-benchmark challenge

Why:

- public, Python, and recently active;
- already has model cataloging, benchmark planning, prompt hashes, receipts,
  model-drift checks, budgets, held-out scoring, and role selection;
- functions as a hard negative control against duplicating existing evaluation
  infrastructure.

Before inspection, pre-register the candidate evidence categories, materiality
rule, and independent adjudicator. Pass only if RepoFit adds decision-relevant
intent, specimen, benchmark-validity, guardrail-attribution, or change-impact
evidence under that frozen rule. Finding an arbitrary missing detail is not a
pass. Failure is evidence for narrowing the product.

The inspected checkout contains unrelated user modifications. Research remains
read-only and must not touch them. Freeze a clean commit plus an explicit
working-tree content manifest, or use a clean read-only worktree for the selected
state.

### 3. eMedGen — later high-stakes validation

Why:

- explicit model-admission, privacy, replay, challenger, and fail-closed
  requirements;
- represents the business case where prior vetting is expensive and evidence
  must be defensible.

Why not first:

- private, clinically adjacent, and materially higher data/compliance risk;
- current checkout has extensive user work and untracked artifacts;
- requires a separate private-data scope and fixture review.

Use only after public pilots pass. Start with public/synthetic replay artifacts,
never personal or genomic data.

A separate data-classification, access, retention, deletion, legal/compliance,
and export review is required. Synthetic or public-fixture evidence cannot be
reported as clinical validation.

## Method sources, not initial pilots

### My_OR_Bench

Use its live model discovery, raw output preservation, fixed real-task method,
executable code checks, and account-level budget enforcement as baseline
components. Do not use an evaluation repository as the sole evidence that
RepoFit works; that would be circular.

### Model Lab root

Use its Hugging Face discovery, artifact provenance, MLX preparation, chat, and
guardrail-suite foundation as implementation substrate only after design
approval. It is not a valid first target because it is itself the evaluator.

Current limits are explicit: its `run`, `grade`, `report`, and `compare` commands
are stubs; large model files are not content-hashed by the current manifest
helper; no repository compiler, A-D orchestrator, sandbox, statistics,
benchmark-validation layer, or change-impact graph exists.

### Agent_Pidgeon and clinical firewall repositories

Mine methods such as flight recording, semantic diffs, authority boundaries,
and hash-chained receipts. Defer as pilots until the public workflow and data
handling are proven.

## GitHub portfolio snapshot

The authenticated `deesatzed` portfolio confirms relevant public and private
repositories including eMedGen, CAM_CAM, My_OR_Bench, CAM_Assistant, MLX-SAGE,
Living_Node_Swarm, clininfo-gate, clinclaw-firewall, ClinicalAiForensics, and
Agent_Pidgeon. A broad code-search pass found recurring model clients,
benchmarks, guardrails, receipts, and admission patterns, but the GitHub search
quota was exhausted before a complete census. The next pass should use a
stratified repository sample and direct repository inspection rather than more
unbounded code search.

## Required scaling pilot

After Living Node and only if the method passes, choose one public or safely
scoped repository with at least 20 model-dependent call sites or workflow edges.
The purpose is not another accuracy demonstration. It tests whether contract
review, inheritance, and change-impact reuse amortize at a realistic scale.

Stop the compiler path if reviewer effort grows linearly without acceptable
reuse or if incumbent-mechanism proposals dominate.
