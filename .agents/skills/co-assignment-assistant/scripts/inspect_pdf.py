#!/usr/bin/env python3
"""Inspect an uploaded assignment PDF: page sizes, fonts, text y-coordinates,
placeholders, embedded images, and blank/solid-color image boxes (common PDF export bug).

Usage:
    python3 inspect_pdf.py "<path/to/assignment.pdf>"
"""
import re
import sys
import zlib
from collections import Counter

import pymupdf


PLACEHOLDER_TERMS = (
    "submission date", "register", "name:", "student", "github",
    "todo", "complete the code", "expected output", "____", "task ", "co1", "co2", "co3", "co4", "co5",
)


def inspect_image_colors(doc, page_idx, xref):
    """Return unique RGB color count for large embedded images to flag blank grey boxes."""
    try:
        info = doc.extract_image(xref)
        if not info or info.get("width", 0) < 120 or info.get("height", 0) < 60:
            return None
        pix = pymupdf.Pixmap(doc, xref)
        if pix.n - pix.alpha > 3:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        samples = pix.samples
        step = max(1, (len(samples) // pix.n) // 4000) * pix.n
        colors = Counter()
        for idx in range(0, len(samples) - pix.n + 1, step):
            colors[tuple(samples[idx:idx + min(3, pix.n)])] += 1
        return info["width"], info["height"], len(colors), colors.most_common(3)
    except Exception:
        return None


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 inspect_pdf.py <assignment.pdf>")
        sys.exit(1)

    path = sys.argv[1]
    doc = pymupdf.open(path)
    print(f"PDF: {path} | Pages: {len(doc)}")

    for i, page in enumerate(doc):
        print(f"\n=== Page {i + 1} ({page.rect.width:.1f} x {page.rect.height:.1f} pt) ===")
        fonts = set()
        for b in page.get_text("dict")["blocks"]:
            if b["type"] == 0:
                for line in b["lines"]:
                    for span in line["spans"]:
                        fonts.add((span["font"], round(span["size"], 1)))
        print("  Fonts:", sorted(fonts)[:10])

        for b in page.get_text("blocks"):
            if b[6] == 0:
                txt = b[4].strip().replace("\n", " ")
                if txt and any(term in txt.lower() for term in PLACEHOLDER_TERMS):
                    print(f"  y={b[1]:5.1f}..{b[3]:5.1f}: {txt[:100]}")

        seen_xrefs = set()
        for img in page.get_images(full=True):
            xref = img[0]
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)
            stats = inspect_image_colors(doc, i, xref)
            if stats:
                w, h, uniq, top = stats
                rects = page.get_image_rects(xref)
                bbox = [round(v, 1) for v in rects[0]] if rects else []
                flag = "  <-- LIKELY BLANK/SOLID BOX!" if uniq <= 12 else ""
                print(f"  IMAGE xref={xref} {w}x{h} bbox={bbox} unique_colors={uniq} top={top}{flag}")


if __name__ == "__main__":
    main()
