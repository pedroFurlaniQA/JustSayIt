<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-dark.svg">
    <img alt="JustSayIt: local voice dictation. Speak, pause, paste." src="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-light.svg" width="760">
  </picture>
</p>

<!-- languages:start -->
<p align="center">
  <b>English</b> |
  <a href="README.pt-BR.md">Português</a> |
  <a href="README.es.md">Español</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a>
</p>
<!-- languages:end -->

<p align="center">
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/pedroFurlaniQA/JustSayIt?style=flat&logo=github&label=stars"></a>
  <a href="https://pypi.org/project/justsayit/"><img alt="PyPI" src="https://img.shields.io/pypi/v/justsayit?logo=pypi&logoColor=white&label=pypi"></a>
  <a href="https://pepy.tech/projects/justsayit"><img alt="Downloads" src="https://img.shields.io/pepy/dt/justsayit?label=downloads"></a>
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml"><img alt="Test suite" src="https://img.shields.io/github/actions/workflow/status/pedroFurlaniQA/JustSayIt/ci.yml?branch=main&logo=githubactions&logoColor=white&label=test%20suite"></a>
  <a href="https://pypi.org/project/justsayit/"><img alt="Python versions" src="https://img.shields.io/pypi/pyversions/justsayit?logo=python&logoColor=white"></a>
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/releases"><img alt="Platform: Windows" src="https://img.shields.io/badge/platform-Windows-0078D6?logo=windows&logoColor=white"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/github/license/pedroFurlaniQA/JustSayIt?label=license"></a>
  <a href="https://github.com/astral-sh/ruff"><img alt="Ruff" src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json"></a>
</p>

<p align="center">
  <a href="#whats-new">What's new</a> ·
  <a href="#what-it-does">What it does</a> ·
  <a href="#who-it-is-for">Who it is for</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#setup-and-languages">Languages</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#configuration">Configuration</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#troubleshooting">Troubleshooting</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

---

> **just say it** /dʒʌst seɪ ɪt/ *(phrase)*: skip the keyboard — press a hotkey, say what you mean, pause, and your words are in the prompt.

**Want to stop typing — in chat, email, notes, documents, your terminal or any browser field — without your voice ever leaving your PC?**

`JustSayIt` is a local voice-dictation tool for Windows. It records while you speak, stops by itself when you pause, transcribes with Whisper on your own computer and pastes the text into the focused field — ready to review and send. It answers three questions:

| Question | Answer |
|---|---|
| **What it does** | Listens through your microphone, detects the end of your speech (VAD), transcribes locally with Whisper and pastes the text with `Ctrl+V` (or sends it through a CLI command). The audio never leaves your machine. |
| **What it is for** | Dictating messages, emails, notes, documents, prompts and commit messages into any app with a text field — speak instead of typing. |
| **How to use it** | Install with `install.ps1`, the `.exe` from Releases or `pipx install justsayit`; run `justsayit setup` once; then press `Ctrl+Alt+D`, speak and pause. Optional: `justsayit widget` adds a floating button that records and opens a glass review box to edit the text before copying or pasting. |

## What's new

- **0.5.0** — the floating widget now runs on **Qt (PySide6)** with a real **liquid glass** surface: it captures the desktop behind it, blurs and refracts it, and its waveform and glow follow the real microphone levels and the cursor. Tune the look in the new `glass` section of `config.json`; the review box also got a visual polish.
- **0.4.5** — the widget now opens a **liquid-glass review box** with the transcript so you can edit it before **Copy** or **Paste**. With the widget off, dictation keeps auto-pasting as before. The project is now fully generic: speak instead of typing, in any app.
- **0.4.4** — type the command in lowercase: `justsayit setup`, `justsayit run`, `justsayit widget`. The capitalized `JustSayIt` still works.
- **0.4.3** — `justsayit setup` now asks for the **recording hotkey** with a list of options (`Ctrl+Alt+D` default, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) and shows it when setup finishes. You can also pass `--hotkey "ctrl+alt+space"`.
- **0.4.2** — setup always starts in English until you choose the interface language.

See [CHANGELOG.md](CHANGELOG.md) for every release.

## What it does

Press a hotkey (or click the floating widget), speak, and the text lands where you were typing. A **voice-activity detector (VAD)** stops the recording when you pause and **Whisper** transcribes locally (audio never leaves your machine). With the widget off the text is pasted into the focused field with `Ctrl+V` — ready to review and send; with the widget on it opens a glass review box so you can edit it first.

`Ctrl+Alt+D` → speak → pause → text in the focused field — or click the floating 🎙 widget, which records and then shows the transcript in an editable liquid-glass box.

- 🔒 **Fully local** — the audio never leaves your computer. Only the model is downloaded once.
- ⚡ **No stop button** — VAD ends the recording on silence.
- 🎙 **Floating widget with editable preview** — click to record; when done, a liquid-glass box lets you fix the text, then **Copy** it or **Paste** it into the window that was active before the click.
- 🌍 **Translated interface** — English by default, with Português (Brasil), Español, Français and Deutsch; setup picks the right Whisper model for your language.
- 🧠 **Vocabulary hint** — `initial_prompt` helps Whisper with names and terms you use often (the default is a neutral everyday sentence).
- ⌨️ **Optional CLI mode** — send the transcript to any command with `run_command` and `run_cwd`.

## Who it is for

- **Anyone who would rather speak than type** — chat, email, notes, documents, search boxes and forms: JustSayIt works at the OS level, so it works in any app with a text field (browser, chat, office suite, editor, terminal).
- **Developers who live in the terminal** — dictate commit messages, PR descriptions, issue reports and prompts without switching to the mouse.
- **Support, sales and office teams** — reply to customers and write reports by talking, with a review step before sending.
- **People with wrist strain or RSI** — fewer keystrokes and less typing.
- **Privacy-minded users** — no account, no API key, no cloud: the model runs on your PC and the audio is never uploaded.

## Quick start

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # installs, runs justsayit setup, adds the PATH command and autostart
```

1. Answer the four setup questions: **interface language**, **dictation language**, **hotkey** and **model quality**.
2. Open any app with a text field (chat, email, notes, document, editor, terminal) and click where the text should go.
3. With the widget off: press `Ctrl+Alt+D`, speak, pause for ~1 second — review the text and press Enter. With the widget on: press the hotkey or click the mic, then edit the text in the review box and choose **Copy** or **Paste**.

> Prefer a single file? Download `JustSayIt-windows-x64.zip` from [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extract it and run `.\JustSayIt.exe setup`, then `.\JustSayIt.exe run`. Prefer pip? `pipx install justsayit`.

## Requirements

- Windows 10/11
- Python 3.10+ (the installer can install it via `winget` if needed)
- ~75 MB to ~1.5 GB free space depending on the Whisper model you pick

> Linux and macOS: the core (VAD and Whisper) is portable, but the global hotkey, beeps and installer target Windows. Contributions are welcome.

## Installation

### Option 1 — installer (recommended)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

The script creates an isolated environment in `%LOCALAPPDATA%\justsayit`, installs the package, runs **`justsayit setup`** (interface language, dictation language, hotkey and Whisper model), adds the `justsayit` command to your PATH and enables autostart with Windows (default hotkey: `Ctrl+Alt+D`).

Run it straight from GitHub if you prefer:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Installer options: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Option 2 — executable

Download `JustSayIt-windows-x64.zip` from [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extract it and run:

```powershell
.\JustSayIt.exe setup    # choose language, hotkey and download the right model
.\JustSayIt.exe run
```

### Option 3 — pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## Setup and languages

`justsayit setup` is a short CLI wizard (also run by `install.ps1`):

1. **Interface language** — English, Português (Brasil), Español, Français or Deutsch.
2. **Dictation language** — the language you will actually speak.
3. **Hotkey to start recording** — pick from the list (`Ctrl+Alt+D` by default) so it does not clash with your editor, terminal or browser shortcuts.
4. **Model quality** — fast (`tiny`), balanced (`small`) or accurate (`medium`).

The dictation language decides which Whisper model is downloaded, because Whisper has faster and more accurate **English-only** models (`.en`) alongside the multilingual ones:

| Dictation language | Fast | Balanced | Accurate |
| --- | --- | --- | --- |
| English (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Any other / auto | `tiny` | `small` | `medium` |

Whisper can transcribe any of the supported dictation languages (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) with the multilingual models. The chosen settings are saved to `config.json` (`ui_language`, `language`, `model`, `hotkey`) and the model is downloaded once.

Run it again whenever you change languages, or pass flags for scripts:

```powershell
justsayit setup                                   # interactive
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # accept current defaults
justsayit setup --language pt --no-download       # save settings only
```

To translate a single run without touching the config, use `justsayit --ui-language pt_BR doctor` or set `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Usage

```powershell
justsayit run          # background daemon waiting for the hotkey (Ctrl+Alt+D)
justsayit widget       # open the floating widget (click to record and paste)
justsayit once         # record one utterance, transcribe, paste, then exit
justsayit setup        # choose interface/dictation language, hotkey and Whisper model
justsayit devices      # list microphones (to set "device" in the config)
justsayit doctor       # check dependencies, microphone, model, widget and hotkey
justsayit config --open
```

During recording:

| Action | What happens |
| --- | --- |
| Speak and pause for ~1 s | Stops and transcribes automatically |
| Press the hotkey again (or click the widget) | Stops recording right away |
| Stay silent for 6 s | Cancels without pasting anything |
| High / low / two low beeps | Started / transcribing / nothing detected |

### Floating widget (optional)

The widget is an always-visible liquid-glass card rendered with Qt (PySide6): it captures the desktop behind it, blurs and refracts it, and reacts to the cursor and live microphone levels:

| State | Look | Title |
| --- | --- | --- |
| Ready | blue glass pill, glossy mic button | `Ready` + hotkey hint |
| Recording | red-tinted glass, pink halo and waveform bars | `Listening…` |
| Transcribing | amber-tinted glass, amber bars | `Transcribing…` |
| Nothing detected | slate grey flash | `Nothing detected` |
| Review | expanded glass box with editable text and buttons | `Review & copy` |

The desktop behind the card is captured only in the widget area (throttled) and blurred in place; on non-Windows systems or when capture is unavailable, a procedural glass gradient is used. On Windows 10 2004+ the widget excludes itself from the capture so the glass never grabs its own image. The interface language you chose is used for every label.

- **Click the mic** to start recording; click again (or pause) to stop.
- When the transcript is ready, the widget expands into the **review box**: edit the text freely, then:
  - **Copy** — puts the edited text on the clipboard and shows `Copied!` (the box stays open).
  - **Paste** — copies the edited text, closes the box, restores focus to the window that was active before the click and sends `Ctrl+V`.
  - **Record again** — discards the draft and starts a new recording.
  - **×** or `Esc` — closes the box without copying.
- **Drag** the glass pill or the review-box header to move it; the position is saved in `%LOCALAPPDATA%\justsayit\widget.json`.
- **Right-click** for record/stop, open `config.json`, quit.

Because clicking the widget steals focus from the app you were using, JustSayIt tracks the last foreground window that is not its own, calls `SetForegroundWindow` to give focus back, and only then sends `Ctrl+V`.

With the widget **off** (the default) nothing changes: the hotkey records, stops on silence and pastes immediately.

Open it together with `justsayit run` (including autostart):

```powershell
justsayit config --set widget=true
# or, for a single run:
justsayit run --widget
```

> The widget uses Qt (PySide6), installed as a regular dependency of `justsayit`. If Qt cannot start (`justsayit doctor` warns you), use the global hotkey only.

### In any app

1. `justsayit run` (or Windows autostart) and, if you like, `justsayit widget`.
2. Open any app with a text field — chat, email, notes, document, editor, browser, terminal — and click where the text should go.
3. With the widget off: press `Ctrl+Alt+D`, speak, wait for the text.
4. With the widget on: press `Ctrl+Alt+D` or click the mic, then edit the text in the review box and choose **Copy** or **Paste**.
5. Review and send.

Most apps accept `Ctrl+V` for pasting. If an app or terminal does not, set `"paste_mode": "shift+insert"` or `"type"`. If the target app runs as administrator on Windows, JustSayIt must run as administrator too.

### Send directly through the CLI

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Each dictation appends the text as the last argument to that command in that folder — use it for your own notes script, a todo app or any CLI you like.

## Configuration

File: `%APPDATA%\justsayit\config.json` (created on first run).

| Key | Default | Description |
| --- | --- | --- |
| `ui_language` | `en` | Interface language: `en`, `pt_BR`, `es`, `fr`, `de` or `auto` (system) |
| `hotkey` | `ctrl+alt+d` | Global hotkey (syntax of the `keyboard` library) |
| `suppress_hotkey` | `true` | Do not let the hotkey reach the focused app |
| `widget` | `false` | Open the floating widget together with `justsayit run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` for English-only) |
| `language` | `en` | Dictation language (`auto` detects; see `justsayit setup`) |
| `device` | `null` | Microphone (number or name) |
| `vad` | `webrtc` | `webrtc` or `energy` (fallback) |
| `vad_aggressiveness` | `2` | 0–3; raise it in noisy places |
| `silence_ms` | `1000` | Silence that ends the utterance |
| `start_timeout_s` | `6` | How long to wait for you to start speaking |
| `max_record_s` | `120` | Maximum length of one recording |
| `initial_prompt` | neutral everyday sentence | Vocabulary that helps Whisper with names and terms you use often |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` or `type` |
| `beep` | `true` | Feedback beeps |
| `run_command` / `run_cwd` | `null` | Send through a CLI command (text appended as the last argument) |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Set values from the command line:

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## How it works

```
┌──────────┐   ┌────────────────┐   ┌──────────────────┐   ┌────────────────┐
│ hotkey / │ → │ 16 kHz capture │ → │ VAD (WebRTC)     │ → │ faster-whisper │
│ widget   │   │ sounddevice    │   │ speech / silence │   │ int8 on CPU    │
└──────────┘   └────────────────┘   └──────────────────┘   └────────┬───────┘
                                                                    │
                                                                    ↓
                                                     ┌────────────────────────────┐
                                                     │ paste (pyperclip + Ctrl+V) │
                                                     │ or any CLI command         │
                                                     └────────────────────────────┘
```

| Module | Responsibility |
| --- | --- |
| `src/justsayit/audio.py` | Capture, WebRTC VAD (with energy fallback), silence trimming |
| `src/justsayit/asr.py` | Model loading and transcription |
| `src/justsayit/app.py` | Dictation state (idle/listening/transcribing) and preview hook |
| `src/justsayit/setup.py` | Language → Whisper model rules and the `setup` wizard |
| `src/justsayit/i18n.py` + `locales/` | Translatable interface messages (English fallback) |
| `src/justsayit/output.py` | Paste, type, beeps and CLI delivery |
| `src/justsayit/focus.py` | Remember the last external window and restore focus before `Ctrl+V` |
| `src/justsayit/widget.py` + `qt_widget.py` | Floating widget entry point and Qt UI: click/drag/menu, review box with editable text, Copy/Paste |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | Liquid-glass renderer: live desktop backdrop, blur/refraction, material settings |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Development

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # builds the .exe
```

`tests/test_readme.py` keeps the documentation in sync: every translation links every other one, keeps the same headings, the same header (logo and badges) and the same commands as the English README.

## Translations

- **Interface**: add `src/justsayit/locales/<code>.py` with the same keys as `en.py`, register it in `locales/__init__.py` and `i18n.py`. `pytest` checks that every catalog has the same keys and placeholders as English.
- **READMEs**: the English `README.md` is the source; translations live in `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md` and `README.ko.md`. Copy `README.md`, translate it, add the language to the bar in every README and run `pytest` (`tests/test_readme.py` checks that structure, links and commands stay in sync).
- **Installer (`install.ps1`)**: English only, like the Windows installers of most open-source projects.

## Troubleshooting

| Symptom | Likely cause / fix |
| --- | --- |
| Does not paste into the focused app | Cursor outside the text field, or an app/terminal without `Ctrl+V`: use `shift+insert`/`type`. If the target app runs as administrator, JustSayIt must too. |
| Widget pastes in the wrong place | The focus goes back to the last active window before the click; if it was closed/minimized, the text lands in the current window. With the widget on, check the text in the review box before clicking Paste. |
| Transcript has a typo | With the widget on, edit it in the review box before Copy/Paste. Otherwise use a bigger model or add terms to `initial_prompt`. |
| Widget does not open | Qt (PySide6) could not start (`justsayit doctor` warns); reinstall the app or run `pip install PySide6`, or use the global hotkey. |
| Hears nothing | Run `justsayit devices` and set `device`; try `vad_aggressiveness: 1`. |
| Cuts speech in the middle | Increase `silence_ms` (e.g. 1500). |
| Wrong words | Use `model: medium` and add terms to `initial_prompt`. |
| Non-English dictation gives odd results | You may have an English-only model: run `justsayit setup` (or `justsayit doctor` to see a warning). |
| Hotkey does not work | Another app uses `Ctrl+Alt+D`; switch to `ctrl+shift+d` or `f9` with `justsayit config --set hotkey=ctrl+shift+d`. |
| First run is slow | That is the one-time Whisper model download. |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Clickable floating widget with colour states and focus restore before `Ctrl+V`
- [x] Liquid-glass review box in the widget: edit the transcript, then Copy or Paste (widget off keeps auto-paste)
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
