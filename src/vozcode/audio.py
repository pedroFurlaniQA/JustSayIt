"""Captura de audio e deteccao de voz (VAD).

O VAD decide quando a fala comeca e quando termina, para que o usuario nao
precise apertar o atalho duas vezes nem editar silencio na mao.
"""

from __future__ import annotations

import threading
import time
from typing import Any

import numpy as np

from .logs import log


class WebrtcVad:
    """VAD do WebRTC: leve e preciso, roda em tempo real."""

    def __init__(self, rate: int, frame_ms: int, aggressiveness: int) -> None:
        import webrtcvad

        self._vad = webrtcvad.Vad(max(0, min(3, int(aggressiveness))))
        self._rate = rate
        self._frame_ms = frame_ms

    def is_speech(self, frame: bytes) -> bool:
        try:
            return self._vad.is_speech(frame, self._rate)
        except Exception:
            return False


class EnergyVad:
    """Reserva por energia (RMS), para quando o webrtcvad nao esta disponivel."""

    def __init__(self, rate: int, frame_ms: int, aggressiveness: int) -> None:
        self._noise = 0.0
        self._threshold = 0.010 + 0.004 * int(aggressiveness)

    def is_speech(self, frame: bytes) -> bool:
        samples = np.frombuffer(frame, dtype=np.int16).astype(np.float32) / 32768.0
        rms = float(np.sqrt(np.mean(samples * samples)) + 1e-9)
        if rms > max(self._threshold, self._noise * 3.0):
            return True
        self._noise = 0.95 * self._noise + 0.05 * rms
        return False


def make_vad(cfg: dict[str, Any]):
    if str(cfg.get("vad", "webrtc")).lower() != "energy":
        try:
            return WebrtcVad(int(cfg["sample_rate"]), int(cfg["frame_ms"]), int(cfg["vad_aggressiveness"]))
        except Exception as exc:  # pragma: no cover - depende do ambiente
            log(f"webrtcvad indisponivel ({exc}); usando VAD por energia.")
    return EnergyVad(int(cfg["sample_rate"]), int(cfg["frame_ms"]), int(cfg["vad_aggressiveness"]))


def trim_silence(audio: np.ndarray, rate: int, frame_ms: int) -> np.ndarray:
    """Remove silencio nas pontas (evita alucinacao do Whisper)."""
    frame = max(1, rate * int(frame_ms) // 1000)
    count = len(audio) // frame
    if count < 2:
        return audio
    frames = audio[: count * frame].reshape(count, frame)
    rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-12)
    threshold = max(0.006, float(np.percentile(rms, 90)) * 0.12)
    voiced = np.flatnonzero(rms > threshold)
    if voiced.size == 0:
        return audio
    pad = 8  # ~240 ms de folga em cada ponta
    start = max(0, int(voiced[0]) - pad)
    end = min(count, int(voiced[-1]) + pad + 1)
    return audio[start * frame : end * frame]


def record_audio(cfg: dict[str, Any], stop_event: threading.Event) -> tuple[np.ndarray | None, bool]:
    """Grava ate o VAD detectar fim de fala.

    Para quando: houve fala e depois ``silence_ms`` de silencio, o atalho foi
    apertado de novo (``stop_event``), ninguem falou em ``start_timeout_s`` ou
    ``max_record_s`` foi atingido.

    Retorna ``(audio_float32, ouviu_fala)``; ``audio`` e ``None`` se nada foi falado.
    """
    import sounddevice as sd

    rate = int(cfg["sample_rate"])
    frame_ms = int(cfg["frame_ms"])
    frame_samples = max(1, rate * frame_ms // 1000)
    vad = make_vad(cfg)

    frames: list[bytes] = []
    heard_speech = False
    speech_samples = 0
    silent_tail_ms = 0.0
    started = time.monotonic()

    with sd.InputStream(
        samplerate=rate,
        channels=1,
        dtype="int16",
        blocksize=frame_samples,
        device=cfg.get("device"),
    ) as stream:
        while True:
            if stop_event.is_set():
                break
            data, _overflowed = stream.read(frame_samples)
            raw = data.tobytes()
            frames.append(raw)
            now = time.monotonic()

            if vad.is_speech(raw):
                heard_speech = True
                speech_samples += frame_samples
                silent_tail_ms = 0.0
            elif heard_speech:
                silent_tail_ms += frame_ms

            if heard_speech and silent_tail_ms >= float(cfg["silence_ms"]):
                break
            if not heard_speech and now - started >= float(cfg["start_timeout_s"]):
                break
            if now - started >= float(cfg["max_record_s"]):
                break

    min_samples = rate * float(cfg["min_speech_ms"]) / 1000.0
    if not heard_speech or speech_samples < min_samples:
        return None, False

    audio = np.frombuffer(b"".join(frames), dtype=np.int16).astype(np.float32) / 32768.0
    return trim_silence(audio, rate, frame_ms), True


def load_audio_file(path: str, rate: int = 16000) -> np.ndarray:
    """Carrega um audio como float32 mono em ``rate``.

    WAV e lido com o modulo ``wave`` (sem depender do PyAV); outros formatos
    usam o decodificador do faster-whisper.
    """
    import wave
    from pathlib import Path

    file_path = Path(path)
    if file_path.suffix.lower() == ".wav":
        with wave.open(str(file_path), "rb") as wf:
            channels = wf.getnchannels()
            width = wf.getsampwidth()
            src_rate = wf.getframerate()
            raw = wf.readframes(wf.getnframes())
        if width == 2:
            data = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
        elif width == 1:
            data = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128.0) / 128.0
        elif width == 4:
            data = np.frombuffer(raw, dtype="<i4").astype(np.float32) / 2147483648.0
        else:
            raise ValueError(f"WAV de {width * 8} bits nao suportado")
        if channels > 1:
            data = data.reshape(-1, channels).mean(axis=1)
        if src_rate != rate and data.size > 1:
            n_out = round(data.size * rate / src_rate)
            data = np.interp(np.linspace(0, data.size - 1, n_out), np.arange(data.size), data).astype(np.float32)
        return data

    from faster_whisper.audio import decode_audio

    return decode_audio(path, sampling_rate=rate)
