import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routers import webhook
from app.config import settings

logging.basicConfig(
    level=logging.DEBUG if settings.debug else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("RapidTruth starting on %s:%d", settings.app_host, settings.app_port)
    yield
    logger.info("RapidTruth shutting down")


app = FastAPI(
    title="RapidTruth",
    description="WhatsApp health misinformation fact-checker for Malaysia",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(webhook.router)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "RapidTruth"}
