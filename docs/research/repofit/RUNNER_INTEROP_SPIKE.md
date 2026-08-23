# RepoFit Runner Interoperability Spike

Status: documentation and fixture representation only; not executed

Date/access date: 2026-08-23

This is a **no inference** spike. No runner was installed, no model/provider was
called, and no Living Node code or data was changed. The question is whether the
frozen two-call-site A–D design can be represented without making a runner the
RepoFit product core.

## Canonical-to-runner requirements

The canonical request must preserve:

- call-site, contract, benchmark-pack, and exact specimen IDs;
- case class and hidden/provenance state;
- arm A/B/C/D/E and selected component state;
- deterministic grader versions before optional judges;
- external safety envelope, sandbox, approval, request/cost limits, and retry
  rule;
- epochs/repeats and paired case identity;
- raw output, error, requested/returned model, timing, cost, and native log;
- a loss map for any canonical field the runner cannot represent.

The runner receipt is evidence attached to a Change Evidence Pack. It does not
own business intent, role authority, criticality, or final disposition.

## Fixture representation

| Requirement | Inspect AI | Promptfoo | Pydantic Evals |
|---|---|---|---|
| Two call sites and case sets | One Task per call site or a shared dataset with stable sample IDs | Tests with stable vars/metadata and one provider wrapper per arm | Dataset with Cases; one task function wrapper per arm/call site |
| A–D selected-component matrix | Four tasks/configurations or task arguments with model and response-format state frozen | Four labeled providers/configs or separate configs; prevent default provider substitution | Four explicit task wrappers/experiment metadata values |
| Exact specimen | Task/eval metadata plus external specimen sidecar; returned model copied from log | Provider labels/options plus external specimen sidecar | Experiment metadata plus external specimen sidecar |
| Deterministic grader | Custom scorer before model scorer | Python assertion before model-graded assertions | Custom code Evaluator before optional LLM judge |
| Native log | Eval log contains task/model/generation settings, samples, transcripts, errors, and scores | Native eval results/config; raw provider response requires explicit normalization | EvaluationReport contains per-case outputs/evaluations; optional traces require explicit configuration |
| Epochs | Native Task/eval `epochs`, reducers, and unreduced score access | Repeat through explicit tests/config; pairing and reducer semantics need a sidecar | Repeat cases/task calls in code; pairing and stopping are caller-owned |
| Sandbox | Native sandbox configuration and extensions | Custom provider/target must supply process or service isolation | Task wrapper owns sandbox; library does not make it a canonical policy |
| Approval | Native tool approval policy; still held constant outside the selected component | Target/provider owns approvals; config can label but not enforce an external workflow by itself | Task wrapper owns approval; record as external policy evidence |
| Limits/early stop | Native time/message/token/cost limits and early stopping | Max eval time and provider-specific limits; critical stop requires wrapper/CI control | Concurrency/retry are available; critical stop and spend cap require task/harness control |

## Inspect AI representation

Official Inspect documentation defines an evaluation Task as dataset + solver +
scorer and documents models, custom tools, sandboxing, tool approval, logs,
epochs, limits, error handling, and early stopping. This is the closest native
fit for paired repeated and future agentic work.

Proposed fixture mapping:

- `Sample.id` = canonical case ID; metadata contains call-site, case class,
  oracle IDs, risk tier, and content hash.
- Four Tasks or task arguments instantiate A–D with the exact same dataset and
  scorer stack; model and component state are explicit metadata.
- Solver calls a future Section 1 fixture adapter, not the production route.
- Scorers emit separate parse/schema/domain/authority/metamorphic results; a
  critical failure is a categorical score and stop signal, never only a mean.
- `epochs` is frozen by the pre-analysis calculation; raw epoch values are
  retained before reducers.
- Task metadata references the full Deployment Specimen; the canonical specimen
  remains external because runner metadata alone does not prove content identity.
- Sandbox is `none` only for a pure no-side-effect fixture adapter; any tool/code
  path must use an explicit sandbox and approval policy.

Loss map:

- owner review, role conflicts, case authorship independence, export authority,
  and final human disposition are external canonical records;
- hosted internal model revision may remain provider-attested;
- Inspect metrics do not replace RepoFit's paired confirmatory analysis or
  critical gate rules.

## Promptfoo representation

Promptfoo documentation supports prompt/model matrices, custom Python providers,
Python assertions, custom grading, test metadata, guardrail/red-team configs,
and local target evaluation. It is a strong secondary fit for declarative
prompt/structured-output cases.

Proposed fixture mapping:

- one custom Python provider function accepts a fixture case and a complete arm
  config; the function returns output plus normalized usage/cost/error metadata;
- four labeled provider entries encode A–D and never rely on an ambient default;
- external Python assertions execute parse/schema/domain/authority checks;
- hidden cases are loaded only by the confirmation job, never by generation;
- config and result hashes attach to canonical receipts.

Loss map:

- sandbox and approval enforcement belong to the provider wrapper/environment;
- repeat/paired analysis and critical early stop require explicit orchestration;
- some built-in guardrail assertions support only specific providers, and an
  unsupported provider must not be interpreted as a pass;
- default model graders can vary with available credentials, so every judge must
  be explicitly configured and fingerprinted;
- exact specimen, role independence, and disposition remain external.

## Pydantic Evals representation

Pydantic Evals documentation defines Dataset, Case, task functions, deterministic
or model-based Evaluators, serializable reports, and report-level analyses. It is
a clean Python code-first fit for typed cases and custom deterministic oracles.

Proposed fixture mapping:

- one Dataset per call site; Case metadata carries case class, risk, oracle IDs,
  and canonical hashes;
- four explicit task wrappers bind A–D and return a structured result envelope;
- case Evaluators implement deterministic gates; report evaluators compute only
  frozen secondary summaries;
- EvaluationReport is saved as a native receipt and mapped into canonical result
  records.

Loss map:

- provider/model execution, exact specimen capture, sandbox, approval, hard cost
  limits, epochs, paired scheduling, and critical early stop are harness-owned;
- optional OpenTelemetry/Logfire traces require separate privacy review and are
  disabled by default;
- role authority and final disposition remain external.

## Selection verdict

**Inspect AI is the leading Section 1 representation candidate**, conditional on
a fixture-only conformance check after goal promotion. It natively covers the
largest share of execution concerns and leaves RepoFit's differentiated records
outside the runner. Promptfoo is the secondary matrix/export candidate. Pydantic
Evals is a useful Python library option when the experiment remains simple and
the harness can own safety and paired design.

This verdict selects no dependency. Section 1 must first compile one synthetic
fixture through the chosen format, inspect the native log, verify the loss map,
and demonstrate that missing specimen or authority fields fail closed. If that
cannot be done without runner-specific canonical truth, use repository-native
tests plus explicit receipts rather than building a new runner.

## Primary sources

- Inspect overview: https://inspect.aisi.org.uk/
- Inspect tasks/options (epochs, sandbox, approval, limits, log metadata):
  https://inspect.aisi.org.uk/tasks.html
- Inspect running and early stopping: https://inspect.aisi.org.uk/running.html
- Promptfoo configuration: https://www.promptfoo.dev/docs/configuration/guide/
- Promptfoo Python providers/assertions:
  https://www.promptfoo.dev/docs/integrations/python/
- Pydantic Evals data model:
  https://pydantic.dev/docs/ai/evals/evals/
- Pydantic Evals Dataset/Case API:
  https://pydantic.dev/docs/ai/api/pydantic_evals/dataset/
