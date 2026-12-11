import hmac
from nexa.config import settings

def is_admin(telegram_id: int) -> bool:
    return bool(settings.admin_id and telegram_id == settings.admin_id)

def verify_webhook_secret(received: str | None) -> bool:
    expected = settings.webhook_secret
    return bool(expected and received and hmac.compare_digest(expected, received))
