from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy import select, func
from nexa.config import settings
from nexa.security.auth import is_admin
from nexa.bot.keyboards import admin_keyboard
from nexa.bot.states import PENDING
from nexa.db.session import SessionLocal
from nexa.db.models import User, VideoJob, ProviderKey
from nexa.repositories.providers import add_agnes_key

async def admin_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    uid, action = q.from_user.id, q.data.split(":", 1)[1]
    if not is_admin(uid):
        await q.message.reply_text("Action réservée à l'administrateur.")
        return
    if action == "home":
        await q.message.reply_text("Panneau administrateur :", reply_markup=admin_keyboard())
    elif action == "addkey":
        PENDING[uid] = "addkey"
        await q.message.reply_text("Envoie ta clé API Agnes. Elle sera chiffrée en base.")
    elif action == "keys":
        async with SessionLocal() as s:
            rows = (await s.execute(select(ProviderKey))).scalars().all()
        await q.message.reply_text("\n".join(
            f"Clé #{r.id}: {'active' if r.is_active else 'inactive'}" for r in rows
        ) or "Aucune clé enregistrée.")
    elif action == "stats":
        async with SessionLocal() as s:
            users = await s.scalar(select(func.count()).select_from(User))
            jobs = await s.scalar(select(func.count()).select_from(VideoJob))
            done = await s.scalar(select(func.count()).select_from(VideoJob).where(VideoJob.status == "completed"))
        await q.message.reply_text(f"Utilisateurs : {users}\nDemandes : {jobs}\nTerminées : {done}")
    elif action in {"channel", "group", "welcome", "credits", "broadcast"}:
        PENDING[uid] = action
        prompts = {
            "channel": "Envoie OFF pour désactiver ou l'identifiant du canal, par exemple @moncanal.",
            "group": "Envoie le lien du groupe.",
            "welcome": "Envoie le message d'accueil.",
            "credits": "Envoie : ID_TELEGRAM NOMBRE_DE_CREDITS.",
            "broadcast": "Envoie le texte de diffusion.",
        }
        await q.message.reply_text(prompts[action])
    elif action == "users":
        async with SessionLocal() as s:
            rows = (await s.execute(select(User).order_by(User.created_at.desc()).limit(25))).scalars().all()
        await q.message.reply_text("\n".join(
            f"{r.telegram_id} @{r.username or '-'} | {r.credits} crédits" for r in rows
        ) or "Aucun utilisateur.")

async def admin_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    action = PENDING.get(uid)
    if not action or not is_admin(uid):
        return
    value = (update.message.text or "").strip()
    PENDING.pop(uid, None)
    if action == "addkey":
        async with SessionLocal() as s:
            await add_agnes_key(s, value)
        await update.message.reply_text("Clé Agnes enregistrée et chiffrée.")
    elif action == "welcome":
        from nexa.repositories.settings import set_value
        async with SessionLocal() as s:
            await set_value(s, "welcome", value)
        await update.message.reply_text("Message d'accueil enregistré.")
    elif action == "channel":
        from nexa.repositories.settings import set_value
        async with SessionLocal() as s:
            await set_value(s, "required_channel", "" if value.upper() == "OFF" else value)
        await update.message.reply_text("Paramètre de canal enregistré.")
    elif action == "group":
        from nexa.repositories.settings import set_value
        async with SessionLocal() as s:
            await set_value(s, "group_link", value)
        await update.message.reply_text("Lien du groupe enregistré.")
    elif action == "credits":
        from nexa.repositories.users import add_credits
        try:
            target, amount = map(int, value.split())
            async with SessionLocal() as s:
                ok = await add_credits(s, target, amount)
            await update.message.reply_text("Crédits modifiés." if ok else "Utilisateur introuvable.")
        except Exception:
            await update.message.reply_text("Format attendu : ID_TELEGRAM NOMBRE.")
    elif action == "broadcast":
        async with SessionLocal() as s:
            users = (await s.execute(select(User).where(User.is_banned.is_(False)))).scalars().all()
            ids = [u.telegram_id for u in users]
        sent = failed = 0
        for target in ids:
            try:
                await context.bot.send_message(target, value)
                sent += 1
            except Exception:
                failed += 1
        await update.message.reply_text(f"Diffusion terminée. Envoyés : {sent}, échecs : {failed}.")
