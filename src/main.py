from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.core.config import settings
from src.core.database import db
from src.core.cache import cache

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await db.connect()
    await cache.connect()
    yield
    # Shutdown
    await cache.disconnect()
    await db.disconnect()

from src.api.routes import categories, products

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan
)

app.include_router(categories.router)
app.include_router(products.router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
