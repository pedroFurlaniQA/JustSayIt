"""Local transcription with faster-whisper."""

from __future__ import annotations

import re
import time
from typing import Any

import numpy as np

from .i18n import t
from .logs import log
from .setup import model_mismatch

_SPACE_BEFORE_PUNCT = re.compile(r"\s+([,.;:!?])")
_MULTI_SPACE = re.compile(r"\s{2,}")


def clean_text(text: str) -> str:
    text = text.replace("\n", " ").strip()
    text = _SPACE_BEFORE_PUNCT.sub(r"\1", text)
    text = _MULTI_SPACE.sub(" ", text)
    return text.strip()


class Transcriber:
    """Loads the model on demand and transcribes 16 kHz float32 audio."""

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.cfg = cfg
        self._model = None

    def load(self):
        if self._model is None:
            from faster_whisper import WhisperModel

            name = str(self.cfg.get("model", "small"))
            log(t("log.loading_model", name=name))
            started = time.monotonic()
            self._model = WhisperModel(
                name,
                device=str(self.cfg.get("whisper_device", "cpu")),
                compute_type=str(self.cfg.get("compute_type", "int8")),
            )
            log(t("log.model_ready", seconds=time.monotonic() - started))
            self._warn_on_mismatch(name)
        return self._model

    def _warn_on_mismatch(self, model: str) -> None:
        mismatch = model_mismatch(model, self.cfg.get("language"))
        if mismatch:
            log(t("log.english_only_mismatch", model=model, language=mismatch))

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
        log(t("log.transcribed", seconds=time.monotonic() - started, text=text))
        return text
