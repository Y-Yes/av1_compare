from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Optional
from av1_compare.config import SERIES_COLORS, DEFAULT_ACCENT

@dataclass
class EncodingVariant:
    """A single encoding configuration to be compared."""

    label: str
    vf_filter: Optional[str]
    crf: int
    svt_preset: int
    extra_svt_params: Optional[str] = None

    @property
    def series(self) -> str:
        """Single-character group identifier taken from the start of the label."""
        return self.label.strip()[0] if self.label.strip() else "A"

    @property
    def accent_color(self) -> tuple[int, int, int]:
        return SERIES_COLORS.get(self.series, DEFAULT_ACCENT)

    @property
    def safe_label(self) -> str:
        """Filesystem-safe version of the label (no spaces or special chars)."""
        raw = "".join(c if c.isalnum() else "_" for c in self.label).strip("_")
        return "_".join(part for part in raw.split("_") if part)

    @property
    def svt_params_string(self) -> str:
        base = "tune=0"
        return f"{base}:{self.extra_svt_params}" if self.extra_svt_params else base


@dataclass
class VideoInfo:
    """Metadata for a video file."""

    path: Path
    duration: float
    width: int
    height: int

    @property
    def size_mb(self) -> float:
        return self.path.stat().st_size / 1_048_576

    def __str__(self) -> str:
        return (
            f"{self.path.name}  "
            f"{self.width}×{self.height}  "
            f"{self.duration:.1f}s  "
            f"{self.size_mb:.1f} MB"
        )