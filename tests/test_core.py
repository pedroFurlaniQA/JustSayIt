import re
from pathlib import Path

import numpy as np

import justsayit
from justsayit.asr import clean_text
from justsayit.audio import EnergyVad, trim_silence
from justsayit.config import DEFAULTS, apply_overrides, load_config, save_config


def test_package_version_matches_pyproject():
    root = Path(__file__).resolve().parents[1]
    pyproject = (root / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"', pyproject, flags=re.M)
    assert match and justsayit.__version__ == match.group(1)


def _tone(rate: int, seconds: float, freq: float = 220.0) -> np.ndarray:
    t = np.arange(int(rate * seconds)) / rate
    return (0.3 * np.sin(2 * np.pi * freq * t)).astype(np.float32)


def test_trim_silence_removes_edges():
    rate = 16000
    silence = np.zeros(rate, dtype=np.float32)
    audio = np.concatenate([silence, _tone(rate, 0.5), silence])
    trimmed = trim_silence(audio, rate, 30)
    assert len(trimmed) < len(audio)
    assert 0.4 * rate < len(trimmed) < 1.3 * rate


def test_trim_silence_keeps_short_audio():
    audio = np.zeros(100, dtype=np.float32)
    assert len(trim_silence(audio, 16000, 30)) == len(audio)


def test_clean_text():
    assert clean_text("  ola ,  mundo !\n") == "ola, mundo!"
    assert clean_text("") == ""


def test_energy_vad_detects_tone():
    rate = 16000
    vad = EnergyVad(rate, 30, 2)
    loud = np.clip(_tone(rate, 0.03) * 3, -1, 1)
    raw = (loud * 32767).astype("<i2").tobytes()
    assert vad.is_speech(raw) is True


def test_config_roundtrip(tmp_path):
    path = tmp_path / "config.json"
    cfg = dict(DEFAULTS)
    cfg["model"] = "base"
    cfg["silence_ms"] = 1500
    save_config(cfg, path)
    loaded = load_config(path, create=False)
    assert loaded["model"] == "base"
    assert loaded["silence_ms"] == 1500


def test_config_ignores_unknown_keys(tmp_path):
    path = tmp_path / "config.json"
    path.write_text('{"model": "tiny", "nao_existe": 1}', encoding="utf-8")
    loaded = load_config(path, create=False)
    assert loaded["model"] == "tiny"
    assert "nao_existe" not in loaded


def test_apply_overrides_coercion():
    cfg = dict(DEFAULTS)
    out = apply_overrides(cfg, {"language": "auto", "device": "3", "silence_ms": "700", "paste_mode": None})
    assert out["language"] is None
    assert out["device"] == 3
    assert out["silence_ms"] == 700
    assert out["paste_mode"] == DEFAULTS["paste_mode"]


def test_default_hotkey_and_widget():
    assert DEFAULTS["hotkey"] == "ctrl+alt+d"
    assert DEFAULTS["widget"] is False


def test_english_is_the_default():
    assert DEFAULTS["ui_language"] == "en"
    assert DEFAULTS["language"] == "en"
    assert DEFAULTS["model"] == "small.en"


def test_config_coerces_widget_bool(tmp_path):
    path = tmp_path / "config.json"
    path.write_text('{"widget": "true", "silence_ms": "1200"}', encoding="utf-8")
    loaded = load_config(path, create=False)
    assert loaded["widget"] is True
    assert loaded["silence_ms"] == 1200


def test_on_result_hook_takes_over_delivery(monkeypatch):
    from justsayit import app as app_mod

    cfg = dict(DEFAULTS, beep=False, paste=False)
    delivered = []
    monkeypatch.setattr(
        app_mod, "record_audio", lambda cfg, stop, on_level=None: (np.zeros(1600, dtype=np.float32), True)
    )
    monkeypatch.setattr(app_mod, "beep", lambda *args, **kwargs: None)
    monkeypatch.setattr(app_mod, "deliver", lambda *args, **kwargs: delivered.append((args, kwargs)))
    dictation = app_mod.Dictation(cfg)
    monkeypatch.setattr(dictation, "prepare", lambda: None)
    monkeypatch.setattr(dictation.transcriber, "transcribe", lambda audio: "hello world")
    results = []

    def on_result(text, hwnd):
        results.append((text, hwnd))
        return True

    dictation.on_result = on_result
    assert dictation.listen(restore_hwnd=123) == "hello world"
    assert results == [("hello world", 123)]
    assert delivered == []


def test_on_level_hook_receives_live_microphone_levels(monkeypatch):
    from justsayit import app as app_mod
    from justsayit.audio import frame_levels

    def fake_record(cfg, stop, on_level=None):
        assert callable(on_level)
        on_level(0.5, 0.25)
        return np.zeros(1600, dtype=np.float32), True

    cfg = dict(DEFAULTS, beep=False, paste=False)
    monkeypatch.setattr(app_mod, "record_audio", fake_record)
    monkeypatch.setattr(app_mod, "beep", lambda *args, **kwargs: None)
    dictation = app_mod.Dictation(cfg)
    monkeypatch.setattr(dictation, "prepare", lambda: None)
    monkeypatch.setattr(dictation.transcriber, "transcribe", lambda audio: "hello")
    levels = []
    dictation.on_level = lambda peak, rms: levels.append((peak, rms))
    assert dictation.listen() == "hello"
    assert levels == [(0.5, 0.25)]

    # A raising callback must never break dictation.
    def broken(peak, rms):
        raise RuntimeError("boom")

    dictation.on_level = broken
    dictation.listen()

    # Raw frame levels: silence is zero, speech is lifted into 0..1.
    assert frame_levels(np.zeros((480, 1), dtype=np.int16)) == (0.0, 0.0)
    peak, rms = frame_levels(np.full((480, 1), 16384, dtype=np.int16))
    assert 0.0 < peak <= 1.0 and 0.0 < rms <= 1.0
    assert frame_levels(np.full((4, 1), 32767, dtype=np.int16)) == (1.0, 1.0)


def test_without_on_result_dictation_still_autopastes(monkeypatch):
    from justsayit import app as app_mod

    cfg = dict(DEFAULTS, beep=False, paste=True)
    delivered = []
    monkeypatch.setattr(
        app_mod, "record_audio", lambda cfg, stop, on_level=None: (np.zeros(1600, dtype=np.float32), True)
    )
    monkeypatch.setattr(app_mod, "beep", lambda *args, **kwargs: None)
    monkeypatch.setattr(app_mod, "deliver", lambda *args, **kwargs: delivered.append((args, kwargs)))
    dictation = app_mod.Dictation(cfg)
    monkeypatch.setattr(dictation, "prepare", lambda: None)
    monkeypatch.setattr(dictation.transcriber, "transcribe", lambda audio: "hello world")
    assert dictation.listen(restore_hwnd=9) == "hello world"
    assert len(delivered) == 1
    assert delivered[0][0][1] == "hello world"
    assert delivered[0][1]["restore_hwnd"] == 9


def test_on_result_failure_falls_back_to_delivery(monkeypatch):
    from justsayit import app as app_mod

    cfg = dict(DEFAULTS, beep=False, paste=True)
    delivered = []
    monkeypatch.setattr(
        app_mod, "record_audio", lambda cfg, stop, on_level=None: (np.zeros(1600, dtype=np.float32), True)
    )
    monkeypatch.setattr(app_mod, "beep", lambda *args, **kwargs: None)
    monkeypatch.setattr(app_mod, "deliver", lambda *args, **kwargs: delivered.append((args, kwargs)))
    dictation = app_mod.Dictation(cfg)
    monkeypatch.setattr(dictation, "prepare", lambda: None)
    monkeypatch.setattr(dictation.transcriber, "transcribe", lambda audio: "hello")
    dictation.on_result = lambda text, hwnd: False
    assert dictation.listen() == "hello"
    assert len(delivered) == 1


def test_generic_default_prompt_and_widget_helpers():
    from justsayit import widget

    assert "opencode" not in str(DEFAULTS["initial_prompt"]).lower()
    assert widget._pretty_hotkey("ctrl+alt+d") == "Ctrl+Alt+D"
    points = widget._round_points(0, 0, 100, 40, 20)
    assert len(points) == 24
    assert widget._mix("#000000", "#ffffff", 0.5) == "#808080"


def test_foreground_tracker_ignores_own_windows(monkeypatch):
    from justsayit import focus

    seq = iter([111, 222, 333])
    monkeypatch.setattr(focus, "get_foreground", lambda: next(seq))
    monkeypatch.setattr(focus, "window_pid", lambda hwnd: 999 if hwnd == 222 else 1)
    tracker = focus.ForegroundTracker(own_pid=999)
    assert tracker.poll() == 111
    assert tracker.last == 111
    assert tracker.poll() == 222
    assert tracker.last == 111  # JustSayIt's own window (the widget) is ignored
    assert tracker.poll() == 333
    assert tracker.last == 333
