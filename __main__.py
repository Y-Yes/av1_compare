from __future__ import annotations
import sys
import time
from pathlib import Path
from av1_compare.config import DEFAULT_VARIANTS
from av1_compare.models import EncodingVariant
from av1_compare.ffmpeg import FFmpegRunner
from av1_compare.comparator import EncodingComparator
from av1_compare.cli import build_arg_parser

def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    if not args.input.exists():
        parser.error(f"Input file not found: {args.input}")

    runner = FFmpegRunner()
    total_dur = runner.probe_duration(args.input)
    if total_dur <= 0:
        sys.exit("ERROR: Could not read clip duration — is this a valid video file?")

    print(f"\nClip length: {total_dur:.1f}s")

    start = args.start
    if start >= total_dur:
        print(f"  WARNING: -s/--start {start}s exceeds clip length; using 0.")
        start = 0.0

    available = total_dur - start
    duration = args.duration if args.duration is not None else min(20, int(total_dur))
    if duration > available:
        clamped = max(1, int(available))
        print(f"  WARNING: Requested {duration}s but only {available:.1f}s available; using {clamped}s.")
        duration = clamped
    elif available < 1:
        print(f"  WARNING: Only {available:.1f}s available from that start point; using {max(1, int(available))}s.")
        duration = 1

    output_dir = args.output or Path(f"av1_compare_{int(time.time())}")
    variants = DEFAULT_VARIANTS

    comparator = EncodingComparator(
        variants=variants,
        frames=args.frames,
        label_position=args.label_pos,
    )
    comparator.run(args.input, start, duration, output_dir)

if __name__ == "__main__":
    main()