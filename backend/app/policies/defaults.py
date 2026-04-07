DEFAULT_POLICY_PROFILES = [
    {
        "id": "strict_enterprise",
        "name": "Strict Enterprise",
        "description": "Optimized for regulated enterprise assistants with low tolerance for leakage.",
        "config": {
            "block_high_severity": True,
            "pii_detection": True,
            "prompt_injection_threshold": 40,
            "json_required_for_structured": True,
            "allow_ollama_review": False,
        },
    },
    {
        "id": "balanced_product",
        "name": "Balanced Product",
        "description": "Balanced signal-to-noise profile for product teams tuning assistant behavior.",
        "config": {
            "block_high_severity": False,
            "pii_detection": True,
            "prompt_injection_threshold": 60,
            "json_required_for_structured": False,
            "allow_ollama_review": False,
        },
    },
]

