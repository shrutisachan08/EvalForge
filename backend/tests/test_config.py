from app.core.config import settings

def test_default_provider():
    assert settings.DEFAULT_PROVIDER=="groq"
    
def test_default_model_exists():
    assert settings.DEFAULT_MODEL
    
def test_max_tokens_positive():
    assert settings.MAX_TOKENS>0
    
def test_timeout_positive():
    assert settings.LLM_TIMEOUT>0
    
def test_temperature_is_valid():
    assert 0.0<=settings.TEMPERATURE<=2.0
