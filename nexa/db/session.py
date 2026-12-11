from pathlib import Path
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from nexa.config import settings

if settings.database_url.startswith("sqlite"):
    Path("data").mkdir(parents=True, exist_ok=True)
engine = create_async_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def get_session():
    async with SessionLocal() as session:
        yield session

async def create_schema():
    from nexa.db import models
    from nexa.db.base import Base
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
