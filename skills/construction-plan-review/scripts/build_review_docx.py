#!/usr/bin/env python3
"""
build_review_docx.py — Render a construction plan review into a formatted .docx.

Why this exists: every plan review produces the same kinds of documents (findings
log, plain-English summary, compliance table, comment responses, revision diff).
Rather than re-derive python-docx formatting each run, pass the review content as
structured JSON and get a consistent document using sensible formatting defaults:
Arial; body 12pt; headings 14pt+; title 16-17pt; bullets 11pt min; 8pt
space-after. Never ship .md as a final deliverable — always .docx.

Usage:
    python build_review_docx.py <input.json> <output.docx>

Input JSON schema (all sections optional; include what the review produced):
{
  "title": "Plan Review — Findings & Issues Log",
  "meta": {                         # rendered as a labeled block under the title
    "Project": "Moreno Valley Circle K — 12345 Example St (APN ...)",
    "Plan set": "Precise Grading — LGR22-0004.R001 — dated 2026-05-01",
    "Jurisdiction": "City of Moreno Valley",
    "Code edition": "2025 CBC [VERIFY]",
    "Reviewed": "2026-06-18"
  },
  "sections": [                     # ordered; each is one of the block types below
    {"type": "heading", "level": 1, "text": "Critical"},
    {"type": "paragraph", "text": "Some narrative text."},
    {"type": "bullets", "items": ["First item", "Second item"]},
    {"type": "finding", "severity": "HIGH", "discipline": "Coordination",
     "title": "FFE conflict", "sheet": "A-2.0 / C-3", "location": "grid A/1",
     "body": "Arch shows FFE 1487.50; civil shows 1486.90 ...",
     "action": "Design team to confirm controlling elevation and revise."},
    {"type": "table", "headers": ["Requirement", "Source", "Where", "Status"],
     "rows": [["Accessible parking", "CBC 11B [VERIFY]", "A-1", "Appears addressed"]]}
  ]
}

Findings render with a severity tag. To build a full Findings Log, emit a
"heading" per severity (Critical/High/Medium/Low/Items to verify) followed by the
"finding" blocks under it.
"""

import json
import sys

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

FONT = "Arial"
BODY = 12
TITLE = 17
BULLET = 11
SPACE_AFTER = 8

SEVERITY_COLORS = {
    "CRITICAL": RGBColor(0xC0, 0x00, 0x00),
    "HIGH": RGBColor(0xC4, 0x5A, 0x00),
    "MEDIUM": RGBColor(0x7F, 0x6A, 0x00),
    "LOW": RGBColor(0x40, 0x40, 0x40),
    "VERIFY": RGBColor(0x1F, 0x4E, 0x79),
}


def _style(run, size, bold=False, color=None):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color


def _para(doc, space_after=SPACE_AFTER):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    return p


def add_title(doc, text):
    p = _para(doc)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    _style(p.add_run(text), TITLE, bold=True)


def add_meta(doc, meta):
    for label, value in meta.items():
        p = _para(doc, space_after=2)
        _style(p.add_run(f"{label}: "), BODY, bold=True)
        _style(p.add_run(str(value)), BODY)
    _para(doc, space_after=SPACE_AFTER)


def add_heading(doc, text, level=1):
    size = 15 if level == 1 else 14
    p = _para(doc)
    _style(p.add_run(text), size, bold=True)


def add_paragraph(doc, text):
    p = _para(doc)
    _style(p.add_run(text), BODY)


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        _style(p.add_run(str(item)), BULLET)


def add_finding(doc, f):
    sev = str(f.get("severity", "")).upper()
    p = _para(doc, space_after=2)
    _style(p.add_run(f"[{sev}] "), BODY, bold=True,
           color=SEVERITY_COLORS.get(sev))
    head = " — ".join(x for x in [f.get("discipline"), f.get("title")] if x)
    _style(p.add_run(head), BODY, bold=True)
    loc_bits = []
    if f.get("sheet"):
        loc_bits.append(f"Sheet {f['sheet']}")
    if f.get("location"):
        loc_bits.append(str(f["location"]))
    if loc_bits:
        lp = _para(doc, space_after=2)
        _style(lp.add_run(" | ".join(loc_bits)), BODY, bold=False)
    if f.get("body"):
        bp = _para(doc, space_after=2)
        _style(bp.add_run(str(f["body"])), BODY)
    if f.get("action"):
        ap = _para(doc, space_after=SPACE_AFTER)
        _style(ap.add_run("Action: "), BODY, bold=True)
        _style(ap.add_run(str(f["action"])), BODY)


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Light Grid Accent 1"
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.paragraphs[0].clear()
        _style(cell.paragraphs[0].add_run(str(h)), BODY, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            if i >= len(cells):
                break
            cells[i].paragraphs[0].clear()
            _style(cells[i].paragraphs[0].add_run(str(val)), BULLET)
    _para(doc, space_after=SPACE_AFTER)


def build(data, out_path):
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(BODY)

    if data.get("title"):
        add_title(doc, data["title"])
    if data.get("meta"):
        add_meta(doc, data["meta"])

    for s in data.get("sections", []):
        t = s.get("type")
        if t == "heading":
            add_heading(doc, s.get("text", ""), s.get("level", 1))
        elif t == "paragraph":
            add_paragraph(doc, s.get("text", ""))
        elif t == "bullets":
            add_bullets(doc, s.get("items", []))
        elif t == "finding":
            add_finding(doc, s)
        elif t == "table":
            add_table(doc, s.get("headers", []), s.get("rows", []))
        else:
            add_paragraph(doc, json.dumps(s))

    doc.save(out_path)
    print(f"Wrote {out_path}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python build_review_docx.py <input.json> <output.docx>")
        sys.exit(1)
    with open(sys.argv[1], "r", encoding="utf-8-sig") as fh:
        data = json.load(fh)
    build(data, sys.argv[2])


if __name__ == "__main__":
    main()
