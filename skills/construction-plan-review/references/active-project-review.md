# Active-Project Review — Document Control for a Job Under Construction

The core skill assumes a *static permit set* being checked before approval. An
ongoing project is different: the set is approved and being built, and a stream of
documents — revised sheets, ASIs, bulletins, RFI responses, shop drawings, field
sketches — flows in against it. Here the governing question is no longer "is this
sheet right?" but **"is this the current set, and what does this new document
change against what is already approved or already built?"**

Use this file when the project is under construction and the user hands you
anything other than a clean first submittal: a revised sheet, an architect's
supplemental instruction, a bulletin, an RFI answer, a shop drawing, a field
photo, or a "which set is current?" question. The three disciplines from the core
skill still hold and are never dropped: **read only what is on the document**
(never invent), **flag regulatory items `[VERIFY]`** (never certify), and **state
what you did not cover**. Several modes here overlap the trackers in
`owner-rep-modes.md` (permit/agency, submittal register, inspection/closeout) —
reach for those for the tracking artifact; use this file for the *document-control
judgment* that feeds them.

---

## 1. Current-set control — establish what is current before anything else

Nothing else in this file is reliable until you know what document you are holding
and whether it is the governing version. Classify every incoming PDF:

- **Type** — current approved/permit set, a revised sheet (delta), an ASI
  (architect's supplemental instruction), a bulletin/PR (proposal request), an RFI
  response, a shop drawing/submittal, a vendor cut sheet, or an informal field
  sketch. Each carries different authority: a stamped permit sheet governs; an RFI
  answer or field sketch may *not* yet be incorporated into the set and may not be
  permitted.
- **Currency** — for any sheet, is it the latest revision of that sheet number?
  Compare delta numbers, revision dates, and title-block dates against the sheet
  index and any prior copy you have.

Flag the classic document-control failures:

- **Stale sheet in use** — an older revision of a sheet still being built from
  while a newer delta exists. This is the single most expensive document-control
  error: work installed to a superseded drawing.
- **Missing deltas** — the title block or revision narrative references a delta
  number that is not reflected on the sheet (or vice-versa).
- **Unclouded changes** — content that differs from the prior version with no
  revision cloud or delta — the reader cannot see what moved.
- **Authority gap** — a change being built from an RFI answer, email, or sketch
  that was never rolled into a permitted revised sheet. Flag whether the change
  needs a permit revision before it is built. `[VERIFY with the building dept /
  AHJ]`.

Output: a short "what is current / what is superseded / what is unincorporated"
statement, plus findings for every stale-sheet or authority-gap risk.

---

## 2. Revision-impact review — when a revised sheet comes in

For each revised sheet or delta, answer four questions in order. Do not stop at
"what changed" — the impact is the point.

1. **What changed?** Follow clouds and deltas first, then verify against actual
   content (clouds are sometimes missing or stale — itself a finding). State the
   change concretely (dimension, elevation, detail, note, count).
2. **Who is affected?** Which trades, which other sheets, which already-issued
   submittals or shop drawings now disagree with the new version.
3. **Does it move cost, schedule, inspection, procurement, or installed work?**
   Tag each — this is the `risk_type` forecast (see `owner-rep-modes.md` mode 2).
4. **Does it conflict with already-built work?** The highest-stakes question on a
   live job. If the revision changes something that is already in the ground or
   framed, flag it as potential rework and pin it to the field condition.

A revision whose title block was *not* updated, or that breaks a coordination
relationship established elsewhere in the set, is a finding — same as in the
core skill's Phase 6, but here the consequence is field rework, not plan-check
rejection.

---

## 3. RFI / ASI / bulletin coordination — check the answer against the set

An RFI response, ASI, or bulletin is only useful if it actually resolves the
question without creating a new one. Cross-check it against the plan set:

- **Does it resolve the conflict it addresses?** Read the original question/
  condition, then test whether the answer fully closes it or leaves a gap.
- **Does it create new conflicts?** An ASI that changes a dimension, detail, or
  spec can break coordination with sheets it never mentions. Run the affected slice
  of the Phase 3 coordination matrix against it.
- **Is it consistent with the current set and with other recent ASIs/bulletins?**
  Sequential ASIs sometimes contradict each other or an earlier RFI answer.

Produce three buckets for each item:

- **Field action** — what gets built/changed, and on which sheet/detail/location.
- **Design-team follow-up** — what the architect/engineer must still issue
  (e.g., the change needs to be incorporated into a revised sheet, or a permit
  revision). Don't invent the design decision — flag it.
- **Possible cost / schedule impact** — the forecast, tagged by `risk_type`.

This stays a *change-impact* exercise, not contract negotiation — see mode 8.

---

## 4. Plan-vs-field check — drawings against the as-built reality

When the user provides site photos, field markups, or field notes, compare them to
the plans. Be honest about method: state what was confirmed from a photo vs. what
still needs a field measurement.

- **Installed work that does not match the drawings** — pin to both the sheet and
  the photo/location.
- **Drawings that don't reflect field conditions** — existing utilities, grades,
  access, or dimensions the plans got wrong or that changed in the field.
- **Areas needing architect/engineer clarification** — where the mismatch needs a
  design call (route to an RFI), not just a note.

This extends `owner-rep-modes.md` mode 6 (existing-condition / photo comparison)
into the live-build phase, where the question is conformance of *installed* work,
not just demolition/existing conditions at the start.

---

## 5. Submittal / shop-drawing cross-check — vendor docs against the design

Compare shop drawings, product data, and equipment submittals against the plans
and specs. The job is to catch where the fabricated/ordered thing won't match the
designed thing *before* it is built or delivered.

- Do shop-drawing dimensions, capacities, and configurations match the plans and
  schedules?
- Do product substitutions change anything downstream (clearances, connections,
  rough-in, structural support, code listing)?
- Are listed/approved ratings present where code requires them? `[VERIFY against
  the applicable code edition]`.

High-value targets on this project type: **fuel canopy** (deferred structural),
**UST** (tank/piping/monitoring submittals + CUPA), **MEP equipment** (rough-in
and capacity), **doors/hardware**, **signage**, **fire systems** (sprinkler/alarm
shop drawings), and **carwash equipment** (water reclaim, sewer, stacking). This
overlaps the submittal register in `owner-rep-modes.md` mode 4 — use that for the
tracking columns; use this for the conformance check itself.

---

## 6. Inspection readiness by sheet — pull the sheets for the next inspection

Given an upcoming inspection, assemble the relevant sheets, notes, and details and
produce a focused readiness checklist for *that* inspection — not the whole-job
closeout list (that's `owner-rep-modes.md` mode 5).

- Identify the inspection (e.g., underground plumbing, footing/foundation,
  rough framing, UST, fire, ADA final) and pull the specific sheets, details, and
  general notes that govern it.
- List what the inspector will check and what must be verifiable on site: required
  details installed, special-inspection sign-offs, depths/slopes/clearances, listed
  assemblies, and any deferred items that must be approved first.
- Flag anything not yet resolved that would fail or delay the inspection.

Example: *before underground plumbing inspection — verify line sizes and slopes
against the plumbing sheet, cleanout locations, grease/oil interceptor detail,
and that the trench/bedding detail is the one called out.* Keep every code item
`[VERIFY]`.

---

## 7. Trade-coordination view — give one trade only what it needs

For a specific trade, summarize from the set only the scope that trade has to
execute and coordinate — a filtered read, not a full multi-discipline review.

- **Electrical** — rough-in locations, panel/feeder scope, SCE/utility
  coordination, fixtures and controls.
- **Plumbing** — tie-ins, points of connection, interceptor, fixture rough-in.
- **Structural** — embeds, anchor bolts, hold-downs, special inspections.
- **Civil/grading** — grading conflicts, drainage, utility crossings, off-site.
- **Fire** — access, hydrants, suppression scope, fuel-dispensing requirements.

Pull the relevant sheets and the coordination relationships that trade depends on
(from Phase 3), and flag where another trade's work or a recent ASI/revision
affects it. The value is a clean, locatable scope slice the trade can actually
build from.

---

## 8. Change-impact flag — not change-order negotiation

Keep this skill on the *plans* side of a change. When a revision, ASI, or RFI
answer carries cost or schedule consequences, say so plainly and tie it to the
documents: *"This revision may affect cost/schedule because it changes
[X] on sheet [Y], which conflicts with already-installed [Z]."* Identify the
impact, the affected scope, and the `risk_type`.

Do **not** price the change, draft the change order, opine on entitlement, or take
a contract position — that is owner/contract territory, not plan review. Flag the
impact and route it; let the user (or counsel, per the construction integrity
rules) handle the negotiation. A change-impact flag that is specific and
document-anchored is worth more than a guess at a number.

---

## Action output — how every active-project check ends

Active-project work is judged by whether someone can act on it, not by length.
Close every check by sorting what you found into these buckets — drop the ones
that don't apply, and pin each item to the document/sheet/location it came from:

- **Do now** — the owner/user's immediate action.
- **Ask design team** — what the architect/engineer must decide or issue (a design
  call you can't make; route to an RFI or a revised sheet).
- **Tell trade** — the specific scope a trade must execute or stop, named to the
  trade.
- **Watch at inspection** — what to verify on site before/at the next inspection.
- **Update the drawing set** — changes that must be incorporated into a permitted
  revised sheet before they are built (flag if a permit revision is required —
  `[VERIFY w/ AHJ]`).

A quick check delivers this inline as a short list. Only escalate to a formal
Findings Log / xlsx issue log when the user wants to track, assign, or status the
items.
