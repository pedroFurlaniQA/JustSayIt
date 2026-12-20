"""Windows autostart (shortcut in the Startup folder)."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from .config import is_windows
from .i18n import t

SHORTCUT_NAME = "JustSayIt.lnk"


def startup_dir() -> Path:
    appdata = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
    return Path(appdata) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"


def shortcut_path() -> Path:
    return startup_dir() / SHORTCUT_NAME


def launcher() -> tuple[str, str]:
    """Return (executable, arguments) to start dictation without a console."""
    if getattr(sys, "frozen", False):  # .exe built by PyInstaller
        return sys.executable, "run --quiet"
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    exe = str(pythonw if pythonw.exists() else Path(sys.executable))
    return exe, "-m justsayit run --quiet"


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
        raise RuntimeError(t("autostart.only_windows"))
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
        "$s.Description = 'JustSayIt - voice dictation'; "
        "$s.Save()"
    )
    code, output = _powershell(script)
    if code != 0 or not link.exists():
        raise RuntimeError(t("autostart.failed", output=output or code))
    return link


def uninstall() -> bool:
    link = shortcut_path()
    if link.exists():
        link.unlink()
        return True
    return False


def status() -> bool:
    return shortcut_path().exists()
