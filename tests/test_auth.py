import os
os.environ.setdefault("ADMIN_ID", "12345")
os.environ.setdefault("WEBHOOK_SECRET", "test-webhook-secret")
os.environ.setdefault("MASTER_ENCRYPTION_KEY", "MDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDA=")
from nexa.security.auth import is_admin, verify_webhook_secret

def test_admin_check():
    assert is_admin(12345)
    assert not is_admin(98765)

def test_webhook_secret():
    assert verify_webhook_secret("test-webhook-secret")
    assert not verify_webhook_secret("wrong")
