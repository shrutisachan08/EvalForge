from groq import Groq
from app.core.config import settings
from app.core.exceptions import ProviderError
from app.providers.base import LLMProvider

class GroqProvider(LLMProvider):
    def __init__(self):
        if not settings.GROQ_API_KEY:
            raise ProviderError("Groq API key is missing."
             "Configure GROQ_API_KEY in your .env file.")
        self.client=Groq(
            api_key=settings.GROQ_API_KEY,
            timeout=settings.LLM_TIMEOUT
        )
        self.model=settings.DEFAULT_MODEL
    def generate_response(self,prompt:str,system_prompt:str|None=None,
                 temperature:float=0.0,max_tokens:int=1024)->str:
        messages=[]
        if system_prompt:
            messages.append({
                "role":"system",
                "content":system_prompt
            })
        messages.append({
            "role":"user",
            "content":prompt
        })
        try:
            response=self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            content=response.choices[0].message.content
            if content is None:
                raise ProviderError("Groq returned an empty response.")
            return content
        except ProviderError:
            raise
        except Exception as e:
            raise ProviderError(f"Groq request failed:{e}") from e
        