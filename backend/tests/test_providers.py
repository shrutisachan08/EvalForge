import pytest
from app.core.config import settings
from app.core.exceptions import ConfigurationError, ProviderError
from app.providers.factory import get_provider
from app.providers.groq_provider import GroqProvider

def test_factory_selects_groq(monkeypatch):
    monkeypatch.setattr(
        settings,
        "GROQ_API_KEY",
        "test-key"
    )
    provider = get_provider("groq")
    assert isinstance(provider, GroqProvider)
def test_factory_uses_default_provider(monkeypatch):
    monkeypatch.setattr(
        settings,
        "GROQ_API_KEY",
        "test-key"
    )

    monkeypatch.setattr(
        settings,
        "DEFAULT_PROVIDER",
        "groq"
    )

    provider = get_provider()

    assert isinstance(provider, GroqProvider)
def test_factory_rejects_unknown_provider():

    with pytest.raises(ConfigurationError):
        get_provider("unknown")

def test_groq_requires_api_key(monkeypatch):

    monkeypatch.setattr(
        settings,
        "GROQ_API_KEY",
        ""
    )
    with pytest.raises(ProviderError):
        GroqProvider()
