from fastapi import APIRouter, Depends

from app.api.dependencies import get_repository
from app.schemas.suites import TestSuite
from app.storage.repository import GuardrailRepository

router = APIRouter()


@router.get("", response_model=list[TestSuite])
def list_suites(repository: GuardrailRepository = Depends(get_repository)) -> list[TestSuite]:
    return repository.list_suites()

