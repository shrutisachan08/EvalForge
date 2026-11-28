from app.core.config import settings
from app.core.exceptions import ConfigurationError
from app.providers.base import LLMProvider
from app.providers.groq_provider import GroqProvider

def get_provider(provider_name:str|None=None)->LLMProvider:
    name=(
        provider_name or settings.DEFAULT_PROVIDER
    ).lower()
    providers={
        "groq":GroqProvider
    }
    provider_class=providers.get(name)
    if provider_class is None:
        raise ConfigurationError(f"Unsupported provider:{name}")
    return provider_class()

    