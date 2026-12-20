# 🎙️ VozCode

**Local voice dictation for Windows, built for [OpenCode](https://opencode.ai).**

Press a hotkey, speak, and the text lands in the prompt. A **voice-activity detector (VAD)** stops the recording when you pause, **Whisper** transcribes locally (audio never leaves your machine), and the text is pasted into the focused field — ready to review and send.

```
Ctrl+Alt+Space  →  "refactor the login function and run the tests"  →  text in the OpenCode prompt
```

[![CI](https://github.com/pedroFurlaniQA/vozcode/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroFurlaniQA/vozcode/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## Why

OpenCode has no voice input: audio attachments never reach the model and there is no microphone button. VozCode solves it at the OS level, so it works in OpenCode, terminals, editors and browsers.

- 🔒 **Fully local** — the audio never leaves your computer.
- ⚡ **No stop button** — VAD ends the recording on silence.
- 🧠 **Project vocabulary** — `initial_prompt` teaches names like `OpenCode`, `commit`, `deploy`.
- ⌨️ **Optional OpenCode CLI mode** — send the transcript with `opencode run "<text>"`.

## Requirements

- Windows 10/11, Python 3.10+ (the installer can install it via `winget`)
- ~1 GB free space for the `small` model

## Install

```powershell
git clone https://github.com/pedroFurlaniQA/vozcode.git
cd vozcode
powershell -ExecutionPolicy Bypass -File install.ps1
```

Or grab `vozcode-windows-x64.zip` from [Releases](https://github.com/pedroFurlaniQA/vozcode/releases), or `pipx install vozcode`.

## Usage

```powershell
vozcode run          # background daemon waiting for the hotkey
vozcode once         # record one utterance, transcribe, paste
vozcode devices      # list microphones
vozcode doctor       # check dependencies, mic and hotkey
vozcode config --open
```

Default hotkey: `Ctrl+Alt+Space`. It stops automatically after ~1 s of silence; press the hotkey again to stop immediately.

### With OpenCode

1. Run `vozcode run`.
2. Open OpenCode and click the prompt.
3. Press the hotkey, speak, wait for the text.
4. Review and press Enter.

OpenCode binds `prompt.paste` to `Ctrl+V`, so the transcript arrives as a normal paste. If your terminal does not accept it, set `"paste_mode": "shift+insert"` or `"type"`.

### CLI mode

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Each dictation runs `opencode run "<text>"` in `run_cwd`.

## Configuration

`%APPDATA%\vozcode\config.json` (created on first run). See the table in the [Portuguese README](README.md#configuração) for every key: `hotkey`, `model`, `language`, `device`, `vad_aggressiveness`, `silence_ms`, `start_timeout_s`, `initial_prompt`, `paste_mode`, `beep`, `run_command`, `compute_type`.

```powershell
vozcode config --set model=medium --set hotkey="ctrl+alt+d"
```

## How it works

`sounddevice` captures 16 kHz audio → WebRTC VAD detects speech/silence → `faster-whisper` (int8 on CPU) transcribes → `pyperclip` + `Ctrl+V` pastes, or `opencode run` receives the text.

## Development

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
powershell -ExecutionPolicy Bypass -File build.ps1   # builds the .exe
```

## License

[MIT](LICENSE) © Pedro Furlani
