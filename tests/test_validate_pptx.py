"""Regression tests for the public PPTX validator CLI."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches


VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate_pptx.py"


class ValidatorTests(unittest.TestCase):
    def run_deck(self, counts, *args, out_of_bounds=False):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.pptx"
            prs = Presentation()
            for count in counts:
                slide = prs.slides.add_slide(prs.slide_layouts[6])
                slide.shapes.add_textbox(
                    prs.slide_width if out_of_bounds else Inches(1),
                    Inches(1), Inches(2), Inches(1)
                ).text = "测试"
                if count:
                    slide.notes_slide.notes_text_frame.text = "字" * count
            prs.save(path)
            return subprocess.run(
                [sys.executable, str(VALIDATOR), str(path), *args],
                capture_output=True, text=True, check=False
            )

    def assert_exit(self, expected, counts, *args, **kwargs):
        result = self.run_deck(counts, *args, **kwargs)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_five_minute_slot_boundary(self):
        for count, expected in [(989, 0), (990, 0), (991, 1), (1023, 1), (1050, 1)]:
            with self.subTest(count=count):
                output = self.assert_exit(expected, [count], "--target-minutes", "4.5")
                self.assertIn(f"~{count} chars", output)
                self.assertIn("duration within target" if expected == 0 else "exceeds target", output.lower())

    def test_ten_minute_slot_boundary(self):
        self.assert_exit(0, [1870], "--target-minutes", "8.5")
        self.assert_exit(1, [1871], "--target-minutes", "8.5")
        self.assert_exit(1, [1950], "--target-minutes", "8.5")

    def test_total_across_slides(self):
        self.assert_exit(0, [495, 495], "--target-minutes", "4.5")
        self.assert_exit(1, [495, 496], "--target-minutes", "4.5")

    def test_custom_pace(self):
        self.assert_exit(0, [900], "--target-minutes", "4.5", "--wpm", "200")
        self.assert_exit(1, [901], "--target-minutes", "4.5", "--wpm", "200")

    def test_no_target_keeps_layout_and_notes_checks(self):
        self.assert_exit(0, [1100])
        self.assertIn("[FAIL] Empty speaker notes", self.assert_exit(1, [0]))
        self.assertIn("[FAIL] Out-of-bounds", self.assert_exit(1, [10], out_of_bounds=True))

    def test_invalid_pace_or_target(self):
        for option, value in [
            ("--wpm", "0"), ("--wpm", "-1"),
            ("--target-minutes", "0"), ("--target-minutes", "-1"),
            ("--target-minutes", "nan"), ("--target-minutes", "inf")
        ]:
            with self.subTest(option=option, value=value):
                self.assert_exit(2, [10], option, value)


if __name__ == "__main__":
    unittest.main()
