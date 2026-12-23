from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="local", alias="INKDESK_ENV")
    vault_root: Path = Field(
        default=Path(__file__).resolve().parents[2] / "vault",
        alias="INKDESK_VAULT_ROOT",
    )
    repo_root: str | None = Field(default=None, alias="INKDESK_REPO_ROOT")
    enable_file_watcher: bool = Field(default=True, alias="INKDESK_ENABLE_FILE_WATCHER")
    graph_sse_heartbeat_seconds: float = Field(default=15.0, alias="INKDESK_GRAPH_SSE_HEARTBEAT_SECONDS")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()