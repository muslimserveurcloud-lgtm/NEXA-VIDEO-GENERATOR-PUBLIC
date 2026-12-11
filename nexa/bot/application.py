from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from nexa.config import settings
from nexa.bot.handlers.start import start
from nexa.bot.handlers.user import user_callback, user_text
from nexa.bot.handlers.admin import admin_callback, admin_text

def build_bot():
    if not settings.telegram_bot_token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing")
    app = Application.builder().token(settings.telegram_bot_token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(admin_callback, pattern=r"^admin:"))
    app.add_handler(CallbackQueryHandler(user_callback, pattern=r"^user:"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, admin_text), group=0)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, user_text), group=1)
    return app
