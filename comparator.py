from __future__ import annotations
import shutil
import time
from pathlib import Path
from typing import Optional
from av1_compare.models import EncodingVariant, VideoInfo
from av1_compare.ffmpeg import FFmpegRunner, SegmentExtractor
from av1_compare.image import FrameLabeler

class EncodingComparator:
    #Manages the lifecycle loop: extracts segments, runs encoders, captures, and maps frames.

    def __init__(
        self,
        variants: list[EncodingVariant],
        frames: int = 20,
        label_position: str = "top",
    ) -> None:
        self.variants = variants
        self.frames = frames
        self._runner = FFmpegRunner()
        self._labeler = FrameLabeler(position=label_position)
        self._extractor = SegmentExtractor(self._runner)

    def run(
        self,
        input_path: Path,
        start: float,
        duration: int,
        output_dir: Path,
    ) -> None:
        self._runner.check_dependencies()

        tmp = output_dir / "tmp"
        tmp.mkdir(parents=True)

        try:
            segment = self._extractor.extract(
                input_path, tmp / "segment.mkv", start, duration
            )
            self._print_header(input_path, segment, start, duration, output_dir)

            for idx, variant in enumerate(self.variants):
                self._process_variant(idx, variant, segment, tmp, output_dir)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

        self._print_footer(output_dir)

    def _calculate_fps(self, duration: float) -> float:
        return self.frames / duration if duration > 0 else 1.0

    def _process_variant(
        self,
        idx: int,
        variant: EncodingVariant,
        segment: VideoInfo,
        tmp: Path,
        output_dir: Path,
    ) -> None:
        print(f"\n[{idx + 1}/{len(self.variants)}] {variant.label}")

        raw_dir = tmp / f"raw_{idx:02d}"
        raw_dir.mkdir(exist_ok=True)
        encoded_path = tmp / f"v{idx:02d}.mkv"

        result = self._encode(variant, segment.path, encoded_path)
        if result is None:
            return

        size_mb, elapsed = result
        ratio = segment.size_mb / size_mb if size_mb > 0 else 0
        print(f"    {size_mb:.2f} MB  ({ratio:.1f}x smaller)  [{elapsed:.0f}s encode]")

        saved = self._extract_frames(
            idx, variant, encoded_path, raw_dir, output_dir,
            segment.duration, size_mb, ratio,
        )
        print(f"    {saved} frame(s) saved")

    def _encode(
        self,
        variant: EncodingVariant,
        segment: Path,
        output: Path,
    ) -> Optional[tuple[float, float]]:
        cmd = ["ffmpeg", "-v", "error", "-i", str(segment)]
        if variant.pix_fmt:
            cmd += ["-pix_fmt", variant.pix_fmt]

        if variant.vf_filter:
            cmd += ["-vf", variant.vf_filter]
        
        svt_params = variant.svt_params_string
        if "intra-period" not in svt_params:
            svt_params += ":intra-period=24"
        
        cmd += [
            "-c:v", "libsvtav1",
            "-preset", str(variant.svt_preset),
            "-crf", str(variant.crf),
            "-svtav1-params", svt_params,
            "-an", str(output), "-y",
        ]

        t0 = time.perf_counter()
        self._runner.run(cmd)
        elapsed = time.perf_counter() - t0

        if not output.exists():
            print("    !! Encode failed — skipping this variant.")
            return None

        return output.stat().st_size / 1_048_576, elapsed

    def _extract_frames(
        self,
        variant_idx: int,
        variant: EncodingVariant,
        encoded: Path,
        raw_dir: Path,
        output_dir: Path,
        duration: float,
        size_mb: float,
        ratio: float,
    ) -> int:
        fps = self._calculate_fps(duration)
        denoise_tag = self._denoise_description(variant.vf_filter, variant.extra_svt_params)

        # Normalize video presentation timestamps prior to applying fps filters
        self._runner.run([
            "ffmpeg", "-v", "error",
            "-i", str(encoded),
            "-vf", f"setpts=PTS-STARTPTS,fps={fps}",
            str(raw_dir / "frame_%04d.png"), "-y",
        ], silent=True)

        saved = 0
        raw_frames = sorted(raw_dir.glob("frame_*.png"))

        for fi, raw_png in enumerate(raw_frames[:self.frames]):
            ts = (fi + 1) * duration / (self.frames + 1)

            line1 = (
                f"{variant.label.strip()}"
                f"   |   {size_mb:.2f} MB  ({ratio:.1f}x smaller)"
            )
            line2 = (
                f"t={ts:.1f}s  ·  CRF {variant.crf}"
                f"  ·  preset {variant.svt_preset}  ·  {denoise_tag}"
            )

            frame_dir = output_dir / f"frame_{fi + 1:04d}_t{ts:.1f}s"
            frame_dir.mkdir(exist_ok=True)
            out_png = frame_dir / f"{variant_idx:02d}_{variant.safe_label}.png"
            self._labeler.apply(raw_png, out_png, line1, line2, variant.accent_color)
            saved += 1

        return saved

    @staticmethod
    def _denoise_description(
        vf: Optional[str], extra_svt: Optional[str]
    ) -> str:
        if not vf:
            return "no denoise"

        parts = []
        if "hqdn3d" in vf:
            if "10:8" in vf:
                parts.append("hqdn3d heavy")
            elif "6:5" in vf:
                parts.append("hqdn3d medium")
            else:
                parts.append("hqdn3d light")
        if "nlmeans" in vf:
            parts.append("nlmeans")
        if "film-grain" in (extra_svt or ""):
            parts.append("film-grain")

        return " + ".join(parts) if parts else vf

    def _print_header(
        self,
        src: Path,
        seg: VideoInfo,
        start: float,
        duration: int,
        out: Path,
    ) -> None:
        print()
        print("=" * 62)
        print("  AV1 Encoding Comparison")
        print("=" * 62)
        print(f"  Input    : {src.name}  ({seg.duration:.1f}s)")
        print(f"  Segment  : {start:.1f}s → {start + duration:.1f}s  ({duration}s)")
        print(f"  Variants : {len(self.variants)}")
        print(f"  Frames   : {self.frames} per variant")
        print(f"  Output   : {out}/")
        print("=" * 62)

    @staticmethod
    def _print_footer(out: Path) -> None:
        print()
        print("=" * 62)
        print(f"  Saved at  =>  {out}/")
        print()
        print("  Frames are grouped into timestamped folders.")
        print("  Open the pictures in an image viewer and flip through")
        print("  to compare encoding variants at the same frame.")
        print("=" * 62)
        print()
