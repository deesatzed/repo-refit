# Standards

- Authority before activity: only the root `GOAL.md` is active; roadmap and
  successor goals do not authorize implementation or live experiments.
- Evidence before claims: retain raw run manifests and distinguish fixture,
  synthetic, smoke, live, shadow, and production evidence.
- Local-first: do not upload models, prompts, transcripts, or reports by
  default.
- Secrets never enter prompts, logs, reports, or model artifacts.
- Remote model code is opt-in and visibly flagged.
- MLX is imported lazily so portable tests do not require Metal.
- Deterministic graders run before optional model-judge graders.
- Critical gates override aggregates; missing evidence cannot score as a pass.
- Generated cases and inferred contracts are proposals until independently
  validated against real oracles and owner review.
- A behavior-relevant model, revision, tokenizer, template, quantization,
  runtime, decoding, prompt, tool, validator, guardrail, permission, sandbox,
  or hardware change creates a distinct Deployment Specimen or an explicit
  invalidation event.
- Existing inventory and eval infrastructure is adapted through boundaries;
  RepoFit owns assurance contracts, specimen identity, evidence, dispositions,
  and change impact.
- `BUILD_GUIDELINES.md` is the detailed RepoFit engineering standard. If it
  conflicts with an active goal, stop and record the conflict before proceeding.
