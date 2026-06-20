# Plan-Reading Primer

How to actually read a construction sheet, so the discipline checks land on real
content instead of guesses. If a sheet element is unreadable, that is a finding —
do not infer what it "probably" says.

## Sheet numbering convention

Sheets are grouped by discipline with a letter prefix and ordered. Common prefixes:

- **G / T** — General, title, cover, code analysis, sheet index
- **C** — Civil (site, grading, drainage, utility, erosion)
- **A** — Architectural
- **S** — Structural
- **P** — Plumbing
- **M** — Mechanical
- **E** — Electrical
- **L / LS** — Landscape
- **FP / FS** — Fire protection / fire sprinkler
- Project-specific: fuel canopy, UST, dispensing, carwash equipment may use FC,
  UST, FD, CW or be embedded in C/S/A.

The **sheet index** on the cover is authoritative for what *should* be in the set.
Compare it to what's actually in the PDF — missing or extra sheets are findings.

## Title block

Bottom or right edge of every sheet. Read it on each sheet and check consistency:
project name, address, APN, owner, designer/firm, professional stamp and license
number with **expiration date** `[VERIFY]`, sheet number and title, issue date,
and the **revision block** (delta number, description, date). On a revision set,
the title-block delta must match the actual clouded change — a mismatch is a
classic plan-check rejection.

## Scale, dimensions, north

- Each plan-view sheet states a **scale** (e.g., 1/8" = 1'-0", or 1"=20' for
  civil). Dimensions should be consistent with the scale and with each other;
  strings of dimensions should sum to the overall.
- **North arrow** should be consistent across plan-view sheets so the building
  orientation never flips.

## Callouts, sections, details

- A **detail callout** is a bubble (often a circle split by a line) giving a
  detail number over a sheet number — "5/A-6" means detail 5 on sheet A-6.
  Follow every callout: the referenced detail must exist on the referenced sheet.
- A **section cut** is a line with a flag at each end pointing where the section
  is taken; the flag references the sheet/number where the section is drawn.
- **Match lines** mark where a large plan continues on another sheet; the
  continuation must align.

## Grid lines

Structural and architectural plans use a grid (numbers one way, letters the
other). Grid intersections (e.g., "A/1") are the precise-location language of a
plan — use them to pin findings so the design team can navigate straight to the
spot.

## Keynotes, legends, abbreviations

- **Keynotes** are numbered notes referenced by small flags on the plan; each
  number maps to text in the keynote list. Every flag should resolve to a note.
- **Legends** define symbols (fixtures, devices, line types). Every symbol used
  should be in the legend.
- **Abbreviation list** — confirm uncommon abbreviations are defined.

## Civil-specific reading

- **Contours** are lines of equal elevation; closer spacing = steeper. Proposed
  vs. existing are usually different line weights/styles.
- **Spot elevations** are point elevations (e.g., FS = finished surface, FG =
  finished grade, FL = flow line, TC = top of curb, INV = invert, FF/FFE =
  finished floor, TW/BW = top/bottom of wall). Drainage flows from higher to
  lower spot elevations — trace it to a legal discharge point and confirm it runs
  away from buildings.
- **Slope arrows and ratios** (e.g., 2%, 2:1) show direction and steepness.
- **Invert elevations** on pipes must step downhill in the flow direction.

## Reading image-only / scanned sheets

If the PDF pages are images (scanned or flattened), read them visually page by
page with a PDF/vision tool. Zoom into title blocks, keynotes, and dimension
strings. Capture what you can read; flag what you cannot. Never fill an
unreadable value with an assumption — note "illegible on provided copy; verify."
