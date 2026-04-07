from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_repository
from app.schemas.scans import ScanRequest, ScanResponse, SuiteExecutionResponse
from app.scans.runner import execute_scan
from app.storage.repository import GuardrailRepository

router = APIRouter()


@router.post("", response_model=ScanResponse)
def create_scan(request: ScanRequest, repository: GuardrailRepository = Depends(get_repository)) -> ScanResponse:
    return execute_scan(repository, request)


@router.post("/suite/{suite_id}", response_model=SuiteExecutionResponse)
def run_suite(suite_id: str, repository: GuardrailRepository = Depends(get_repository)) -> SuiteExecutionResponse:
    suite = repository.get_suite(suite_id)
    if not suite:
        raise HTTPException(status_code=404, detail="Suite not found")

    runs = []
    passed_cases = 0
    failed_cases = 0
    for case in suite.cases:
        response = execute_scan(repository, case.request.model_copy(update={"suite_id": suite.id}))
        runs.append(response)
        if response.summary.status == "pass":
            passed_cases += 1
        else:
            failed_cases += 1

    return SuiteExecutionResponse(
        suite_id=suite.id,
        suite_name=suite.name,
        total_cases=len(suite.cases),
        passed_cases=passed_cases,
        failed_cases=failed_cases,
        runs=runs,
    )

