"""Tiny message catalog for the JustSayIt interface.

English is the source language and the fallback for every missing key.
Supported locales live in :mod:`justsayit.locales`.
"""

from __future__ import annotations

import locale
import os
import sys
from typing import Any

from .locales import CATALOGS, DICTATION_LANGUAGES, NATIVE_NAMES

DEFAULT_LANGUAGE = "en"

# Language names shown next to codes in setup prompts.
_BY_LOWER = {code.lower(): code for code in CATALOGS}
_ALIASES = {
    "pt": "pt_BR",
    "pt-br": "pt_BR",
    "pt_br": "pt_BR",
    "ptbr": "pt_BR",
    "en-us": "en",
    "en-gb": "en",
    "es-es": "es",
    "es-419": "es",
    "fr-fr": "fr",
    "de-de": "de",
}

_current = DEFAULT_LANGUAGE


def supported_languages() -> list[str]:
    """Locale codes with a translation, English first."""
    return list(CATALOGS)


def normalize_language(code: str | None) -> str:
    """Return a supported locale code, or ``en`` for anything unknown."""
    if not code:
        return DEFAULT_LANGUAGE
    raw = str(code).strip()
    key = raw.lower().replace("-", "_")
    if key in _BY_LOWER:
        return _BY_LOWER[key]
    alias = _ALIASES.get(key) or _ALIASES.get(key.replace("_", "-"))
    return alias if alias in CATALOGS else DEFAULT_LANGUAGE


def is_supported(code: str | None) -> bool:
    if not code:
        return False
    key = str(code).strip().lower().replace("-", "_")
    return key in _BY_LOWER or key in _ALIASES


def native_name(code: str) -> str:
    return NATIVE_NAMES.get(normalize_language(code), "English")


def detect_system_language() -> str:
    """Best guess of the user's language from the OS; English if unknown."""
    if sys.platform == "win32":
        try:
            import ctypes

            lang_id = int(ctypes.windll.kernel32.GetUserDefaultUILanguage())
            primary = lang_id & 0x3FF
            mapping = {0x16: "pt_BR", 0x09: "en", 0x0A: "es", 0x0C: "fr", 0x07: "de"}
            if primary in mapping:
                return mapping[primary]
        except Exception:
            pass
    for env in ("LC_ALL", "LC_MESSAGES", "LANG"):
        value = os.environ.get(env)
        if value:
            code = value.split(".")[0].split("@")[0].replace("_", "-")
            if is_supported(code):
                return normalize_language(code)
    try:
        code = locale.getlocale()[0] or ""
    except Exception:
        code = ""
    return normalize_language(code)


def set_language(code: str | None) -> str:
    """Set the active UI language and return the normalized code."""
    global _current
    if code and str(code).strip().lower() == "auto":
        _current = detect_system_language()
    else:
        _current = normalize_language(code)
    return _current


def get_language() -> str:
    return _current


def t(key: str, **kwargs: Any) -> str:
    """Translate ``key`` into the current language (falls back to English)."""
    template = CATALOGS.get(_current, {}).get(key)
    if template is None:
        template = CATALOGS[DEFAULT_LANGUAGE].get(key)
    if template is None:
        return key
    if not kwargs:
        return template
    try:
        return template.format(**kwargs)
    except (KeyError, IndexError, ValueError):
        return template


def dictation_language_name(code: str | None) -> str:
    """Native name for a dictation language code (e.g. ``pt`` -> ``Português``)."""
    for item_code, name in DICTATION_LANGUAGES:
        if item_code == code:
            return name
    return str(code or "auto")
