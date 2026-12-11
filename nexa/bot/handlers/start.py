from telegram import Update
from telegram.ext import ContextTypes
from nexa.config import settings
from nexa.security.auth import is_admin
from nexa.bot.keyboards import admin_keyboard, user_keyboard
from nexa.db.session import SessionLocal
from nexa.repositories.users import get_or_create_user

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    async with SessionLocal() as session:
        row = await get_or_create_user(session, user)
    if is_admin(user.id):
        await update.message.reply_text(
            f"🛡 {settings.app_name}\nPropriétaire : {settings.owner_name}\nPanneau administrateur",
            reply_markup=admin_keyboard())
    else:
        await update.message.reply_text(
            f"Bienvenue sur {settings.app_name}.\nCrédits : {row.credits}",
            reply_markup=user_keyboard())
