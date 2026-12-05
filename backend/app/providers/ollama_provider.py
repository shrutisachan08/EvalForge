import httpx
from app.core.config import settings
from app.core.exceptions import ProviderError
from app.providers.base import LLMProvider

class OllamaProvider(LLMProvider):
    def __init__(self):
        self.base_url=settings.OLLAMA_BASE_URL.rstrip("/")
        self.model=settings.OLLAMA_MODEL
    def generate_response(self,prompt:str,system_prompt:str|None=None,temperature:float=0.0,
                          max_tokens:int=1024)->str:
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
        payload={
            "model":self.model,
            "messages":messages,
            "stream":False,
            "options":{
                "temperature":temperature,
                "num_predict":max_tokens
            }
        }
        try:
            response=httpx.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=settings.LLM_TIMEOUT
            )
            response.raise_for_status()
            data=response.json()
            content=data.get("message",{}).get("content")
            if content is None:
                raise ProviderError("OLLama returned an empty response.")
            return content
        except ProviderError:
            raise
        except Exception as e:
            raise ProviderError(f"OLLama request failed: {e}") from e
            