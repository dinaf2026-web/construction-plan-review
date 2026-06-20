#!/usr/bin/env python3
"""
pdf_intake.py — Repeatable intake for a plan-set PDF: render pages + build a
sheet register.

Why this exists: every review starts the same way — open the PDF, figure out the
sheet index, and get readable images of each page. Doing that by hand each time is
slow and inconsistent. This renders every page to PNG and writes a sheet-register
CSV the reviewer fills/verifies (page, sheet number, title, date, revision,
discipline). Render at higher DPI for image-only/scanned sheets.

Usage:
    python pdf_intake.py <plans.pdf> <output_dir> [--dpi 200]

Outputs:
    <output_dir>/page_001.png ... one image per page
    <output_dir>/sheet_register.csv  (page, sheet_no, title, date, revision,
                                      discipline, has_text, notes)

The has_text column flags pages with little/no extractable text (likely scanned
or image-only) so you know to read them visually. Sheet number/title/discipline
are best-effort blank for the reviewer to confirm — never guess sheet content.

DEPENDENCY: requires PyMuPDF (`import fitz`). It is present in the Claude runtime
but NOT in every environment (e.g. the Codex runtime, where docx/openpyxl exist
but fitz does not). If fitz is missing this script exits with install guidance
rather than failing silently — install with `pip install PyMuPDF`, or skip the
script and read the PDF pages directly with the `pdf` skill / `pdf-viewer`.
"""

import csv
import os
import sys

DISCIPLINE_PREFIX = {
    "G": "General", "T": "General/Title", "C": "Civil", "A": "Architectural",
    "S": "Structural", "P": "Plumbing", "M": "Mechanical", "E": "Electrical",
    "L": "Landscape", "FP": "Fire", "FS": "Fire", "FC": "Fuel canopy",
    "UST": "UST", "CW": "Carwash",
}


def guess_discipline(text_head):
    head = (text_head or "").upper()
    for pre in sorted(DISCIPLINE_PREFIX, key=len, reverse=True):
        if pre in head[:200]:
            return DISCIPLINE_PREFIX[pre]
    return ""


def main():
    if len(sys.argv) < 3:
        print("Usage: python pdf_intake.py <plans.pdf> <output_dir> [--dpi N]")
        sys.exit(1)
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print(
            "ERROR: pdf_intake.py requires PyMuPDF (`import fitz`), which is not "
            "installed in this environment.\n"
            "  Fix:  pip install PyMuPDF\n"
            "  Or:   skip this script and read the PDF pages directly with the "
            "`pdf` skill / `pdf-viewer`.",
            file=sys.stderr,
        )
        sys.exit(2)

    pdf, outdir = sys.argv[1], sys.argv[2]
    dpi = 200
    if "--dpi" in sys.argv:
        dpi = int(sys.argv[sys.argv.index("--dpi") + 1])
    os.makedirs(outdir, exist_ok=True)
    zoom = dpi / 72.0

    doc = fitz.open(pdf)
    rows = []
    for i, pg in enumerate(doc):
        n = i + 1
        pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
        img = os.path.join(outdir, f"page_{n:03d}.png")
        pix.save(img)
        text = pg.get_text() or ""
        has_text = "yes" if len(text.strip()) > 40 else "NO (read visually)"
        rows.append({
            "page": n, "sheet_no": "", "title": "", "date": "",
            "revision": "", "discipline": guess_discipline(text),
            "has_text": has_text, "notes": "",
        })
        print(f"page {n}: {img}  has_text={has_text}")
    doc.close()

    reg = os.path.join(outdir, "sheet_register.csv")
    cols = ["page", "sheet_no", "title", "date", "revision", "discipline",
            "has_text", "notes"]
    with open(reg, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"\nSheet register: {reg}  ({len(rows)} pages)")
    print("Confirm sheet_no/title/date/revision/discipline against each page — "
          "do not rely on the auto-guessed discipline.")


if __name__ == "__main__":
    main()
