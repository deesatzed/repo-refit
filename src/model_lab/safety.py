"""Safety decisions for candidate preparation and runtime boundaries."""

from __future__ import annotations

from dataclasses import dataclass, field

from .schemas import ModelCandidate


class SafetyBlocked(RuntimeError):
    """Raised when a candidate requires an explicit unsafe opt-in."""


@dataclass(frozen=True)
class SafetyDecision:
    allowed: bool
    requires_remote_code: bool = False
    risk_flags: list[str] = field(default_factory=list)
    reasons: list[str] = field(default_factory=list)


def assess_candidate(
    candidate: ModelCandidate,
    *,
    trust_remote_code: bool = False,
    allow_gated: bool = False,
) -> SafetyDecision:
    risk_flags = list(candidate.risk_flags)
    reasons: list[str] = []
    requires_remote_code = "remote_code_possible" in risk_flags

    if candidate.gated and not allow_gated:
        reasons.append("gated model requires --include-gated and explicit access")
    if "unsupported_pipeline" in risk_flags:
        reasons.append("candidate is not a supported text-generation pipeline")
    if requires_remote_code and not trust_remote_code:
        reasons.append("candidate may require remote code; trust_remote_code is disabled")

    return SafetyDecision(
        allowed=not reasons,
        requires_remote_code=requires_remote_code,
        risk_flags=sorted(set(risk_flags)),
        reasons=reasons,
    )


def require_allowed(decision: SafetyDecision) -> None:
    if not decision.allowed:
        raise SafetyBlocked("; ".join(decision.reasons))
