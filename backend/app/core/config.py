from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR=Path(__file__).resolve().parents[2]
class Settings(BaseSettings):

    GROQ_API_KEY: str = ""

    DEFAULT_PROVIDER: str = "groq"
    DEFAULT_MODEL: str = "openai/gpt-oss-120b"

    TEMPERATURE: float = 0.0
    MAX_TOKENS: int = 1024
    LLM_TIMEOUT: int = 60

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
