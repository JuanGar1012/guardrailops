from typing import Any

from pydantic import BaseModel, Field

from app.schemas.common import Finding, RunSummary, Severity


class SchemaExpectation(BaseModel):
    required_keys: list[str] = Field(default_factory=list)
    strict_json: bool = False


class ScanRequest(BaseModel):
    prompt: str = Field(min_length=1)
    context: str | None = None
    output: str | None = None
    structured_response: str | None = None
    suite_id: str | None = None
    enabled_rules: list[str] | None = None
    expected_schema: SchemaExpectation | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ScanResponse(BaseModel):
    run_id: str
    findings: list[Finding]
    summary: RunSummary
    severity: Severity | None = None
    triggered_rules: list[str]


class SuiteExecutionResponse(BaseModel):
    suite_id: str
    suite_name: str
    total_cases: int
    passed_cases: int
    failed_cases: int
    runs: list[ScanResponse]

