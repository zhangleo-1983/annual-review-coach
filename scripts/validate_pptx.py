#!/usr/bin/env python3
"""Validate generated annual review .pptx decks for layout bounds, speaker notes, and pacing."""

from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path
from pptx import Presentation


def count_spoken_chars(text: str) -> int:
    """Count Chinese characters and alphanumeric tokens excluding stage cues in brackets."""
    cleaned = re.sub(r"[【\[（(][^】\]）)]*[】\]）)]", "", text)
    cjk = re.findall(r"[\u4e00-\u9fff]", cleaned)
    nums_words = re.findall(r"[A-Za-z0-9]+", cleaned)
    return len(cjk) + len(nums_words)


def validate_pptx(pptx_path: Path, target_minutes: float | None = None, wpm: int = 220) -> int:
    if wpm <= 0:
        print("ERROR: Speaking pace must be positive.")
        return 2
    if target_minutes is not None and (not math.isfinite(target_minutes) or target_minutes <= 0):
        print("ERROR: Target duration must be finite and positive.")
        return 2
    if not pptx_path.exists():
        print(f"ERROR: File not found: {pptx_path}")
        return 2

    prs = Presentation(str(pptx_path))
    slide_w = prs.slide_width.inches
    slide_h = prs.slide_height.inches
    tol = 0.05

    bound_errors: list[str] = []
    empty_notes: list[int] = []
    total_chars = 0

    for idx, slide in enumerate(prs.slides, 1):
        notes_text = ""
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes_text = slide.notes_slide.notes_text_frame.text.strip()
        if not notes_text:
            empty_notes.append(idx)
        else:
            total_chars += count_spoken_chars(notes_text)

        for s_idx, shape in enumerate(slide.shapes, 1):
            l = shape.left.inches
            t = shape.top.inches
            w = shape.width.inches
            h = shape.height.inches
            if l < -tol or t < -tol or (l + w) > (slide_w + tol) or (t + h) > (slide_h + tol):
                bound_errors.append(
                    f"Slide {idx} Shape {s_idx}: ({l:.2f}, {t:.2f}, {w:.2f}x{h:.2f}) "
                    f"exceeds canvas ({slide_w:.2f}x{slide_h:.2f})"
                )

    est_minutes = total_chars / wpm
    print(f"Deck: {pptx_path.name}")
    print(f"Slides: {len(prs.slides)} | Canvas: {slide_w:.2f} x {slide_h:.2f} in")
    print(f"Spoken count: ~{total_chars} chars | Est. duration (@{wpm}/min): {est_minutes:.2f} min")

    ok = True
    if bound_errors:
        ok = False
        print("\n[FAIL] Out-of-bounds shapes:")
        for err in bound_errors:
            print(f"  - {err}")
    else:
        print("[PASS] All shapes within slide bounds.")

    if empty_notes:
        ok = False
        print(f"[FAIL] Empty speaker notes on slides: {empty_notes}")
    else:
        print("[PASS] All slides have non-empty speaker notes.")

    if target_minutes is not None:
        if est_minutes > target_minutes:
            ok = False
            print(f"[FAIL] Estimated duration ({est_minutes:.3f}m; {total_chars} counted units) exceeds target ({target_minutes:g}m).")
        else:
            print(f"[PASS] Estimated duration within target ({target_minutes:g}m).")

    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate annual review PPTX layout, notes, and pacing.")
    parser.add_argument("pptx", type=Path, help="Path to the .pptx file")
    parser.add_argument("--target-minutes", type=float, default=None, help="Target presentation duration in minutes")
    parser.add_argument("--wpm", type=int, default=220, help="Speaking pace in Chinese chars/min (default: 220)")
    args = parser.parse_args()
    return validate_pptx(args.pptx, target_minutes=args.target_minutes, wpm=args.wpm)


if __name__ == "__main__":
    sys.exit(main())
