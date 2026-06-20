# AV1 Encoding Comparison Tool 🎬

A Python command-line utility for testing various SVT-AV1 encoder settings and analyzing their direct impact on file size and visual quality.

The tool automates encoding a specific segment of your input video across multiple configurations, then extracts synchronized screenshots from each variant for a direct comparison.

By opening the output folders in your favorite image viewer and flipping between the frames, you can spot exactly when compression artifacts begin to degrade your footage. This allows you to find the optimal configuration for any purpose whether you are targeting archiving, streaming, or local recording.


## Prerequisites

You need Python 3 and a build of FFmpeg that includes `libsvtav1`.

**1. Install FFmpeg**
* Linux: `apt/pacman install ffmpeg`
* macOS: `brew install ffmpeg`
* Windows: Download a pre-compiled binary from `gyan.dev` or use `winget install ffmpeg`

**2. Install Python Dependencies**
```bash
pip install Pillow
```

## For furhter reading about the av1 encoder

To learn more about optimizing SVT-AV1 parameters, choosing the right CRF quality preset speeds, reffer to these resources:

* **[Comprehensive AV1 Encoding Guide (ffmpeg.party)](https://ffmpeg.party/guides/av1/)**
* https://academysoftwarefoundation.github.io/EncodingGuidelines/EncodeAv1.html
* https://gist.github.com/dvaupel/716598fc9e7c2d436b54ae00f7a34b95