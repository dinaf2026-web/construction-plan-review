# Owner's-Rep Modes

A plan review can do more than describe the plans — it can run the parts of an
owner's-representative's job that depend on reading the documents. Offer or apply
these modes when the engagement and inputs warrant them. Each is optional and
additive to the core review; pull in only what the user needs. Keep the same
disciplines as the core review: flag `[VERIFY]` on regulatory items, pin findings
to a sheet/location, and never invent content.

## 1. Bid / estimate cross-check
Compare the plans against a proposal, bid, or estimate. Surface: scope on the
plans that is missing from the bid; bid line items with no corresponding plan
scope; quantities that disagree (counts, areas, lengths); exclusions and
allowances that hide real cost; and "by others" gaps. Output as issues with
`risk_type = Payment` or `Change order`. Inputs needed: the plan set + the
proposal/estimate (and subcontractor quotes if available).

## 2. RFI / change-order risk log
For each finding, predict the downstream consequence if it is not resolved now:
permit delay, field RFI, change order, inspection fail, rework, procurement
delay, or payment risk. This is the `risk_type` column in the issue log
(`scripts/build_issue_log_xlsx.py`). The value is foresight — telling the owner
which issues become money and schedule later, not just which are "wrong."

## 3. Permit / agency tracker
Build a tracker of every approval the project needs: agency, required approval,
the trigger sheet/scope, the required document, responsible party, status,
deadline, and verification source. For MOVAL/Circle K, seed it from
`references/moval-agencies.md` (CUP/Planning, Building/Willdan, MVFD, RCDEH/CUPA
UST, EMWD, SCAQMD, Transportation/Flood). Use the issue-log script or a dedicated
tracker sheet. Keep every agency requirement `[VERIFY]`.

## 4. Submittal / deferred-item register
List every deferred submittal and required submittal the plans call for or imply:
trusses, canopy (deferred structural), fire sprinklers, UST, equipment, signage,
Title 24 forms, special inspections, shop drawings. Columns: item, responsible
party, status, needed-by, and the sheet/note that calls for it. Missing or
un-tracked deferred items are a common source of late surprises.

## 5. Inspection / closeout checklist
Build the closeout/inspection list the project will be held to: special
inspections (per the structural notes), compaction/soils, concrete, fire final,
ADA, UST/CUPA, EMWD, SCAQMD, warranties, as-builts, O&M manuals. Tie each to the
sheet/agency that requires it. Useful near the end of a job and to confirm the
plans actually call out the inspections that will be required.

## 6. Existing-condition / photo comparison
Compare the plans to site photos or field conditions: demolition conditions,
existing utilities, access constraints, and field conflicts the plans don't
reflect. Pin each conflict to both the sheet and the photo. Honest about method:
note what was confirmed from photos vs. what still needs a field check.

## 7. Specs / project-manual review
When a project manual / specifications exist, catch conflicts between drawings and
specs: drawing-vs-spec contradictions, substitutions, warranty language, product
requirements, Division 01 submittal requirements, and "by others" gaps. A
drawing that disagrees with its spec is a dispute waiting to happen — flag both
locations.

---

When a mode produces tracked data (modes 1–5 especially), prefer the issue-log
output (`scripts/build_issue_log_xlsx.py`) so it is sortable, assignable, and
status-trackable, alongside the narrative `.docx`. The goal is an owner's-rep
command center — issue tracker, agency tracker, bid/scope checker, RFI/change-
order predictor, and closeout helper — not just a report.
