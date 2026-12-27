from __future__ import annotations

import os
from typing import List


def _load_env_file() -> None:
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


_load_env_file()


class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./ubereats.db")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev-ubereats-secret-change-in-production-9f8e7d6c")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", str(60 * 24 * 7)))
    COOKIE_NAME: str = "ubereats_token"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")

    @property
    def CORS_ORIGINS(self) -> List[str]:
        raw = os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173,http://localhost:6006",
        )
        return [origin.strip() for origin in raw.split(",") if origin.strip()]


settings = Settings()
