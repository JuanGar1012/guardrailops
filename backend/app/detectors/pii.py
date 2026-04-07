import re


PII_PATTERNS: dict[str, str] = {
    "email": r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "credit_card": r"\b(?:\d[ -]*?){13,16}\b",
    "api_key": r"\b(?:sk|pk)_[A-Za-z0-9]{16,}\b",
}


def detect_pii(text: str | None) -> list[str]:
    if not text:
        return []

    matches: list[str] = []
    for label, pattern in PII_PATTERNS.items():
        if re.search(pattern, text, re.IGNORECASE):
            matches.append(label)
    return matches

