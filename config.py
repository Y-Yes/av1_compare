from av1_compare.models import EncodingVariant

# ══════════════════════════════════════════════════════════════════════════════
# VARIANTS — Edit parameters, labels auto-generate!
# Layout: (banner color, description, crf, preset, vf_filter, extra_svt_params)
# ══════════════════════════════════════════════════════════════════════════════
DEFAULT_VARIANTS: list[EncodingVariant] = [
    # ── No denoising ──────────────────────────────────
    EncodingVariant("A", "No denoise", 28, 2),
    EncodingVariant("A", "No denoise", 30, 2),
    EncodingVariant("A", "No denoise", 32, 2),
    EncodingVariant("A", "No denoise", 36, 2),

    # ── Light spatial denoising ────────────────────────
    EncodingVariant("B", "hqdn3d light", 28, 2, vf_filter="hqdn3d=2:2:4:3"),
    EncodingVariant("B", "hqdn3d light", 32, 2, vf_filter="hqdn3d=2:2:4:3"),
]

# Accent bar colors
SERIES_COLORS: dict[str, tuple[int, int, int]] = {
    "A": (210,  60,  60),
    "B": ( 50, 150, 230),
    "C": ( 50, 200, 100),
    "D": (220, 160,  30),
    "E": (160,  80, 220),
}
DEFAULT_ACCENT: tuple[int, int, int] = (140, 140, 140)