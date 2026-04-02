from pydantic import AnyHttpUrl, validator
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    # =========================
    # Application
    # =========================
    APP_NAME: str = "Real Estate API"
    ENV: str = "local"
    LOGGING_LEVEL: str = "INFO"

    # =========================
    # Security / Auth
    # =========================
    SECRET_KEY: str = ""
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    DATABASE_URL: str = ""

    APP_TIMEZONE: str = "UTC"

    CORS_ORIGINS: List[AnyHttpUrl] | List[str] = []

    @validator("CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()
