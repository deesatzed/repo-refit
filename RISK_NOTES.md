# Risk Notes

## Risks

| Risk | Severity | Control |
|---|---:|---|
| Mixing AGPL, MIT, Apache, and unlicensed code | High | Prefer clean method adaptation; perform license review before code reuse |
| Treating the root or hackerterm code as reusable despite no license | High | Assume no reuse permission until a license is supplied |
| Presenting Model Lab as end-to-end complete | High | Keep run, grading, reporting, and live MLX explicitly unverified |
| Privacy theater caused by incomplete redaction or overlooked derived data | High | Threat-model inputs, caches, logs, outputs, manifests, and restoration maps |
| Scores or privacy receipts mistaken for certification | High | Scope every result to a versioned suite and observable evidence |
| Telemetry leaking paths, process names, IPs, or repository names | High | Minimize fields, redact by default, and keep exports opt-in |
| Redistributing restricted model weights | High | Verify model license and gating before packaging or transfer |
| Building a portfolio mashup rather than solving one urgent job | Medium | Require one user, one trigger, and one measurable outcome |
| Historical handoffs drifting from repository state | Medium | Prefer current Git state, source, tests, and maintained README files |
| Assuming unrun builds work | Medium | Mark unrun builds unverified until dependencies are installed and tests run |
| Distributed scheduling increasing attack surface | Medium | Start with a single-device slice; add peers only after local value is proven |
| Treating cloned third-party repositories as owned portfolio code | High | Record origin and license; separate reference, dependency, and clean-room adaptation decisions |
| Fresh live-data tasks becoming irreproducible | High | Persist retrieval time, canonical source ID, source hash or permitted snapshot, and resolution rule |
| Scraping commercial visual sites without API or reuse permission | High | Start only with authoritative open APIs after terms review |
| Capability passports creating durable overtrust | High | Bind every permission to model revision, quantization, prompt suite, tools, machine, and expiry |
| Dynamic benchmarks measuring extraction rather than reasoning | Medium | Include task families with delayed resolution, contradiction handling, and controlled counterfactuals |
| Adaptive method selection reinforcing early noise | Medium | Keep relevance dominant, require explicit outcome feedback, and preserve exploration/control cases |
| Simulated assumptions being mistaken for calibrated forecasts | High | Label scenario versus forecast; require resolution and calibration evidence before predictive claims |

## Safe Next Step

No implementation or code reuse should begin until the user need, threat model, and license boundary for the selected application are approved. First run a manual no-code validation: five fresh resolvable tasks, two models, blind repeat judging, and a written record of whether the result changed a model-use decision.
