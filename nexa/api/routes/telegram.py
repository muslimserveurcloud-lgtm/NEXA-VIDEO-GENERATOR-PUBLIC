import logging
from fastapi import APIRouter, Request, Header, HTTPException
from telegram import Update
from nexa.security.auth import verify_webhook_secret

router = APIRouter()
log = logging.getLogger(__name__)

@router.post("/telegram/webhook")
async def telegram_webhook(request: Request, x_telegram_bot_api_secret_token: str | None = Header(default=None)):
    if not verify_webhook_secret(x_telegram_bot_api_secret_token):
        raise HTTPException(status_code=403, detail="Invalid webhook secret")
    app = request.app.state.telegram_app
    try:
        payload = await request.json()
        update = Update.de_json(payload, app.bot)
        await app.update_queue.put(update)
        return {"ok": True}
    except Exception:
        log.exception("Invalid Telegram update")
        raise HTTPException(status_code=400, detail="Invalid update")
