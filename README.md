# Construction Plan Review

A Claude skill that reviews construction/building **plan sets** the way a seasoned
plan checker and owner's rep would — carefully, sheet by sheet, across every
discipline — and handles **active-project document control** once a job is under
construction.

Two governing instincts run through everything it does:

1. **Read what is actually on the sheet** — never guess at content it cannot see.
2. **Flag everything regulatory for verification** (`[VERIFY]`) — never state a
   code requirement as settled fact, and never claim a design "complies."

## What it does

The skill branches first on **which job phase you're in**:

- **Permit-set review** — a whole set (or sheet) being checked before/at submittal
  or approval. Runs three reviewer "gates," reads discipline by discipline
  (architectural, civil/grading, structural, plumbing, mechanical, electrical,
  fuel canopy, UST, carwash, fire, landscape), then a cross-sheet **coordination
  pass** where the costly contradictions hide, then a compliance/agency
  cross-check. Responds to city plan-check correction letters and compares
  revisions.

- **Active-project document control** — the job is permitted and building, and the
  input is a single document or small packet flowing against the approved set: a
  revised sheet/delta, an ASI, a bulletin, an RFI response, a shop drawing, or a
  site photo. Modes: current-set control, revision-impact review, RFI/ASI/bulletin
  coordination, plan-vs-field check, shop-drawing cross-check, inspection
  readiness, and trade-coordination views. Delivers a short **action list** (Do
  now / Ask design team / Tell trade / Watch at inspection / Update the drawing
  set) rather than a heavy report.

## Deliverables

- **Findings / Issues Log** — opens with a scannable at-a-glance table (ID,
  severity, discipline, sheet/location, finding, risk, action), then severity-
  ranked detail entries.
- **Plain-English Plan Summary** — sheet-by-sheet, for a non-engineer owner.
- **Compliance Cross-Check** — requirement → where addressed → verify table.
- **City-Comment Responses** and **Revision Comparison** when those inputs exist.
- **Issue Log (XLSX/CSV)** — trackable companion with a risk-type forecast column.

Narrative deliverables are generated as `.docx`; tracking logs as `.xlsx`/`.csv`;
quick active-project checks are delivered inline as a short action list.

## Layout

```
skills/construction-plan-review/
├── SKILL.md                         # the skill
├── references/                      # loaded as each phase needs them
│   ├── active-project-review.md     # active-project document-control modes
│   ├── coordination-checks.md       # cross-sheet coordination matrix
│   ├── discipline-checklists.md     # per-discipline review checklists
│   ├── moval-agencies.md            # example CA agency map + Title 24 framing
│   ├── output-templates.md          # exact deliverable structures
│   ├── owner-rep-modes.md           # document-driven owner's-rep modes
│   └── plan-reading-primer.md       # how to read a sheet
└── scripts/
    ├── pdf_intake.py                # render pages + build a sheet register (needs PyMuPDF)
    ├── build_review_docx.py         # render a review JSON → formatted .docx
    └── build_issue_log_xlsx.py      # render findings → trackable .xlsx
```

> The `moval-agencies.md` reference uses Moreno Valley / Riverside County, CA and a
> gas-station/convenience-store/carwash project as a worked example of a complex
> multi-agency jurisdiction. The skill works for any project and any jurisdiction;
> swap in your own agency map.

## Install (Cowork / Claude)

1. Cowork → **Settings → Add marketplace**
2. Paste: `github.com/dinaf2026-web/construction-plan-review`
3. **Sync**, then **Install**.

## Credits

Created by **Dina Farhat**. Original work. Licensed under the [MIT License](LICENSE).
