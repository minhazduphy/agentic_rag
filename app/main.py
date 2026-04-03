from fastapi import FastAPI

from app.api.routes import router
from app.utils.config import get_settings
from app.utils.logging import configure_logging, get_logger

settings = get_settings()
configure_logging(settings.log_level)
logger = get_logger(__name__)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Agentic RAG API with local retrieval and multi-agent orchestration.",
)
app.include_router(router)


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Starting %s in %s mode", settings.app_name, settings.app_env)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name, "env": settings.app_env}
