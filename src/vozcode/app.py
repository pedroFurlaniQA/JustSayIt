"""Fluxo de ditado: atalho global -> gravacao -> transcricao -> colagem."""

from __future__ import annotations

import threading
import traceback
from typing import Any

from .asr import Transcriber
from .audio import record_audio
from .logs import log
from .output import beep, deliver


class Dictation:
    """Estado do ditado. Use :meth:`toggle` no atalho global."""

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.cfg = cfg
        self.transcriber = Transcriber(cfg)
        self.busy = False
        self.stop_event = threading.Event()
        self._lock = threading.Lock()

    def prepare(self) -> None:
        """Baixa/carrega o modelo antes de aceitar o primeiro atalho."""
        self.transcriber.load()

    def listen(self, allow_paste: bool = True) -> str:
        """Grava uma fala, transcreve e entrega. Retorna o texto (ou "")."""
        self.prepare()
        beep(self.cfg, "start")
        log("Ouvindo...")
        audio, ok = record_audio(self.cfg, self.stop_event)
        if not ok or audio is None:
            beep(self.cfg, "error")
            log("Nenhuma fala detectada.")
            return ""
        beep(self.cfg, "stop")
        text = self.transcriber.transcribe(audio)
        if text:
            deliver(self.cfg, text, allow_paste=allow_paste)
            beep(self.cfg, "done")
        else:
            beep(self.cfg, "error")
            log("Transcricao vazia.")
        return text

    def toggle(self) -> None:
        """Inicia a gravacao ou encerra a atual."""
        with self._lock:
            if self.busy:
                self.stop_event.set()
                return
            self.busy = True
            self.stop_event.clear()
        threading.Thread(target=self._worker, daemon=True).start()

    def _worker(self) -> None:
        try:
            self.listen()
        except Exception as exc:  # pragma: no cover - depende de hardware
            beep(self.cfg, "error")
            log(f"Erro: {exc}\n{traceback.format_exc()}")
        finally:
            with self._lock:
                self.busy = False
