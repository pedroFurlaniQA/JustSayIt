"""Audio capture and voice activity detection (VAD).

The VAD decides when speech starts and stops, so the user neither has to press
the hotkey twice nor trim silence by hand.
"""

from __future__ import annotations

import threading
import time
from collections.abc import Callable
from typing import Any

import numpy as np

from .i18n import t
from .logs import log


class WebrtcVad:
    """WebRTC VAD: lightweight and accurate, runs in real time."""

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
    """Energy (RMS) fallback for when webrtcvad is unavailable."""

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
        except Exception as exc:  # pragma: no cover - environment dependent
            log(t("log.vad_fallback", error=exc))
    return EnergyVad(int(cfg["sample_rate"]), int(cfg["frame_ms"]), int(cfg["vad_aggressiveness"]))


def trim_silence(audio: np.ndarray, rate: int, frame_ms: int) -> np.ndarray:
    """Remove silence at both ends (prevents Whisper hallucinations)."""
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
    pad = 8  # ~240 ms of slack on each side
    start = max(0, int(voiced[0]) - pad)
    end = min(count, int(voiced[-1]) + pad + 1)
    return audio[start * frame : end * frame]


def frame_levels(data: Any) -> tuple[float, float]:
    """Visual peak/RMS levels (0..1) for one int16 audio frame.

    The raw speech values are small (RMS around 0.02-0.2 of full scale), so
    they are lifted into a range that is pleasant for waveform bars and glow.
    """
    samples = np.asarray(data, dtype=np.float32).reshape(-1) / 32768.0
    if samples.size == 0:
        return 0.0, 0.0
    peak = float(np.max(np.abs(samples)))
    rms = float(np.sqrt(np.mean(samples * samples)))
    return min(1.0, peak * 1.5), min(1.0, rms * 5.0)


def record_audio(
    cfg: dict[str, Any],
    stop_event: threading.Event,
    on_level: Callable[[float, float], None] | None = None,
) -> tuple[np.ndarray | None, bool]:
    """Record until the VAD detects the end of speech.

    Stops when: speech was heard followed by ``silence_ms`` of silence, the
    hotkey was pressed again (``stop_event``), nobody spoke within
    ``start_timeout_s`` or ``max_record_s`` was reached.

    ``on_level`` (optional) is called from the recording thread about every
    50 ms with ``(peak, rms)`` visual levels in 0..1, so the widget can drive
    its waveform and glass glow from the real microphone.

    Returns ``(audio_float32, heard_speech)``; ``audio`` is ``None`` if nothing
    was spoken.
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
    last_level_at = 0.0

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

            if on_level is not None and now - last_level_at >= 0.05:
                last_level_at = now
                try:
                    on_level(*frame_levels(data))
                except Exception:
                    pass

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
    """Load an audio file as mono float32 at ``rate``.

    WAV is read with the stdlib ``wave`` module (no PyAV dependency); other
    formats use the faster-whisper decoder.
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
            raise ValueError(t("log.wav_unsupported", bits=width * 8))
        if channels > 1:
            data = data.reshape(-1, channels).mean(axis=1)
        if src_rate != rate and data.size > 1:
            n_out = round(data.size * rate / src_rate)
            data = np.interp(np.linspace(0, data.size - 1, n_out), np.arange(data.size), data).astype(np.float32)
        return data

    from faster_whisper.audio import decode_audio

    return decode_audio(path, sampling_rate=rate)
