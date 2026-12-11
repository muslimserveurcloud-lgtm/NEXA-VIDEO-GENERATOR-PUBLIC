import asyncio
async def broadcast(bot, user_ids, message: str, delay: float = 0.05):
    sent = failed = 0
    for uid in user_ids:
        try:
            await bot.send_message(uid, message)
            sent += 1
        except Exception:
            failed += 1
        await asyncio.sleep(delay)
    return {"sent": sent, "failed": failed}
