# Gallery Generator

An offline photo gallery video generator for theatre projection, originally developed for Phone 3 in *Dear Evan Hansen*.

**AI development disclosure:** This application is AI-generated, developed with ChatGPT assistance. Review the code and test all output before production use.

## Output

| Setting | Default |
|---|---|
| Resolution | 1500 × 958 |
| Duration | 300 seconds |
| Frame rate | 30 fps |
| Codec | ProRes 422 LT (MOV) |
| Audio | None |

Screen content only; matches a 15 × 9.58 cm opening. Supports JPEG, PNG, WEBP, TIFF and BMP in nested folders. Convert HEIC first. Use photographs with permission. Recommended: 50–100 photos.

## Installation (macOS)

```sh
brew install python ffmpeg
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Run `bash "Launch Gallery.command"` or double-click the launcher if executable. Select the photo folder and output file.

## Command line

```sh
.venv/bin/python gallery.py /path/to/photos -o Phone3_Gallery.mov
.venv/bin/python gallery.py /path/to/photos -o Preview.mov --preview
.venv/bin/python gallery.py /path/to/photos -o Alternate.mov --seed 42 --duration 300
.venv/bin/python gallery.py --help
```

The seeded sequence includes scrolling, selection, holds, crossfades and zooms, returning to the initial gallery view. No app switching is included.

## QLab

Target Phone 3, layer over the phone frame, scale uniformly and loop indefinitely. Verify the final render on the actual show system.

## Tests

With FFmpeg and FFprobe installed:

```sh
.venv/bin/python -m unittest discover -s tests -v
```

Tests use generated images, not cast photographs. No network access is required after dependency installation.

## Licence

MIT. See [LICENSE](LICENSE). The licence covers the software, not photographs or third-party media.
