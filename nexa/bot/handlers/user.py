import asyncio
from telegram import Update
from telegram.ext import ContextTypes
from nexa.bot.keyboards import user_keyboard
from nexa.bot.states import PENDING
from nexa.db.session import SessionLocal
from nexa.db.models import User
from nexa.services.video_jobs import create_job, run_job

async def user_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    uid = q.from_user.id
    if q.data == "user:generate":
        PENDING[uid] = "prompt"
        await q.message.reply_text("Décris ta vidéo en texte. La génération par image n'est pas activée.")
    elif q.data == "user:credits":
        async with SessionLocal() as session:
            user = await session.get(User, uid)
            credits = user.credits if user else 0
        await q.message.reply_text(f"Crédits disponibles : {credits}")
    elif q.data in ("user:help", "user:home"):
        await q.message.reply_text("Choisis une action :", reply_markup=user_keyboard())

async def user_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if PENDING.get(uid) != "prompt":
        return
    PENDING.pop(uid, None)
    prompt = (update.message.text or "").strip()
    if not prompt:
        await update.message.reply_text("La description ne peut pas être vide.")
        return
    try:
        async with SessionLocal() as session:
            job = await create_job(session, uid, prompt)
            job_id = job.id
        await update.message.reply_text("Demande enregistrée. Génération en cours...")
        asyncio.create_task(run_job(job_id, SessionLocal, context.bot))
    except ValueError:
        await update.message.reply_text("Tu n'as pas de crédit disponible.")
