
from __future__ import annotations

import os
from dataclasses import dataclass


def _init(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, default))
    except (TypeError, ValueError):
        return default
    

@dataclass(frozen=True)
class Settings:
    database_url: str
    secret_key: str
    access_token_ttl_minutes: int
    max_failed_logins: int
    lockout_minutes: int
    mpesa_env: str
    sms_provider: str
    
    @classmethod
    def load(cls) -> "Settings":
        return cls(
            database_url=os.getenv("DATABASE_URL", "sqlite:///./chama.db"),
            secret_key=os.getenv("SECRET_KEY", "dev-insecure-change-me"),
            access_token_ttl_minutes=_init("ACCESS_TOKEN_TTL_MINUTES", 30),
            max_failed_logins=_init("MAX_FAILED_LOGINS", 5),
            lockout_minutes=_init("LOCKOUT_MINUTES", 15),
            mpesa_env=os.getenv("MPESA_ENV", "sandbox"),
            sms_provider=os.getenv("SMS_PROVIDER", "console")
        )
        
        
settings = Settings.load()