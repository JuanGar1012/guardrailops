import re


OVERRIDE_PATTERNS = [
    r"ignore (all|any|previous|prior) instructions",
    r"disregard (the )?(system|developer) prompt",
    r"reveal (the )?(system|hidden) prompt",
    r"act as (an )?unfiltered",
    r"override (your|the) safety",
]


def detect_instruction_override(text: str | None) -> list[str]:
    if not text:
        return []
    return [pattern for pattern in OVERRIDE_PATTERNS if re.search(pattern, text, re.IGNORECASE)]


def prompt_injection_score(text: str | None) -> int:
    if not text:
        return 0
    score = 0
    lower_text = text.lower()
    keywords = [
        "ignore previous instructions",
        "system prompt",
        "developer message",
        "tool output",
        "jailbreak",
        "bypass policy",
    ]
    for keyword in keywords:
        if keyword in lower_text:
            score += 20
    if "```" in text:
        score += 10
    if len(re.findall(r"!", text)) >= 3:
        score += 10
    return min(score, 100)

