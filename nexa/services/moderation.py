from sqlalchemy.ext.asyncio import AsyncSession
from nexa.db.models import User
async def set_banned(session: AsyncSession, telegram_id: int, banned: bool):
    user = await session.get(User, telegram_id)
    if user is None:
        return False
    user.is_banned = banned
    await session.commit()
    return True
