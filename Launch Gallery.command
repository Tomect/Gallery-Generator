#!/bin/bash
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! command -v python3 >/dev/null || ! command -v ffmpeg >/dev/null; then echo 'Install Python and FFmpeg: brew install python ffmpeg'; read -r -p 'Press Enter to close'; exit 1; fi
if [[ ! -x .venv/bin/python ]]; then
  python3 -m venv .venv || exit 1
fi
PY=.venv/bin/python
"$PY" -m pip install -r requirements.txt || exit 1
PHOTOS=$(osascript -e 'POSIX path of (choose folder with prompt "Choose the folder containing your gallery photographs")') || exit 0
OUT=$(osascript -e 'POSIX path of (choose file name with prompt "Save gallery video as" default name "Phone3_Gallery.mov")') || exit 0
[[ "$OUT" == *.mov ]] || OUT="$OUT.mov"
"$PY" gallery.py "$PHOTOS" -o "$OUT"
read -r -p 'Press Enter to close'
