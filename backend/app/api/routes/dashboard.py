from fastapi import APIRouter, Depends

from app.api.dependencies import get_repository
from app.schemas.dashboard import DashboardResponse
from app.storage.repository import GuardrailRepository

router = APIRouter()


@router.get("", response_model=DashboardResponse)
def get_dashboard(repository: GuardrailRepository = Depends(get_repository)) -> DashboardResponse:
    return repository.dashboard()

