"""Transcricao local com faster-whisper."""

from __future__ import annotations

import re
import time
from typing import Any

import numpy as np

from .logs import log

_SPACE_BEFORE_PUNCT = re.compile(r"\s+([,.;:!?])")
_MULTI_SPACE = re.compile(r"\s{2,}")


def clean_text(text: str) -> str:
    text = text.replace("\n", " ").strip()
    text = _SPACE_BEFORE_PUNCT.sub(r"\1", text)
    text = _MULTI_SPACE.sub(" ", text)
    return text.strip()


class Transcriber:
    """Carrega o modelo sob demanda e transcreve audio float32 em 16 kHz."""

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.cfg = cfg
        self._model = None

    def load(self):
        if self._model is None:
            from faster_whisper import WhisperModel

            name = str(self.cfg.get("model", "small"))
            log(f"Carregando modelo Whisper '{name}' (o primeiro uso baixa o modelo)...")
            started = time.monotonic()
            self._model = WhisperModel(
                name,
                device=str(self.cfg.get("whisper_device", "cpu")),
                compute_type=str(self.cfg.get("compute_type", "int8")),
            )
            log(f"Modelo pronto em {time.monotonic() - started:.1f}s.")
        return self._model

    def transcribe(self, audio: np.ndarray) -> str:
        model = self.load()
        language = self.cfg.get("language") or None
        started = time.monotonic()
        segments, _info = model.transcribe(
            audio,
            language=language,
            beam_size=int(self.cfg.get("beam_size", 5)),
            vad_filter=True,
            condition_on_previous_text=False,
            initial_prompt=self.cfg.get("initial_prompt") or None,
        )
        text = clean_text(" ".join(segment.text.strip() for segment in segments))
        log(f"Transcrito em {time.monotonic() - started:.1f}s: {text!r}")
        return text
