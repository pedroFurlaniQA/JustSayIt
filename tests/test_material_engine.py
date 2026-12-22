"""Tests for the liquid-glass material engine, config and Qt widget behaviour."""

from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

from justsayit import glass_config
from justsayit import material_engine as m
from justsayit import widget as widget_mod
from justsayit.i18n import t as tr


@pytest.fixture(scope="module")
def qapp():
    from PySide6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])
    yield app
    app.processEvents()


# ---------------------------------------------------------------------------
# Material configuration
# ---------------------------------------------------------------------------

def test_material_defaults():
    mat = m.Material()
    assert mat.material_opacity == 0.65
    assert mat.backdrop_blur == 12.0
    assert mat.refraction_strength == 0.18
    assert mat.glass_thickness == 4.0
    assert mat.edge_distortion == 0.10
    assert mat.chromatic_dispersion == 0.05
    assert mat.specular_intensity == 0.8
    assert mat.ambient_shadow == 0.3
    assert mat.cursor_reactive is True
    assert mat.audio_reactive is True


def test_clamp_sanitizes_out_of_range_values():
    mat = m.Material(material_opacity=3.0, backdrop_blur=-5.0, edge_distortion=1.5, backdrop_refresh_ms=1)
    mat.clamp()
    assert mat.material_opacity == 1.0
    assert mat.backdrop_blur == 0.0
    assert mat.edge_distortion == 1.0
    assert mat.backdrop_refresh_ms == 40


def test_to_dict_and_from_dict_round_trip():
    mat = m.Material()
    data = mat.to_dict()
    assert data["material_opacity"] == 0.65
    assert data["backdrop_blur"] == 12.0
    restored = m.Material.from_dict(data)
    assert restored.material_opacity == mat.material_opacity
    assert restored.backdrop_blur == mat.backdrop_blur
    assert restored.glow == mat.glow


def test_from_dict_with_glass_block_and_invalid_entries():
    cfg = {
        "material_opacity": 0.7,
        "backdrop_blur": 20,
        "refraction_strength": 0.25,
        "glass_thickness": 5,
        "edge_distortion": 0.15,
        "chromatic_dispersion": 0.07,
        "specular_intensity": 0.9,
        "ambient_shadow": 0.4,
        "cursor_reactive": False,
        "audio_reactive": False,
        "tint_dark": [30, 39, 56],
        "tint_light": [239, 245, 250],
        "rim_color": [255, 255, 255],
        "glow": {"idle": [120, 169, 223], "listening": [105, 183, 255]},
        "unknown_key": "ignored",
    }
    mat = glass_config.Material.from_dict(cfg)
    assert mat.material_opacity == 0.7
    assert mat.backdrop_blur == 20
    assert mat.refraction_strength == 0.25
    assert mat.glass_thickness == 5
    assert mat.cursor_reactive is False
    assert mat.audio_reactive is False
    assert mat.tint_dark == (30, 39, 56)
    assert mat.glow["listening"] == (105, 183, 255)
    assert mat.glow["idle"] == (120, 169, 223)  # default kept

    # Invalid / missing sections are tolerated.
    assert glass_config.Material.from_dict(None).material_opacity == 0.65
    assert glass_config.Material.from_dict("nope").backdrop_blur == 12.0


def test_glass_from_config_and_widget_helper():
    mat = glass_config.glass_from_config({"glass": {"material_opacity": 0.4}})
    assert mat.material_opacity == 0.4
    mat2 = widget_mod._material_from_config({"glass": {"backdrop_blur": 24, "material_opacity": 0.3}})
    assert mat2.backdrop_blur == 24
    assert mat2.material_opacity == 0.3
    assert widget_mod._material_from_config({}).material_opacity == 0.65


# ---------------------------------------------------------------------------
# Backdrop and rendering
# ---------------------------------------------------------------------------

def test_backdrop_falls_back_to_procedural(qapp):
    from PySide6.QtCore import QRect

    backdrop = m.Backdrop()
    img = backdrop.get_backdrop(QRect(0, 0, 10, 10))
    assert img is not None and not img.isNull()
    assert img.width() == 10 and img.height() == 10


def test_render_glass_image_produces_rounded_transparent_surface(qapp):
    from PySide6.QtCore import QPointF, QRect

    mat = m.Material()
    img = m.render_glass_image(QRect(0, 0, 100, 50), mat, "idle", QPointF(50, 25), 0.0, 0.0, None)
    assert img is not None and not img.isNull()
    assert img.width() == 100 and img.height() == 50
    # Rounded corner is transparent, centre is opaque-ish glass.
    assert img.pixelColor(0, 0).alpha() == 0
    assert img.pixelColor(50, 25).alpha() > 150


def test_render_glass_image_accepts_backdrop_image(qapp):
    from PySide6.QtCore import QPointF, QRect
    from PySide6.QtGui import QColor, QImage

    backdrop = QImage(80, 40, QImage.Format.Format_ARGB32_Premultiplied)
    backdrop.fill(QColor(200, 120, 60))
    img = m.render_glass_image(QRect(0, 0, 80, 40), m.Material(), "listening", QPointF(10, 10), 0.4, 0.3, backdrop)
    assert not img.isNull()
    assert img.width() == 80 and img.height() == 40


def test_material_engine_surface_image_and_state(qapp):
    from PySide6.QtCore import QPointF, QRect

    engine = m.MaterialEngine(m.Material(backdrop_blur=6))
    try:
        engine.state = "listening"
        engine.set_audio_levels(0.5, 0.4)
        engine.set_cursor_position(QPointF(20, 15))
        img = engine.surface_image(QRect(100, 100, 120, 60))
        assert not img.isNull()
        assert img.width() == 120 and img.height() == 60
        assert engine.audio_peak == 0.5 and engine.audio_rms == 0.4
        engine.set_audio_levels(5.0, -1.0)
        assert engine.audio_peak == 1.0 and engine.audio_rms == 0.0
        engine.material = m.Material(material_opacity=0.9)
        assert engine.material.material_opacity == 0.9
    finally:
        engine.cleanup()


# ---------------------------------------------------------------------------
# Qt widget behaviour
# ---------------------------------------------------------------------------

@pytest.fixture
def glass_widget(qapp):
    from justsayit.qt_widget import GlassWidget

    w = GlassWidget(material_props=m.Material(backdrop_blur=4))
    yield w
    w._quitting = True
    w.close()


def test_widget_thread_safe_result_opens_review(qapp, glass_widget):
    w = glass_widget
    w.tracker = type("T", (), {"last": 4242})()
    assert w.on_result("hello world", None) is True
    qapp.processEvents()
    assert w._view == "review"
    assert w._text_edit.toPlainText() == "hello world"
    assert w._btn_copy.text() == tr("widget.review.copy")
    assert w._btn_record.text() == tr("widget.review.record")
    assert w._btn_paste.text() == tr("widget.review.paste")
    assert w._result_hwnd == 4242


def test_widget_copy_and_paste_callbacks(qapp, glass_widget):
    w = glass_widget
    copied: list[str] = []
    pasted: list[tuple[str, object]] = []
    w.copy_text = copied.append
    w.paste_text = lambda text, hwnd: pasted.append((text, hwnd))

    w.open_review("first draft", 99)
    w._text_edit.setPlainText("edited text")
    w._on_copy_clicked()
    assert copied == ["edited text"]
    assert w._btn_copy.text() == tr("widget.review.copied")

    w._on_paste_clicked()
    assert pasted == [("edited text", 99)]
    assert w._view == "compact"


def test_widget_reopen_review_and_escape_closes(qapp, glass_widget):
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QKeyEvent

    w = glass_widget
    w.open_review("text", None)
    assert w._view == "review"
    assert w.width() == 500 and w.height() == 304
    event = QKeyEvent(QKeyEvent.Type.KeyPress, Qt.Key.Key_Escape, Qt.KeyboardModifier.NoModifier)
    w.keyPressEvent(event)
    assert w._view == "compact"
    assert w.width() == 372 and w.height() == 108


def test_widget_state_transitions_and_error_flash(qapp, glass_widget):
    w = glass_widget
    w.open_review("text", None)
    w.on_state("listening")
    qapp.processEvents()
    assert w._view == "compact"
    assert w._display_state() == "listening"

    w.on_state("transcribing")
    qapp.processEvents()
    assert w._display_state() == "transcribing"

    w.on_state("error")
    w.on_state("idle")
    qapp.processEvents()
    assert w._display_state() == "error"  # flash persists briefly
    w._error_until = 0.0
    assert w._display_state() == "idle"


def test_widget_live_microphone_levels_drive_engine(qapp, glass_widget):
    w = glass_widget
    w.on_state("listening")
    qapp.processEvents()
    assert w._levels_seen is False
    w.set_audio_levels(0.6, 0.4)  # safe from the audio thread
    qapp.processEvents()
    assert w._levels_seen is True
    assert w._engine.audio_peak == pytest.approx(0.6)
    assert w._engine.audio_rms == pytest.approx(0.4)
    # Synthetic fallback must not overwrite live levels while listening.
    w._anim_tick()
    assert w._engine.audio_peak == pytest.approx(0.6)
    # Leaving the listening state resets the glow/bars.
    w.on_state("transcribing")
    qapp.processEvents()
    assert w._engine.audio_peak == 0.0 and w._engine.audio_rms == 0.0


def test_widget_mic_click_triggers_on_release_not_double(qapp, glass_widget):
    from PySide6.QtCore import QPointF, Qt
    from PySide6.QtGui import QMouseEvent

    w = glass_widget
    calls: list[int] = []
    w.trigger = lambda: calls.append(1)
    pos = QPointF(54, 54)
    gpos = QPointF(54, 54)
    press = QMouseEvent(QMouseEvent.Type.MouseButtonPress, pos, gpos, Qt.MouseButton.LeftButton,
                        Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)
    release = QMouseEvent(QMouseEvent.Type.MouseButtonRelease, pos, gpos, Qt.MouseButton.LeftButton,
                          Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier)
    w.mousePressEvent(press)
    assert calls == []
    w.mouseReleaseEvent(release)
    assert calls == [1]
