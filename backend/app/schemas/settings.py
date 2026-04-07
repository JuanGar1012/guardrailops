from pydantic import BaseModel


class PolicyProfile(BaseModel):
    id: str
    name: str
    description: str
    config: dict


class SettingsResponse(BaseModel):
    active_policy_profile: str
    ollama_enabled: bool
    available_profiles: list[PolicyProfile]

