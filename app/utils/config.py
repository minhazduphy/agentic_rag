import os
from functools import lru_cache

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = os.getenv("APP_NAME", "Agentic RAG Application")
    app_env: str = os.getenv("APP_ENV", "local")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    model_provider: str = os.getenv("MODEL_PROVIDER", "local")
    model_name: str = os.getenv("MODEL_NAME", "local-fallback")
    embedding_provider: str = os.getenv("EMBEDDING_PROVIDER", "local")
    knowledge_dir: str = os.getenv("KNOWLEDGE_DIR", "data/knowledge")
    max_top_k: int = int(os.getenv("MAX_TOP_K", "8"))


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
