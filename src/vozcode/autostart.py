"""Inicio automatico no Windows (atalho na pasta Inicializar)."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from .config import is_windows

SHORTCUT_NAME = "VozCode.lnk"


def startup_dir() -> Path:
    appdata = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
    return Path(appdata) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"


def shortcut_path() -> Path:
    return startup_dir() / SHORTCUT_NAME


def launcher() -> tuple[str, str]:
    """Retorna (executavel, argumentos) para iniciar o ditado sem console."""
    if getattr(sys, "frozen", False):  # .exe gerado pelo PyInstaller
        return sys.executable, "run --quiet"
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    exe = str(pythonw if pythonw.exists() else Path(sys.executable))
    return exe, "-m vozcode run --quiet"


def _powershell(script: str) -> tuple[int, str]:
    result = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode, (result.stdout + result.stderr).strip()


def install() -> Path:
    if not is_windows():
        raise RuntimeError("Inicio automatico implementado apenas para Windows.")
    target, arguments = launcher()
    link = shortcut_path()
    link.parent.mkdir(parents=True, exist_ok=True)
    script = (
        "$ws = New-Object -ComObject WScript.Shell; "
        f"$s = $ws.CreateShortcut('{link}'); "
        f"$s.TargetPath = '{target}'; "
        f"$s.Arguments = '{arguments}'; "
        f"$s.WorkingDirectory = '{Path.home()}'; "
        "$s.WindowStyle = 7; "
        "$s.Description = 'VozCode - ditado por voz'; "
        "$s.Save()"
    )
    code, output = _powershell(script)
    if code != 0 or not link.exists():
        raise RuntimeError(f"Falha ao criar atalho: {output or code}")
    return link


def uninstall() -> bool:
    link = shortcut_path()
    if link.exists():
        link.unlink()
        return True
    return False


def status() -> bool:
    return shortcut_path().exists()
