from app.core.config import settings
from app.providers.base import LLMProvider
from app.providers.factory import get_provider

class JudgeEngine:
    def __init__(self,provider:LLMProvider|None=None):
        self.provider=provider or get_provider()
    def evaluate(self,prompt:str,system_prompt:str|None=None,
                 temperature:float|None=None,max_tokens:int|None=None)->str:
        if not prompt.strip():
            raise ValueError("Prompt cannot be empty.")
        return self.provider.generate_response(prompt=prompt,system_prompt=system_prompt,temperature=(
            settings.TEMPERATURE if temperature is None else temperature
        ),max_tokens=(
            settings.MAX_TOKENS if max_tokens is None else max_tokens
        ))