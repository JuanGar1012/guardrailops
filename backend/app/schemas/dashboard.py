from pydantic import BaseModel, Field

from app.schemas.common import Severity


class TopFailureCategory(BaseModel):
    category: str
    count: int


class RecentFlaggedRun(BaseModel):
    run_id: str
    created_at: str
    severity: Severity | None = None
    summary: str
    categories: list[str] = Field(default_factory=list)


class DashboardResponse(BaseModel):
    total_runs: int
    passed_runs: int
    review_runs: int
    failed_runs: int
    high_severity_runs: int
    top_failure_categories: list[TopFailureCategory]
    recent_flagged_runs: list[RecentFlaggedRun]

