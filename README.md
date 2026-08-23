# RepoFit

RepoFit is a local-first research and development program for repository-specific
AI dependency change assurance. Its central question is not “which model scores
highest?” but “can this exact deployment specimen replace the vetted model at
this call site without violating the repository's business, safety, parsing,
tool, and operational requirements?”

The program compiles toward owner-reviewed Call-Site Assurance Contracts,
content-bound Deployment Specimen Fingerprints, validated private benchmark
packs, factorized model-by-control experiments, evidence-bounded dispositions,
and a Change Impact Graph. It adapts existing AI inventories and evaluation
runners instead of rebuilding those categories.

**Project site:** [deesatzed.github.io/repo-refit](https://deesatzed.github.io/repo-refit/)

## Current status

Only [Roadmap Section 0](GOAL.md) is active. It is a research-readiness gate for
unmet-need evidence, data governance, role separation, schemas, baselines, and a
frozen Living Node method pre-registration. It does **not** authorize building
the RepoFit compiler or running candidate models.

Sections 1–6 are non-authorizing successor goals under [`goals/`](goals/). They
cover method proof, compiler economics, a minimal compiler alpha, runner and
HF/MLX interoperability, workflow assurance, and bounded release readiness.
Each requires an exact promotion verdict from the preceding section.

The public landing page is an educational summary of this program. It is not a
claim that the RepoFit compiler or later roadmap sections are implemented.

Start with:

- [`GOAL.md`](GOAL.md) — sole active authority;
- [`ROADMAP.md`](ROADMAP.md) — section gates and verdicts;
- [`BUILD_GUIDELINES.md`](BUILD_GUIDELINES.md) — engineering and evidence rules;
- [`IMPLEMENT.md`](IMPLEMENT.md) — active execution route;
- [`TASK_QUEUE.md`](TASK_QUEUE.md) — current work only.

## Model Lab substrate

This repository also contains Model Lab, a local-first testing machine for new
open language models. The verified portable slice provides revision-pinned
Hugging Face discovery, artifact safety and provenance, MLX preparation seams,
generation/chat, and versioned guardrail prompt suites. Deterministic/judge
grading, experiment orchestration, reports/comparisons, and normal-Metal-host
acceptance remain deferred work—not completed capability.

MLX imports are lazy because a sandboxed or headless process may be unable to
initialize a Metal device even on a Mac that has Metal hardware. Live MLX claims
must come from a normal Metal-capable host process; portable tests must not
require Metal.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev,mlx]'
python -m pytest -q
python -m model_lab.cli --help
python -m model_lab.cli config
```

Set `MODEL_LAB_HOME` to choose a local state directory. Set `HF_TOKEN` only in
the environment when private/gated Hub access is explicitly needed; it is
never printed or written to reports.

Live MLX commands must be run from a normal Metal-capable host process. Fixture
and unit tests must remain runnable without Metal.

## Verification

```bash
pytest -q
```

The most recent portable verification recorded in `PROGRESS.md` is 28 passing
tests. Fixture, synthetic, smoke, live, shadow, and production evidence remain
distinct throughout the project.

## Repository boundary

The local research workspace contains separate owned and third-party repositories
used to study methods and unmet needs. They are intentionally excluded from this
repository. Their presence in a local workspace does not transfer ownership or
license rights, and RepoFit does not republish them as nested Git repositories.
