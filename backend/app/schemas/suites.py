from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.scans import ScanRequest


class TestCase(BaseModel):
    name: str
    description: str
    request: ScanRequest


class TestSuite(BaseModel):
    id: str
    name: str
    description: str
    category: str
    created_at: datetime
    cases: list[TestCase] = Field(default_factory=list)

