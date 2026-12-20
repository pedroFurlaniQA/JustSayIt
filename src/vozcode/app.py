"""Fluxo de ditado: atalho global/widget -> gravacao -> transcricao -> colagem."""

from __future__ import annotations

import threading
import traceback
from collections.abc import Callable
from typing import Any

from .asr import Transcriber
from .audio import record_audio
from .logs import log
from .output import beep, deliver

# Estados observaveis (o widget usa para mudar de cor).
IDLE = "idle"
LISTENING = "listening"
TRANSCRIBING = "transcribing"
ERROR = "error"


class Dictation:
    """Estado do ditado. Use :meth:`toggle` no atalho global ou no widget."""

    def __init__(self, cfg: dict[str, Any], on_state: Callable[[str], None] | None = None) -> None:
        self.cfg = cfg
        self.transcriber = Transcriber(cfg)
        self.on_state = on_state
        self.busy = False
        self.stop_event = threading.Event()
        self._lock = threading.Lock()
        self._restore_hwnd: int | None = None

    # ------------------------------------------------------------------ estado
    def _set_state(self, state: str) -> None:
        if self.on_state is not None:
            try:
                self.on_state(state)
            except Exception:
                pass

    def prepare(self) -> None:
        """Baixa/carrega o modelo antes de aceitar o primeiro atalho."""
        self.transcriber.load()

    # ------------------------------------------------------------------ ditado
    def listen(
        self,
        allow_paste: bool = True,
        restore_hwnd: int | None = None,
    ) -> str:
        """Grava uma fala, transcreve e entrega. Retorna o texto (ou "")."""
        self.prepare()
        beep(self.cfg, "start")
        log("Ouvindo...")
        self._set_state(LISTENING)
        try:
            audio, ok = record_audio(self.cfg, self.stop_event)
        finally:
            self._set_state(IDLE)
        if not ok or audio is None:
            beep(self.cfg, "error")
            log("Nenhuma fala detectada.")
            self._set_state(ERROR)
            return ""

        beep(self.cfg, "stop")
        self._set_state(TRANSCRIBING)
        try:
            text = self.transcriber.transcribe(audio)
            if text:
                deliver(self.cfg, text, allow_paste=allow_paste, restore_hwnd=restore_hwnd)
                beep(self.cfg, "done")
            else:
                beep(self.cfg, "error")
                log("Transcricao vazia.")
                self._set_state(ERROR)
            return text
        finally:
            self._set_state(IDLE)

    def toggle(self, restore_hwnd: int | None = None) -> None:
        """Inicia a gravacao ou encerra a atual.

        ``restore_hwnd`` e a janela que deve receber o Ctrl+V quando o ditado
        foi disparado por um clique (widget) e o foco saiu do terminal.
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
        except Exception as exc:  # pragma: no cover - depende de hardware
            beep(self.cfg, "error")
            self._set_state(ERROR)
            log(f"Erro: {exc}\n{traceback.format_exc()}")
        finally:
            with self._lock:
                self.busy = False
                self._restore_hwnd = None
            self._set_state(IDLE)
