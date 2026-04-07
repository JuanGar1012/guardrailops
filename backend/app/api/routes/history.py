from fastapi import APIRouter, Depends

from app.api.dependencies import get_repository
from app.schemas.common import Finding, StoredRun
from app.storage.repository import GuardrailRepository

router = APIRouter()


@router.get("/runs", response_model=list[StoredRun])
def list_runs(repository: GuardrailRepository = Depends(get_repository)) -> list[StoredRun]:
    return repository.list_runs()


@router.get("/runs/{run_id}/findings", response_model=list[Finding])
def run_findings(run_id: str, repository: GuardrailRepository = Depends(get_repository)) -> list[Finding]:
    return repository.get_run_findings(run_id)

