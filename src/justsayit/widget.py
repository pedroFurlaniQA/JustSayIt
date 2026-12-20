"""Optional floating widget: record, review/edit the transcript, then copy or paste.

The widget is a small always-on-top glass pill (drag to move). On click or hotkey:

    blue (ready) -> red (recording) -> amber (transcribing) -> glass review box

The review box shows the transcript in an editable field so it can be fixed
before it leaves the widget: **Copy** puts it on the clipboard, **Paste** copies,
restores focus to the window that was active before the widget click and sends
Ctrl+V, **Record again** starts a new take and the close button discards it.
With the widget off, :class:`justsayit.app.Dictation` keeps auto-pasting as before.

On Windows 10/11 the card asks DWM for acrylic blur behind the window so the
gradient reads as frosted glass; elsewhere (or if the API is unavailable) the
painted gradient is used as-is.
"""

from __future__ import annotations

import json
import math
import os
import time
import tkinter as tk
from pathlib import Path
from typing import Any

from . import focus
from .app import ERROR, IDLE, LISTENING, TRANSCRIBING, Dictation
from .config import config_path, state_dir
from .i18n import t
from .logs import log
from .output import paste_text

_KEY = "#010203"  # magic colour for transparent rounded corners on Windows

# Compact glass pill
_W, _H = 372, 108
_M = 5
_BTN_CX, _BTN_CY, _BTN_R = 54, 54, 30
_BAR_X0, _BAR_STEP = 302, 11

# Expanded review box
_EW, _EH = 500, 304
_EDIT_X, _EDIT_Y, _EDIT_W, _EDIT_H = 36, 80, 428, 132
_ACTION_Y = 236
_ACTION_H = 44

_FLASH_S = 1.0

_GLASS = {
    IDLE: (("#24345c", "#0e1526"), "#93b4f0"),
    LISTENING: (("#3b2033", "#160f1c"), "#f2a1ab"),
    TRANSCRIBING: (("#3a2d1a", "#16110c"), "#f0c26b"),
    ERROR: (("#2b3345", "#10141f"), "#94a3b8"),
}
_MIC = {
    IDLE: ("#2563eb", "#93c5fd"),
    LISTENING: ("#dc2626", "#fca5a5"),
    TRANSCRIBING: ("#d97706", "#fcd34d"),
    ERROR: ("#475569", "#cbd5e1"),
}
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


def _draw_glass(
    canvas: tk.Canvas,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    r: int,
    top: str,
    bottom: str,
    outline: str,
    tag: str,
    blobs: tuple[tuple[int, int, int, int, str], ...] = (),
) -> None:
    """Paint a frosted card: vertical gradient, soft colour blobs, rounded corners, luminous edge."""
    height = max(1, y2 - y1)
    y = y1
    while y < y2:
        canvas.create_rectangle(
            x1, y, x2, min(y2, y + 2), fill=_mix(top, bottom, (y - y1) / height), outline="", tags=(tag,)
        )
        y += 2
    for bx1, by1, bx2, by2, colour in blobs:
        bx1, by1 = max(x1, bx1), max(y1, by1)
        bx2, by2 = min(x2, bx2), min(y2, by2)
        if bx2 > bx1 and by2 > by1:
            canvas.create_oval(bx1, by1, bx2, by2, fill=colour, outline="", tags=(tag,))
    d = 2 * r
    for ax1, ay1, ax2, ay2, start in (
        (x1, y1, x1 + d, y1 + d, 90),
        (x2 - d, y1, x2, y1 + d, 0),
        (x2 - d, y2 - d, x2, y2, 270),
        (x1, y2 - d, x1 + d, y2, 180),
    ):
        canvas.create_arc(ax1, ay1, ax2, ay2, start=start, extent=90, style="pieslice", fill=_KEY,
                          outline="", tags=(tag,))
    canvas.create_polygon(_round_points(x1, y1, x2, y2, r), smooth=True, splinesteps=36, fill="",
                          outline=outline, width=1.5, tags=(tag,))
    canvas.create_polygon(_round_points(x1 + 2, y1 + 2, x2 - 2, y2 - 2, max(4, r - 2)), smooth=True,
                          splinesteps=36, fill="", outline="#3a4d7a", width=1, tags=(tag,))
    canvas.create_arc(x1 + 12, y1 + 3, x2 - 12, y1 + 2 * r + 8, start=25, extent=130, style="arc",
                      outline="#e2ecff", width=1.5, tags=(tag,))


def _draw_mic_icon(canvas: tk.Canvas, cx: int, cy: int, scale: float, colour: str, tag: str) -> list[int]:
    s = scale
    width = max(2, round(3 * s))
    return [
        canvas.create_oval(cx - 7 * s, cy - 18 * s, cx + 7 * s, cy - 4 * s, fill=colour, outline="", tags=(tag,)),
        canvas.create_rectangle(cx - 7 * s, cy - 11 * s, cx + 7 * s, cy + 4 * s, fill=colour, outline="", tags=(tag,)),
        canvas.create_oval(cx - 7 * s, cy - 2 * s, cx + 7 * s, cy + 12 * s, fill=colour, outline="", tags=(tag,)),
        canvas.create_arc(cx - 13 * s, cy - 8 * s, cx + 13 * s, cy + 16 * s, start=180, extent=180, style="arc",
                          outline=colour, width=width, tags=(tag,)),
        canvas.create_line(cx, cy + 16 * s, cx, cy + 22 * s, fill=colour, width=width, tags=(tag,)),
        canvas.create_line(cx - 6 * s, cy + 22 * s, cx + 6 * s, cy + 22 * s, fill=colour, width=width, tags=(tag,)),
    ]


def _enable_acrylic(root: tk.Misc) -> bool:
    """Ask Windows 10/11 to blur the desktop behind the window (best effort)."""
    if os.name != "nt":
        return False
    try:
        import ctypes
        from ctypes import wintypes

        class _Accent(ctypes.Structure):
            _fields_ = [
                ("AccentState", ctypes.c_int),
                ("AccentFlags", ctypes.c_int),
                ("GradientColor", ctypes.c_uint),
                ("AnimationId", ctypes.c_int),
            ]

        class _Data(ctypes.Structure):
            _fields_ = [
                ("Attribute", ctypes.c_int),
                ("Data", ctypes.c_void_p),
                ("SizeOfData", ctypes.c_size_t),
            ]

        user32 = ctypes.windll.user32
        user32.GetAncestor.argtypes = [wintypes.HWND, ctypes.c_uint]
        user32.GetAncestor.restype = wintypes.HWND
        user32.SetWindowCompositionAttribute.argtypes = [wintypes.HWND, ctypes.POINTER(_Data)]
        user32.SetWindowCompositionAttribute.restype = wintypes.BOOL
        hwnd = user32.GetAncestor(root.winfo_id(), 2) or root.winfo_id()
        # ACCENT_ENABLE_ACRYLICBLURBEHIND = 4; colour is 0xAABBGGRR (dark blue tint).
        accent = _Accent(4, 2, 0xB82E1C14, 0)
        data = _Data(19, ctypes.cast(ctypes.pointer(accent), ctypes.c_void_p), ctypes.sizeof(accent))
        return bool(user32.SetWindowCompositionAttribute(hwnd, ctypes.byref(data)))
    except Exception:
        return False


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


class JustSayItWidget:
    """Floating glass widget with an editable transcript review box."""

    def __init__(self, root: tk.Tk, dictation: Dictation, cfg: dict[str, Any]) -> None:
        self.root = root
        self.dictation = dictation
        self.cfg = cfg
        self.tracker = focus.ForegroundTracker()
        self._incoming = IDLE  # last state received from Dictation (other thread)
        self._pending_result: tuple[str, int | None] | None = None
        self._state = IDLE
        self._view = "compact"
        self._flash_until = 0.0
        self._press: tuple[int, int, int, int] | None = None
        self._press_on_mic = False
        self._dragging = False
        self._moved = False
        self._hover = False
        self._last_drawn = ""
        self._last_hover = False
        self._result_hwnd: int | None = None
        self._copy_job: str | None = None
        self._ex, self._ey = 0, 0

        self._setup_window()
        self._build_compact()
        self._build_editor()
        self.compact.pack()
        self.canvas = self.compact  # backwards-friendly alias
        self._enable_glass()
        self._draw_compact()
        self._poll_focus()
        self._sync()

    # ------------------------------------------------------------------ window
    def _setup_window(self) -> None:
        root = self.root
        root.title("JustSayIt")
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        try:
            root.attributes("-alpha", 0.97)
        except tk.TclError:
            pass
        try:
            root.wm_attributes("-transparentcolor", _KEY)
        except tk.TclError:
            pass  # other OSes: stays a dark square background

        pos = _load_pos()
        if pos is None:
            pos = (root.winfo_screenwidth() - _W - 48, root.winfo_screenheight() - _H - 140)
        self._x, self._y = pos
        root.geometry(f"{_W}x{_H}+{self._x}+{self._y}")
        root.bind("<Escape>", self._on_escape)

    def _enable_glass(self) -> None:
        try:
            self.root.update_idletasks()
            _enable_acrylic(self.root)
        except Exception:
            pass

    # ------------------------------------------------------------ compact view
    def _build_compact(self) -> None:
        c = tk.Canvas(self.root, width=_W, height=_H, bg=_KEY, highlightthickness=0, bd=0)
        self.compact = c
        x1, y1, x2, y2 = _M, _M, _W - _M, _H - _M
        _draw_glass(
            c, x1, y1, x2, y2, 34, *_GLASS[IDLE][0], _GLASS[IDLE][1], "glass",
            blobs=((-20, 48, 130, 90, "#1b3060"), (240, -10, 420, 50, "#2a2a66")),
        )

        # pulsing halo while recording
        self._halo = c.create_oval(0, 0, 0, 0, fill="", outline="#f87171", width=2, state="hidden", tags=("halo",))

        # mic button: glossy blue bubble
        self._mic_shadow = c.create_oval(_BTN_CX - _BTN_R, _BTN_CY - _BTN_R + 3, _BTN_CX + _BTN_R,
                                         _BTN_CY + _BTN_R + 3, fill="#070b14", outline="", tags=("mic",))
        self._mic_circle = c.create_oval(_BTN_CX - _BTN_R, _BTN_CY - _BTN_R, _BTN_CX + _BTN_R, _BTN_CY + _BTN_R,
                                         fill=_MIC[IDLE][0], outline=_MIC[IDLE][1], width=2, tags=("mic",))
        self._mic_gloss = c.create_arc(_BTN_CX - _BTN_R + 4, _BTN_CY - _BTN_R + 3, _BTN_CX + _BTN_R - 4,
                                       _BTN_CY + 6, start=35, extent=110, style="arc", outline="#dbeafe",
                                       width=2, tags=("mic",))
        self._mic_icon = _draw_mic_icon(c, _BTN_CX, _BTN_CY, 1.0, "#ffffff", "mic")

        self._title = c.create_text(102, 41, anchor="w", text="", fill="#f8fafc",
                                    font=("Segoe UI", 12, "bold"), tags=("text",))
        self._subtitle = c.create_text(102, 65, anchor="w", text="", fill="#a8bbdd",
                                       font=("Segoe UI", 8), width=190, tags=("text",))
        self._bars: list[int] = []
        self._bar_x: list[int] = []
        for i in range(5):
            bx = _BAR_X0 + i * _BAR_STEP
            self._bar_x.append(bx)
            self._bars.append(c.create_line(bx, _BTN_CY, bx, _BTN_CY, fill="#fda4af", width=4,
                                            capstyle="round", state="hidden", tags=("bars",)))

        c.bind("<ButtonPress-1>", self._on_press)
        c.bind("<B1-Motion>", self._on_drag)
        c.bind("<ButtonRelease-1>", self._on_release)
        c.bind("<Button-3>", self._on_menu)
        c.bind("<Motion>", self._on_motion)
        c.bind("<Leave>", self._on_leave)

    def _in_mic(self, x: float, y: float) -> bool:
        return (x - _BTN_CX) ** 2 + (y - _BTN_CY) ** 2 <= (_BTN_R + 5) ** 2

    # ------------------------------------------------------------- editor view
    def _build_editor(self) -> None:
        c = tk.Canvas(self.root, width=_EW, height=_EH, bg=_KEY, highlightthickness=0, bd=0)
        self.expand = c
        _draw_glass(
            c, _M, _M, _EW - _M, _EH - _M, 30, "#2a3c66", "#0d1322", "#9bb8ee", "glass",
            blobs=((-40, 190, 220, 300, "#182b58"), (300, -40, 520, 90, "#2d2a6b")),
        )

        # header: mini mic badge, titles and close button
        c.create_oval(28, 21, 64, 57, fill="#1f2d4f", outline="#7ea6ea", width=1.5, tags=("header", "drag"))
        _draw_mic_icon(c, 46, 39, 0.52, "#dbeafe", "drag")
        c.create_text(76, 31, anchor="w", text=t("widget.review.title"), fill="#f8fafc",
                      font=("Segoe UI", 11, "bold"), tags=("header", "drag"))
        c.create_text(76, 49, anchor="w", text=t("widget.review.subtitle"), fill="#9fb0d0",
                      font=("Segoe UI", 8), tags=("header", "drag"))

        self._close_circle = c.create_oval(452, 21, 480, 49, fill="#223152", outline="#4a6296",
                                           width=1.2, tags=("close",))
        self._close_glyph = c.create_text(466, 35, text="×", fill="#dbe6fb",
                                          font=("Segoe UI", 12, "bold"), tags=("close",))
        c.tag_bind("close", "<Button-1>", lambda _e: self._collapse())
        c.tag_bind("close", "<Enter>", lambda _e: self._close_hover(True))
        c.tag_bind("close", "<Leave>", lambda _e: self._close_hover(False))

        # editable transcript panel
        c.create_polygon(_round_points(24, 68, _EW - 24, 222, 18), smooth=True, splinesteps=36,
                         fill="#0a111f", outline="#3d5384", width=1.3, tags=("panel",))

        # action buttons
        specs = (
            ("record", 24, 174, t("widget.review.record"), False),
            ("copy", 184, 324, t("widget.review.copy"), False),
            ("paste", 334, 476, t("widget.review.paste"), True),
        )
        self._buttons: dict[str, int] = {}
        for name, x1, x2, label, primary in specs:
            key, text_item = self._make_button(c, x1, _ACTION_Y, x2, _ACTION_Y + _ACTION_H,
                                               label, primary, f"btn:{name}")
            self._buttons[key] = text_item

        # drag by the header/title area
        c.tag_bind("drag", "<ButtonPress-1>", self._on_header_press)

        self.text = tk.Text(
            self.root, wrap="word", bg="#0a111f", fg="#f1f5fb", insertbackground="#ffffff",
            selectbackground="#2563eb", selectforeground="#ffffff", relief="flat", bd=0,
            highlightthickness=0, padx=8, pady=6, font=("Segoe UI", 11), undo=True,
        )
        self.text.bind("<Escape>", self._on_escape)
        self.text.bind("<Control-Return>", lambda _e: self._paste_from_editor())
        self.text.bind("<Button-3>", self._on_menu)

    def _make_button(self, c: tk.Canvas, x1: int, y1: int, x2: int, y2: int, text: str,
                     primary: bool, tag: str) -> tuple[str, int]:
        r = (y2 - y1) / 2
        fill, hover, outline = ("#2f6df6", "#4b84ff", "#b6d0ff") if primary else ("#1d2a47", "#2a3b63", "#50699d")
        c.create_polygon(_round_points(x1, y1, x2, y2, r), smooth=True, splinesteps=36,
                         fill=fill, outline=outline, width=1.2, tags=(tag, "btn"))
        if primary:
            c.create_arc(x1 + 10, y1 + 3, x2 - 10, y2 - 1, start=35, extent=110, style="arc",
                         outline="#dbe8ff", width=1.4, tags=(tag, "btn", "sheen"))
        label = c.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=text, fill="#ffffff",
                              font=("Segoe UI", 10, "bold"), tags=(tag, "btn"))
        c.tag_bind(tag, "<Enter>", lambda _e, t_=tag, f_=hover: self._hover_button(t_, f_, True))
        c.tag_bind(tag, "<Leave>", lambda _e, t_=tag, f_=fill: self._hover_button(t_, f_, False))
        c.tag_bind(tag, "<Button-1>", lambda _e, t_=tag: self._on_button(t_))
        return tag, label

    def _hover_button(self, tag: str, fill: str, hover: bool) -> None:
        self.expand.itemconfigure(self._buttons[tag], fill=fill)
        self.expand.configure(cursor="hand2" if hover else "")

    def _close_hover(self, hover: bool) -> None:
        self.expand.itemconfigure(self._close_circle, fill="#33476f" if hover else "#223152")
        self.expand.configure(cursor="hand2" if hover else "")

    def _on_button(self, tag: str) -> None:
        name = tag.split(":", 1)[1]
        if name == "record":
            self._collapse()
            self.trigger()
        elif name == "copy":
            self._copy_from_editor()
        elif name == "paste":
            self._paste_from_editor()

    # ---------------------------------------------------------------- geometry
    def _place_editor(self) -> None:
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        ex = self._x + (_W - _EW) // 2
        ey = self._y + _H - _EH
        ex = max(8, min(ex, sw - _EW - 8))
        ey = max(8, min(ey, sh - _EH - 56))
        self._ex, self._ey = ex, ey
        self.root.geometry(f"{_EW}x{_EH}+{ex}+{ey}")

    def _open_editor(self, text: str, hwnd: int | None) -> None:
        self._result_hwnd = hwnd
        self._view = "editor"
        self._incoming = IDLE
        self.compact.pack_forget()
        self.expand.pack()
        self.expand.configure(cursor="")
        self._reset_copy_label()
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", text)
        self.text.edit_reset()
        self.text.mark_set("insert", "end-1c")
        self._place_editor()
        self.text.place(x=_EDIT_X, y=_EDIT_Y, width=_EDIT_W, height=_EDIT_H)
        self.root.lift()
        self.root.attributes("-topmost", True)
        self.root.after(30, self._focus_editor)
        log(t("log.review_opened"))

    def _focus_editor(self) -> None:
        if self._view != "editor":
            return
        try:
            self.text.focus_force()
        except tk.TclError:
            pass

    def _collapse(self) -> None:
        if self._view != "compact":
            self._reset_copy_label()
            self._view = "compact"
            self.text.place_forget()
            self.expand.pack_forget()
            self.compact.pack()
            self._last_drawn = ""
            self._last_hover = not self._hover
        self.root.geometry(f"{_W}x{_H}+{self._x}+{self._y}")

    def _on_escape(self, _event: Any = None) -> str:
        if self._view == "editor":
            self._collapse()
            return "break"
        return ""

    def _on_header_press(self, event: Any) -> None:
        self._dragging = True
        self._moved = False
        self._press = (event.x_root, event.y_root, self._ex, self._ey)
        self.root.bind("<B1-Motion>", self._on_header_drag)
        self.root.bind("<ButtonRelease-1>", self._on_header_release)

    def _on_header_drag(self, event: Any) -> None:
        if not self._dragging or self._press is None:
            return
        px, py, wx, wy = self._press
        dx, dy = event.x_root - px, event.y_root - py
        if not self._moved and abs(dx) + abs(dy) < 5:
            return
        self._moved = True
        self._ex, self._ey = wx + dx, wy + dy
        self.root.geometry(f"{_EW}x{_EH}+{self._ex}+{self._ey}")

    def _on_header_release(self, _event: Any = None) -> None:
        self.root.unbind("<B1-Motion>")
        self.root.unbind("<ButtonRelease-1>")
        if not self._dragging:
            return
        self._dragging = False
        if self._moved and self._view == "editor":
            self._x = self._ex + (_EW - _W) // 2
            self._y = self._ey + _EH - _H
            _save_pos(self._x, self._y)
        self._press = None

    # ------------------------------------------------------------- compact events
    def _on_motion(self, event: Any) -> None:
        hover = self._in_mic(event.x, event.y)
        self.compact.configure(cursor="hand2" if hover else "")
        if hover != self._hover:
            self._hover = hover
            self._draw_compact()

    def _on_leave(self, _event: Any = None) -> None:
        if self._hover:
            self._hover = False
            self._draw_compact()

    def _on_press(self, event: Any) -> None:
        self._dragging = True
        self._moved = False
        self._press_on_mic = self._in_mic(event.x, event.y)
        self._press = (event.x_root, event.y_root, self._x, self._y)

    def _on_drag(self, event: Any) -> None:
        if not self._dragging or self._press is None:
            return
        px, py, wx, wy = self._press
        dx, dy = event.x_root - px, event.y_root - py
        if not self._moved and abs(dx) + abs(dy) < 5:
            return
        self._moved = True
        self._x = wx + dx
        self._y = wy + dy
        self.root.geometry(f"{_W}x{_H}+{self._x}+{self._y}")

    def _on_release(self, _event: Any = None) -> None:
        if not self._dragging:
            return
        self._dragging = False
        self._press = None
        if self._moved:
            _save_pos(self._x, self._y)
            return
        if self._press_on_mic:
            self.trigger()

    def _on_menu(self, event: Any) -> None:
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label=t("widget.menu.record"), command=self.trigger)
        menu.add_command(label=t("widget.menu.config"), command=self._open_config)
        menu.add_separator()
        menu.add_command(label=t("widget.menu.quit"), command=self.quit)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _open_config(self) -> None:
        path = config_path()
        try:
            os.startfile(str(path))  # type: ignore[attr-defined]
        except Exception:
            try:
                import subprocess

                subprocess.Popen(["notepad", str(path)])
            except Exception:
                pass

    # ------------------------------------------------------------------ actions
    def trigger(self) -> None:
        """Widget click: poll the previous window, then record/stop."""
        self.tracker.poll()
        self.dictation.toggle(restore_hwnd=self.tracker.last)

    def quit(self) -> None:
        self.tracker.stop()
        _save_pos(self._x, self._y)
        try:
            self.root.destroy()
        except tk.TclError:
            pass

    def _editor_text(self) -> str:
        return self.text.get("1.0", "end-1c").strip()

    def _copy_text(self, text: str) -> None:
        try:
            import pyperclip

            pyperclip.copy(text)
        except Exception:
            try:
                self.root.clipboard_clear()
                self.root.clipboard_append(text)
                self.root.update_idletasks()
            except tk.TclError:
                pass
        log(t("log.copied"))

    def _reset_copy_label(self) -> None:
        if self._copy_job is not None:
            try:
                self.root.after_cancel(self._copy_job)
            except tk.TclError:
                pass
            self._copy_job = None
        if hasattr(self, "_buttons") and "btn:copy" in self._buttons:
            self.expand.itemconfigure(self._buttons["btn:copy"], text=t("widget.review.copy"))

    def _copy_from_editor(self) -> None:
        text = self._editor_text()
        if not text:
            return
        self._copy_text(text)
        self.expand.itemconfigure(self._buttons["btn:copy"], text=t("widget.review.copied"))

        def _restore() -> None:
            self._copy_job = None
            self.expand.itemconfigure(self._buttons["btn:copy"], text=t("widget.review.copy"))

        self._copy_job = self.root.after(1400, _restore)

    def _paste_from_editor(self) -> str:
        text = self._editor_text()
        if not text:
            return "break"
        hwnd = self._result_hwnd or self.tracker.last
        self._collapse()
        paste_text(self.cfg, text, restore_hwnd=hwnd)
        log(t("log.pasted"))
        return "break"

    # -------------------------------------------------------------------- loops
    def _poll_focus(self) -> None:
        self.tracker.poll()
        self.root.after(150, self._poll_focus)

    def _set_incoming(self, state: str) -> None:
        """Called by Dictation (from any thread)."""
        self._incoming = state

    def _set_result(self, text: str, hwnd: int | None = None) -> bool:
        """Called by Dictation (from any thread) instead of pasting: open the review box."""
        self._pending_result = (text, hwnd)
        return True

    def _sync(self) -> None:
        state = self._incoming
        if state == ERROR:
            self._flash_until = time.monotonic() + _FLASH_S
            self._incoming = self._state if self._state != ERROR else IDLE
            if self._view == "editor":
                self._collapse()
        elif state in (LISTENING, TRANSCRIBING, IDLE):
            if state == LISTENING and self._view == "editor":
                self._collapse()
            self._state = state
        pending = self._pending_result
        if pending is not None:
            self._pending_result = None
            self._open_editor(*pending)
        self._tick()
        self.root.after(50, self._sync)

    def _display_state(self) -> str:
        if time.monotonic() < self._flash_until:
            return ERROR
        return self._state

    def _status_text(self, state: str) -> tuple[str, str]:
        hotkey = _pretty_hotkey(str(self.cfg.get("hotkey") or "ctrl+alt+d"))
        if state == LISTENING:
            return t("widget.listening"), t("widget.listening_hint")
        if state == TRANSCRIBING:
            return t("widget.transcribing"), t("widget.transcribing_hint")
        if state == ERROR:
            return t("widget.error"), t("widget.error_hint")
        return t("widget.ready"), t("widget.hint", hotkey=hotkey)

    def _draw_compact(self) -> None:
        state = self._display_state()
        self._last_drawn = state
        self._last_hover = self._hover
        c = self.compact
        if state == IDLE and self._hover:
            fill, outline = "#3b82f6", "#bfdbfe"
        else:
            fill, outline = _MIC[state]
        c.itemconfigure(self._mic_circle, fill=fill, outline=outline)
        title, subtitle = self._status_text(state)
        c.itemconfigure(self._title, text=title)
        c.itemconfigure(self._subtitle, text=subtitle)

        animated = state in (LISTENING, TRANSCRIBING)
        c.itemconfigure(self._halo, state="normal" if state == LISTENING else "hidden")
        bar_colour = "#fda4af" if state == LISTENING else "#fcd34d"
        for item in self._bars:
            c.itemconfigure(item, state="normal" if animated else "hidden", fill=bar_colour)
        if animated:
            self._animate(state)

    def _animate(self, state: str) -> None:
        now = time.monotonic()
        c = self.compact
        if state == LISTENING:
            radius = _BTN_R + 3 + 4 * (0.5 + 0.5 * math.sin(now * 6.0))
            c.coords(self._halo, _BTN_CX - radius, _BTN_CY - radius, _BTN_CX + radius, _BTN_CY + radius)
            base, amp, speed = 7.0, 13.0, 10.0
        else:
            base, amp, speed = 5.0, 7.0, 5.0
        for i, item in enumerate(self._bars):
            half = base + amp * (0.5 + 0.5 * math.sin(now * speed + i * 1.1))
            x = self._bar_x[i]
            c.coords(item, x, _BTN_CY - half, x, _BTN_CY + half)

    def _tick(self) -> None:
        if self._view != "compact":
            return
        display = self._display_state()
        if display != self._last_drawn or self._hover != self._last_hover:
            self._draw_compact()
        elif display in (LISTENING, TRANSCRIBING):
            self._animate(display)


def run_widget(dictation: Dictation, cfg: dict[str, Any]) -> int:
    """Open the widget and block until the user picks quit."""
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        log(t("log.tk_missing", error=exc))
        return 2

    widget = JustSayItWidget(root, dictation, cfg)
    dictation.on_state = widget._set_incoming
    dictation.on_result = widget._set_result
    widget._draw_compact()
    if focus.IS_WINDOWS:
        widget.tracker.start()
    log(t("log.widget_opened"))
    root.protocol("WM_DELETE_WINDOW", widget.quit)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        widget.quit()
    return 0
