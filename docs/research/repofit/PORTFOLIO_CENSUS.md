# RepoFit Section 0 Portfolio Census

Status: bounded local metadata census complete; target sample shortfall recorded

Date: 2026-08-23

Canonical record:
`artifacts/repofit/section-0/portfolio-census.json`

## Frozen selection rule

Inspect the current root Git repository and every nested Git root within three
directory levels, metadata-first and read-only. Do not widen into
adjacent or private repositories merely to achieve the planned 10–15 count.
Nested worktrees remain untouched.

The workspace contains eight eligible Git roots, so all eight were included and
the minimum-sample shortfall is two. This is an evidence limitation, not a reason
to pretend directories or external repositories are part of the sample.

## Coverage summary

| Repository | Revision | State | Relevant strata | Static evidence |
|---|---|---|---|---|
| RepoFit / Model Lab root | `7a1607c` | dirty with current work | HF discovery, MLX, prompt suites, structured generation | Confirmed substrate; grading/orchestration/reporting remain incomplete |
| Living Node Swarm | `9004b75` | clean | two structured-output call sites, fallback, proposal/approval | Confirmed first method target; fresh runtime proof absent |
| My_OR_Bench | `9f7ace1` | clean | live discovery, benchmark, executable grading, budgets | Confirmed method substrate; circular as sole RepoFit proof |
| MiniPromptLib | `1f3203f` | clean | prompt workflow, deterministic state, local storage | Confirmed workflow method; no model caller found |
| DocCloak | `71101e2` | clean | privacy, local transformation, worker isolation | Partial static reference; no model caller found |
| SiliconScope | `a1644e5` | clean | Swift, runtime/hardware telemetry, fleet | Partial specimen/observability reference; no model caller found |
| AlterSend | `9ab4abd` | clean | side effects, encrypted transfer, resumable state | Partial transport reference; no model caller found |
| hackerterm-console | `63e2a82` | clean | preflight, graceful degradation, evidence labels | Partial boundary method; no model caller found |

## Decision-relevant findings

- Only Living Node supplies the bounded two-call-site target needed by the
  active pre-registration. Its model ID alone would omit parsers, response-
  format fallback, untrusted context, provider routing, and proposed-versus-
  active authority.
- Model Lab and My_OR_Bench contain useful candidate-intake and execution
  substrate but cannot independently prove RepoFit because they are evaluators.
- The remaining repositories contribute privacy, telemetry, capability,
  lifecycle, and workflow-state methods. They do not provide evidence that
  repository-specific model migration is a repeated market need.
- Python and TypeScript model-adjacent surfaces are represented. Swift appears
  only in telemetry, not in a selected model-dependent call site.
- Current static evidence is rich enough to design a public method pilot but not
  to estimate migration frequency, person-time, willingness to pay, or compiler
  economics.

## Evidence labels

`confirmed` means the bounded source or test evidence directly supports the
recorded static claim. `partial` means source structure or historical proof is
present but current execution, authority, or relevant behavior is incomplete.
`claim_only` is reserved for unsupported project prose; no census entry relies
solely on that label.

No repository README, filename, or historical result is treated as current live
validation. Detailed limitations and per-repository gaps remain in the canonical
JSON record.
