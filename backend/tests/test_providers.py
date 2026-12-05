import pytest
from app.core.config import settings
from app.core.exceptions import ConfigurationError, ProviderError
from app.providers.factory import get_provider
from app.providers.groq_provider import GroqProvider
from app.providers.openai_provider import OpenAIProvider
from app.providers.gemini_provider import GeminiProvider
from app.providers.ollama_provider import OllamaProvider


def test_factory_selects_groq(monkeypatch):
    monkeypatch.setattr(
        settings,
        "GROQ_API_KEY",
        "test-key"
    )
    provider = get_provider("groq")
    assert isinstance(provider, GroqProvider)
def test_factory_selects_openai(monkeypatch):
    monkeypatch.setattr(
        settings,
        "OPENAI_API_KEY",
        "test-key"
    )
    provider=get_provider("openai")
    assert isinstance(provider,OpenAIProvider)
def test_factory_selects_gemini(monkeypatch):
    monkeypatch.setattr(
        settings,
        "GEMINI_API_KEY",
        "test-key"
    )
    provider=get_provider("gemini")
    assert isinstance(provider,GeminiProvider)
def test_factory_selects_ollama():
    provider=get_provider("ollama")
    assert isinstance(provider,OllamaProvider)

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
def test_openai_requires_api_key(monkeypatch):
    monkeypatch.setattr(
        settings,
        "OPENAI_API_KEY",
        ""
    )
    with pytest.raises(ProviderError):
        OpenAIProvider()
def test_gemini_requires_api_key(monkeypatch):
    monkeypatch.setattr(
        settings,
        "GEMINI_API_KEY",
        ""
    )
    with pytest.raises(ProviderError):
        GeminiProvider()