import contextlib
import logging
import sys

from fastapi import FastAPI

from src.api.v1.routes import categories
from src.core.cache import cache
from src.core.config import settings

# Configuración de logging con force=True para sobrescribir configuraciones previas
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)-5.5s [%(name)s] %(message)s",
    datefmt="%H:%M:%S",
    stream=sys.stdout,
    force=True,
)

logger = logging.getLogger(__name__)


@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    # Action on startup
    await cache.connect()

    yield

    # Action on shutdown
    await cache.disconnect()
    logger.info("--- API SHUTDOWN ---")


app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)


app.include_router(categories.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
