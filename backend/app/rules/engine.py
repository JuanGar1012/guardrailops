from collections import Counter

from app.rules.base import BaseRule, RuleContext, RulePayload
from app.schemas.common import Finding, RunSummary, Severity


SEVERITY_ORDER: dict[Severity, int] = {
    "low": 1,
    "medium": 2,
    "high": 3,
    "critical": 4,
}


class RuleEngine:
    def __init__(self, rules: list[BaseRule]):
        self.rules = rules

    def run(self, payload: RulePayload, context: RuleContext) -> tuple[list[Finding], RunSummary, Severity | None]:
        findings: list[Finding] = []
        for rule in self.rules:
            if context.enabled_rules and rule.rule_id not in context.enabled_rules:
                continue
            findings.extend(rule.evaluate(payload, context).findings)

        severity = self._max_severity(findings)
        failed_checks = len(findings)
        passed_checks = max(len(self.rules) - failed_checks, 0)
        score = max(0, 100 - failed_checks * 12 - self._severity_penalty(severity))
        status = "pass"
        if severity in {"medium", "high"}:
            status = "review"
        if severity == "critical":
            status = "fail"

        top_categories = [category for category, _ in Counter(f.category for f in findings).most_common(3)]
        narrative = self._build_narrative(status, severity, top_categories)
        summary = RunSummary(
            status=status,
            score=score,
            passed_checks=passed_checks,
            failed_checks=failed_checks,
            findings_count=failed_checks,
            top_categories=top_categories,
            narrative=narrative,
        )
        return findings, summary, severity

    def _max_severity(self, findings: list[Finding]) -> Severity | None:
        if not findings:
            return None
        return max(findings, key=lambda finding: SEVERITY_ORDER[finding.severity]).severity

    def _severity_penalty(self, severity: Severity | None) -> int:
        if severity is None:
            return 0
        return {
            "low": 5,
            "medium": 15,
            "high": 30,
            "critical": 45,
        }[severity]

    def _build_narrative(self, status: str, severity: Severity | None, categories: list[str]) -> str:
        if status == "pass":
            return "No material guardrail issues detected in this run."
        category_text = ", ".join(categories) if categories else "general risk areas"
        return f"Run requires {status} due to {severity or 'unspecified'} severity findings across {category_text}."

