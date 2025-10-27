from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    gemini_api_key: str
    host: str = "0.0.0.0"
    port: int = 8001
    model_name: str = "gemini-2.5-flash-lite"
    temperature: float = 0.7
    max_tokens: Optional[int] = None

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
