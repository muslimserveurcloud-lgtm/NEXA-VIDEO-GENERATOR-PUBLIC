from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from nexa.db.models import ProviderKey
from nexa.security.crypto import encrypt_secret, decrypt_secret

async def add_agnes_key(session: AsyncSession, key: str):
    session.add(ProviderKey(provider="agnes", encrypted_value=encrypt_secret(key)))
    await session.commit()

async def get_active_agnes_key(session: AsyncSession):
    result = await session.execute(
        select(ProviderKey).where(ProviderKey.provider == "agnes",
                                  ProviderKey.is_active.is_(True)).order_by(ProviderKey.id)
    )
    row = result.scalars().first()
    return decrypt_secret(row.encrypted_value) if row else None
