# AV1 Encoding Comparison Tool 🎬


A command-line utility that encodes a segment of your video across multiple SVT-AV1 settings and grabs synchronized screenshots from each variant so you can compare them side by side.

Open the output folders in your image viewer, flip through the frames, and spot when compression artifacts start to show. Helps you find the sweet spot between file size and visual quality, whether you're archiving, streaming, or just trying save space on your drive.


Because if you're gonna hoard your old drone footage forever "just in case", this is the tool I made to compress it properly.

---

## Installation

**Prerequisites:** Python 3, and a build of FFmpeg that includes `libsvtav1`.

**1. Install FFmpeg**
```
# Linux (Debian/Ubuntu)
sudo apt install ffmpeg

# Linux (Arch)
sudo pacman -S ffmpeg

# macOS
brew install ffmpeg

# Windows
winget install ffmpeg

or just an .exe from the web like usual: https://www.gyan.dev/ffmpeg/builds/
```

**2. Get the tool**
```
git clone https://github.com/Y-Yes/av1_compare.git
cd av1_compare
pip install -r requirements.txt
```

---

## Usage

```bash
python -m av1_compare clip.mp4
python -m av1_compare clip.mp4 -s 30 -d 20
python -m av1_compare clip.mp4 -f 10 -p bottom
python -m av1_compare clip.mp4 -o my_results/
```

### Options

| Argument | Description |
|---|---|
| `input` | Video file (any format FFmpeg can read) |
| `-s, --start` | Start time in seconds (default: 0) |
| `-d, --duration` | Segment length in seconds (default: min(20, remaining clip)) |
| `-f, --frames` | Number of frames per variant (default: 20) |
| `-p, --label-pos` | Info bar position: `top` or `bottom` (default: top) |
| `-o, --output` | Output directory |

### What you get

The tool creates a timestamped directory (e.g. `av1_compare_1740000000/`) containing timestamped subdirectories — one folder per frame position. Inside each folder are PNG screenshots from every variant at that exact moment, labelled with the encoding settings, CRF, file size ratio, and compression ratio. Flip between them to judge quality differences.

---

## Customising variants

Variants are defined in `config.py`. Each variant specifies:

- **series_id** — a letter (A, B, C…) that determines the label accent colour
- **description** — shown on the screenshot overlay
- **crf** — SVT-AV1 CRF value (lower = better quality, larger file)
- **svt_preset** — SVT-AV1 preset (lower = slower, better compression)
- **vf_filter** *(optional)* — FFmpeg video filter string (e.g. `hqdn3d=2:2:4:3`)
- **extra_svt_params** *(optional)* — extra `-svtav1-params` additions
- **pix_fmt** *(optional)* — pixel format override (e.g. `yuv420p10le`)

Add your own entries to `DEFAULT_VARIANTS` and re-run. The tool will pick them up automatically.

---

## Further reading about AV1

- [Comprehensive AV1 Encoding Guide (ffmpeg.party)](https://ffmpeg.party/guides/av1/)
- [AOM Encoding Guidelines — AV1](https://academysoftwarefoundation.github.io/EncodingGuidelines/EncodeAv1.html)
- [SVT-AV1 parameters and tweaks (gist)](https://gist.github.com/dvaupel/716598fc9e7c2d436b54ae00f7a34b95)

---

## License

GNU General Public License v3.0 — see [LICENSE](LICENSE).