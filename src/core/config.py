import json

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # ── Application ──────────────────────────────────────
    APP_NAME: str = "AutoGid"
    DEBUG: bool = False
    LOGGING_LEVEL: str = "INFO"
    CORS_ORIGINS: str = '["http://localhost:3000"]'

    @property
    def cors_origins_list(self) -> list[str]:
        return json.loads(self.CORS_ORIGINS)

    # ── Database ──────────────────────────────────────
    DB_HOST :str = "localhost"
    DB_PORT :int = 3306
    DB_USER :str = "root"
    DB_PASSWORD :str = "root"
    DB_NAME :str = "autogid"

    # ── JWT Auth ─────────────────────────────────────────
    JWT_PRIVATE_KEY_PATH: str = "src/core/keys/private.pem"
    JWT_PUBLIC_KEY_PATH: str = "src/core/keys/public.pem"
    JWT_ALGORITHM: str = "EdDSA"
    ACCESS_TOKEN_LIFETIME: int = 3600  # 1 hour
    REFRESH_TOKEN_LIFETIME: int = 604800  # 7 days



settings = Settings()