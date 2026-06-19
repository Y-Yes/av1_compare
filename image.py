from __future__ import annotations
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

class FrameLabeler:
    """Handles visual composition of screenshot annotations and metadata overlays."""

    _FONT_PATHS = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "C:/Windows/Fonts/arialbd.ttf",
    ]

    def __init__(
        self,
        bar_height: int = 60,
        font_size: int = 19,
        position: str = "top",
    ) -> None:
        self.bar_height = bar_height
        self.font_size = font_size
        self.position = position
        self._font_cache: dict[int, ImageFont.FreeTypeFont] = {}

    def _get_font(self, size: int) -> ImageFont.FreeTypeFont:
        if size not in self._font_cache:
            font = ImageFont.load_default()
            for path in self._FONT_PATHS:
                if os.path.exists(path):
                    try:
                        font = ImageFont.truetype(path, size)
                        break
                    except Exception:
                        continue
            self._font_cache[size] = font
        return self._font_cache[size]

    def apply(
        self,
        src: Path,
        dst: Path,
        line1: str,
        line2: str,
        accent: tuple[int, int, int],
    ) -> None:
        """Add a label bar to *src* and write the result to *dst*."""
        img = Image.open(src).convert("RGB")
        w, h = img.size

        canvas = Image.new("RGB", (w, h + self.bar_height))

        if self.position == "top":
            canvas.paste(img, (0, self.bar_height))
            bar_y = 0
        else:
            canvas.paste(img, (0, 0))
            bar_y = h

        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, bar_y, w, bar_y + self.bar_height], fill=(18, 18, 18))
        draw.rectangle([0, bar_y, 5, bar_y + self.bar_height], fill=accent)
        draw.text(
            (14, bar_y + 6), line1,
            font=self._get_font(self.font_size),
            fill=(255, 255, 255),
        )
        draw.text(
            (14, bar_y + 32), line2,
            font=self._get_font(max(12, self.font_size - 4)),
            fill=(170, 170, 170),
        )
        canvas.save(dst)