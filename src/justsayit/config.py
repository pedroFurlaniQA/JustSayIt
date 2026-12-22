"""JustSayIt configuration: defaults, loading, saving and user paths."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

from .i18n import t

APP_NAME = "justsayit"

DEFAULTS: dict[str, Any] = {
    "ui_language": "en",
    "hotkey": "ctrl+alt+d",
    "suppress_hotkey": True,
    "widget": False,
    "glass": {},
    "model": "small.en",
    "language": "en",
    "device": None,
    "sample_rate": 16000,
    "frame_ms": 30,
    "vad": "webrtc",
    "vad_aggressiveness": 2,
    "silence_ms": 1000,
    "min_speech_ms": 250,
    "start_timeout_s": 6,
    "max_record_s": 120,
    "beam_size": 5,
    "whisper_device": "cpu",
    "compute_type": "int8",
    "initial_prompt": "Hello, thank you for the message. Please send the report by Friday.",
    "paste": True,
    "paste_mode": "ctrl+v",
    "paste_delay_s": 0.25,
    "beep": True,
    "run_command": None,
    "run_cwd": None,
    "log": True,
}

# Fields that accept "auto" as no value.
_NULLABLE = {"language", "device", "run_command", "run_cwd", "initial_prompt"}


def is_windows() -> bool:
    return os.name == "nt"


def app_dir() -> Path:
    """User configuration folder."""
    if is_windows():
        base = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        return Path(base) / APP_NAME
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(base) / APP_NAME


def state_dir() -> Path:
    """State folder (logs, local cache)."""
    if is_windows():
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        return Path(base) / APP_NAME
    base = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(base) / APP_NAME


def config_path() -> Path:
    override = os.environ.get("JUSTSAYIT_CONFIG")
    if override:
        return Path(override).expanduser()
    return app_dir() / "config.json"


def log_path() -> Path:
    return state_dir() / f"{APP_NAME}.log"


def _coerce(key: str, value: Any) -> Any:
    """Normalize values coming from CLI/JSON (e.g. "2" -> 2, "auto" -> None)."""
    if key in _NULLABLE and isinstance(value, str) and value.strip().lower() in {"", "auto", "none", "null"}:
        return None
    if key == "device" and isinstance(value, str) and value.strip().lstrip("-").isdigit():
        return int(value)
    default = DEFAULTS.get(key)
    if isinstance(default, bool) and isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "sim", "on"}
    if isinstance(default, int) and not isinstance(default, bool):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default
    if isinstance(default, float):
        try:
            return float(value)
        except (TypeError, ValueError):
            return default
    return value


def load_config(path: Path | None = None, create: bool = True) -> dict[str, Any]:
    """Load config.json over the defaults, creating the file when missing."""
    cfg = dict(DEFAULTS)
    target = path or config_path()
    if target.exists():
        try:
            data = json.loads(target.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                for key, value in data.items():
                    if key in DEFAULTS:
                        cfg[key] = _coerce(key, value)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[justsayit] {t('log.config_invalid', path=target, error=exc)}", file=sys.stderr)
    elif create:
        try:
            save_config(cfg, target)
        except OSError:
            pass
    return cfg


def save_config(cfg: dict[str, Any], path: Path | None = None) -> Path:
    target = path or config_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    data = {key: cfg.get(key, DEFAULTS[key]) for key in DEFAULTS}
    target.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return target


def apply_overrides(cfg: dict[str, Any], overrides: dict[str, Any]) -> dict[str, Any]:
    """Apply command-line options (None values are ignored)."""
    out = dict(cfg)
    for key, value in overrides.items():
        if value is None:
            continue
        out[key] = _coerce(key, value)
    return out
