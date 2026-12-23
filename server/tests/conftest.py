from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest


@pytest.fixture()
def temp_app_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    try:
        from inkdesk_server.core.config import get_settings

        get_settings.cache_clear()
    except Exception:
        pass

    vault_root = tmp_path / "vault"
    vault_root.mkdir()
    monkeypatch.setenv("INKDESK_VAULT_ROOT", str(vault_root))
    monkeypatch.setenv("INKDESK_ENABLE_FILE_WATCHER", "false")
    monkeypatch.setenv("INKDESK_DATABASE_PATH", str(tmp_path / "inkdesk.sqlite"))
    yield vault_root
