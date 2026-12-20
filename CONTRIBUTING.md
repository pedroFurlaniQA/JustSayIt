# Contributing to JustSayIt

Thanks for your interest! This project is small and open to ideas.

## Before opening an issue

- Run `JustSayIt doctor` and paste the output.
- Include the last lines of `%LOCALAPPDATA%\justsayit\justsayit.log`.
- Mention the version (`JustSayIt --version`), your Windows version and the model in use.

## Development environment

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
```

To test the pipeline without running the microphone, use `JustSayIt file <audio.wav> --stdout`.

## Code standards

- Python 3.10+, type hints on public functions, clean `ruff` (`ruff check src tests`).
- No network access at runtime other than the one-time Whisper model download.
- Audio is never written to disk or sent to servers.
- Behavior changes need a test in `tests/` and an entry in `CHANGELOG.md`.
- Code comments, docstrings, identifiers and logs are in English.
- User-facing strings go through `justsayit.i18n.t("key")` with a matching entry in **every** catalog under `src/justsayit/locales/`. English (`en.py`) is the source and fallback; `pytest` fails if a catalog is missing a key or has different placeholders.

## Translations

Thank you for helping translate JustSayIt! Two kinds of files are involved:

1. **Interface** — copy `src/justsayit/locales/en.py` to `src/justsayit/locales/<code>.py`, translate the values (keep the keys and `{placeholders}` intact), register it in `src/justsayit/locales/__init__.py` (`CATALOGS` and `NATIVE_NAMES`) and add its aliases to `src/justsayit/i18n.py`.
2. **Documentation** — copy `README.md` to `README.<code>.md`, translate it, add the language to the switcher at the top of every README and mention it in `i18n.py` (`detect_system_language`) if the OS language should be auto-detected.

You do not need to translate `install.ps1` or code comments. Machine-assisted translations are welcome as a first draft, but please review them for natural wording.

## Pull requests

1. Open an issue describing the problem or idea.
2. Fork the repo, create a branch (`feat/my-feature`) and keep commits small.
3. Make sure `pytest` and `ruff` pass.
4. Describe in the PR what changed and how to test it.

By contributing you agree that your contribution is licensed under the MIT License.
