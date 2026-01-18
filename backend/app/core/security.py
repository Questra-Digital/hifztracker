import secrets
import hashlib
from datetime import datetime, timedelta
from .config import settings


def generate_otp() -> str:
    return "".join([str(secrets.randbelow(10)) for _ in range(settings.OTP_LENGTH)])


def hash_otp(otp: str) -> str:
    return hashlib.sha256(otp.encode()).hexdigest()


def verify_otp(otp: str, hashed_otp: str) -> bool:
    return hash_otp(otp) == hashed_otp


def is_otp_expired(created_at: datetime) -> bool:
    expiry_time = created_at + timedelta(minutes=settings.OTP_EXPIRY_MINUTES)
    return datetime.utcnow() > expiry_time


def verify_admin_credentials(email: str, password: str) -> bool:
    return email == settings.ADMIN_EMAIL and password == settings.ADMIN_PASSWORD
