import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "gallery.py"


class GalleryTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)],
            capture_output=True, text=True, timeout=120
        )

    def test_help(self):
        result = self.run_cli("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--preview", result.stdout)

    def test_missing_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_cli(Path(tmp) / "missing")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Photo folder does not exist", result.stderr)

    def test_invalid_width(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_cli(tmp, "--width", 321)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("even width", result.stderr)

    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg required")
    def test_empty_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_cli(tmp)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("No readable photographs", result.stderr)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                         "FFmpeg and FFprobe required")
    def test_preview_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            photos = root / "photos"
            photos.mkdir()
            for i, colour in enumerate(("red", "green", "blue")):
                Image.new("RGB", (160, 100), colour).save(photos / f"{i}.jpg")
            output = root / "preview.mov"
            result = self.run_cli(photos, "--preview", "--width", 320,
                                  "--fps", 5, "-o", output)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(output.is_file())
            self.assertFalse((root / "preview.partial.mov").exists())
            probe = subprocess.check_output([
                "ffprobe", "-v", "error", "-show_streams", "-show_format",
                "-of", "json", str(output)
            ], text=True)
            data = json.loads(probe)
            self.assertEqual(len(data["streams"]), 1)
            video = data["streams"][0]
            self.assertEqual(video["codec_name"], "prores")
            self.assertEqual(video["codec_tag_string"], "apcs")
            self.assertEqual((video["width"], video["height"]), (320, 204))
            self.assertEqual(video["avg_frame_rate"], "5/1")
            self.assertAlmostEqual(float(data["format"]["duration"]), 15, places=1)
            self.assertEqual(int(video["nb_frames"]), 75)


if __name__ == "__main__":
    unittest.main()
