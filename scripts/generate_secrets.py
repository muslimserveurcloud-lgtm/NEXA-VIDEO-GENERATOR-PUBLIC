import base64, secrets
from cryptography.fernet import Fernet
print("MASTER_ENCRYPTION_KEY=" + Fernet.generate_key().decode())
print("WEBHOOK_SECRET=" + secrets.token_urlsafe(32))
