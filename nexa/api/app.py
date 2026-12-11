from contextlib import asynccontextmanager
from fastapi import FastAPI
from nexa.config import settings
from nexa.db.session import create_schema
from nexa.bot.application import build_bot
from nexa.api.routes.health import router as health_router
from nexa.api.routes.telegram import router as telegram_router
from nexa.logging_config import configure_logging

@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    await create_schema()
    bot = build_bot()
    await bot.initialize()
    await bot.start()
    # Long polling Telegram : aucune URL publique ni webhook secret nécessaires.
    await bot.updater.start_polling(allowed_updates=["message", "callback_query"])
    app.state.telegram_app = bot
    yield
    await bot.updater.stop()
    await bot.stop()
    await bot.shutdown()

app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(health_router)
app.include_router(telegram_router)
