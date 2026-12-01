DEH – Phone 3 photo gallery generator

Default output: 1500 × 958 pixels, 30 fps, 300 seconds, silent ProRes 422 LT MOV.
This is the SCREEN only, not the phone frame. Its aspect ratio matches 15 × 9.58 cm exactly.

Mac setup (once): install Homebrew if needed, then in Terminal run:
  brew install python ffmpeg

Double-click Launch Gallery.command (or run bash "Launch Gallery.command" in Terminal).
The launcher creates a local Python virtual environment and installs Pillow if needed.
Choose a photo folder and an output filename. Use photos with permission.
JPEG, PNG, WEBP, TIFF and BMP supported; convert HEIC first. Nested folders supported.
Recommended 50–100 photographs. The generator uses randomised but repeatable activity,
including smooth scrolling, image selection, holds, crossfades and occasional zooms.
It returns to the first gallery view at the end for a clean loop.

Command-line usage from this folder:
  python3 -m venv .venv
  .venv/bin/python -m pip install Pillow
  .venv/bin/python gallery.py /path/to/photos -o Phone3_Gallery.mov
  .venv/bin/python gallery.py /path/to/photos -o Preview.mov --preview
  .venv/bin/python gallery.py /path/to/photos -o Alternate.mov --seed 42 --duration 300
  .venv/bin/python gallery.py --help

QLab: target Phone 3, layer the video over the phone frame, scale uniformly to fit
its 15:9.58 screen opening, mute/no audio, and loop indefinitely.
The generator operates offline after dependency installation. It does not send photos anywhere.
No additional app-switching sequence is included in this first version.
AI-generated code; test the final render and QLab playback before production.
