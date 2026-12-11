from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from nexa.config import settings


def _fernet() -> Fernet:
    # Clé générée automatiquement et conservée dans le stockage local du service.
    # Ne pas supprimer data/.nexa_fernet.key après avoir ajouté des clés Agnes.
    if settings.master_encryption_key:
        raw = settings.master_encryption_key.encode()
    else:
        data_dir = Path("data")
        data_dir.mkdir(parents=True, exist_ok=True)
        key_file = data_dir / ".nexa_fernet.key"
        if key_file.exists():
            raw = key_file.read_bytes().strip()
        else:
            raw = Fernet.generate_key()
            key_file.write_bytes(raw + b"\n")
            try:
                key_file.chmod(0o600)
            except OSError:
                pass
    try:
        return Fernet(raw)
    except Exception as exc:
        raise RuntimeError("Clé locale de chiffrement invalide") from exc


def encrypt_secret(value: str) -> str:
    return _fernet().encrypt(value.encode()).decode()


def decrypt_secret(value: str) -> str:
    try:
        return _fernet().decrypt(value.encode()).decode()
    except InvalidToken as exc:
        raise RuntimeError("Impossible de déchiffrer la clé Agnes stockée") from exc
