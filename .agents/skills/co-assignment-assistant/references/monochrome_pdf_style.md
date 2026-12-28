# Monochrome PDF Style & In-Place Assembly Reference

Use this reference when generating answer pages, monochrome diagrams, and PyMuPDF overlays for any CO assignment PDF.

## 1. Matching Original Print Aesthetics (Pure Greyscale)
Every color value must satisfy `R == G == B` (zero chromatic tint):
- **Primary text, headings, thick rules:** `#000000` / `(0, 0, 0)`
- **Secondary text / captions / running headers:** `#333333`–`#444444` / `(0.25, 0.25, 0.25)`–`(0.38, 0.38, 0.38)`
- **Table headers (matches classic Word/Google Docs PDF exports):** `#D9D9D9` fill + bold `#000000` text + `#404040` border
- **Subtle shading (banners, alternate rows, code/callout boxes):** `#EAEAEA`, `#F2F2F2`, `#F4F4F4`, `#F7F7F7`
- **Page background:** `#FFFFFF` / `(1, 1, 1)`

## 2. Reusable Answer-Page CSS (for Headless Chrome)
```css
@page {
  size: 596pt 842pt;              /* Match original PDF page size (A4 shown) */
  margin: 40pt 66pt 48pt 66pt;
}
* { box-sizing: border-box; }
body {
  font-family: Arial, "Liberation Sans", sans-serif;
  font-size: 7.9pt;
  line-height: 1.28;
  color: #000000;
  margin: 0;
  padding: 0;
}
.ans-banner {
  border-top: 1.0pt solid #000000;
  border-bottom: 1.0pt solid #000000;
  border-left: 3.0pt solid #000000;
  background: #EAEAEA;
  padding: 3.5pt 8pt;
  margin: 0 0 5.5pt 0;
  font-size: 8.8pt;
  font-weight: bold;
  color: #000000;
}
h3 {
  font-size: 8.2pt;
  color: #000000;
  margin: 5.5pt 0 2.5pt 0;
  padding-bottom: 1pt;
  border-bottom: 0.6pt solid #808080;
}
p, li { color: #000000; }
p { margin: 0 0 3.2pt 0; text-align: justify; }
table {
  width: 100%;
  border-collapse: collapse;
  margin: 3pt 0 4.5pt 0;
  font-size: 7.1pt;
  line-height: 1.22;
  page-break-inside: avoid;
}
th {
  background: #D9D9D9;
  color: #000000;
  font-weight: bold;
  text-align: left;
  padding: 2.5pt 3.8pt;
  border: 0.6pt solid #404040;
}
th code {
  background: transparent;        /* Prevents light pill inside table headers */
  color: #000000;
  font-size: 6.7pt;
  padding: 0;
}
td {
  padding: 2.3pt 3.8pt;
  border: 0.5pt solid #666666;
  vertical-align: top;
  color: #000000;
}
tr:nth-child(even) td { background: #F7F7F7; }
pre {
  background: #F4F4F4;
  border: 0.5pt solid #808080;
  border-left: 2.2pt solid #333333;
  padding: 3.5pt 5.5pt;
  margin: 2pt 0 4pt 0;
  font-family: "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 6.1pt;
  line-height: 1.19;
  color: #000000;
  white-space: pre-wrap;
  word-break: break-word;
  page-break-inside: avoid;
}
code {
  font-family: "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 7.0pt;
  background: #EEEEEE;
  color: #000000;
  padding: 0 1.5pt;
  border-radius: 1pt;
}
.alt-box {
  background: #F5F5F5;
  border: 0.6pt solid #555555;
  border-left: 2.8pt solid #000000;
  padding: 3.8pt 6.5pt;
  margin: 4pt 0 2.5pt 0;
  font-size: 7.5pt;
  page-break-inside: avoid;
}
.badge {
  display: inline-block;
  font-size: 6.4pt;
  font-weight: bold;
  padding: 0.5pt 3.2pt;
  border-radius: 1.5pt;
  background: #E6E6E6;
  color: #000000;
  border: 0.5pt solid #404040;
}
.badge-no {
  background: #FFFFFF;
  color: #000000;
  border: 0.7pt dashed #000000;
}
.fig-wrap { text-align: center; margin: 3.5pt 0 4pt 0; page-break-inside: avoid; }
.fig-wrap img { max-width: 97%; border: 0.5pt solid #808080; background: #FFFFFF; }
.fig-cap { font-size: 6.8pt; color: #444444; font-style: italic; margin-top: 1.5pt; }
```

## 3. Matplotlib Monochrome Palette & B&W Print Tips
- Use grey stops `#1A1A1A`, `#404040`, `#666666`, `#999999`, `#CCCCCC`, `#EAEAEA`, `#FFFFFF` with `#000000` edges (`linewidth=0.8`).
- Add hatching (`'///'`, `'\\\\\\'`, `'..'`) to distinguish key bars or series (e.g., alternative method vs. primary method) in B&W print.
- Keep `FancyBboxPatch` `pad=0.003` so adjacent rounded boxes never overlap borders.
- Save with `dpi=220, bbox_inches='tight', facecolor='#FFFFFF'`.

## 4. PyMuPDF Pitfalls & Proven Helpers
1. **Auto-fit text boxes (never assume fixed font size fits!):**
   `page.insert_textbox()` silently returns a negative value and draws **nothing** when text overflows. Always loop font size downward and raise if it fails:
   ```python
   def insert_autofit_code(page, rect, text, start_fs=6.0, min_fs=4.0, lh=1.05):
       fs = start_fs
       while fs >= min_fs:
           est_h = len(text.splitlines()) * fs * lh * 1.15
           if est_h <= rect.height - 2:
               rc = page.insert_textbox(
                   rect, text, fontname="cour", fontsize=fs,
                   color=(0.07, 0.07, 0.07), lineheight=lh
               )
               if rc >= 0:
                   return fs, rc
           fs -= 0.15
       raise RuntimeError(f"Text did not fit even at {min_fs}pt")
   ```
2. **Prevent cover-page overlap:** Read exact `page.get_text("blocks")` bounding boxes before placing Student Details or date values. Prefer open whitespace beside metadata lines rather than between tight vertical lines.
3. **Headless Chrome command:**
   ```bash
   google-chrome --headless=new --disable-gpu --no-sandbox \
     --no-pdf-header-footer --print-to-pdf=out.pdf "file:///abs/path/in.html"
   ```
4. **Verbatim slicing:** Use `show_pdf_page(dest, src_doc, page_idx, clip=pymupdf.Rect(0, y0, width, y1))` to keep original typography, rules, and screenshots crisp and exact.
5. **Truncate raw logs by line, never by character index:** `"\n".join(text.splitlines()[:N])`.
6. **Consistent headers/footers:** White out only the old footer strip (e.g., `y=796..822`) before drawing the grey separator line and centered `Page X of N` footer so numbers update accurately when answer pages are interleaved.
7. **Script color scan:** Before rendering, grep builder scripts for any `#RRGGBB` or `color=(r, g, b)` where channels are not equal (catches stray blue-grey tints like `#475569` or `#CBD5E1`).
