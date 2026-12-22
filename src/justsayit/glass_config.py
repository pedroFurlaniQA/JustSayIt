"""Liquid Glass Material Engine — configuration (all visual properties centralized).

Every number that shapes the glass surface lives here: material opacity,
backdrop blur, refraction strength, glass thickness, specular highlights,
ambient shadow, edge distortion, chromatic dispersion and the reactive
switches (cursor / audio). The widget reads a single :class:`Material`
instance, so the look can be tuned from one place (and persisted to
``config.json`` under the ``glass`` key).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, fields
from typing import Any


@dataclass
class Material:
    """Centralized liquid-glass material properties."""

    # --- optical body ---------------------------------------------------
    material_opacity: float = 0.65  # 0.0 (invisible) .. 1.0 (opaque)
    backdrop_blur: float = 12.0  # px
    refraction_strength: float = 0.18  # 0.0 .. 1.0
    glass_thickness: float = 4.0  # px, perceived optical edge thickness
    edge_distortion: float = 0.10  # 0.0 .. 1.0
    chromatic_dispersion: float = 0.05  # 0.0 .. 1.0

    # --- lighting --------------------------------------------------------
    specular_intensity: float = 0.8  # 0.0 .. 1.0
    ambient_shadow: float = 0.3  # 0.0 .. 1.0
    cursor_reactive: bool = True
    audio_reactive: bool = True

    # --- colours ---------------------------------------------------------
    tint_dark: tuple[int, int, int] = (27, 39, 56)  # ink tint over backdrop
    tint_light: tuple[int, int, int] = (239, 245, 250)  # light tint
    rim_color: tuple[int, int, int] = (255, 255, 255)

    # --- state glows (idle, listening, transcribing, error, success) ------
    glow: dict[str, tuple[int, int, int]] = field(
        default_factory=lambda: {
            "idle": (120, 169, 223),
            "listening": (105, 183, 255),
            "transcribing": (170, 130, 255),
            "error": (240, 120, 120),
            "success": (87, 220, 167),
        }
    )

    # --- timing (ms) ------------------------------------------------------
    backdrop_refresh_ms: int = 120  # throttled backdrop capture rate
    frame_budget_ms: float = 16.0  # target frame time (60 fps)
    state_fade_ms: int = 240  # smooth transition between states

    # ------------------------------------------------------------------
    def clamp(self) -> Material:
        """Sanitize every float into its sane range (in place + return self)."""
        self.material_opacity = _clamp(self.material_opacity, 0.05, 1.0)
        self.backdrop_blur = _clamp(self.backdrop_blur, 0.0, 48.0)
        self.refraction_strength = _clamp(self.refraction_strength, 0.0, 1.0)
        self.glass_thickness = _clamp(self.glass_thickness, 0.0, 24.0)
        self.edge_distortion = _clamp(self.edge_distortion, 0.0, 1.0)
        self.chromatic_dispersion = _clamp(self.chromatic_dispersion, 0.0, 0.5)
        self.specular_intensity = _clamp(self.specular_intensity, 0.0, 1.0)
        self.ambient_shadow = _clamp(self.ambient_shadow, 0.0, 1.0)
        self.backdrop_refresh_ms = max(40, int(self.backdrop_refresh_ms))
        self.frame_budget_ms = max(8.0, float(self.frame_budget_ms))
        self.state_fade_ms = max(0, int(self.state_fade_ms))
        self.cursor_reactive = bool(self.cursor_reactive)
        self.audio_reactive = bool(self.audio_reactive)
        return self

    def to_dict(self) -> dict[str, Any]:
        """Plain dict for config.json persistence (glass key)."""
        data = asdict(self)
        data["tint_dark"] = list(self.tint_dark)
        data["tint_light"] = list(self.tint_light)
        data["rim_color"] = list(self.rim_color)
        for key in ("glow",):
            data[key] = {k: list(v) for k, v in self.glow.items()}
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> Material:
        """Build from the ``glass`` section of config.json (tolerant)."""
        mat = cls()
        if not isinstance(data, dict):
            return mat.clamp()
        valid = {f.name for f in fields(cls)}
        for key, value in data.items():
            if key not in valid:
                continue
            if key == "glow" and isinstance(value, dict):
                merged = dict(mat.glow)
                for state, colour in value.items():
                    try:
                        merged[str(state)] = tuple(int(c) for c in colour)
                    except (TypeError, ValueError):
                        continue
                mat.glow = merged
            elif key in ("tint_dark", "tint_light", "rim_color") and isinstance(value, (list, tuple)):
                try:
                    setattr(mat, key, tuple(int(c) for c in value))
                except (TypeError, ValueError):
                    pass
            elif isinstance(value, (int, float, bool)):
                setattr(mat, key, value)
        return mat.clamp()


def _clamp(value: float, low: float, high: float) -> float:
    try:
        v = float(value)
    except (TypeError, ValueError):
        return low
    return max(low, min(high, v))


def glass_from_config(cfg: dict[str, Any]) -> Material:
    """Extract the ``glass`` material block from a JustSayIt config dict."""
    return Material.from_dict(cfg.get("glass"))
