#Configuration settings and constants for the AV1 comparison tool.

# ══════════════════════════════════════════════════════════════════════════════
# VARIANTS — edit this list to define what you want to compare.
# Tuple layout: (label, vf_filter, crf, svt_preset, extra_svt_params)
# ══════════════════════════════════════════════════════════════════════════════
DEFAULT_VARIANTS: list[tuple] = [
    # ── No denoising — CRF quality sweep ──────────────────────────────────
    ("A  No denoise  CRF 28  P2", None,              28, 2, None),
    ("A  No denoise  CRF 30  P2", None,              30, 2, None),
    ("A  No denoise  CRF 32  P2", None,              32, 2, None),
    ("A  No denoise  CRF 36  P2", None,              36, 2, None),

    # ── Light spatial denoising ────────────────────────────────────────────
    ("B  hqdn3d light  CRF 28  P2", "hqdn3d=2:2:4:3", 28, 2, None),
    ("B  hqdn3d light  CRF 32  P2", "hqdn3d=2:2:4:3", 32, 2, None),
]

# Accent bar colors per label series (first character of label)
SERIES_COLORS: dict[str, tuple[int, int, int]] = {
    "A": (210,  60,  60),
    "B": ( 50, 150, 230),
    "C": ( 50, 200, 100),
    "D": (220, 160,  30),
    "E": (160,  80, 220),
}
DEFAULT_ACCENT: tuple[int, int, int] = (140, 140, 140)