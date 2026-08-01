from fastapi import FastAPI

from .api import router as api_router
from .core.config import settings
from .db.base import Base
from .db.session import engine

app = FastAPI(title="Link Shortener")

app.include_router(api_router, prefix="/api")


@app.on_event("startup")
async def on_startup() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/")
async def root() -> dict[str, str]:
    return {"status": "ok"}
