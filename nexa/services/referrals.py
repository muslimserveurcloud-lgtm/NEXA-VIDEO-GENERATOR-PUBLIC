"""Referral rules are intentionally configurable before rewards are activated."""
def referral_link(bot_username: str, telegram_id: int) -> str:
    return f"https://t.me/{bot_username}?start=ref_{telegram_id}"
