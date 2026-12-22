"""Liquid Glass Material Engine — core implementation.

Renders the liquid-glass surface using pure QPainter (no OpenGL context
required, so it works reliably with PyInstaller). Glass surface properties
live in :class:`Material` (centralized in ``glass_config``).

Real desktop backdrop behind the widget is captured via :class:`Backdrop`
(the screen region behind the widget only, throttled) with a native procedural
fallback when capture is unavailable.

GLSL shader sources are provided here (``VERTEX_SHADER_SOURCE`` /
``FRAGMENT_SHADER_SOURCE``) so the surface can be ported to QML/Qt Quick
shaders where an OpenGL context is available.
"""

from __future__ import annotations

import math

from PySide6.QtCore import QPointF, QRect, QRectF, QSize, Qt
from PySide6.QtGui import (
    QColor,
    QImage,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
    QRadialGradient,
)
from PySide6.QtWidgets import (
    QGraphicsBlurEffect,
    QGraphicsPixmapItem,
    QGraphicsScene,
    QWidget,
)

from .backdrop import Backdrop, _procedural_fallback
from .glass_config import Material

# ---------------------------------------------------------------------------
# GLSL shader sources (for QML / Qt Quick ports where OpenGL is available)
# ---------------------------------------------------------------------------

VERTEX_SHADER_SOURCE = """
#version 330 core
layout(location = 0) in vec2 aPos;
layout(location = 1) in vec2 aTexCoord;

out vec2 vTexCoord;

uniform mat4 projection;
uniform mat4 view;

void main() {
    gl_Position = projection * view * vec4(aPos, 0.0, 1.0);
    vTexCoord = aTexCoord;
}
"""

FRAGMENT_SHADER_SOURCE = """
#version 330 core
in vec2 vTexCoord;
out vec4 fragColor;

uniform sampler2D backdropTexture;
uniform float opacity;
uniform float blurRadius;
uniform float refractionStrength;
uniform float glassThickness;
uniform vec2 resolution;
uniform float time;
uniform vec2 cursorPos;
uniform float audioPeak;
uniform bool audioReactive;
uniform float chromatic_dispersion;
uniform bool cursor_reactive;

void main() {
    vec2 uv = vTexCoord;

    // Cursor-reactive distortion
    float distortion = 0.0;
    vec2 dir = vec2(0.0);
    if (cursorPos != vec2(0.0)) {
        dir = uv - cursorPos / resolution;
        float d = length(dir);
        distortion = smoothstep(0.3, 0.0, d) * 0.02;
    }

    // Chromatic dispersion
    vec3 color;
    float disp = refractionStrength * chromatic_dispersion;
    color.r = texture(backdropTexture, uv + vec2(disp, 0.0)).r;
    color.g = texture(backdropTexture, uv).g;
    color.b = texture(backdropTexture, uv - vec2(disp, 0.0)).b;

    // Refraction displacement
    vec2 distortedUv = uv + dir * distortion * refractionStrength;
    vec4 refracted = texture(backdropTexture, distortedUv);

    // Audio-reactive intensity
    float audioFactor = 1.0;
    if (audioReactive) {
        audioFactor = 0.7 + 0.3 * sin(time * 3.0 + audioPeak * 6.28);
    }

    vec4 glass = refracted * vec4(color * 0.8 + vec3(0.1), 1.0) * audioFactor;
    glass.a = opacity;

    // Edge highlight (thickness effect)
    float edge = length(uv - 0.5);
    float edgeDist = smoothstep(0.45, 0.5, edge);
    vec4 edgeRefraction = texture(backdropTexture, uv + dir * edgeDist * refractionStrength * 0.5);
    float edgeGlow = pow(1.0 - edge, 3.0) * glassThickness * 0.1;
    glass.rgb += edgeGlow * refracted.rgb;

    // Ambient shadow
    float ambient = 0.3 + 0.2 * fract(sin(uv * 5.0 + time * 0.5));
    glass.rgb *= ambient;

    fragColor = glass;
}
"""


# ---------------------------------------------------------------------------
# Renderer: builds a QImage of the glass surface over a rect
# ---------------------------------------------------------------------------

def _corner_radius(w: int, h: int) -> float:
    return float(max(8, min(34, min(w, h) // 3)))


def _blur_backdrop(backdrop: QImage, w: int, h: int, radius: float) -> QImage:
    """Scale ``backdrop`` to ``w`` x ``h`` and blur it with Qt's C++ blur."""
    if backdrop is None or backdrop.isNull():
        return _procedural_fallback(w, h)

    src = backdrop
    if src.size() != QSize(w, h):
        src = src.scaled(w, h, Qt.AspectRatioMode.IgnoreAspectRatio,
                         Qt.TransformationMode.SmoothTransformation)

    scene = QGraphicsScene()
    scene.setSceneRect(0, 0, w, h)
    item = QGraphicsPixmapItem(QPixmap.fromImage(src))
    item.setPos(0, 0)
    if radius > 0:
        effect = QGraphicsBlurEffect()
        effect.setBlurRadius(radius)
        effect.setBlurHints(QGraphicsBlurEffect.BlurHint.QualityHint)
        item.setGraphicsEffect(effect)
    scene.addItem(item)

    out = QImage(w, h, QImage.Format.Format_ARGB32_Premultiplied)
    out.fill(QColor(0, 0, 0, 0))
    painter = QPainter(out)
    scene.render(painter, QRectF(0, 0, w, h), QRectF(0, 0, w, h))
    painter.end()
    return out


def render_glass_image(
    rect: QRect,
    material: Material,
    state: str,
    cursor_pos: QPointF,
    audio_peak: float,
    audio_rms: float,
    backdrop: QImage,
) -> QImage:
    """Render the glass surface for ``rect`` with ``material`` over ``backdrop``.

    ``rect`` is the local surface rectangle (origin at 0,0); ``cursor_pos`` is
    in the same local coordinate space. ``backdrop`` may be ``None`` to use the
    procedural fallback.
    """
    w = max(1, int(rect.width()))
    h = max(1, int(rect.height()))

    # --- 1. Blur the backdrop (Qt blur effect, C++ speed) --------------------
    blurred = _blur_backdrop(backdrop, w, h, material.backdrop_blur)

    # --- 2. Compose glass surface ------------------------------------------
    img = QImage(w, h, QImage.Format.Format_ARGB32_Premultiplied)
    if img.isNull():
        return img
    img.fill(QColor(0, 0, 0, 0))

    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)

    corner = _corner_radius(w, h)
    glass_path = QPainterPath()
    glass_path.addRoundedRect(QRectF(0, 0, w, h), corner, corner)

    # Draw blurred backdrop inside the glass shape only (transparent corners).
    p.setClipPath(glass_path)
    p.drawImage(QRectF(0, 0, w, h), blurred, QRectF(blurred.rect()))
    p.setClipping(False)

    # --- 3. Dark ink tint at material opacity + light sheen on top -----------
    opacity = max(0.0, min(1.0, float(material.material_opacity)))
    dark = material.tint_dark
    p.fillPath(glass_path, QColor(dark[0], dark[1], dark[2], int(round(opacity * 255))))

    light = material.tint_light
    sheen = QLinearGradient(QPointF(0, 0), QPointF(0, h))
    sheen.setColorAt(0.0, QColor(light[0], light[1], light[2], int(round(46 * opacity))))
    sheen.setColorAt(0.45, QColor(light[0], light[1], light[2], int(round(10 * opacity))))
    sheen.setColorAt(1.0, QColor(light[0], light[1], light[2], 0))
    p.fillPath(glass_path, sheen)

    # --- 4. Edge bands (optical thickness / rim) -----------------------------
    rim_c = material.rim_color
    rim = QLinearGradient(QPointF(0, 0), QPointF(w, h))
    rim.setColorAt(0.0, QColor(rim_c[0], rim_c[1], rim_c[2], 230))
    rim.setColorAt(0.5, QColor(rim_c[0], rim_c[1], rim_c[2], 70))
    rim.setColorAt(1.0, QColor(rim_c[0], rim_c[1], rim_c[2], 190))
    p.setPen(QPen(rim, max(1.0, material.glass_thickness / 2 + 0.5)))
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.drawPath(glass_path)

    inset = max(1.5, material.glass_thickness)
    if w > 2 * inset and h > 2 * inset:
        p.setPen(QPen(QColor(255, 255, 255, 52), max(0.5, material.glass_thickness / 3)))
        p.drawRoundedRect(
            QRectF(inset, inset, w - 2 * inset, h - 2 * inset),
            max(corner - inset, 4), max(corner - inset, 4),
        )

    # --- 5. Refraction bands: displaced backdrop samples ---------------------
    bands = 6
    for i in range(bands):
        d = material.refraction_strength * 9.0 * (1.0 - i / bands)
        if d <= 0.05:
            continue
        outer = QRectF(d, d, w - 2 * d, h - 2 * d)
        if outer.width() <= 0 or outer.height() <= 0:
            break
        inner = QRectF(d + 0.75, d + 0.75, w - 2 * d - 1.5, h - 2 * d - 1.5)
        band_path = QPainterPath()
        band_path.addRoundedRect(outer, max(corner - i, 2), max(corner - i, 2))
        inner_path = QPainterPath()
        inner_path.addRoundedRect(inner, max(corner - i - 1, 2), max(corner - i - 1, 2))
        diff_path = band_path.subtracted(inner_path)

        # Shifted backdrop copy masked to the edge band to approximate refraction
        shifted = QImage(w, h, QImage.Format.Format_ARGB32_Premultiplied)
        shifted.fill(QColor(0, 0, 0, 0))
        sp = QPainter(shifted)
        sp.setClipPath(diff_path)
        sp.drawImage(QRectF(0, 0, w, h), blurred, QRectF(-d, -d, w + 2 * d, h + 2 * d))
        sp.setOpacity(0.55)
        sp.end()
        p.drawImage(QRectF(0, 0, w, h), shifted, QRectF(shifted.rect()))

    # --- 6. Cursor-reactive specular radial highlight ------------------------
    glow_color = material.glow.get(state, material.glow["idle"])
    if material.cursor_reactive and cursor_pos is not None:
        cx = max(0.0, min(float(w - 1), cursor_pos.x()))
        cy = max(0.0, min(float(h - 1), cursor_pos.y()))
        radial = QRadialGradient(QPointF(cx, cy), w * 0.55)
        spec_alpha = int(round((34 + audio_peak * 90) * material.specular_intensity))
        radial.setColorAt(0.0, QColor(255, 255, 255, max(0, min(255, spec_alpha))))
        tint_a = int(round((26 + audio_peak * 60) * material.specular_intensity))
        radial.setColorAt(0.35, QColor(glow_color[0], glow_color[1], glow_color[2], max(0, min(255, tint_a))))
        radial.setColorAt(1.0, QColor(glow_color[0], glow_color[1], glow_color[2], 0))
        p.save()
        p.setClipPath(glass_path)
        p.fillPath(glass_path, radial)
        p.restore()

    # --- 7. Audio-reactive illumination (peak/rms modulation) ---------------
    if material.audio_reactive and (audio_peak > 0 or audio_rms > 0):
        intensity = max(0.0, min(1.0, audio_peak))
        if audio_rms > 0:
            intensity = max(intensity, math.sqrt(max(0.0, min(1.0, audio_rms))))

        glow = QRadialGradient(QPointF(w * 0.5, h * 0.5), max(w, h) * 0.55)
        glow.setColorAt(0.0, QColor(glow_color[0], glow_color[1], glow_color[2],
                                    int(round(255 * intensity * 0.18))))
        glow.setColorAt(1.0, QColor(glow_color[0], glow_color[1], glow_color[2], 0))
        p.save()
        p.setClipPath(glass_path)
        p.fillPath(glass_path, glow)
        p.restore()

    # --- 8. Ambient shadow at the bottom, inside the glass --------------------
    shadow_alpha = int(round(255 * material.ambient_shadow * 0.35))
    if shadow_alpha > 0:
        shadow = QLinearGradient(QPointF(0, h * 0.45), QPointF(0, h))
        shadow.setColorAt(0.0, QColor(0, 0, 0, 0))
        shadow.setColorAt(1.0, QColor(0, 0, 0, shadow_alpha))
        p.save()
        p.setClipPath(glass_path)
        p.fillPath(glass_path, shadow)
        p.restore()

    p.end()
    return img


# ---------------------------------------------------------------------------
# MaterialEngine — manages backend state and renders surfaces on demand
# ---------------------------------------------------------------------------

class MaterialEngine:
    """Manages the material state, backdrop capture, cursor/audio levels.

    The widget calls :meth:`surface_image` to obtain the current glass surface
    ``QImage`` for repainting.
    """

    def __init__(self, properties: Material | None = None):
        self._props = (properties or Material()).clamp()
        self._backdrop = Backdrop(refresh_ms=self._props.backdrop_refresh_ms)
        self._state = "idle"
        self._cursor_pos = QPointF(0, 0)
        self._audio_peak = 0.0
        self._audio_rms = 0.0
        self._running = False

    @property
    def material(self) -> Material:
        return self._props

    @material.setter
    def material(self, value: Material) -> None:
        self._props = value.clamp()
        self._backdrop.refresh_ms = self._props.backdrop_refresh_ms

    @property
    def state(self) -> str:
        return self._state

    @state.setter
    def state(self, value: str) -> None:
        self._state = value

    @property
    def cursor_pos(self) -> QPointF:
        return self._cursor_pos

    @cursor_pos.setter
    def cursor_pos(self, value: QPointF) -> None:
        self._cursor_pos = value

    @property
    def audio_peak(self) -> float:
        return self._audio_peak

    @property
    def audio_rms(self) -> float:
        return self._audio_rms

    def set_audio_levels(self, peak: float, rms: float) -> None:
        self._audio_peak = max(0.0, min(1.0, peak))
        self._audio_rms = max(0.0, min(1.0, rms))

    def set_cursor_position(self, pos: QPointF) -> None:
        self._cursor_pos = pos

    def surface_image(self, rect: QRect, hide_region: QWidget | None = None) -> QImage:
        """Return a QImage of the glass surface for the global ``rect``.

        The desktop behind ``rect`` is captured (or synthesized), then rendered
        with the cursor position translated into local surface coordinates.
        """
        local = QRect(0, 0, max(1, rect.width()), max(1, rect.height()))
        backdrop = self._backdrop.get_backdrop(rect, hide_region=hide_region)
        cursor_local = QPointF(
            self._cursor_pos.x() - rect.x(),
            self._cursor_pos.y() - rect.y(),
        )
        return render_glass_image(
            local, self._props, self._state, cursor_local,
            self._audio_peak, self._audio_rms, backdrop,
        )

    def refresh_backdrop(self, rect: QRect, hide_region: QWidget | None = None) -> QImage:
        """Drop the cached backdrop and capture ``rect`` again.

        Call this from a timer (never from ``paintEvent``): when ``hide_region``
        is given the widget is briefly hidden while capturing.
        """
        self._backdrop.invalidate()
        return self._backdrop.get_backdrop(rect, hide_region=hide_region)

    def invalidate_backdrop(self) -> None:
        self._backdrop.invalidate()

    def start(self) -> None:
        self._running = True

    def stop(self) -> None:
        self._running = False

    def cleanup(self) -> None:
        self.stop()
        self._backdrop.invalidate()


def create_material_window(parent: QWidget, properties: Material | None = None) -> MaterialEngine:
    """Factory to create a MaterialEngine integrated with ``parent`` QWidget."""
    return MaterialEngine(properties)


# ---------------------------------------------------------------------------
# Minimal smoke test (headless-ish: works without visible OpenGL)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys

    from PySide6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication(sys.argv)

    class DummyParent(QWidget):
        def __init__(self):
            super().__init__()
            self.resize(400, 300)

    parent = DummyParent()
    props = Material(
        material_opacity=0.65,
        backdrop_blur=12.0,
        refraction_strength=0.18,
        glass_thickness=4.0,
        edge_distortion=0.1,
        chromatic_dispersion=0.05,
        specular_intensity=0.8,
        ambient_shadow=0.3,
        cursor_reactive=True,
        audio_reactive=True,
    )

    engine = create_material_window(parent, props)
    rect = QRect(0, 0, 400, 300)

    try:
        for i in range(20):
            engine.set_audio_levels(0.1 + i * 0.04, 0.05 + i * 0.02)
            engine.set_cursor_position(QPointF(parent.width() // 2, parent.height() // 2))
            engine.state = "listening" if i > 5 else "idle"
            img = engine.surface_image(rect)
            assert not img.isNull()
            assert img.width() == 400
            app.processEvents()
    except KeyboardInterrupt:
        pass
    finally:
        engine.cleanup()

    sys.exit(app.exec())
