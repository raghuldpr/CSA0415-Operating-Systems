#!/usr/bin/env python3
"""Verify a completed CO assignment PDF for:
1. Strict black, white, and neutral greyscale compliance (pixel chroma audit).
2. Page-fill density (flags sparse orphan spillover pages and footer proximity).
3. Optional PNG rendering of pages for visual inspection.

Usage:
    python3 verify_monochrome_pdf.py "<completed.pdf>" [preview_dir] [chroma_tol]
"""
import os
import sys

import pymupdf
from PIL import Image


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 verify_monochrome_pdf.py <completed.pdf> [preview_dir] [chroma_tol]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    preview_dir = sys.argv[2] if len(sys.argv) >= 3 else None
    tol = int(sys.argv[3]) if len(sys.argv) >= 4 else 2

    if preview_dir:
        os.makedirs(preview_dir, exist_ok=True)

    doc = pymupdf.open(pdf_path)
    total_colored = 0
    max_chroma = 0
    sparse_pages = []
    crowded_pages = []

    print(f"Auditing {pdf_path} ({len(doc)} pages, chroma_tol={tol})...")
    for i, page in enumerate(doc):
        # 1. Pixel chroma check
        pix = page.get_pixmap(dpi=100, colorspace=pymupdf.csRGB)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        data = img.get_flattened_data() if hasattr(img, "get_flattened_data") else img.getdata()
        colored = 0
        for r, g, b in data:
            diff = max(abs(r - g), abs(g - b), abs(r - b))
            if diff > max_chroma:
                max_chroma = diff
            if diff > tol:
                colored += 1
        total_colored += colored

        # 2. Fill-density check (ignore top header <=35pt and bottom footer >=792pt on A4)
        h = page.rect.height
        footer_cut = h - 50
        max_y = 0.0
        for b in page.get_text("blocks"):
            if 35 < b[1] < footer_cut and b[3] < h - 46:
                max_y = max(max_y, b[3])
        for im in page.get_image_info():
            bb = im["bbox"]
            if 35 < bb[1] < footer_cut and bb[3] < h - 46:
                max_y = max(max_y, bb[3])

        flags = []
        if colored:
            flags.append(f"COLORED={colored}")
        if 0 < max_y < h * 0.34:
            flags.append("SPARSE")
            sparse_pages.append(i + 1)
        if max_y > h - 58:
            flags.append("NEAR_FOOTER")
            crowded_pages.append(i + 1)

        first = page.get_text("text").strip().replace("\n", " ")[:48]
        flag_str = f"  [{', '.join(flags)}]" if flags else ""
        print(f"  P{i + 1:02d} fill={max_y:5.1f}/{footer_cut:.0f}{flag_str}: {first}")

        if preview_dir:
            page.get_pixmap(dpi=115).save(os.path.join(preview_dir, f"p{i + 1:02d}.png"))

    print("\n=== AUDIT SUMMARY ===")
    print(f"Pages checked:          {len(doc)}")
    print(f"Total colored pixels:   {total_colored} (max RGB diff = {max_chroma})")
    print(f"Sparse pages (<34%):    {sparse_pages or 'none'}")
    print(f"Near-footer warnings:   {crowded_pages or 'none'}")
    if total_colored > 0:
        sys.exit(2)


if __name__ == "__main__":
    main()
