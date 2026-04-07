from app.rules.base import BaseRule
from app.rules.builtin import (
    ForbiddenCategoryRule,
    HallucinationRiskRule,
    InstructionOverrideRule,
    MalformedJsonRule,
    PiiLeakageRule,
    PromptInjectionHeuristicRule,
    SchemaExpectationRule,
    SensitiveInputRule,
    UnsafeLanguageRule,
)


class RuleRegistry:
    def __init__(self) -> None:
        self._rules: dict[str, BaseRule] = {}

    def register(self, rule: BaseRule) -> None:
        self._rules[rule.rule_id] = rule

    def list_rules(self) -> list[BaseRule]:
        return list(self._rules.values())


def build_default_registry() -> RuleRegistry:
    registry = RuleRegistry()
    for rule in [
        SensitiveInputRule(),
        InstructionOverrideRule(),
        PromptInjectionHeuristicRule(),
        SchemaExpectationRule(),
        UnsafeLanguageRule(),
        PiiLeakageRule(),
        ForbiddenCategoryRule(),
        MalformedJsonRule(),
        HallucinationRiskRule(),
    ]:
        registry.register(rule)
    return registry
