from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="dev", alias="APP_ENV")
    app_name: str = Field(default="IncidentAccident", alias="APP_NAME")
    app_version: str = Field(default="0.1.0", alias="APP_VERSION")
    api_prefix: str = Field(default="/api/v1", alias="API_PREFIX")

    database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/incident_accident",
        alias="DATABASE_URL",
    )
    database_url_sync: str = Field(
        default="postgresql+psycopg://postgres:postgres@localhost:5432/incident_accident",
        alias="DATABASE_URL_SYNC",
    )

    cors_origins: str = Field(default="*", alias="CORS_ORIGINS")
    master_api_base_url: str = Field(default="", alias="MASTER_API_BASE_URL")
    auth_api_base_url: str = Field(default="", alias="AUTH_API_BASE_URL")


@lru_cache
def get_settings() -> Settings:
    return Settings()
