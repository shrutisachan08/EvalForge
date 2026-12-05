from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR=Path(__file__).resolve().parents[2]
class Settings(BaseSettings):

    GROQ_API_KEY: str = ""
    OPENAI_API_KEY: str = ""
    GEMINI_API_KEY: str = ""

    DEFAULT_PROVIDER: str = "groq"
    GROQ_MODEL: str = "openai/gpt-oss-120b"
    OPENAI_MODEL:str="gpt-4.1-mini"
    GEMINI_MODEL:str="gemini-2.5-flash"
    OLLAMA_MODEL:str="llama3.2"
    
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    TEMPERATURE: float = 0.0
    MAX_TOKENS: int = 1024
    LLM_TIMEOUT: int = 60

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
