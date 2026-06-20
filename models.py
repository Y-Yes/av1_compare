from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

# Constants moved here to resolve circular dependency
SERIES_COLORS: dict[str, tuple[int, int, int]] = {
    "A": (210,  60,  60),
    "B": ( 50, 150, 230),
    "C": ( 50, 200, 100),
    "D": (220, 160,  30),
    "E": (160,  80, 220),
}
DEFAULT_ACCENT: tuple[int, int, int] = (140, 140, 140)

@dataclass
class EncodingVariant:
    """A single encoding configuration to be compared."""
    series_id: str
    description: str
    crf: int
    svt_preset: int
    vf_filter: Optional[str] = None
    extra_svt_params: Optional[str] = None
    pix_fmt: Optional[str] = None

    @property
    def label(self) -> str:
        return f"{self.series_id} {self.description} CRF {self.crf} P{self.svt_preset}"

    @property
    def series(self) -> str:
        return self.series_id

    @property
    def accent_color(self) -> tuple[int, int, int]:
        return SERIES_COLORS.get(self.series, DEFAULT_ACCENT)

    @property
    def safe_label(self) -> str:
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
        return f"{self.path.name} {self.width}×{self.height} {self.duration:.1f}s {self.size_mb:.1f} MB"