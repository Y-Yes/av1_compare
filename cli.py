from __future__ import annotations
import argparse
from pathlib import Path

def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="av1_compare",
        description="Compare libsvtav1 encoding settings via labeled screenshots.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  python3 -m av1_compare clip.mp4
  python3 -m av1_compare clip.mp4 -s 30 -d 20
  python3 -m av1_compare clip.mp4 -f 10 -p bottom
  python3 -m av1_compare clip.mp4 -o my_results/
        """,
    )
    parser.add_argument(
        "input", type=Path,
        help="Input video file (any format supported by ffmpeg).",
    )
    parser.add_argument(
        "-s", "--start", type=float, default=0.0, metavar="SECONDS",
        help="Start time of the segment in seconds. (default: 0)",
    )
    parser.add_argument(
        "-d", "--duration", type=int, default=None, metavar="SECONDS",
        help="Segment length in seconds. (default: min(20, remaining clip))",
    )
    parser.add_argument(
        "-f", "--frames", type=int, default=20, metavar="N",
        help="Number of frames to extract per variant. (default: 20)",
    )
    parser.add_argument(
        "-p", "--label-pos", choices=["top", "bottom"], default="top",
        help="Where to draw the info bar. (default: top)",
    )
    parser.add_argument(
        "-o", "--output", type=Path, default=None, metavar="DIR",
        help="Output directory. (default: av1_compare_<unix_timestamp>)",
    )
    return parser