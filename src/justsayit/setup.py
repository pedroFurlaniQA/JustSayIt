"""Interactive setup: interface language, dictation language, hotkey and model.

Whisper ships English-only models (``tiny.en``, ``small.en``, ``medium.en``...)
that are faster and more accurate for English, plus multilingual models for
every other language. Setup maps the chosen dictation language to the right
model and downloads it once, so each user gets the model that fits them.
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from pathlib import Path

from .config import DEFAULTS, apply_overrides, config_path, load_config, save_config
from .i18n import (
    DEFAULT_LANGUAGE,
    detect_system_language,
    is_supported,
    set_language,
    supported_languages,
    t,
)
from .locales import DICTATION_LANGUAGES, NATIVE_NAMES

#: quality name -> base Whisper model (size tiers shown in the menu)
QUALITY_CHOICES: list[tuple[str, str]] = [
    ("fast", "tiny"),
    ("balanced", "small"),
    ("accurate", "medium"),
]
_QUALITY_BY_NAME = dict(QUALITY_CHOICES)
_QUALITY_BY_BASE = {base: name for name, base in QUALITY_CHOICES}
DEFAULT_QUALITY = "balanced"
ENGLISH_SUFFIX = ".en"

#: Recording hotkeys offered by the wizard. The first is the default; the
#: others avoid the shortcuts most editors, browsers and IDEs already use.
DEFAULT_HOTKEY = str(DEFAULTS["hotkey"])
HOTKEY_CHOICES: list[str] = [
    DEFAULT_HOTKEY,
    "ctrl+alt+space",
    "ctrl+alt+j",
    "ctrl+alt+k",
    "ctrl+alt+u",
    "ctrl+alt+x",
]
_HOTKEY_NAMES = {"ctrl": "Ctrl", "alt": "Alt", "shift": "Shift", "space": "Space", "win": "Win"}

InputFn = Callable[[str], str]
OutFn = Callable[[str], None]


# ----------------------------------------------------------------- hotkey rules
def normalize_hotkey(value: str | None) -> str | None:
    """Lower-case, trim and validate a hotkey such as ``ctrl+alt+d``."""
    if value is None:
        return None
    parts = [part.strip().lower() for part in str(value).split("+")]
    if not parts or any(not part for part in parts):
        return None
    if len(parts) != len(set(parts)):
        return None
    return "+".join(parts)


def format_hotkey(hotkey: str) -> str:
    """Human-friendly label for menus: ``ctrl+alt+space`` -> ``Ctrl+Alt+Space``."""
    return "+".join(_HOTKEY_NAMES.get(part, part.upper() if len(part) == 1 else part.capitalize())
                    for part in hotkey.split("+"))


def hotkey_options(current: str | None = None) -> list[str]:
    """Curated hotkeys plus the saved one when it is a custom value."""
    options = list(HOTKEY_CHOICES)
    saved = normalize_hotkey(current)
    if saved and saved not in options:
        options.append(saved)
    return options


# ---------------------------------------------------------------- model rules
def base_model_of(model: str | None) -> str:
    """Strip the English-only suffix (``small.en`` -> ``small``)."""
    name = str(model or "small").strip().lower()
    return name[:-3] if name.endswith(ENGLISH_SUFFIX) else name


def is_english_only(model: str | None) -> bool:
    return str(model or "").strip().lower().endswith(ENGLISH_SUFFIX)


def model_for_language(base_model: str, language: str | None) -> str:
    """Pick the right Whisper model for the dictation language.

    English gets the English-only variant (``small.en``), which is faster and
    more accurate than the multilingual model of the same size. Every other
    language, and ``auto``, uses the multilingual model.
    """
    base = base_model_of(base_model)
    lang = str(language or "").strip().lower()
    if lang == "en" or lang.startswith(("en-", "en_")):
        return base + ENGLISH_SUFFIX
    return base


def quality_for_model(model: str | None) -> str | None:
    return _QUALITY_BY_BASE.get(base_model_of(model))


def model_mismatch(model: str | None, language: str | None) -> str | None:
    """Return the language when an English-only model cannot handle it."""
    if not is_english_only(model):
        return None
    lang = str(language or "auto").strip().lower()
    if lang == "auto" or lang.startswith("en"):
        return None
    return lang


# ---------------------------------------------------------------- console I/O
def _print(text: str = "") -> None:
    try:
        print(text)
    except UnicodeEncodeError:
        encoding = getattr(sys.stdout, "encoding", None) or "ascii"
        try:
            print(text.encode(encoding, errors="replace").decode(encoding, errors="replace"))
        except Exception:
            pass


def _ask_choice(question: str, labels: list[str], default: int, input_fn: InputFn, out: OutFn) -> int:
    """Show a numbered menu and return the 1-based pick (default on empty input)."""
    out("")
    out(f"{question}:")
    for number, label in enumerate(labels, start=1):
        mark = "*" if number == default else " "
        out(f"  {mark} {number}) {label}")
    while True:
        try:
            raw = input_fn(f"  > [{default}]: ").strip()
        except (EOFError, KeyboardInterrupt):
            out("")
            return default
        if not raw:
            return default
        if raw.isdigit() and 1 <= int(raw) <= len(labels):
            return int(raw)
        out(f"  {t('setup.invalid_choice')}")


def _system_dictation_language() -> str:
    code = detect_system_language().split("_")[0]
    codes = [item for item, _ in DICTATION_LANGUAGES]
    return code if code in codes else "en"


# ----------------------------------------------------------------------- main
def run_setup(
    path: Path | None = None,
    *,
    ui_language: str | None = None,
    language: str | None = None,
    quality: str | None = None,
    model: str | None = None,
    hotkey: str | None = None,
    assume_yes: bool = False,
    download: bool = True,
    input_fn: InputFn | None = None,
    out: OutFn | None = None,
) -> int:
    """Ask for UI language, dictation language, hotkey and quality; save and fetch model."""
    ask = input_fn or input
    write = out or _print
    target = path or config_path()
    cfg = load_config(target)

    ui_codes = supported_languages()
    dict_codes = [code for code, _ in DICTATION_LANGUAGES]
    system_dict = _system_dictation_language()
    saved_code = str(cfg.get("ui_language") or DEFAULT_LANGUAGE)

    if ui_language and str(ui_language).strip().lower() != "auto" and not is_supported(ui_language):
        set_language(DEFAULT_LANGUAGE)
        write(t("setup.invalid_language", code=ui_language, choices=", ".join(ui_codes)))
        return 2

    # Interactive setup always starts in English, whatever the saved config or
    # the OS language says: the first answer is the interface language and the
    # rest of the wizard follows that choice. Flags and --yes keep the explicit
    # or saved language.
    if ui_language:
        set_language(ui_language)
    elif assume_yes:
        set_language(saved_code)
    else:
        set_language(DEFAULT_LANGUAGE)
    title = t("setup.title")
    write("")
    write(title)
    write("=" * len(title))

    # 1. Interface language (the menu is in English until the user picks one).
    if ui_language:
        chosen_ui = set_language(ui_language)
    elif assume_yes:
        chosen_ui = set_language(saved_code)
    else:
        labels = [NATIVE_NAMES[code] for code in ui_codes]
        pick = _ask_choice(t("setup.ui_language"), labels, 1, ask, write)
        chosen_ui = set_language(ui_codes[pick - 1])

    forced_hotkey = normalize_hotkey(hotkey) if hotkey is not None else None
    if hotkey is not None and not forced_hotkey:
        write(t("setup.invalid_hotkey", hotkey=hotkey))
        return 2

    # 2. Dictation language: what the user will actually speak.
    if language:
        raw_lang = str(language).strip().lower().replace("_", "-").split("-")[0]
        if raw_lang not in dict_codes:
            write(t("setup.invalid_language", code=language, choices=", ".join(dict_codes)))
            return 2
        chosen_lang = raw_lang
    elif assume_yes:
        current = str(cfg.get("language") or "en").lower()
        chosen_lang = current if current in dict_codes else system_dict
    else:
        default_lang = dict_codes.index(system_dict) + 1 if system_dict in dict_codes else 1
        labels = [name for _, name in DICTATION_LANGUAGES]
        pick = _ask_choice(t("setup.dictation_language"), labels, default_lang, ask, write)
        chosen_lang = dict_codes[pick - 1]

    # 3. Recording hotkey: options that stay out of the way of common workflows.
    if forced_hotkey:
        chosen_hotkey = forced_hotkey
    elif assume_yes:
        chosen_hotkey = normalize_hotkey(cfg.get("hotkey")) or DEFAULT_HOTKEY
    else:
        saved_hotkey = normalize_hotkey(cfg.get("hotkey")) or DEFAULT_HOTKEY
        options = hotkey_options(saved_hotkey)
        default_hotkey = options.index(saved_hotkey) + 1 if saved_hotkey in options else 1
        labels = [format_hotkey(item) for item in options]
        pick = _ask_choice(t("setup.hotkey"), labels, default_hotkey, ask, write)
        chosen_hotkey = options[pick - 1]

    # 4. Quality -> the right Whisper model for that language.
    forced_model = str(model).strip() if model else None
    if forced_model:
        chosen_model = forced_model
    elif quality:
        quality_key = str(quality).strip().lower()
        if quality_key not in _QUALITY_BY_NAME:
            write(t("setup.invalid_quality", quality=quality, choices=", ".join(_QUALITY_BY_NAME)))
            return 2
        chosen_model = model_for_language(_QUALITY_BY_NAME[quality_key], chosen_lang)
    elif assume_yes:
        chosen_model = model_for_language(base_model_of(cfg.get("model")), chosen_lang)
    else:
        default_quality = quality_for_model(cfg.get("model")) or DEFAULT_QUALITY
        labels = [
            t(f"setup.quality.{name}", model=model_for_language(base, chosen_lang))
            for name, base in QUALITY_CHOICES
        ]
        names = [name for name, _ in QUALITY_CHOICES]
        pick = _ask_choice(t("setup.quality"), labels, names.index(default_quality) + 1, ask, write)
        chosen_model = model_for_language(_QUALITY_BY_NAME[names[pick - 1]], chosen_lang)

    # Save and fetch the model.
    cfg = apply_overrides(
        cfg,
        {
            "ui_language": chosen_ui,
            "language": chosen_lang,
            "model": chosen_model,
            "hotkey": chosen_hotkey,
        },
    )
    save_config(cfg, target)
    write("")
    write(t("setup.saved", language=chosen_lang, model=chosen_model, ui=chosen_ui, hotkey=chosen_hotkey))
    if chosen_lang == "en" and is_english_only(chosen_model):
        write(t("setup.english_only_hint", model=chosen_model))

    if not download:
        write(t("setup.done", hotkey=chosen_hotkey))
        return 0

    from .asr import Transcriber

    try:
        Transcriber(cfg).load()
    except Exception as exc:
        write(t("setup.model_failed", model=chosen_model, error=exc))
        return 1
    write(t("setup.done", hotkey=chosen_hotkey))
    return 0
