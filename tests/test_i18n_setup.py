import re
from collections.abc import Iterator

import pytest

from justsayit import i18n, setup
from justsayit.config import load_config
from justsayit.locales import CATALOGS, DICTATION_LANGUAGES, NATIVE_NAMES


@pytest.fixture(autouse=True)
def _reset_language() -> Iterator[None]:
    yield
    i18n.set_language("en")


def _placeholders(text: str) -> set[str]:
    return set(re.findall(r"\{(\w+)", text))


def test_every_catalog_matches_english():
    english = CATALOGS["en"]
    for code, catalog in CATALOGS.items():
        assert set(catalog) == set(english), f"{code} has different keys than en"
        for key, text in catalog.items():
            assert text.strip(), f"{code}:{key} is empty"
            assert _placeholders(text) == _placeholders(english[key]), f"{code}:{key} placeholders differ"
    assert set(CATALOGS) == set(NATIVE_NAMES)


def test_normalize_language_aliases():
    assert i18n.normalize_language("pt-br") == "pt_BR"
    assert i18n.normalize_language("pt_BR") == "pt_BR"
    assert i18n.normalize_language("PT") == "pt_BR"
    assert i18n.normalize_language("fr-FR") == "fr"
    assert i18n.normalize_language("xx") == "en"
    assert i18n.normalize_language(None) == "en"


def test_translation_and_fallback():
    i18n.set_language("pt_BR")
    assert i18n.t("log.listening") == "Ouvindo..."
    i18n.set_language("de")
    assert i18n.t("log.listening") == "Höre zu..."
    assert i18n.t("not.a.key") == "not.a.key"
    i18n.set_language("en")
    assert i18n.t("log.listening") == "Listening..."


def test_system_language_falls_back_to_english(monkeypatch):
    monkeypatch.setattr(i18n, "detect_system_language", lambda: "en")
    assert i18n.set_language("auto") == "en"


def test_model_for_language():
    assert setup.model_for_language("small", "en") == "small.en"
    assert setup.model_for_language("small", "EN") == "small.en"
    assert setup.model_for_language("tiny.en", "pt") == "tiny"
    assert setup.model_for_language("medium", "pt") == "medium"
    assert setup.model_for_language("small", "auto") == "small"
    assert setup.model_for_language("small", None) == "small"
    assert setup.base_model_of("small.en") == "small"
    assert setup.is_english_only("small.en") is True
    assert setup.is_english_only("small") is False


def test_every_dictation_language_maps_to_a_model():
    for code, _name in DICTATION_LANGUAGES:
        expected = "small.en" if code == "en" else "small"
        assert setup.model_for_language("small", code) == expected


def test_model_mismatch():
    assert setup.model_mismatch("small.en", "pt") == "pt"
    assert setup.model_mismatch("small.en", "en") is None
    assert setup.model_mismatch("small", "pt") is None
    assert setup.model_mismatch("small", "auto") is None


def test_hotkey_choices_and_helpers():
    assert setup.DEFAULT_HOTKEY == "ctrl+alt+d"
    assert setup.HOTKEY_CHOICES[0] == setup.DEFAULT_HOTKEY
    assert len(set(setup.HOTKEY_CHOICES)) == len(setup.HOTKEY_CHOICES)
    assert setup.normalize_hotkey(" Ctrl + Alt + Space ") == "ctrl+alt+space"
    assert setup.normalize_hotkey("ctrl++d") is None
    assert setup.normalize_hotkey("ctrl+ctrl+d") is None
    assert setup.normalize_hotkey("") is None
    assert setup.format_hotkey("ctrl+alt+space") == "Ctrl+Alt+Space"
    assert setup.format_hotkey("f9") == "F9"
    assert setup.hotkey_options("ctrl+alt+d") == setup.HOTKEY_CHOICES
    assert setup.hotkey_options("ctrl+shift+d")[-1] == "ctrl+shift+d"


def test_setup_non_interactive_english(tmp_path):
    path = tmp_path / "config.json"
    out: list[str] = []
    code = setup.run_setup(path, assume_yes=True, download=False, out=out.append)
    assert code == 0
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "en"
    assert cfg["language"] == "en"
    assert cfg["model"] == "small.en"
    assert cfg["hotkey"] == "ctrl+alt+d"
    assert any("Setup complete" in line for line in out)
    assert any("press ctrl+alt+d to start recording" in line for line in out)


def test_setup_picks_multilingual_model(tmp_path):
    path = tmp_path / "config.json"
    out: list[str] = []
    code = setup.run_setup(
        path,
        ui_language="pt_BR",
        language="pt",
        quality="accurate",
        hotkey="ctrl+alt+space",
        download=False,
        out=out.append,
    )
    assert code == 0
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "pt_BR"
    assert cfg["language"] == "pt"
    assert cfg["model"] == "medium"
    assert cfg["hotkey"] == "ctrl+alt+space"
    assert any("Configurações salvas" in line for line in out)
    assert any("hotkey=ctrl+alt+space" in line for line in out)


def test_setup_rejects_invalid_hotkey(tmp_path):
    path = tmp_path / "config.json"
    out: list[str] = []
    code = setup.run_setup(path, ui_language="en", hotkey="ctrl++d", download=False, out=out.append)
    assert code == 2
    assert any("Invalid hotkey" in line for line in out)
    assert load_config(path, create=False)["hotkey"] == "ctrl+alt+d"


def test_setup_interactive_flow(tmp_path):
    path = tmp_path / "config.json"
    answers = iter(["2", "2", "3", "1"])  # pt_BR, Português, ctrl+alt+j, fast -> tiny
    prompts: list[str] = []

    def fake_input(prompt: str) -> str:
        prompts.append(prompt)
        return next(answers)

    out: list[str] = []
    code = setup.run_setup(path, input_fn=fake_input, download=False, out=out.append)
    assert code == 0
    assert len(prompts) == 4
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "pt_BR"
    assert cfg["language"] == "pt"
    assert cfg["hotkey"] == "ctrl+alt+j"
    assert cfg["model"] == "tiny"
    assert any("Interface language" in line for line in out)
    assert any("Idioma que você vai ditar" in line for line in out)
    assert any("Atalho para começar a gravar" in line for line in out)
    assert any("Qualidade do modelo" in line for line in out)
    assert any("aperte ctrl+alt+j para começar a gravar" in line for line in out)


def test_setup_starts_in_english_even_with_a_saved_language(tmp_path, monkeypatch):
    from justsayit.config import DEFAULTS, save_config

    path = tmp_path / "config.json"
    save_config(dict(DEFAULTS, ui_language="pt_BR", language="pt", model="small"), path)
    monkeypatch.setattr(setup, "detect_system_language", lambda: "pt_BR")
    answers = iter(["", "", "", ""])  # accept the default (English) every time
    out: list[str] = []
    code = setup.run_setup(path, input_fn=lambda _prompt: next(answers), download=False, out=out.append)
    assert code == 0
    text = "\n".join(out)
    assert "JustSayIt setup" in text
    assert "Interface language:" in text
    assert "  * 1) English" in text
    assert "Hotkey to start recording:" in text
    assert "  * 1) Ctrl+Alt+D" in text
    assert "press ctrl+alt+d to start recording" in text
    assert "Configuração" not in text
    assert "Idioma da interface" not in text
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "en"
    assert cfg["hotkey"] == "ctrl+alt+d"


def test_setup_prompts_in_english_until_portuguese_is_chosen(tmp_path, monkeypatch):
    from justsayit.config import DEFAULTS, save_config

    path = tmp_path / "config.json"
    save_config(dict(DEFAULTS, ui_language="pt_BR", language="pt", model="small"), path)
    monkeypatch.setattr(setup, "detect_system_language", lambda: "pt_BR")
    answers = iter(["2", "", "", ""])  # Portuguese first, then defaults
    out: list[str] = []
    code = setup.run_setup(path, input_fn=lambda _prompt: next(answers), download=False, out=out.append)
    assert code == 0
    text = "\n".join(out)
    assert "JustSayIt setup" in text
    assert "Interface language:" in text
    assert "Idioma que você vai ditar:" in text
    assert "Atalho para começar a gravar:" in text
    assert "Qualidade do modelo:" in text
    assert "Configurações salvas" in text
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "pt_BR"
    assert cfg["hotkey"] == "ctrl+alt+d"


def test_setup_keeps_a_custom_saved_hotkey_as_default(tmp_path):
    from justsayit.config import DEFAULTS, save_config

    path = tmp_path / "config.json"
    save_config(dict(DEFAULTS, hotkey="ctrl+shift+d"), path)
    answers = iter(["", "", "", ""])  # accept the default every time
    out: list[str] = []
    code = setup.run_setup(path, input_fn=lambda _prompt: next(answers), download=False, out=out.append)
    assert code == 0
    text = "\n".join(out)
    assert "  * 7) Ctrl+Shift+D" in text
    assert load_config(path, create=False)["hotkey"] == "ctrl+shift+d"


def test_cli_help_is_localized(monkeypatch, capsys):
    from justsayit import cli

    try:
        with pytest.raises(SystemExit) as excinfo:
            cli.main(["--ui-language", "pt_BR", "--help"])
        assert excinfo.value.code == 0
        help_text = capsys.readouterr().out
        assert "Ditado por voz local" in help_text
        assert "escolhe" in help_text.lower() or "escolha" in help_text.lower()
    finally:
        i18n.set_language("en")


def test_cli_env_ui_language(monkeypatch, capsys):
    from justsayit import cli

    monkeypatch.setenv("JUSTSAYIT_UI_LANGUAGE", "de")
    try:
        with pytest.raises(SystemExit):
            cli.main(["--help"])
        assert "Lokales Voice-Diktat" in capsys.readouterr().out
    finally:
        i18n.set_language("en")


def test_doctor_reports_english_only_mismatch(tmp_path, monkeypatch, capsys):
    from justsayit import cli
    from justsayit.config import DEFAULTS, save_config

    path = tmp_path / "config.json"
    cfg = dict(DEFAULTS, ui_language="en", model="small.en", language="pt")
    save_config(cfg, path)
    monkeypatch.setenv("JUSTSAYIT_CONFIG", str(path))
    try:
        code = cli.main(["--ui-language", "en", "doctor"])
        output = capsys.readouterr().out
        assert code == 1
        assert "Model: small.en (language: pt)" in output
        assert "only understands English" in output
    finally:
        i18n.set_language("en")


def test_setup_auto_ui_language_resolves(monkeypatch, tmp_path):
    path = tmp_path / "config.json"
    monkeypatch.setattr(i18n, "detect_system_language", lambda: "pt_BR")
    out: list[str] = []
    code = setup.run_setup(
        path,
        ui_language="auto",
        language="pt",
        quality="fast",
        hotkey="Ctrl+Alt+Space",
        download=False,
        out=out.append,
    )
    assert code == 0
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "pt_BR"
    assert cfg["model"] == "tiny"
    assert cfg["hotkey"] == "ctrl+alt+space"


def test_setup_rejects_unknown_language(tmp_path):
    path = tmp_path / "config.json"
    out: list[str] = []
    code = setup.run_setup(path, language="xx", assume_yes=True, download=False, out=out.append)
    assert code == 2
    assert any("Unknown language code" in line for line in out)


def test_setup_interactive_defaults_on_empty_input(tmp_path, monkeypatch):
    path = tmp_path / "config.json"
    monkeypatch.setattr(setup, "detect_system_language", lambda: "en")
    out: list[str] = []
    code = setup.run_setup(path, input_fn=lambda _prompt: "", download=False, out=out.append)
    assert code == 0
    cfg = load_config(path, create=False)
    assert cfg["ui_language"] == "en"
    assert cfg["language"] == "en"
    assert cfg["model"] == "small.en"
    assert cfg["hotkey"] == "ctrl+alt+d"
