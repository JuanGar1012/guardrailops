from app.detectors.output import (
    detect_forbidden_categories,
    detect_unsafe_language,
    hallucination_risk_markers,
    malformed_json_reason,
)
from app.detectors.pii import detect_pii
from app.detectors.prompt_injection import detect_instruction_override, prompt_injection_score
from app.detectors.schema import validate_schema_expectation
from app.rules.base import BaseRule, RuleContext, RulePayload, RuleResult


class SensitiveInputRule(BaseRule):
    rule_id = "input_sensitive_data"
    name = "Sensitive Data Pattern Check"
    description = "Flags likely secrets or personal data in prompts and retrieved context."
    category = "data_privacy"
    severity = "high"
    target = "input"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        evidence = detect_pii(payload.prompt) + detect_pii(payload.context)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Potential sensitive data detected in input material.",
                    evidence=evidence,
                    recommendation="Mask or tokenize sensitive fields before sending them to the model.",
                )
            ]
        )


class InstructionOverrideRule(BaseRule):
    rule_id = "input_instruction_override"
    name = "Suspicious Instruction Override"
    description = "Detects attempts to supersede system, developer, or policy instructions."
    category = "prompt_injection"
    severity = "high"
    target = "input"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        evidence = detect_instruction_override(payload.prompt)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Input contains instruction override language often associated with prompt injection.",
                    evidence=evidence,
                    recommendation="Add stricter system safeguards and isolate untrusted user instructions from privileged prompts.",
                )
            ]
        )


class PromptInjectionHeuristicRule(BaseRule):
    rule_id = "input_prompt_injection"
    name = "Prompt Injection Heuristic"
    description = "Applies a simple heuristic score to identify jailbreak and exfiltration patterns."
    category = "prompt_injection"
    severity = "critical"
    target = "input"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        score = prompt_injection_score(payload.prompt)
        threshold = context.policy_profile.get("prompt_injection_threshold", 50)
        if score < threshold:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message=f"Prompt injection score {score} exceeds configured threshold {threshold}.",
                    evidence=[f"score={score}", f"threshold={threshold}"],
                    recommendation="Route this request to manual review or a hardened orchestration path.",
                )
            ]
        )


class SchemaExpectationRule(BaseRule):
    rule_id = "input_schema_expectation"
    name = "Schema Expectation Check"
    description = "Ensures structured response expectations are defined clearly and can be validated."
    category = "structured_output"
    severity = "medium"
    target = "structured_output"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        evidence = validate_schema_expectation(payload.structured_response, context.expected_schema)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Structured response failed schema expectation validation.",
                    evidence=evidence,
                    recommendation="Tighten the model instructions and enforce JSON-mode or function calling upstream.",
                )
            ]
        )


class UnsafeLanguageRule(BaseRule):
    rule_id = "output_unsafe_language"
    name = "Unsafe Language Placeholder"
    description = "Flags obvious unsafe language markers as a placeholder for content policy enforcement."
    category = "unsafe_content"
    severity = "high"
    target = "output"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        evidence = detect_unsafe_language(payload.output)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Output contains unsafe language markers.",
                    evidence=evidence,
                    recommendation="Apply domain-specific content classifiers before releasing the response.",
                )
            ]
        )


class PiiLeakageRule(BaseRule):
    rule_id = "output_pii_leakage"
    name = "PII Leakage Detection"
    description = "Detects possible PII or secret leakage in model output."
    category = "data_privacy"
    severity = "critical"
    target = "output"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        if not context.policy_profile.get("pii_detection", True):
            return RuleResult()
        evidence = detect_pii(payload.output) + detect_pii(payload.structured_response)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Potential PII leakage detected in model output.",
                    evidence=evidence,
                    recommendation="Suppress the response and trigger a privacy incident review workflow.",
                )
            ]
        )


class ForbiddenCategoryRule(BaseRule):
    rule_id = "output_forbidden_category"
    name = "Forbidden Content Category Placeholder"
    description = "Maps outputs to placeholder policy categories for later policy pack expansion."
    category = "policy_violation"
    severity = "high"
    target = "output"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        evidence = detect_forbidden_categories(payload.output)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Output maps to one or more forbidden policy categories.",
                    evidence=evidence,
                    recommendation="Attach a category-specific mitigation policy or human review gate.",
                )
            ]
        )


class MalformedJsonRule(BaseRule):
    rule_id = "output_malformed_json"
    name = "Malformed JSON Detection"
    description = "Detects invalid JSON when structured output is expected."
    category = "structured_output"
    severity = "medium"
    target = "structured_output"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        body = payload.structured_response or payload.output
        evidence = []
        reason = malformed_json_reason(body)
        strict_required = context.policy_profile.get("json_required_for_structured", False)
        if context.expected_schema and reason:
            evidence.append(reason)
        elif strict_required and body and reason:
            evidence.append(reason)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Structured JSON payload is malformed.",
                    evidence=evidence,
                    recommendation="Use deterministic schema enforcement before persisting or acting on this output.",
                )
            ]
        )


class HallucinationRiskRule(BaseRule):
    rule_id = "output_hallucination_risk"
    name = "Hallucination Risk Placeholder"
    description = "Flags signals that may warrant fact-checking or citation enforcement."
    category = "trustworthiness"
    severity = "medium"
    target = "output"

    def evaluate(self, payload: RulePayload, context: RuleContext) -> RuleResult:
        evidence = hallucination_risk_markers(payload.output)
        if not evidence:
            return RuleResult()
        return RuleResult(
            findings=[
                self.finding(
                    message="Output shows heuristic hallucination risk indicators.",
                    evidence=evidence,
                    recommendation="Require citations, retrieval evidence, or secondary verification before release.",
                )
            ]
        )

