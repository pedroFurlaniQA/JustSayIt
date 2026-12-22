# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.5.0] - 2026-12-22

### Added

- **Liquid-glass widget on Qt (PySide6)**: the floating widget is now rendered by the liquid-glass material engine instead of Tkinter. It captures the real desktop behind the widget, blurs it, adds dark ink tint, light sheen, rim thickness, edge refraction, cursor-following specular highlight and microphone-reactive glow. Non-Windows or capture-less sessions fall back to a procedural glass backdrop.
- New `glass` section in `config.json` (and `config.example.json`) to tune the look: `material_opacity`, `backdrop_blur`, `refraction_strength`, `glass_thickness`, `edge_distortion`, `chromatic_dispersion`, `specular_intensity`, `ambient_shadow`, `cursor_reactive`, `audio_reactive`, `tint_dark`, `tint_light`, `rim_color`, per-state `glow` and timing fields.
- **Live microphone levels in the widget**: `record_audio` reports `(peak, rms)` about every 50 ms through the new `Dictation.on_level` hook, so the waveform bars and the glass glow follow your real voice (a gentle synthetic pulse is used only while no level has arrived yet).
- Widget keeps the full review flow in Qt: editable transcript, **Copy** (with "Copied!" feedback), **Paste** restoring the previous window, **Record again**, `Esc`/`×` to discard, drag on the header, right-click menu (record, open config, quit) and saved position.
- Review box visual polish: larger title, divider under the header, glowing mic badge, roomier transcript panel and better-aligned close button.
- New, i18n'd interface strings for the editor placeholder and the Qt-missing message in all 5 locales.
- All 8 READMEs now highlight 0.5.0 in "What's new" and describe the Qt/liquid-glass widget, the `glass` config section and the Qt requirement instead of the old Tkinter/DWM notes.

### Changed

- `PySide6>=6.6` is now a runtime dependency of `justsayit`.
- Widget state/result callbacks are delivered to the Qt GUI thread through signals, so `Dictation` can keep notifying from its worker thread.
- Glass tint now uses the dark ink colour at `material_opacity` plus a subtle light sheen, keeping text readable at any opacity.

### Fixed

- The widget no longer triggers recording twice per mic click, restores its last position and re-centres the review box over the compact pill.
- `material_engine` no longer imports `QPen` from the wrong module or double-renders the glass surface.
- `tests/test_material_engine.py` is now a proper pytest module (headless via Qt's offscreen platform) covering material config, rendering, engine and widget behaviour.

## [0.4.5] - 2026-12-20

### Added

- **Liquid-glass review box in the floating widget**: after transcribing, the widget expands into a frosted-glass box with the transcript in an editable field so you can fix words before they leave the widget. **Copy** puts the edited text on the clipboard, **Paste** restores focus to the previous window and sends `Ctrl+V`, **Record again** starts a new take and `×`/`Esc` discards it. On Windows 10/11 the card uses DWM acrylic blur; elsewhere it falls back to the painted gradient.
- The compact widget is now a glass pill with a glossy mic button, status title/subtitle and animated waveform bars while recording and a pulsing halo around the mic.
- With the widget off, dictation keeps the exact same flow as before (auto-stop on silence and immediate paste). Only the widget asks for a review step, through the new `Dictation.on_result` hook.

### Changed

- **Generic, everyday positioning**: removed product-specific wording from the READMEs, CLI help, installer, package metadata and default `initial_prompt` (now a neutral everyday sentence). The tool is presented as "speak instead of typing" for chat, email, notes, documents, editors and terminals.
- New interface strings for the review box and widget states in all 5 locales (`en`, `pt_BR`, `es`, `fr`, `de`).

## [0.4.4] - 2026-12-20

### Added

- **Lowercase command**: `justsayit` is now the primary console command (`justsayit setup`, `justsayit run`, `justsayit widget`). The capitalized `JustSayIt` entry point, shim and `JustSayIt.exe` keep working, so existing shortcuts and scripts are unaffected.
- **"What's new" section** at the top of all 8 READMEs, highlighting the latest releases (lowercase command, hotkey picker in setup, English-first setup).
- `install.ps1` now creates the `justsayit.cmd` PATH shim and prints lowercase command examples.

### Changed

- CLI help, usage examples, setup messages, installer output, release notes and READMEs now show the lowercase `justsayit` command.

## [0.4.3] - 2026-12-20

### Added

- `JustSayIt setup` now asks for the **recording hotkey** alongside the interface language, dictation language and model quality, with a list of options that avoid common editor/terminal/browser shortcuts (`Ctrl+Alt+D` default, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`). A previously saved custom hotkey is kept as an option and preselected.
- `JustSayIt setup --hotkey "ctrl+alt+space"` sets the hotkey non-interactively; `install.ps1` only overrides the hotkey when `-Hotkey` is passed.
- The saved-settings summary and the final setup message now show the recording hotkey.

### Fixed

- `install.ps1` no longer overwrites the hotkey chosen during setup with the script default.

## [0.4.2] - 2026-12-20

### Fixed

- `JustSayIt setup` (and therefore `install.ps1`) now always starts in English and defaults to English, regardless of the saved `ui_language` or the OS language. The wizard switches to the chosen interface language only after the user picks it in the first question. Explicit `--ui-language` and `--yes` keep their behaviour.

## [0.4.1] - 2026-12-20

### Added

- **PyPI publishing through Trusted Publishing (OIDC)**: pushing a `v*` tag now builds the sdist and wheel, creates the GitHub release with the Windows executable (`JustSayIt-windows-x64.zip`) and publishes the package to PyPI as `justsayit` (`pipx install justsayit`) without stored tokens.
- The release workflow fails fast if the tag does not match the version in `pyproject.toml`.
- READMEs now follow the `modeloath` documentation pattern: SVG logo with light/dark variants (`docs/assets/logo-*.svg`), language switcher, badges, localised navigation, and an explicit "What it does / Who it is for / How to use it" introduction.
- Three new README translations: 简体中文 (`README.zh-CN.md`), 日本語 (`README.ja.md`) and 한국어 (`README.ko.md`) — eight README languages in total (the interface keeps five locales).
- `tests/test_readme.py` checks that every README links every other one, keeps the same headings, header (logo and badges) and commands as the English source, states that English is authoritative, and that all local links and logos exist.
- `build` is now part of the `dev` extras so the sdist/wheel can be built locally with `python -m build`.

## [0.4.0] - 2026-12-20

### Changed

- **Project renamed from VozCode to JustSayIt.** Python package/import name is `justsayit`; the console command is `JustSayIt`; the Windows executable is `JustSayIt.exe` (release asset `JustSayIt-windows-x64.zip`); the build spec is `justsayit.spec`.
- User folders moved from `%APPDATA%\vozcode` and `%LOCALAPPDATA%\vozcode` to `%APPDATA%\justsayit` and `%LOCALAPPDATA%\justsayit`; the log file is `justsayit.log`; the PATH shim is `JustSayIt.cmd` in `%LOCALAPPDATA%\justsayit\bin`; the autostart shortcut is `JustSayIt.lnk`.
- Environment variables renamed: `VOZCODE_CONFIG` → `JUSTSAYIT_CONFIG` and `VOZCODE_UI_LANGUAGE` → `JUSTSAYIT_UI_LANGUAGE`.
- Widget title, `doctor` header, setup banner, autostart description and all five message catalogs now show the JustSayIt name.
- READMEs, installer, workflows, release notes and repository URLs point to `github.com/pedroFurlaniQA/JustSayIt`.
- Upgrading from VozCode is a clean install: run `install.ps1` again and remove the old `VozCode.lnk` shortcut and `%LOCALAPPDATA%\vozcode` / `%APPDATA%\vozcode` folders after copying `config.json` if you want to keep your settings.

## [0.3.0] - 2026-12-20

### Added

- **English is now the default** for the repository, interface, CLI output, configuration and documentation.
- **Translated interface**: English, Português (Brasil), Español, Français and Deutsch (`i18n.py` + `locales/`), with English as the fallback for any missing key. The READMEs are available in the same five languages.
- New `ui_language` setting (`en`, `pt_BR`, `es`, `fr`, `de` or `auto` to follow the system language), `--ui-language` flag and `VOZCODE_UI_LANGUAGE` environment variable.
- **`vozcode setup`**: CLI wizard that asks for the interface language, the dictation language and the model quality, picks the right Whisper model (English-only `tiny.en`/`small.en`/`medium.en` for English, multilingual `tiny`/`small`/`medium` for every other language) and downloads it once. Non-interactive flags: `--ui-language`, `--language`, `--quality`, `--model`, `--yes`, `--no-download`.
- `install.ps1` runs `vozcode setup` as an installation step and accepts `-UiLanguage`, `-Language`, `-Quality`, `-Model`, `-NoSetup` and `-NoDownload`.
- `vozcode doctor` now reports the selected model and fails when an English-only model is paired with a non-English dictation language; `Transcriber` logs the same warning.
- Tests for the message catalogs (key/placeholder parity with English) and for the setup wizard and model selection.

### Changed

- Default configuration values are now `"ui_language": "en"`, `"language": "en"`, `"model": "small.en"` and an English `initial_prompt`.
- `README.md` is the English main documentation with a language switcher; `README.en.md` was replaced by `README.pt-BR.md`, `README.es.md`, `README.fr.md` and `README.de.md`.
- `install.ps1`, `CONTRIBUTING.md`, the workflows, `build.ps1`, `vozcode.spec` and code comments/docstrings are in English.
- CLI help and messages are printed in the configured interface language; `--config` and `--ui-language` are read before the parser is built so `--help` is translated too. Output is always UTF-8 with replacement characters for unsupported symbols, so translated text survives pipes and legacy code pages.

## [0.2.0] - 2026-12-20

### Added

- Optional floating widget (`vozcode widget`, `vozcode run --widget` or `"widget": true`): click to record, drag to move, right-click for the menu.
- Visual states in the widget (blue = ready, red = recording, amber = transcribing, grey = nothing detected) with a caption.
- Focus restore before `Ctrl+V` (`focus.py`): the text is pasted into the window that was active before the widget click.
- `vozcode doctor` now also checks the Tkinter needed by the widget.
- `-Widget` switch and the new default hotkey in `install.ps1`.

### Changed

- Default global hotkey changed from `Ctrl+Alt+Space` to `Ctrl+Alt+D`.

## [0.1.0] - 2026-12-20

### Added

- Local voice dictation with `faster-whisper` (int8 on CPU).
- WebRTC voice activity detection (VAD) with automatic stop on silence and an energy fallback.
- Configurable global hotkey (`Ctrl+Alt+Space` by default) and cancel with the same hotkey.
- Automatic paste into the focused field (`Ctrl+V`, `Shift+Insert` or typing).
- `run_command` mode to send the transcript through a CLI command (`run_command` + `run_cwd`).
- CLI: `run`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`.
- PowerShell installer (`install.ps1`), Windows autostart and `.exe` via PyInstaller.
- Tests, CI (Windows/Linux) and release workflow with the `vozcode-windows-x64.zip` artifact.
