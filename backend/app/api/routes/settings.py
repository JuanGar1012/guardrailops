from fastapi import APIRouter, Depends

from app.api.dependencies import get_repository
from app.core.config import get_settings
from app.schemas.settings import SettingsResponse
from app.storage.repository import GuardrailRepository

router = APIRouter()


@router.get("", response_model=SettingsResponse)
def get_settings_view(repository: GuardrailRepository = Depends(get_repository)) -> SettingsResponse:
    settings = get_settings()
    return repository.settings(
        active_policy_profile=settings.default_policy_profile,
        ollama_enabled=settings.ollama_enabled,
    )

