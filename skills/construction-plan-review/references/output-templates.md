# Output Templates

Use these exact structures so every review is consistent and the deliverables are
immediately usable. Match the format to the task: **narrative reviews are `.docx`**
(see `scripts/build_review_docx.py`), **tracking logs are `.xlsx`/`.csv`** (see
`scripts/build_issue_log_xlsx.py` and section 6), and **quick active-project
checks may be delivered inline** as a short action list — no file. Never ship
`.md` as a final file.

## Severity scale

Rank every finding so the user knows what to fix first:

- **CRITICAL** — will cause permit rejection, a code violation, a life-safety
  issue, or a build-stopping conflict. Must be resolved before submittal/build.
- **HIGH** — a real error, omission, or cross-sheet conflict that will cause an
  RFI, change order, or plan-check correction if left. Should fix before submittal.
- **MEDIUM** — incompleteness or ambiguity that creates risk or will likely draw
  a city comment. Fix when possible.
- **LOW** — minor inconsistency, clarity, or housekeeping item.
- **VERIFY** — not necessarily an error, but a regulatory/local item that must be
  independently confirmed (code edition, local standard, fee, agency requirement).

Every finding must name the **sheet** and a **location** (grid line, detail
number, keynote, or area description) and end with a clear **action**.

---

## 1. Findings / Issues Log

```
# Plan Review — Findings & Issues Log
Project: [name / address / APN]
Plan set: [title] — [revision / plan-check round] — dated [date]
Jurisdiction: [city/county]   Code edition: [2022 / 2025 CBC] [VERIFY]
Reviewed: [date]   Sheets reviewed: [count / list]

## Summary count
Critical: X | High: X | Medium: X | Low: X | Verify: X

## Findings at a glance
A scannable matrix of every finding — owner reads this first, then drops to the
detail below. One row per finding, ordered by severity (Critical→Verify), then
discipline, then sheet. Render as a `table` block (see build_review_docx.py);
keep IDs identical to the detail entries and to the xlsx issue log so the three
cross-reference. Risk = the downstream consequence (permit delay / field RFI /
change order / inspection fail / rework / procurement / payment).

| ID | Severity | Discipline | Sheet / Location | Finding | Risk | Action |
|---|---|---|---|---|---|---|
| 1 | CRITICAL | Coordination | A-2.0 / C-3, grid A/1 | FFE conflict: arch 1487.50 vs civil 1486.90 | Rework | Confirm controlling elevation; revise |
| 2 | HIGH | Civil | C-3, NW corner | Drive-aisle slope exceeds max | Field RFI | Verify slope; revise grading |
| 3 | VERIFY | Fuel canopy | FC-1 | Canopy clearance ~16 ft | Permit delay | [VERIFY w/ MV Building] |

The matrix never replaces the detail entries — it indexes them. Every row's full
"what's wrong, with specific values" lives in the severity sections below.

## Critical
[#] [Discipline] — [short title]. Sheet [X], [location]. [What's wrong / the
conflict, with specific values]. Action: [what to do].

## High
[same format]

## Medium
[same format]

## Low
[same format]

## Items to verify
[#] [Topic]. [What to confirm and why]. [VERIFY at <source>].
```

Order within each severity by discipline, then sheet number.

---

## 2. Plain-English Plan Summary

Written for an owner who is not an engineer. Explain what the project builds and
how the sheets fit together — no jargon without a plain-language gloss.

```
# Plan Set — Plain-English Summary
Project: [name / address]
Plan set: [title] — [revision] — dated [date]

## What this set builds
[2–4 sentences: the project in plain terms.]

## How the set is organized
[The disciplines present and what each group of sheets covers.]

## Sheet-by-sheet
**[Sheet no.] — [title]**: [what this sheet shows, in plain English, and why it
matters].
[repeat for each sheet]

## The big picture / what to watch
[The handful of things the owner should personally understand or track —
phasing, the agency approvals still needed, the items most likely to slow the
permit.]
```

---

## 3. Compliance Cross-Check

A flagging table — points the user at what to verify, never certifies compliance.

```
# Compliance & Agency Cross-Check
Project / jurisdiction / code edition [VERIFY]

| Requirement / standard | Source [VERIFY] | Where addressed on plans | Status |
|---|---|---|---|
| [e.g., accessible parking count] | CBC 11B [VERIFY w/ architect] | Sheet A-1 / C-2 | Appears addressed |
| [e.g., canopy clearance] | ~16 ft [VERIFY MV] | Sheet FC-1 | Verify |
| [e.g., UST double-wall] | HSC §25280 et seq. [VERIFY] | Sheet UST-1 | Appears addressed |
| ... | ... | ... | Appears missing / Verify |

## Standing agency flags (Circle K / MOVAL)
[List the applicable flags from references/moval-agencies.md that this set
touches — CUP/entitlement, UST/CUPA, EMWD, SCAQMD, MVFD, code edition, EV/
CALGreen, single-wall UST closure — each with what to confirm and with whom.]
```

Status values: **Appears addressed** / **Appears partially addressed** /
**Appears missing** / **Verify**. Never "Complies."

---

## 4. City-Comment Responses

When a plan-check correction letter exists.

```
# Response to Plan-Check Comments
Project / jurisdiction / plan-check round / city reviewer(s)
Correction letter dated [date]   Response dated [date]

## Action list for the design team (do these)
- [comment #] — [what the designer/engineer must change, and on which sheet]

## Comment responses
**Comment [#] ([discipline] / [reviewer]):**
"[exact city wording]"
**Response:** [What was done and exactly where the reviewer will find it — sheet,
detail, note]. [If a design decision is required that can't be made here, say so
and flag for the engineer/architect.]

[repeat for each comment]
```

---

## 5. Revision Comparison

```
# Revision Comparison
Project — [Version A: rev/date] vs [Version B: rev/date]

## Sheet-level changes
- Added: [sheets]
- Removed: [sheets]
- Renamed/renumbered: [sheets]

## Changes by sheet
**[Sheet no.] — [title]**: [what changed]. [Whether the title-block delta /
revision cloud matches the actual change]. [Whether the change affects
coordination established elsewhere].

## Flags
- Changes claimed but not found: [...]
- Changes found but not clouded / title block not updated: [...]
- Changes that break coordination: [...]
```

---

## 6. Issue Log (XLSX/CSV)

A trackable companion to the narrative `.docx`, generated by
`scripts/build_issue_log_xlsx.py`. Produce it whenever the user needs to track,
assign, or status findings (most real jobs, and any active-project work the user
wants tracked rather than answered inline). One row per finding; **`id` matches
the findings-at-a-glance table and the detail entries** so the three
cross-reference.

Columns (in order):

| Column | Contents |
|---|---|
| id | Stable finding number — same across the table, the detail entry, and this log |
| severity | CRITICAL / HIGH / MEDIUM / LOW / VERIFY |
| risk type | permit delay / field RFI / change order / inspection fail / rework / procurement / payment |
| discipline | Civil, Architectural, Coordination, Fuel canopy, UST, … |
| sheet | Sheet number(s) the finding lives on |
| location | Grid line, detail number, keynote, or area description |
| issue | What's wrong / the conflict, with specific values |
| action | What to do |
| responsible party | Who must act (design team / trade / owner / agency) |
| due date | When it must be resolved (blank if unknown) |
| status | Open / In progress / Resolved / Verified |
| city comment # | The plan-check comment this maps to, if any |
| agency | The agency that owns it, if regulatory (MV Building, RCDEH/CUPA, EMWD, …) |

The **risk type** column is what turns the log from a punch list into a forecast —
it tells the owner which findings become money and schedule later, not just which
are "wrong." Keep regulatory rows `[VERIFY]` and never status a row "Complies."
