from av1_compare.models import EncodingVariant

# ══════════════════════════════════════════════════════════════════════════════
# VARIANTS
# ══════════════════════════════════════════════════════════════════════════════
DEFAULT_VARIANTS: list[EncodingVariant] = [
    # ── No denoising ──────────────────────────────────
    EncodingVariant("A", "No denoise", 28, 2),
    EncodingVariant("A", "No denoise", 30, 2),
    EncodingVariant("A", "No denoise", 32, 2),
    EncodingVariant("A", "No denoise", 36, 2),
    EncodingVariant("A", "No denoise", 52, 2),

    # ── Light spatial denoising ────────────────────────
    EncodingVariant("B", "hqdn3d light", 28, 2, vf_filter="hqdn3d=2:2:4:3"),
    EncodingVariant("B", "hqdn3d light", 32, 2, vf_filter="hqdn3d=2:2:4:3"),
]