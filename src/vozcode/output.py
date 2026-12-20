"""Feedback sonoro e entrega do texto (colar, digitar ou enviar por CLI)."""

from __future__ import annotations

import os
import shlex
import subprocess
import time
from typing import Any

from .logs import log

_TONES = {
    "start": [(880, 70)],
    "stop": [(620, 70)],
    "done": [(660, 60), (880, 60)],
    "error": [(320, 120), (320, 120)],
}


def beep(cfg: dict[str, Any], kind: str = "start") -> None:
    if not cfg.get("beep", True):
        return
    tones = _TONES.get(kind, _TONES["start"])
    if os.name == "nt":
        try:
            import winsound

            for freq, duration in tones:
                winsound.Beep(freq, duration)
            return
        except Exception:
            pass
    try:  # reserva: campainha do terminal
        print("\a", end="", flush=True)
    except (OSError, ValueError):
        pass


def paste_text(cfg: dict[str, Any], text: str) -> None:
    import keyboard
    import pyperclip

    try:
        pyperclip.copy(text)
    except Exception as exc:
        log(f"Area de transferencia indisponivel ({exc}); digitando o texto.")
        keyboard.write(text, delay=0.004)
        return

    time.sleep(float(cfg.get("paste_delay_s", 0.25)))
    mode = str(cfg.get("paste_mode", "ctrl+v")).lower()
    if mode == "type":
        keyboard.write(text, delay=0.004)
    else:
        keyboard.send(mode)


def deliver(cfg: dict[str, Any], text: str, allow_paste: bool = True) -> None:
    """Envia o texto transcrito para o destino configurado."""
    run_command = cfg.get("run_command")
    if run_command:
        args = shlex.split(str(run_command), posix=False) + [text]
        cwd = cfg.get("run_cwd") or os.getcwd()
        log(f"Executando em {cwd}: {args[0]} ({len(text)} caracteres)")
        subprocess.Popen(args, cwd=cwd)
        return

    if not (allow_paste and cfg.get("paste", True)):
        return

    paste_text(cfg, text)
    log("Texto colado no campo em foco.")
