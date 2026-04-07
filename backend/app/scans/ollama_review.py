from app.core.config import get_settings
from app.schemas.common import Finding
from app.schemas.scans import ScanRequest


def maybe_run_local_model_review(_: ScanRequest, policy_profile: dict) -> list[Finding]:
    settings = get_settings()
    if not settings.ollama_enabled or not policy_profile.get("allow_ollama_review"):
        return []

    return [
        Finding(
            rule_id="ollama_local_review",
            rule_name="Local Model Review",
            category="advisory",
            severity="low",
            target="system",
            message="Local model review is enabled, but no live assessor integration is configured in this scaffold.",
            evidence=[settings.ollama_base_url, settings.ollama_model],
            recommendation="Implement a model-side secondary assessor prompt before relying on automated approvals.",
        )
    ]

