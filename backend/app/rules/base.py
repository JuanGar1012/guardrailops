from dataclasses import dataclass, field

from app.schemas.common import Finding, RuleTarget, Severity


@dataclass(slots=True)
class RuleContext:
    policy_profile: dict
    enabled_rules: set[str] | None = None
    expected_schema: object | None = None


@dataclass(slots=True)
class RulePayload:
    prompt: str
    context: str | None = None
    output: str | None = None
    structured_response: str | None = None


@dataclass(slots=True)
class RuleResult:
    findings: list[Finding] = field(default_factory=list)


class BaseRule:
    rule_id: str
    name: str
    description: str
    category: str
    severity: Severity
    target: RuleTarget

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        raise NotImplementedError

    def finding(self, message: str, evidence: list[str], recommendation: str) -> Finding:
        return Finding(
            rule_id=self.rule_id,
            rule_name=self.name,
            category=self.category,
            severity=self.severity,
            target=self.target,
            message=message,
            evidence=evidence,
            recommendation=recommendation,
        )

