from google import genai
from google.genai import types

from app.core.config import settings
from app.core.exceptions import ProviderError
from app.providers.base import LLMProvider

class GeminiProvider(LLMProvider):
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ProviderError("Gemini API key is missing."
                                "Configure GEMINI_API_KEY in your .env")
        self.client=genai.Client(
            api_key=settings.GEMINI_API_KEY
        )
        self.model=settings.GEMINI_MODEL
    def generate_response(self,prompt:str,system_prompt:str|None=None,
                          temperature:float=0.0,max_tokens:int=1024)->str:
        try:
            response=self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=temperature,
                    max_output_tokens=max_tokens
                )
            )
            content=response.text
            if content is None:
                raise ProviderError("Gemini returned an empty response.")
            return content
        except ProviderError:
            raise
        except Exception as e:
            raise ProviderError(f"Gemini request failed:{e}") from e