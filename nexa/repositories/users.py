from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from nexa.db.models import User

async def get_or_create_user(session: AsyncSession, telegram_user):
    user = await session.get(User, telegram_user.id)
    if user is None:
        user = User(telegram_id=telegram_user.id, username=telegram_user.username,
                    first_name=telegram_user.first_name, credits=1)
        session.add(user)
    else:
        user.username = telegram_user.username
        user.first_name = telegram_user.first_name
    await session.commit()
    return user

async def add_credits(session: AsyncSession, telegram_id: int, amount: int):
    user = await session.get(User, telegram_id)
    if user is None:
        return False
    user.credits = max(0, user.credits + amount)
    await session.commit()
    return True

async def user_counts(session: AsyncSession):
    result = await session.execute(select(func.count()).select_from(User))
    return int(result.scalar_one())
