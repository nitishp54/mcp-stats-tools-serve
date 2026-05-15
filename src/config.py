"""Settings for MCP stats tools service."""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    mcp_server_name: str = "stats-tools"
    api_host: str = "0.0.0.0"
    api_port: int = 8080
    log_level: str = "INFO"


def get_settings() -> Settings:
    return Settings()
