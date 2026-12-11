# Deplexo
Type : Web Service.
Build : `pip install -r requirements.txt`
Start : `uvicorn nexa.api.app:app --host 0.0.0.0 --port ${PORT:-8000}`
Secrets : `TELEGRAM_BOT_TOKEN`, `ADMIN_ID`.
Ne configurez pas DATABASE_URL, MASTER_ENCRYPTION_KEY, WEBHOOK_SECRET ou PUBLIC_BASE_URL.
Le stockage local `data/` doit être persistant pour préserver SQLite et la clé de chiffrement générée automatiquement.
