# 🎙️ JustSayIt

**Local voice dictation for Windows, built for [OpenCode](https://opencode.ai).**

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

Press a hotkey (or click the floating widget), speak, and the text lands in the prompt. A **voice-activity detector (VAD)** stops the recording when you pause, **Whisper** transcribes locally (audio never leaves your machine), and the text is pasted into the focused field — ready to review and send.

```
Ctrl+Alt+D  →  "refactor the login function and run the tests"  →  text in the OpenCode prompt
(or click the floating 🎙 widget → records → pastes with Ctrl+V into the window that was active)
```

[![CI](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pedroFurlaniQA/JustSayIt)](https://github.com/pedroFurlaniQA/JustSayIt/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D6.svg)](#requirements)

---

## Why

OpenCode has no voice input: audio attachments never reach the model and there is no microphone button. JustSayIt solves it at the OS level, so it works in OpenCode, terminals, editors and browsers.

- 🔒 **Fully local** — the audio never leaves your computer. Only the model is downloaded once.
- ⚡ **No stop button** — VAD ends the recording on silence.
- 🎙 **Optional floating widget** — click to record; when done it restores focus to the previous window and pastes with `Ctrl+V`.
- 🌍 **Translated interface** — English by default, with Português (Brasil), Español, Français and Deutsch; setup picks the right Whisper model for your language.
- 🧠 **Project vocabulary** — `initial_prompt` teaches names like `OpenCode`, `commit`, `deploy`.
- ⌨️ **Optional OpenCode CLI mode** — send the transcript with `opencode run "<text>"`.

## Requirements

- Windows 10/11
- Python 3.10+ (the installer can install it via `winget` if needed)
- ~75 MB to ~1.5 GB free space depending on the Whisper model you pick

> Linux and macOS: the core (VAD and Whisper) is portable, but the global hotkey, beeps and installer target Windows. Contributions are welcome.

## Install

### Option 1 — installer (recommended)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

The script creates an isolated environment in `%LOCALAPPDATA%\justsayit`, installs the package, runs **`JustSayIt setup`** (language, dictation language and Whisper model), adds the `JustSayIt` command to your PATH and enables autostart with Windows (default hotkey: `Ctrl+Alt+D`).

Run it straight from GitHub if you prefer:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Installer options: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Option 2 — executable

Download `JustSayIt-windows-x64.zip` from [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extract it and run:

```powershell
.\JustSayIt.exe setup    # choose language and download the right model
.\JustSayIt.exe run
```

### Option 3 — pipx / pip

```powershell
pipx install justsayit
JustSayIt setup
JustSayIt run
```

## Setup and languages

`JustSayIt setup` is a short CLI wizard (also run by `install.ps1`):

1. **Interface language** — English, Português (Brasil), Español, Français or Deutsch.
2. **Dictation language** — the language you will actually speak.
3. **Model quality** — fast (`tiny`), balanced (`small`) or accurate (`medium`).

The dictation language decides which Whisper model is downloaded, because Whisper has faster and more accurate **English-only** models (`.en`) alongside the multilingual ones:

| Dictation language | Fast | Balanced | Accurate |
| --- | --- | --- | --- |
| English (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Any other / auto | `tiny` | `small` | `medium` |

Whisper can transcribe any of the supported dictation languages (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) with the multilingual models. The chosen settings are saved to `config.json` (`ui_language`, `language`, `model`) and the model is downloaded once.

Run it again whenever you change languages, or pass flags for scripts:

```powershell
JustSayIt setup                                   # interactive
JustSayIt setup --ui-language pt_BR --language pt --quality accurate
JustSayIt setup --language en --quality fast      # tiny.en
JustSayIt setup --yes                             # accept current defaults
JustSayIt setup --language pt --no-download       # save settings only
```

To translate a single run without touching the config, use `JustSayIt --ui-language pt_BR doctor` or set `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Usage

```powershell
JustSayIt run          # background daemon waiting for the hotkey (Ctrl+Alt+D)
JustSayIt widget       # open the floating widget (click to record and paste)
JustSayIt once         # record one utterance, transcribe, paste, then exit
JustSayIt setup        # choose interface/dictation language and Whisper model
JustSayIt devices      # list microphones (to set "device" in the config)
JustSayIt doctor       # check dependencies, microphone, model, widget and hotkey
JustSayIt config --open
```

During recording:

| Action | What happens |
| --- | --- |
| Speak and pause for ~1 s | Stops and transcribes automatically |
| Press the hotkey again (or click the widget) | Stops recording right away |
| Stay silent for 6 s | Cancels without pasting anything |
| High / low / two low beeps | Started / transcribing / nothing detected |

### Floating widget (optional)

The widget is a small always-visible button drawn with Tkinter (no external images or new dependencies):

| State | Colour | Caption |
| --- | --- | --- |
| Ready | blue | — |
| Recording | red | `recording...` |
| Transcribing | amber | `transcribing...` |
| Nothing detected | grey | `nothing detected` |

Captions and the menu follow the interface language you chose.

- **Click** to start recording; click again (or pause) to stop. The transcript is pasted with `Ctrl+V` into the window that was active before the click.
- **Drag** to move it; the position is saved in `%LOCALAPPDATA%\justsayit\widget.json`.
- **Right-click** for record/stop, open `config.json`, quit.

Because clicking the widget steals focus from the terminal, JustSayIt tracks the last foreground window that is not its own, calls `SetForegroundWindow` to give focus back, and only then sends `Ctrl+V`.

Open it together with `JustSayIt run` (including autostart):

```powershell
JustSayIt config --set widget=true
# or, for a single run:
JustSayIt run --widget
```

> The widget uses the Tkinter bundled with the Windows Python. On minimal installs without Tk, use the global hotkey only (`JustSayIt doctor` warns you).

### With OpenCode

1. `JustSayIt run` (or Windows autostart) and, if you like, `JustSayIt widget`.
2. Open OpenCode and click the prompt.
3. Press `Ctrl+Alt+D` (or click the widget), speak, wait for the text.
4. Review and press Enter.

OpenCode binds `prompt.paste` to `Ctrl+V`, so the transcript arrives as a normal paste. If your terminal does not accept it, set `"paste_mode": "shift+insert"` or `"type"`.

### Send directly through the CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Each dictation becomes `opencode run "<text>"` in that folder.

## Configuration

File: `%APPDATA%\justsayit\config.json` (created on first run).

| Key | Default | Description |
| --- | --- | --- |
| `ui_language` | `en` | Interface language: `en`, `pt_BR`, `es`, `fr`, `de` or `auto` (system) |
| `hotkey` | `ctrl+alt+d` | Global hotkey (syntax of the `keyboard` library) |
| `suppress_hotkey` | `true` | Do not let the hotkey reach the focused app |
| `widget` | `false` | Open the floating widget together with `JustSayIt run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` for English-only) |
| `language` | `en` | Dictation language (`auto` detects; see `JustSayIt setup`) |
| `device` | `null` | Microphone (number or name) |
| `vad` | `webrtc` | `webrtc` or `energy` (fallback) |
| `vad_aggressiveness` | `2` | 0–3; raise it in noisy places |
| `silence_ms` | `1000` | Silence that ends the utterance |
| `start_timeout_s` | `6` | How long to wait for you to start speaking |
| `max_record_s` | `120` | Maximum length of one recording |
| `initial_prompt` | tech terms | Vocabulary that helps Whisper |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` or `type` |
| `beep` | `true` | Feedback beeps |
| `run_command` / `run_cwd` | `null` | Send through the CLI instead of pasting |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Set values from the command line:

```powershell
JustSayIt config --set model=medium --set hotkey="ctrl+shift+d"
```

## How it works

```
┌──────────┐   ┌───────────────┐   ┌──────────────┐   ┌──────────────────┐
│ hotkey   │ → │ 16 kHz capture│ → │ VAD (WebRTC) │ → │ faster-whisper   │
│ / widget │   │ sounddevice   │   │ speech/silence│  │ int8 on CPU      │
└──────────┘   └───────────────┘   └──────────────┘   └────────┬─────────┘
                                                               ↓
                                          ┌───────────────────────────────┐
                                          │ paste (pyperclip + Ctrl+V) or │
                                          │ `opencode run "<text>"`       │
                                          └───────────────────────────────┘
```

| Module | Responsibility |
| --- | --- |
| `src/justsayit/audio.py` | Capture, WebRTC VAD (with energy fallback), silence trimming |
| `src/justsayit/asr.py` | Model loading and transcription |
| `src/justsayit/app.py` | Dictation state (idle/listening/transcribing) and toggle |
| `src/justsayit/setup.py` | Language → Whisper model rules and the `setup` wizard |
| `src/justsayit/i18n.py` + `locales/` | Translatable interface messages (English fallback) |
| `src/justsayit/output.py` | Paste, type, beeps and CLI delivery |
| `src/justsayit/focus.py` | Remember the last external window and restore focus before `Ctrl+V` |
| `src/justsayit/widget.py` | Tkinter floating widget (click, drag, menu, colour states) |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Development

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # builds the .exe
```

## Translations

- **Interface**: add `src/justsayit/locales/<code>.py` with the same keys as `en.py`, register it in `locales/__init__.py` and `i18n.py`. `pytest` checks that every catalog has the same keys and placeholders as English.
- **Documentation**: copy `README.md` to `README.<code>.md`, translate it and add the language to the switcher at the top of every README.
- **Installer (`install.ps1`)**: English only, like the Windows installers of most open-source projects.

## Troubleshooting

| Symptom | Likely cause / fix |
| --- | --- |
| Does not paste into OpenCode | Cursor outside the prompt, or a terminal without `Ctrl+V`: use `shift+insert`/`type`. If OpenCode runs as administrator, JustSayIt must too. |
| Widget pastes in the wrong place | The focus goes back to the last active window before the click; if it was closed/minimized, the text lands in the current window. |
| Widget does not open | Tkinter is missing from Python (`JustSayIt doctor` warns); use the global hotkey or reinstall Python with Tcl/Tk. |
| Hears nothing | Run `JustSayIt devices` and set `device`; try `vad_aggressiveness: 1`. |
| Cuts speech in the middle | Increase `silence_ms` (e.g. 1500). |
| Wrong words | Use `model: medium` and add terms to `initial_prompt`. |
| Non-English dictation gives odd results | You may have an English-only model: run `JustSayIt setup` (or `JustSayIt doctor` to see a warning). |
| Hotkey does not work | Another app uses `Ctrl+Alt+D`; switch to `ctrl+shift+d` or `f9` with `JustSayIt config --set hotkey=ctrl+shift+d`. |
| First run is slow | That is the one-time Whisper model download. |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Clickable floating widget with colour states and focus restore before `Ctrl+V`
- [x] Interface translations (English, Português, Español, Français, Deutsch) and language-aware Whisper model selection
- [ ] Preferences window (microphone, hotkey, model) without editing JSON
- [ ] Push-to-talk support (hold the hotkey)
- [ ] Tray icon with state (listening / transcribing)
- [ ] Linux/macOS packaging
- [ ] Optional post-processing (punctuation, voice commands)

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Ideas, bugs and PRs are welcome — open an issue.

## License

[MIT](LICENSE) © Pedro Furlani
