from nexa.config import settings
missing = []
for name, value in {
    "TELEGRAM_BOT_TOKEN": settings.telegram_bot_token,
    "ADMIN_ID": settings.admin_id,
    "MASTER_ENCRYPTION_KEY": settings.master_encryption_key,
    "WEBHOOK_SECRET": settings.webhook_secret,
}.items():
    if not value:
        missing.append(name)
if missing:
    print("Missing settings:", ", ".join(missing))
    raise SystemExit(1)
print("Required environment variables are present.")
