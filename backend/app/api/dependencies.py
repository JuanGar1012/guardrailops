from app.core.config import get_settings
from app.storage.repository import GuardrailRepository


def get_repository() -> GuardrailRepository:
    settings = get_settings()
    return GuardrailRepository(settings.database_path)

