"""Message catalogs. English is the source language and the fallback."""

from . import de, en, es, fr
from . import pt_BR as pt_br

CATALOGS: dict[str, dict[str, str]] = {
    "en": en.MESSAGES,
    "pt_BR": pt_br.MESSAGES,
    "es": es.MESSAGES,
    "fr": fr.MESSAGES,
    "de": de.MESSAGES,
}

# Names shown in the language picker, in their own language.
NATIVE_NAMES: dict[str, str] = {
    "en": "English",
    "pt_BR": "Português (Brasil)",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
}

# Dictation languages offered by setup: (code, native name).
DICTATION_LANGUAGES: list[tuple[str, str]] = [
    ("en", "English"),
    ("pt", "Português"),
    ("es", "Español"),
    ("fr", "Français"),
    ("de", "Deutsch"),
    ("it", "Italiano"),
    ("ja", "日本語"),
    ("zh", "中文"),
    ("ru", "Русский"),
]
