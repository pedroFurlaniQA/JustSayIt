"""Qt-based liquid glass widget for JustSayIt.

Two views:
- compact pill (mic button, waveform bars, state text) — click mic to record;
- review editor with the editable transcript plus Record/Copy/Paste buttons.

Everything sits on the liquid-glass surface rendered by
``material_engine.MaterialEngine`` so the real desktop backdrop shows through
with blur/refraction/edge effects while texts, icons and waveform stay sharp.
"""

from __future__ import annotations

import math
import os
import subprocess
import sys
import time
from collections.abc import Callable
from typing import Any

from PySide6.QtCore import QPoint, QPointF, QRect, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import (
    QColor,
    QCursor,
    QFont,
    QGuiApplication,
    QLinearGradient,
    QMouseEvent,
    QPainter,
    QPen,
    QRadialGradient,
    QTextCursor,
)
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QMenu,
    QPushButton,
    QTextEdit,
    QWidget,
)

from .config import config_path
from .glass_config import Material
from .i18n import t
from .logs import log
from .material_engine import MaterialEngine

# ---------------------------------------------------------------------------
# Layout constants (kept identical to the previous Tk widget)
# ---------------------------------------------------------------------------
_PILL_W, _PILL_H = 372, 108
_BTN_CX, _BTN_CY, _BTN_R = 54, 54, 30
_BAR_X0, _BAR_STEP, _BAR_COUNT = 302, 11, 5

_EDIT_W, _EDIT_H = 500, 304
_EDIT_X, _EDIT_Y, _EDIT_W_, _EDIT_H_ = 24, 68, 452, 150
_ACTION_Y, _ACTION_H = 236, 40

_FLASH_S = 1.0

_MIC_COLOURS = {
    "idle": ("#2563eb", "#93c5fd"),
    "listening": ("#dc2626", "#fca5a5"),
    "transcribing": ("#d97706", "#fcd34d"),
    "error": ("#475569", "#cbd5e1"),
    "success": ("#16a34a", "#86efac"),
}


def _qcolor(hex_colour: str, alpha: int = 255) -> QColor:
    c = QColor(hex_colour)
    c.setAlpha(alpha)
    return c


class GlassWidget(QWidget):
    """Floating glass widget: compact pill + review editor, glass-rendered."""

    # states
    IDLE = "idle"
    LISTENING = "listening"
    TRANSCRIBING = "transcribing"
    ERROR = "error"
    SUCCESS = "success"

    # Thread-safe bridges: Dictation calls on_state/on_result from its worker thread.
    _state_signal = Signal(str)
    _result_signal = Signal(str, object)
    _level_signal = Signal(float, float)

    def __init__(self, parent: QWidget | None = None, material_props: Material | None = None):
        super().__init__(parent)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)
        self.setWindowTitle("JustSayIt")
        self.setMinimumSize(1, 1)

        # material engine
        self._engine = MaterialEngine(material_props)
        self._engine.start()

        # state
        self._state = self.IDLE
        self._error_until = 0.0
        self._view = "compact"          # compact | review
        self._compact_pos = QPoint(0, 0)
        self._hover_mic = False
        self._dragging = False
        self._press: tuple[int, int, int, int] | None = None
        self._press_on_mic = False
        self._moved = False
        self._result_hwnd: int | None = None
        self._capture_excluded = False
        self._quitting = False
        self._copy_reset_timer: QTimer | None = None

        # callbacks (wired by widget.run_widget)
        self.trigger: Callable[[], None] | None = None
        self.copy_text: Callable[[str], None] | None = None
        self.paste_text: Callable[[str, int | None], None] | None = None
        self.quit_callback: Callable[[], None] | None = None
        self.tracker: Any = None

        # --- review editor children --------------------------------------
        self._text_edit = QTextEdit(self)
        self._text_edit.setFrameShape(QFrame.Shape.NoFrame)
        self._text_edit.setStyleSheet(
            "QTextEdit { background-color: rgba(8, 14, 28, 155); color: #f1f5fb; "
            "border: 1px solid rgba(130, 160, 220, 105); border-radius: 16px; padding: 10px 12px; "
            "selection-background-color: rgba(59, 130, 246, 180); }"
        )
        self._text_edit.setFont(QFont("Segoe UI", 11))
        self._text_edit.hide()

        self._btn_record = self._make_button(self._on_record_clicked, primary=False)
        self._btn_copy = self._make_button(self._on_copy_clicked, primary=False)
        self._btn_paste = self._make_button(self._on_paste_clicked, primary=True)
        self._btn_close = self._make_button(self._on_close_clicked, primary=False, close=True)

        self.retranslate()

        self._state_signal.connect(self._apply_state)
        self._result_signal.connect(self._apply_result)
        self._level_signal.connect(self._apply_levels)
        self._levels_seen = False

        # timers: animation (only while recording/transcribing) + backdrop refresh
        self._anim_timer = QTimer(self)
        self._anim_timer.setInterval(33)
        self._anim_timer.timeout.connect(self._anim_tick)

        self._tick_timer = QTimer(self)
        self._tick_timer.setInterval(max(60, int(self._engine.material.backdrop_refresh_ms)))
        self._tick_timer.timeout.connect(self._tick)
        self._tick_timer.start()

        self.resize(_PILL_W, _PILL_H)
        self._compact_pos = QPoint(self.x(), self.y())

    # ------------------------------------------------------------------ setup
    def _make_button(self, slot: Callable[[], None], primary: bool, close: bool = False) -> QPushButton:
        btn = QPushButton(self)
        if close:
            btn.setStyleSheet(
                "QPushButton { background-color: rgba(255,255,255,28); color: #dbe6fb; "
                "border: 1px solid rgba(110,140,200,120); border-radius: 15px; "
                "font-family: 'Segoe UI'; font-size: 15px; font-weight: 700; padding: 0; }"
                "QPushButton:hover { background-color: rgba(248,113,113,160); color: #fff; }"
            )
        elif primary:
            btn.setStyleSheet(
                "QPushButton { background-color: rgba(59,130,246,225); color: #fff; "
                "border: 1px solid rgba(147,197,253,220); border-radius: 16px; "
                "font-family: 'Segoe UI'; font-size: 10pt; font-weight: 600; padding: 6px 14px; }"
                "QPushButton:hover { background-color: rgba(96,165,250,245); }"
                "QPushButton:pressed { background-color: rgba(37,99,235,245); }"
            )
        else:
            btn.setStyleSheet(
                "QPushButton { background-color: rgba(255,255,255,26); color: #e2ecff; "
                "border: 1px solid rgba(120,150,210,130); border-radius: 16px; "
                "font-family: 'Segoe UI'; font-size: 10pt; font-weight: 600; padding: 6px 14px; }"
                "QPushButton:hover { background-color: rgba(255,255,255,58); }"
                "QPushButton:pressed { background-color: rgba(255,255,255,90); }"
            )
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        btn.clicked.connect(slot)
        btn.hide()
        return btn

    def retranslate(self) -> None:
        """Refresh every visible label from the active locale."""
        self._text_edit.setPlaceholderText(t("widget.review.placeholder"))
        self._btn_record.setText(t("widget.review.record"))
        self._btn_copy.setText(t("widget.review.copy"))
        self._btn_paste.setText(t("widget.review.paste"))
        self._btn_close.setText("×")
        self._btn_close.setToolTip(t("widget.review.close"))
        self.update()

    # ------------------------------------------------------------------ audio
    def set_audio_levels(self, peak: float, rms: float) -> None:
        """Live microphone levels (0..1); safe to call from the audio thread."""
        self._level_signal.emit(float(peak), float(rms))

    def _apply_levels(self, peak: float, rms: float) -> None:
        self._levels_seen = True
        self._engine.set_audio_levels(peak, rms)
        if self._display_state() == self.LISTENING:
            self.update()

    def set_cursor_position(self, pos: QPointF) -> None:
        self._engine.set_cursor_position(pos)

    # ------------------------------------------------------------- state hooks
    def on_state(self, state: str) -> None:
        """Called by Dictation (from any thread)."""
        self._state_signal.emit(state)

    def on_result(self, text: str, hwnd: int | None = None) -> bool:
        """Called by Dictation (from any thread) instead of pasting: open the review box."""
        self._result_signal.emit(text, hwnd)
        return True

    def _apply_state(self, state: str) -> None:
        if state == self.ERROR:
            self._error_until = time.monotonic() + _FLASH_S
            self.close_review()
        elif state in (self.LISTENING, self.TRANSCRIBING, self.IDLE):
            # Dictation reports IDLE right after ERROR; _display_state() keeps
            # the error flash visible until _error_until expires.
            self._state = state
            if state == self.LISTENING and self._view == "review":
                self.close_review()
        if state == self.LISTENING:
            self._levels_seen = False
        else:
            self._levels_seen = False
            self._engine.set_audio_levels(0.0, 0.0)
        self._sync_anim_timer()
        self.update()

    def _apply_result(self, text: str, hwnd: object) -> None:
        self.open_review(text, hwnd if isinstance(hwnd, int) else None)

    def _display_state(self) -> str:
        if time.monotonic() < self._error_until:
            return self.ERROR
        return self._state

    def _sync_anim_timer(self) -> None:
        display = self._display_state()
        if display in (self.LISTENING, self.TRANSCRIBING, self.ERROR):
            if not self._anim_timer.isActive():
                self._anim_timer.start()
        elif self._anim_timer.isActive():
            self._anim_timer.stop()

    def _anim_tick(self) -> None:
        display = self._display_state()
        if display == self.LISTENING:
            phase = time.monotonic() * 6.0
            if not self._levels_seen:
                # No live microphone levels yet (or no source wired): fall back
                # to a gentle synthetic pulse so the pill never looks frozen.
                self._engine.set_audio_levels(0.28 + 0.22 * math.sin(phase), 0.20 + 0.16 * math.sin(phase * 1.7))
        elif self._engine.audio_peak > 0.0 or self._engine.audio_rms > 0.0:
            self._engine.set_audio_levels(0.0, 0.0)
        if time.monotonic() >= self._error_until and display == self.ERROR:
            self._state = self.IDLE
            self._error_until = 0.0
            self._anim_timer.stop()
        self.update()

    def _tick(self) -> None:
        """Refresh the backdrop/cursor and repaint on a low-frequency cadence."""
        if not self.isVisible():
            return
        self._engine.set_cursor_position(QCursor.pos())
        hide = None if (self._capture_excluded or not self.isVisible()) else self
        self._engine.refresh_backdrop(self.frameGeometry(), hide_region=hide)
        self.update()

    # ---------------------------------------------------------------- geometry
    def _in_mic(self, pos: QPointF) -> bool:
        return (pos.x() - _BTN_CX) ** 2 + (pos.y() - _BTN_CY) ** 2 <= (_BTN_R + 5) ** 2

    def _screen_geometry(self) -> QRect:
        screen = QGuiApplication.screenAt(self.geometry().center()) or QGuiApplication.primaryScreen()
        if screen is None:
            return QRect(0, 0, 1920, 1080)
        return screen.availableGeometry()

    def _clamp_to_screen(self, x: int, y: int, w: int, h: int) -> QPoint:
        avail = self._screen_geometry()
        x = max(avail.left(), min(x, avail.right() - w + 1))
        y = max(avail.top(), min(y, avail.bottom() - h + 1))
        return QPoint(x, y)

    def place_initial(self) -> None:
        """Restore the saved position, or sit near the bottom-right corner."""
        from .widget import _load_pos

        pos = _load_pos()
        avail = QGuiApplication.primaryScreen().availableGeometry() if QGuiApplication.primaryScreen() else QRect(0, 0, 1920, 1080)
        if pos is None:
            pos = (avail.right() - _PILL_W - 48, avail.bottom() - _PILL_H - 140)
        point = self._clamp_to_screen(int(pos[0]), int(pos[1]), _PILL_W, _PILL_H)
        self._compact_pos = point
        self.setGeometry(point.x(), point.y(), _PILL_W, _PILL_H)

    def _layout_review(self) -> None:
        w = self.width()
        self._text_edit.setGeometry(_EDIT_X, _EDIT_Y, w - 2 * _EDIT_X, _EDIT_H_)
        self._btn_record.setGeometry(24, _ACTION_Y, 150, _ACTION_H)
        self._btn_copy.setGeometry(184, _ACTION_Y, 140, _ACTION_H)
        self._btn_paste.setGeometry(334, _ACTION_Y, w - 334 - 24, _ACTION_H)
        self._btn_close.setGeometry(w - 48, 22, 30, 30)

    # ------------------------------------------------------------ review editor
    def open_review(self, text: str, hwnd: int | None = None) -> None:
        if self._view != "review":
            self._compact_pos = QPoint(self.x(), self.y())
        self._result_hwnd = hwnd
        if self._result_hwnd is None and self.tracker is not None:
            try:
                self._result_hwnd = self.tracker.last or None
            except Exception:
                self._result_hwnd = None
        self._view = "review"
        self._state = self.IDLE
        self._error_until = 0.0
        self._sync_anim_timer()

        x = self._compact_pos.x() - (_EDIT_W - _PILL_W) // 2
        y = self._compact_pos.y() - (_EDIT_H - _PILL_H)
        target = self._clamp_to_screen(x, y, _EDIT_W, _EDIT_H)
        self.setGeometry(target.x(), target.y(), _EDIT_W, _EDIT_H)
        self._layout_review()

        self._text_edit.setPlainText(text)
        self._text_edit.moveCursor(QTextCursor.MoveOperation.End)
        self._reset_copy_label()
        self._text_edit.show()
        self._btn_record.show()
        self._btn_copy.show()
        self._btn_paste.show()
        self._btn_close.show()
        self.raise_()
        self.activateWindow()
        QTimer.singleShot(30, self._focus_editor)
        self.update()
        log(t("log.review_opened"))

    def _focus_editor(self) -> None:
        if self._view == "review":
            self._text_edit.setFocus(Qt.FocusReason.OtherFocusReason)

    def close_review(self) -> None:
        if self._view != "review":
            return
        self._view = "compact"
        self._reset_copy_label()
        self._text_edit.hide()
        self._btn_record.hide()
        self._btn_copy.hide()
        self._btn_paste.hide()
        self._btn_close.hide()
        target = self._clamp_to_screen(self._compact_pos.x(), self._compact_pos.y(), _PILL_W, _PILL_H)
        self._compact_pos = target
        self.setGeometry(target.x(), target.y(), _PILL_W, _PILL_H)
        self.update()

    def _editor_text(self) -> str:
        return self._text_edit.toPlainText().strip()

    def _reset_copy_label(self) -> None:
        if self._copy_reset_timer is not None:
            self._copy_reset_timer.stop()
            self._copy_reset_timer = None
        self._btn_copy.setText(t("widget.review.copy"))

    def _on_copy_clicked(self) -> None:
        text = self._editor_text()
        if not text:
            return
        if callable(self.copy_text):
            self.copy_text(text)
        else:
            QApplication.clipboard().setText(text)
        self._btn_copy.setText(t("widget.review.copied"))
        self._copy_reset_timer = QTimer(self)
        self._copy_reset_timer.setSingleShot(True)
        self._copy_reset_timer.timeout.connect(self._reset_copy_label)
        self._copy_reset_timer.start(1400)

    def _on_paste_clicked(self) -> None:
        text = self._editor_text()
        if not text:
            return
        hwnd = self._result_hwnd or (self.tracker.last if self.tracker is not None else None)
        self.close_review()
        if callable(self.paste_text):
            self.paste_text(text, hwnd)

    def _on_record_clicked(self) -> None:
        self.close_review()
        self._trigger_recording()

    def _on_close_clicked(self) -> None:
        self.close_review()

    # -------------------------------------------------------------- mouse input
    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            pos = event.position()
            if self._view == "review":
                # Only the header is a drag handle in the editor view.
                if pos.y() > 60:
                    return
                on_mic = False
            else:
                on_mic = self._in_mic(pos)
            self._dragging = True
            self._moved = False
            self._press_on_mic = on_mic
            self._press = (
                int(event.globalPosition().x()), int(event.globalPosition().y()),
                self.x(), self.y(),
            )
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._dragging and self._press is not None:
            px, py, wx, wy = self._press
            dx = int(event.globalPosition().x()) - px
            dy = int(event.globalPosition().y()) - py
            if not self._moved and abs(dx) + abs(dy) < 5:
                return
            self._moved = True
            self.move(wx + dx, wy + dy)
            return
        if self._view == "compact":
            hover = self._in_mic(event.position())
            if hover != self._hover_mic:
                self._hover_mic = hover
                self.setCursor(Qt.CursorShape.PointingHandCursor if hover else Qt.CursorShape.ArrowCursor)
                self.update()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton or not self._dragging:
            super().mouseReleaseEvent(event)
            return
        self._dragging = False
        self._press = None
        was_moved = self._moved
        on_mic = self._press_on_mic
        self._press_on_mic = False
        self._moved = False
        if was_moved:
            self._remember_position()
            return
        if on_mic and self._view == "compact":
            self._trigger_recording()

    def leaveEvent(self, event) -> None:
        if self._hover_mic:
            self._hover_mic = False
            self.setCursor(Qt.CursorShape.ArrowCursor)
            self.update()
        super().leaveEvent(event)

    def _remember_position(self) -> None:
        if self._view == "review":
            self._compact_pos = QPoint(
                self.x() + (_EDIT_W - _PILL_W) // 2,
                self.y() + _EDIT_H - _PILL_H,
            )
        else:
            self._compact_pos = QPoint(self.x(), self.y())
        self._save_position()

    def _save_position(self) -> None:
        try:
            from .widget import _save_pos as save
            save(self._compact_pos.x(), self._compact_pos.y())
        except Exception:
            pass

    def _trigger_recording(self) -> None:
        if callable(self.trigger):
            self.trigger()

    def contextMenuEvent(self, event) -> None:
        menu = QMenu(self)
        act_record = menu.addAction(t("widget.menu.record"))
        act_config = menu.addAction(t("widget.menu.config"))
        menu.addSeparator()
        act_quit = menu.addAction(t("widget.menu.quit"))
        chosen = menu.exec(event.globalPos())
        if chosen == act_record:
            if self._view == "review":
                self.close_review()
            self._trigger_recording()
        elif chosen == act_config:
            self._open_config()
        elif chosen == act_quit:
            self.quit()

    def _open_config(self) -> None:
        path = config_path()
        try:
            if sys.platform == "win32":
                os.startfile(str(path))  # type: ignore[attr-defined]
            else:
                subprocess.Popen(["xdg-open", str(path)])
        except Exception:
            try:
                subprocess.Popen(["notepad", str(path)])
            except Exception:
                pass

    def quit(self) -> None:
        if self._quitting:
            return
        self._quitting = True
        self._save_position()
        if callable(self.quit_callback):
            self.quit_callback()
        else:
            self.close()

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key.Key_Escape and self._view == "review":
            self.close_review()
            return
        super().keyPressEvent(event)

    # ------------------------------------------------------------- window hooks
    def showEvent(self, event) -> None:
        super().showEvent(event)
        QTimer.singleShot(0, self._exclude_from_capture)

    def _exclude_from_capture(self) -> None:
        """Keep the widget itself out of the screen capture used as backdrop."""
        if sys.platform != "win32":
            return
        try:
            import ctypes

            hwnd = int(self.winId())
            # WDA_EXCLUDEFROMCAPTURE (Windows 10 2004+)
            self._capture_excluded = bool(ctypes.windll.user32.SetWindowDisplayAffinity(hwnd, 0x00000011))
        except Exception:
            self._capture_excluded = False

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self._view == "review":
            self._layout_review()
        self._engine.invalidate_backdrop()

    def moveEvent(self, event) -> None:
        super().moveEvent(event)
        self._engine.invalidate_backdrop()

    def closeEvent(self, event) -> None:
        self._anim_timer.stop()
        self._tick_timer.stop()
        self._engine.cleanup()
        if not self._quitting:
            self._quitting = True
            if callable(self.quit_callback):
                self.quit_callback()
        super().closeEvent(event)

    # ----------------------------------------------------------------- painting
    def _status_text(self, state: str) -> tuple[str, str]:
        hotkey = ""
        try:
            from .widget import _pretty_hotkey
            hotkey = _pretty_hotkey(str(getattr(self, "_hotkey", "") or "ctrl+alt+d"))
        except Exception:
            hotkey = "Ctrl+Alt+D"
        if state == self.LISTENING:
            return t("widget.listening"), t("widget.listening_hint")
        if state == self.TRANSCRIBING:
            return t("widget.transcribing"), t("widget.transcribing_hint")
        if state == self.ERROR:
            return t("widget.error"), t("widget.error_hint")
        return t("widget.ready"), t("widget.hint", hotkey=hotkey)

    def paintEvent(self, event) -> None:
        display = self._display_state()
        self._engine.state = display
        rect_global = QRect(self.x(), self.y(), self.width(), self.height())
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        p.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)

        glass_img = self._engine.surface_image(rect_global)
        if glass_img is not None and not glass_img.isNull():
            p.drawImage(0, 0, glass_img)

        if self._view == "compact":
            self._draw_compact(p, display)
        else:
            self._draw_review(p)
        p.end()

    def _draw_mic_icon(self, p: QPainter, cx: float, cy: float, s: float, colour: QColor) -> None:
        width = max(2.0, 3.0 * s)
        pen = QPen(colour, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(colour)
        p.drawRoundedRect(QRectF(cx - 7 * s, cy - 18 * s, 14 * s, 23 * s), 7 * s, 7 * s)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(pen)
        p.drawArc(QRectF(cx - 13 * s, cy - 9 * s, 26 * s, 25 * s), 180 * 16, 180 * 16)
        p.drawLine(QPointF(cx, cy + 16 * s), QPointF(cx, cy + 22 * s))
        p.drawLine(QPointF(cx - 6 * s, cy + 22 * s), QPointF(cx + 6 * s, cy + 22 * s))

    def _draw_compact(self, p: QPainter, display: str) -> None:
        h = self.height()
        cy = _BTN_CY
        state_key = display if display in _MIC_COLOURS else self.IDLE

        # halo while recording
        if display == self.LISTENING:
            now = time.monotonic()
            radius = _BTN_R + 3 + 4 * (0.5 + 0.5 * math.sin(now * 6.0))
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.setPen(QPen(QColor(248, 113, 113, 150), 2))
            p.drawEllipse(QPointF(_BTN_CX, _BTN_CY), radius, radius)

        # mic shadow + button
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(7, 11, 20, 150))
        p.drawEllipse(QPointF(_BTN_CX, _BTN_CY + 3), _BTN_R, _BTN_R)

        fill_hex, outline_hex = _MIC_COLOURS[state_key]
        fill = QColor(fill_hex)
        if self._hover_mic and display == self.IDLE:
            fill = QColor("#3b82f6")
            outline_hex = "#bfdbfe"
        p.setBrush(fill)
        p.setPen(QPen(QColor(outline_hex), 2))
        p.drawEllipse(QPointF(_BTN_CX, _BTN_CY), _BTN_R, _BTN_R)

        # gloss arc
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor(219, 234, 254, 220), 2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawArc(QRectF(_BTN_CX - _BTN_R + 5, _BTN_CY - _BTN_R + 4, 2 * _BTN_R - 10, 2 * _BTN_R - 10),
                  35 * 16, 110 * 16)

        # mic icon
        self._draw_mic_icon(p, _BTN_CX, cy, 1.0, QColor("#ffffff"))

        # title + subtitle
        title, subtitle = self._status_text(display)
        p.setPen(QColor(248, 250, 252, 245))
        p.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        p.drawText(QRectF(102, 28, 190, 26), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, title)
        p.setPen(QColor(168, 187, 221, 230))
        p.setFont(QFont("Segoe UI", 9))
        p.drawText(QRectF(102, 56, 190, 34),
                   int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop | Qt.TextFlag.TextWordWrap), subtitle)

        # waveform bars while listening/transcribing
        if display in (self.LISTENING, self.TRANSCRIBING):
            now = time.monotonic()
            colour = _qcolor("#fda4af", 235) if display == self.LISTENING else _qcolor("#fcd34d", 235)
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(colour)
            rms = self._engine.audio_rms
            peak = self._engine.audio_peak
            live = self._levels_seen
            for i in range(_BAR_COUNT):
                bx = _BAR_X0 + i * _BAR_STEP
                if display == self.LISTENING:
                    wobble = 0.65 + 0.35 * math.sin(now * 10.0 + i * 1.1)
                    if live:
                        # Driven by the real microphone: quiet input keeps the
                        # bars small, speech opens them up.
                        half = 3.0 + (rms * 30.0 + peak * 4.0) * wobble
                    else:
                        half = 7.0 + 11.0 * (0.5 + 0.5 * math.sin(now * 10.0 + i * 1.1)) + rms * 8.0
                else:
                    half = 4.0 + 6.0 * (0.5 + 0.5 * math.sin(now * 5.0 + i * 1.1)) + peak * 5.0
                half = max(3.0, min(h / 2 - 12, half))
                p.drawRoundedRect(QRectF(bx - 2, cy - half, 4, half * 2), 2.0, 2.0)

    def _draw_review(self, p: QPainter) -> None:
        w = self.width()
        # header badge with soft outer glow
        halo = QRadialGradient(QPointF(46, 37), 26)
        halo.setColorAt(0.0, QColor(96, 165, 250, 70))
        halo.setColorAt(1.0, QColor(96, 165, 250, 0))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(halo)
        p.drawEllipse(QPointF(46, 37), 26, 26)
        p.setPen(QPen(QColor(126, 166, 234, 225), 1.5))
        p.setBrush(QColor(31, 45, 79, 205))
        p.drawEllipse(QPointF(46, 37), 18, 18)
        self._draw_mic_icon(p, 46, 36, 0.52, QColor("#dbeafe"))

        p.setPen(QColor(248, 250, 252, 248))
        p.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        p.drawText(QRectF(76, 15, w - 140, 24), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                   t("widget.review.title"))
        p.setPen(QColor(185, 199, 226, 235))
        p.setFont(QFont("Segoe UI", 9))
        p.drawText(QRectF(76, 39, w - 140, 18), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                   t("widget.review.subtitle"))

        # subtle divider between header and the transcript panel
        divider = QLinearGradient(QPointF(24, 0), QPointF(w - 24, 0))
        divider.setColorAt(0.0, QColor(255, 255, 255, 0))
        divider.setColorAt(0.5, QColor(255, 255, 255, 46))
        divider.setColorAt(1.0, QColor(255, 255, 255, 0))
        p.setPen(QPen(divider, 1))
        p.drawLine(QPointF(24, 62.5), QPointF(w - 24, 62.5))
