"""Simple file + console logger with size-based rotation."""

from __future__ import annotations

import sys
import threading
import time
from pathlib import Path

from .config import log_path

_MAX_BYTES = 1_000_000
_lock = threading.Lock()
_file_enabled = True
_console_enabled = True


def set_file_logging(enabled: bool) -> None:
    global _file_enabled
    _file_enabled = enabled


def set_console(enabled: bool) -> None:
    global _console_enabled
    _console_enabled = enabled


def _rotate(path: Path) -> None:
    try:
        if path.exists() and path.stat().st_size > _MAX_BYTES:
            backup = path.with_suffix(".log.1")
            if backup.exists():
                backup.unlink()
            path.rename(backup)
    except OSError:
        pass


def log(message: str, quiet: bool = False) -> None:
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {message}"
    with _lock:
        if _console_enabled and not quiet and sys.stdout is not None:
            try:
                print(line, flush=True)
            except (OSError, ValueError, UnicodeEncodeError):
                pass
        if not _file_enabled:
            return
        path = log_path()
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            _rotate(path)
            with path.open("a", encoding="utf-8") as fh:
                fh.write(line + "\n")
        except OSError:
            pass
