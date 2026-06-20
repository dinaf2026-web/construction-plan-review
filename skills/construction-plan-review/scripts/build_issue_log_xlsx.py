#!/usr/bin/env python3
"""
build_issue_log_xlsx.py — Turn review findings into a trackable issue log.

Why this exists: a .docx report reads well but can't be tracked. A construction
business needs a living issue log it can sort, filter, assign, and status. This
produces an .xlsx (falls back to .csv if openpyxl is unavailable) with the columns
an owner's rep actually manages against.

Usage:
    python build_issue_log_xlsx.py <input.json> <output.xlsx>

Input JSON schema:
{
  "project": "MOVAL Plaza / Circle K — 12520 Graham St",
  "permit": "BFC23-0092",
  "issues": [
    {
      "id": "H-1",
      "severity": "HIGH",            # CRITICAL/HIGH/MEDIUM/LOW/VERIFY
      "discipline": "Structural",
      "sheet": "calc pp 2,10,17",
      "location": "Sds value",
      "issue": "Sds response contradictory (1.3 vs 1.41)",
      "action": "Soils report or re-derive with Fa=1.2",
      "responsible": "Alex (RAMCAM)",
      "due": "",                     # YYYY-MM-DD or blank
      "status": "Open",              # Open/In progress/Resolved/Verify
      "city_comment_no": "3",
      "agency": "Bldg/Willdan",
      "risk_type": "Permit delay"    # Permit delay/Field RFI/Change order/
                                     # Inspection fail/Rework/Procurement/Payment
    }
  ]
}

The risk_type column lets you predict downstream pain (RFI/change-order/inspection
fail/procurement/payment), which is the difference between a punch list and an
owner's-rep tracker.
"""

import csv
import json
import sys

COLUMNS = [
    ("id", "ID"),
    ("severity", "Severity"),
    ("risk_type", "Risk type"),
    ("discipline", "Discipline"),
    ("sheet", "Sheet"),
    ("location", "Location"),
    ("issue", "Issue"),
    ("action", "Action"),
    ("responsible", "Responsible party"),
    ("due", "Due date"),
    ("status", "Status"),
    ("city_comment_no", "City comment #"),
    ("agency", "Agency"),
]

SEVERITY_FILL = {
    "CRITICAL": "FFC0C0",
    "HIGH": "FFE0B0",
    "MEDIUM": "FFF2B8",
    "LOW": "E2E2E2",
    "VERIFY": "CFE2F3",
}


def write_csv(data, out_path):
    if out_path.lower().endswith(".xlsx"):
        out_path = out_path[:-5] + ".csv"
    with open(out_path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow([h for _, h in COLUMNS])
        for it in data.get("issues", []):
            w.writerow([str(it.get(k, "")) for k, _ in COLUMNS])
    print(f"Wrote {out_path} (csv fallback)")


def write_xlsx(data, out_path):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    ws = wb.active
    ws.title = "Issue Log"

    title = f"{data.get('project','Plan Review')} — Issue Log"
    if data.get("permit"):
        title += f" ({data['permit']})"
    ws.cell(row=1, column=1, value=title).font = Font(name="Arial", bold=True, size=13)
    ws.cell(row=2, column=1, value="Severity: CRITICAL / HIGH / MEDIUM / LOW / VERIFY").font = Font(name="Arial", size=9, italic=True)

    header_row = 4
    thin = Side(style="thin", color="BBBBBB")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    for c, (_, label) in enumerate(COLUMNS, start=1):
        cell = ws.cell(row=header_row, column=c, value=label)
        cell.font = Font(name="Arial", bold=True, size=10, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="34495E")
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        cell.border = border

    r = header_row + 1
    for it in data.get("issues", []):
        for c, (key, _) in enumerate(COLUMNS, start=1):
            cell = ws.cell(row=r, column=c, value=it.get(key, ""))
            cell.font = Font(name="Arial", size=10)
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = border
        sev = str(it.get("severity", "")).upper()
        if sev in SEVERITY_FILL:
            ws.cell(row=r, column=2).fill = PatternFill("solid", fgColor=SEVERITY_FILL[sev])
        r += 1

    widths = {"issue": 46, "action": 40, "location": 18, "sheet": 16,
              "responsible": 18, "agency": 16, "risk_type": 16, "discipline": 14}
    for c, (key, _) in enumerate(COLUMNS, start=1):
        ws.column_dimensions[get_column_letter(c)].width = widths.get(key, 12)

    ws.freeze_panes = f"A{header_row + 1}"
    ws.auto_filter.ref = f"A{header_row}:{get_column_letter(len(COLUMNS))}{max(r-1, header_row)}"
    wb.save(out_path)
    print(f"Wrote {out_path}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python build_issue_log_xlsx.py <input.json> <output.xlsx>")
        sys.exit(1)
    with open(sys.argv[1], "r", encoding="utf-8-sig") as fh:
        data = json.load(fh)
    try:
        write_xlsx(data, sys.argv[2])
    except ImportError:
        write_csv(data, sys.argv[2])


if __name__ == "__main__":
    main()
