"""Dictation flow: global hotkey/widget -> recording -> transcription -> paste."""

from __future__ import annotations

import threading
import traceback
from collections.abc import Callable
from typing import Any

from .asr import Transcriber
from .audio import record_audio
from .i18n import t
from .logs import log
from .output import beep, deliver

# Observable states (the widget uses them to change colour).
IDLE = "idle"
LISTENING = "listening"
TRANSCRIBING = "transcribing"
ERROR = "error"


class Dictation:
    """Dictation state. Call :meth:`toggle` from the hotkey or the widget."""

    def __init__(
        self,
        cfg: dict[str, Any],
        on_state: Callable[[str], None] | None = None,
        on_result: Callable[[str, int | None], bool] | None = None,
    ) -> None:
        self.cfg = cfg
        self.transcriber = Transcriber(cfg)
        self.on_state = on_state
        # Optional preview hook (the widget): receives the transcript and returns
        # True when it took over delivery (editing before copy/paste).
        self.on_result = on_result
        # Optional live microphone levels hook (the widget): receives (peak, rms)
        # in 0..1 while recording so the waveform and glow follow the voice.
        self.on_level: Callable[[float, float], None] | None = None
        self.busy = False
        self.stop_event = threading.Event()
        self._lock = threading.Lock()
        self._restore_hwnd: int | None = None

    # ------------------------------------------------------------------ state
    def _set_state(self, state: str) -> None:
        if self.on_state is not None:
            try:
                self.on_state(state)
            except Exception:
                pass

    def prepare(self) -> None:
        """Download/load the model before accepting the first hotkey press."""
        self.transcriber.load()

    def _report_level(self, peak: float, rms: float) -> None:
        if self.on_level is not None:
            try:
                self.on_level(peak, rms)
            except Exception:
                pass

    # ---------------------------------------------------------------- dictation
    def listen(
        self,
        allow_paste: bool = True,
        restore_hwnd: int | None = None,
    ) -> str:
        """Record one utterance, transcribe and deliver it. Returns the text (or "")."""
        self.prepare()
        beep(self.cfg, "start")
        log(t("log.listening"))
        self._set_state(LISTENING)
        try:
            audio, ok = record_audio(self.cfg, self.stop_event, on_level=self._report_level)
        finally:
            self._set_state(IDLE)
        if not ok or audio is None:
            beep(self.cfg, "error")
            log(t("log.no_speech"))
            self._set_state(ERROR)
            return ""

        beep(self.cfg, "stop")
        self._set_state(TRANSCRIBING)
        try:
            text = self.transcriber.transcribe(audio)
            if text:
                handled = False
                if self.on_result is not None:
                    try:
                        handled = bool(self.on_result(text, restore_hwnd))
                    except Exception:
                        handled = False
                if not handled:
                    deliver(self.cfg, text, allow_paste=allow_paste, restore_hwnd=restore_hwnd)
                beep(self.cfg, "done")
            else:
                beep(self.cfg, "error")
                log(t("log.empty_transcript"))
                self._set_state(ERROR)
            return text
        finally:
            self._set_state(IDLE)

    def toggle(self, restore_hwnd: int | None = None) -> None:
        """Start recording or stop the current one.

        ``restore_hwnd`` is the window that should receive the Ctrl+V when the
        dictation was triggered by a click (widget) and focus moved away.
        """
        with self._lock:
            if self.busy:
                self.stop_event.set()
                return
            self.busy = True
            self.stop_event.clear()
            self._restore_hwnd = restore_hwnd
        threading.Thread(target=self._worker, daemon=True).start()

    def _worker(self) -> None:
        try:
            self.listen(restore_hwnd=self._restore_hwnd)
        except Exception as exc:  # pragma: no cover - hardware dependent
            beep(self.cfg, "error")
            self._set_state(ERROR)
            log(t("log.error", error=exc, traceback=traceback.format_exc()))
        finally:
            with self._lock:
                self.busy = False
                self._restore_hwnd = None
            self._set_state(IDLE)
