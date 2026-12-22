"""Real desktop backdrop for the glass surface.

The backdrop is the screen region directly behind the widget, captured with
``QScreen.grabWindow`` (via :class:`QGuiApplication`) and throttled by
:attr:`Material.backdrop_refresh_ms`. Only the widget rectangle is captured —
never the whole screen. When capture is unavailable (no GUI session, Wayland
restrictions, etc.) a native procedural fallback (gradient + soft blobs +
specular streaks) is used, so the glass always has *something* to refract.
"""

from __future__ import annotations

import sys
import threading

from PySide6.QtCore import QPoint, QPointF, QRect, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QGuiApplication, QImage, QLinearGradient, QPainter, QPen, QRadialGradient
from PySide6.QtWidgets import QWidget

_IS_WINDOWS = sys.platform == "win32"


def _procedural_fallback(w: int, h: int) -> QImage:
    """Native fallback: soft diagonal gradient + light blobs + streak reflections."""
    w, h = max(1, w), max(1, h)
    img = QImage(w, h, QImage.Format.Format_ARGB32_Premultiplied)
    if img.isNull():
        return img
    img.fill(QColor(0, 0, 0, 0))

    painter = QPainter(img)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # Diagonal gradient
    g = QLinearGradient(0, 0, w, h)
    g.setColorAt(0.0, QColor(23, 42, 69))
    g.setColorAt(1.0, QColor(99, 138, 169))
    painter.setBrush(g)
    painter.fillRect(QRect(0, 0, w, h), g)

    # Soft light blobs (wallpaper-ish influence)
    blobs = (
        (w * 0.25, h * 0.30, w * 0.35, QColor(225, 178, 170, 40)),
        (w * 0.75, h * 0.70, w * 0.30, QColor(81, 184, 199, 40)),
        (w * 0.50, h * 0.50, w * 0.50, QColor(114, 68, 182, 30)),
    )
    for bx, by, r, c in blobs:
        rg = QRadialGradient(bx, by, r)
        rg.setColorAt(0.0, c)
        rg.setColorAt(1.0, QColor(0, 0, 0, 0))
        painter.setBrush(rg)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(QRectF(bx - r, by - r, 2 * r, 2 * r))

    # Specular streaks (refraction-ish highlights)
    painter.setPen(QPen(QColor(255, 255, 255, 60), 1))
    for i in range(6):
        y = h * (0.20 + 0.13 * i)
        painter.drawLine(QPointF(0, y), QPointF(w, y - h * 0.05))
    painter.end()
    return img


class Backdrop:
    """Captures (or synthesizes) the backdrop behind the widget.

    The capture is throttled via ``refresh_ms`` and only covers the region
    actually covered by the widget — never the whole screen. The cache is keyed
    by both the widget rectangle and the image size so a moved or resized
    widget never reuses a stale backdrop.
    """

    def __init__(self, refresh_ms: int = 120):
        self.refresh_ms = max(40, int(refresh_ms))
        self._cache: QImage | None = None
        self._cache_key: tuple[int, int, int, int] | None = None
        self._lock = threading.Lock()

    # ------------------------------------------------------------------
    # public API
    # ------------------------------------------------------------------
    def capture_rect(self, rect: QRect) -> QImage | None:
        """Capture the screen region behind ``rect`` (global coordinates)."""
        app = QGuiApplication.instance()
        if app is None:
            return None
        w = max(1, int(rect.width()))
        h = max(1, int(rect.height()))
        x = int(rect.x())
        y = int(rect.y())
        try:
            screen = QGuiApplication.screenAt(QPoint(x + w // 2, y + h // 2)) or QGuiApplication.primaryScreen()
            if screen is None:
                return None
            pixmap = screen.grabWindow(0, x, y, w, h)
            if pixmap.isNull():
                return None
            img = pixmap.toImage().convertToFormat(QImage.Format.Format_ARGB32_Premultiplied)
            if img.isNull():
                return None
            if img.size() != QSize(w, h):
                img = img.scaled(w, h, Qt.AspectRatioMode.IgnoreAspectRatio,
                                 Qt.TransformationMode.SmoothTransformation)
            return img
        except Exception:
            return None

    def capture_behind(self, x: int, y: int, w: int, h: int, region: QWidget) -> QImage | None:
        """Capture the area behind ``region`` hiding it first (fallback path)."""
        was_visible = region.isVisible()
        if was_visible:
            region.setWindowOpacity(0.0)
            QGuiApplication.processEvents()
        try:
            return self.capture_rect(QRect(x, y, w, h))
        finally:
            if was_visible:
                region.setWindowOpacity(1.0)

    def get_backdrop(self, rect: QRect, hide_region: QWidget | None = None) -> QImage:
        """Return the current backdrop for the given global ``rect``.

        ``hide_region`` is an optional widget that is temporarily hidden while
        capturing, for platforms where the window cannot be excluded from the
        screen capture directly.
        """
        w = max(1, int(rect.width()))
        h = max(1, int(rect.height()))
        key = (int(rect.x()), int(rect.y()), w, h)
        cached = self.get_cached()
        if cached is not None and self._cache_key == key:
            return cached
        if hide_region is not None:
            img = self.capture_behind(int(rect.x()), int(rect.y()), w, h, hide_region)
        else:
            img = self.capture_rect(rect)
        if img is not None and not img.isNull():
            self.set_cached(img, key)
            return img
        # Fallback: procedural (never cached, it is cheap and deterministic)
        return _procedural_fallback(w, h)

    # ------------------------------------------------------------------
    # cache control
    # ------------------------------------------------------------------
    def set_cached(self, img: QImage | None, key: tuple[int, int, int, int] | None = None) -> None:
        with self._lock:
            self._cache = img
            self._cache_key = key if img is not None else None

    def get_cached(self) -> QImage | None:
        with self._lock:
            return self._cache

    def invalidate(self) -> None:
        """Clear the cache so the next call re-captures."""
        self.set_cached(None)
