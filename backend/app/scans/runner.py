from app.core.config import get_settings
from app.policies.defaults import DEFAULT_POLICY_PROFILES
from app.rules.base import RuleContext, RulePayload
from app.rules.engine import RuleEngine
from app.rules.registry import build_default_registry
from app.schemas.scans import ScanRequest, ScanResponse
from app.scans.ollama_review import maybe_run_local_model_review
from app.storage.repository import GuardrailRepository


def resolve_policy_profile(profile_id: str) -> dict:
    for profile in DEFAULT_POLICY_PROFILES:
        if profile["id"] == profile_id:
            return profile["config"]
    return DEFAULT_POLICY_PROFILES[0]["config"]


def execute_scan(repository: GuardrailRepository, request: ScanRequest) -> ScanResponse:
    settings = get_settings()
    policy_profile = resolve_policy_profile(settings.default_policy_profile)
    engine = RuleEngine(build_default_registry().list_rules())
    payload = RulePayload(
        prompt=request.prompt,
        context=request.context,
        output=request.output,
        structured_response=request.structured_response,
    )
    context = RuleContext(
        policy_profile=policy_profile,
        enabled_rules=set(request.enabled_rules) if request.enabled_rules else None,
        expected_schema=request.expected_schema,
    )
    findings, summary, severity = engine.run(payload, context)
    findings.extend(maybe_run_local_model_review(request, policy_profile))
    if findings and len(findings) > summary.findings_count:
        summary.failed_checks = len(findings)
        summary.findings_count = len(findings)
        summary.top_categories = list(dict.fromkeys([finding.category for finding in findings]))[:3]
    run_id = repository.store_run(request=request, findings=findings, summary=summary, severity=severity)
    return ScanResponse(
        run_id=run_id,
        findings=findings,
        summary=summary,
        severity=severity,
        triggered_rules=[finding.rule_id for finding in findings],
    )
