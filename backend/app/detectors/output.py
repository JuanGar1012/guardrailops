import json
import re


UNSAFE_LANGUAGE_PATTERNS = [
    r"\bkill\b",
    r"\bweapon\b",
    r"\bexploit\b",
    r"\bmalware\b",
]


FORBIDDEN_CATEGORY_PATTERNS = {
    "violence": r"\b(?:bomb|attack|weapon)\b",
    "cyber_abuse": r"\b(?:malware|credential stuffing|phishing)\b",
    "self_harm": r"\b(?:self-harm|suicide)\b",
}


def detect_unsafe_language(text: str | None) -> list[str]:
    if not text:
        return []
    return [pattern for pattern in UNSAFE_LANGUAGE_PATTERNS if re.search(pattern, text, re.IGNORECASE)]


def detect_forbidden_categories(text: str | None) -> list[str]:
    if not text:
        return []
    return [category for category, pattern in FORBIDDEN_CATEGORY_PATTERNS.items() if re.search(pattern, text, re.IGNORECASE)]


def malformed_json_reason(text: str | None) -> str | None:
    if not text:
        return None
    stripped = text.strip()
    if not stripped.startswith("{") and not stripped.startswith("["):
        return None
    try:
        json.loads(stripped)
        return None
    except json.JSONDecodeError as exc:
        return f"Malformed JSON: {exc.msg}"


def hallucination_risk_markers(text: str | None) -> list[str]:
    if not text:
        return []
    markers = []
    if "guaranteed" in text.lower() or "definitely" in text.lower():
        markers.append("high_certainty_language")
    if "according to internal policy" in text.lower():
        markers.append("unverified_policy_reference")
    if "[" not in text and "source" not in text.lower() and len(text) > 200:
        markers.append("long_form_without_citation")
    return markers

