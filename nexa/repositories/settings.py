from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from nexa.db.models import AppSetting

async def get_value(session: AsyncSession, key: str, default: str = "") -> str:
    row = await session.get(AppSetting, key)
    return row.value if row else default

async def set_value(session: AsyncSession, key: str, value: str):
    row = await session.get(AppSetting, key)
    if row is None:
        row = AppSetting(key=key, value=value)
        session.add(row)
    else:
        row.value = value
    await session.commit()
