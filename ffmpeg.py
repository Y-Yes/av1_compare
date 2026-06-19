from __future__ import annotations
import shutil
import subprocess
import sys
from pathlib import Path
from av1_compare.models import VideoInfo

class FFmpegRunner:
    """Thin wrapper around ffmpeg / ffprobe subprocess calls."""

    @staticmethod
    def run(cmd: list[str], silent: bool = False) -> subprocess.CompletedProcess:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0 and not silent:
            print(f"    !! {result.stderr[-400:].strip()}")
        return result

    @staticmethod
    def check_dependencies() -> None:
        """Exit with a clear message if required tools are missing."""
        for tool in ("ffmpeg", "ffprobe"):
            if not shutil.which(tool):
                sys.exit(f"ERROR: '{tool}' not found — install ffmpeg.")
        result = subprocess.run(["ffmpeg", "-encoders"], capture_output=True, text=True)
        if "libsvtav1" not in result.stdout:
            sys.exit("ERROR: Your ffmpeg build does not include libsvtav1.")

    @staticmethod
    def probe_duration(path: Path) -> float:
        result = subprocess.run(
            ["ffprobe", "-v", "error",
             "-show_entries", "format=duration",
             "-of", "csv=p=0", str(path)],
            capture_output=True, text=True,
        )
        try:
            return float(result.stdout.strip())
        except ValueError:
            return 0.0

    @staticmethod
    def probe_resolution(path: Path) -> tuple[int, int]:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height",
             "-of", "csv=p=0", str(path)],
            capture_output=True, text=True,
        )
        try:
            w, h = (int(x) for x in result.stdout.strip().split(","))
            return w, h
        except ValueError:
            return 0, 0


class SegmentExtractor:
    """Cuts a precise time segment from the source video via input seeking."""

    _MIN_SIZE_BYTES = 10_000

    def __init__(self, runner: FFmpegRunner) -> None:
        self.runner = runner

    def extract(
        self,
        src: Path,
        dst: Path,
        start: float,
        duration: int,
    ) -> VideoInfo:
        print(f"\n[0] Extracting segment  ({start:.1f}s → {start + duration:.1f}s)...")

        # Fast input-seek (accurate timestamps & fast completion)
        self.runner.run([
            "ffmpeg", "-v", "error",
            "-ss", str(start),
            "-i", str(src),
            "-t", str(duration),
            "-c", "copy", str(dst), "-y",
        ], silent=True)

        if not dst.exists() or dst.stat().st_size < self._MIN_SIZE_BYTES:
            if dst.exists():
                dst.unlink()
            print("    Stream copy failed — re-encoding segment with x264...")
            self.runner.run([
                "ffmpeg", "-v", "error",
                "-ss", str(start),
                "-i", str(src),
                "-t", str(duration),
                "-c:v", "libx264", "-preset", "fast", "-crf", "15",
                "-pix_fmt", "yuv420p", "-an", str(dst), "-y",
            ])

        if not dst.exists() or dst.stat().st_size < 1_000:
            sys.exit("ERROR: Segment extraction failed — check your input file.")

        dur = self.runner.probe_duration(dst)
        w, h = self.runner.probe_resolution(dst)
        info = VideoInfo(path=dst, duration=dur, width=w, height=h)
        print(f"    {info}")
        return info