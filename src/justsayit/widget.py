"""Optional floating widget: record, review/edit the transcript, then copy or paste.

The widget is a small always-on-top glass pill (drag to move). On click or hotkey:

    blue (ready) -> red (recording) -> amber (transcribing) -> glass review box

The review box shows the transcript in an editable field so it can be fixed
before it leaves the widget: **Copy** puts it on the clipboard, **Paste** copies,
restores focus to the window that was active before the widget click and sends
Ctrl+V, **Record again** starts a new take and the close button discards it.
With the widget off, :class:`justsayit.app.Dictation` keeps auto-pasting as before.

The widget rendering uses the **liquid-glass material engine** (see
``material_engine``): a frameless, always-on-top surface that captures the real
desktop backdrop behind it, applies blur/refraction/edge thickness and reacts
to cursor and microphone levels.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from . import focus
from .app import Dictation
from .config import state_dir
from .glass_config import Material as GlassMaterial
from .i18n import t
from .logs import log
from .output import paste_text
from .qt_widget import GlassWidget


def _hex_to_rgb(color: str) -> tuple[int, int, int]:
    color = color.lstrip("#")
    return int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)


def _mix(a: str, b: str, f: float) -> str:
    ra, ga, ba = _hex_to_rgb(a)
    rb, gb, bb = _hex_to_rgb(b)
    f = max(0.0, min(1.0, f))
    return f"#{round(ra + (rb - ra) * f):02x}{round(ga + (gb - ga) * f):02x}{round(ba + (bb - ba) * f):02x}"


def _round_points(x1: float, y1: float, x2: float, y2: float, r: float) -> list[float]:
    return [
        x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
        x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
        x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
    ]


def _pretty_hotkey(hotkey: str) -> str:
    return "+".join(part.strip().capitalize() for part in hotkey.split("+") if part.strip())


def _pos_file() -> Path:
    return state_dir() / "widget.json"


def _load_pos() -> tuple[int, int] | None:
    try:
        data = json.loads(_pos_file().read_text(encoding="utf-8"))
        x, y = int(data["x"]), int(data["y"])
        if -5000 < x < 10000 and -5000 < y < 10000:
            return x, y
    except Exception:
        pass
    return None


def _save_pos(x: int, y: int) -> None:
    try:
        path = _pos_file()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"x": int(x), "y": int(y)}), encoding="utf-8")
    except OSError:
        pass


def _material_from_config(cfg: dict[str, Any]) -> GlassMaterial:
    """Build the glass material from the ``glass`` section of config.json."""
    return GlassMaterial.from_dict(cfg.get("glass")).clamp()


def _copy_to_clipboard(text: str) -> None:
    try:
        import pyperclip

        pyperclip.copy(text)
    except Exception:
        try:
            from PySide6.QtWidgets import QApplication

            QApplication.clipboard().setText(text)
        except Exception:
            pass
    log(t("log.copied"))


def run_widget(dictation: Dictation, cfg: dict[str, Any]) -> int:
    """Open the Qt liquid-glass widget and block until the user quits.

    Keeps the public API of the previous Tk implementation: ``Dictation`` calls
    ``on_state`` / ``on_result`` on the widget as before. Backend (hotkey,
    audio, transcription, paste) is untouched.
    """
    try:
        from PySide6.QtWidgets import QApplication
    except Exception as exc:
        log(t("log.qt_missing", error=exc))
        return 2

    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    app.setApplicationName("JustSayIt")
    app.setQuitOnLastWindowClosed(False)

    widget = GlassWidget(material_props=_material_from_config(cfg))
    widget._hotkey = str(cfg.get("hotkey") or "ctrl+alt+d")

    tracker = focus.ForegroundTracker()
    if focus.IS_WINDOWS:
        tracker.start()
    widget.tracker = tracker

    def _trigger() -> None:
        tracker.poll()
        dictation.toggle(restore_hwnd=tracker.last or None)

    def _paste(text: str, hwnd: int | None) -> None:
        paste_text(cfg, text, restore_hwnd=hwnd or tracker.last or None)
        log(t("log.pasted"))

    def _quit() -> None:
        tracker.stop()
        widget._save_position()
        widget.close()
        app.quit()

    widget.trigger = _trigger
    widget.copy_text = _copy_to_clipboard
    widget.paste_text = _paste
    widget.quit_callback = _quit

    dictation.on_state = widget.on_state
    dictation.on_result = widget.on_result
    dictation.on_level = widget.set_audio_levels

    widget.place_initial()
    widget.show()
    widget.raise_()
    log(t("log.widget_opened"))
    try:
        return app.exec()
    except KeyboardInterrupt:
        _quit()
        return 0


class JustSayItWidget:
    """Deprecated compatibility wrapper kept for imports/tests.

    The Tk widget was replaced by :class:`justsayit.qt_widget.GlassWidget`;
    use :func:`run_widget` instead.
    """

    def __init__(self, root: Any, dictation: Dictation, cfg: dict[str, Any]) -> None:
        raise RuntimeError("JustSayItWidget (Tk) was replaced by GlassWidget (Qt); use run_widget().")
