import os
from cryptography.fernet import Fernet
os.environ.setdefault("MASTER_ENCRYPTION_KEY", Fernet.generate_key().decode())
os.environ.setdefault("TELEGRAM_BOT_TOKEN", "test-token")
os.environ.setdefault("ADMIN_ID", "123")
from nexa.security.crypto import encrypt_secret, decrypt_secret

def test_secret_round_trip():
    original = "agnes-secret-test"
    assert decrypt_secret(encrypt_secret(original)) == original
