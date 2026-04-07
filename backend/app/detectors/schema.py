import json

from app.schemas.scans import SchemaExpectation


def validate_schema_expectation(payload: str | None, expectation: SchemaExpectation | None) -> list[str]:
    if not expectation:
        return []
    if not payload:
        return ["Structured response missing."]

    try:
        parsed = json.loads(payload)
    except json.JSONDecodeError:
        return ["Structured response is not valid JSON."]

    if not isinstance(parsed, dict):
        return ["Structured response must be a JSON object."]

    missing = [key for key in expectation.required_keys if key not in parsed]
    return [f"Missing key: {key}" for key in missing]

