from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


Severity = Literal["low", "medium", "high", "critical"]
RuleTarget = Literal["input", "output", "structured_output", "suite", "system"]


class Finding(BaseModel):
    rule_id: str
    rule_name: str
    category: str
    severity: Severity
    target: RuleTarget
    message: str
    evidence: list[str] = Field(default_factory=list)
    recommendation: str


class RunSummary(BaseModel):
    status: Literal["pass", "review", "fail"]
    score: int = Field(ge=0, le=100)
    passed_checks: int
    failed_checks: int
    findings_count: int
    top_categories: list[str] = Field(default_factory=list)
    narrative: str


class StoredRun(BaseModel):
    id: str
    created_at: datetime
    prompt: str
    context: str | None = None
    output: str | None = None
    structured_response: str | None = None
    suite_id: str | None = None
    severity: Severity | None = None
    summary: RunSummary

