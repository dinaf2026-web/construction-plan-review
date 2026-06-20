# Cross-Sheet Coordination Checks

The single highest-value part of a plan review. A sheet can be internally perfect
and still be wrong because it contradicts another sheet. These contradictions are
invisible if you read sheets in isolation — they only appear when you hold two
sheets against each other. In construction they surface later as RFIs, change
orders, failed inspections, and disputes, so catching them now is where the money
is. Default coordination findings to HIGH severity unless clearly trivial.

How to run this pass: during the discipline reads (Phase 2) you captured the
numbers each sheet *asserts* (dimensions, elevations, counts, sizes, locations).
Now compare those assertions across sheets. When two sheets disagree, that is a
finding — and you generally cannot tell which sheet is "right," so report the
conflict and the two values, and let the design team resolve it.

## The coordination matrix

### Architectural ↔ Civil
- Building footprint and dimensions identical on both site plans.
- Setbacks, property lines, easements match.
- Parking count and stall/aisle dimensions match.
- Accessible path of travel continuous and consistent.
- Trash enclosure, equipment, and screening in the same place.
- Finished-floor elevation (FFE) on architectural/structural = pad/FF on civil.

### Architectural ↔ Structural
- Grid lines and column locations identical.
- Overall and bay dimensions match.
- Wall locations, openings, and shafts align.
- Roof slopes/heights consistent.
- Stair/elevator/shaft openings coordinated.

### Structural ↔ MEP (mechanical/electrical/plumbing)
- Equipment locations have structural support (esp. rooftop units).
- Penetrations through structural members shown and acceptable.
- Embeds/anchors for equipment and canopy present.
- Floor/roof openings for ducts, shafts, and pipes coordinated.

### Civil ↔ Plumbing
- Sewer point of connection (POC) and invert match between civil utilities and
  plumbing.
- Domestic water POC, size, and meter match.
- Storm drainage vs. site plumbing/area drains consistent.
- Interceptors (grease/sand-oil) shown consistently and sized.

### Mechanical ↔ Electrical
- Every mechanical unit has a matching electrical circuit/load.
- Equipment schedule loads = panel schedule loads.
- Disconnects and dedicated circuits present for each unit.

### Plumbing ↔ Electrical
- Water heaters, pumps, and powered plumbing equipment have circuits.
- Loads reflected in panel schedule.

### Schedules ↔ Plans (all disciplines)
- Door/window/finish tags on plans all exist in the schedules (and vice versa).
- Mechanical/plumbing/electrical equipment tags match their schedules.
- Panel schedule circuit count and totals match the single-line diagram.

### Details/sections ↔ Plans
- Every callout bubble points to a detail/section that actually exists on the
  referenced sheet.
- The detail's conditions match the location it is called from.

### Fuel / Canopy / UST / Fire (Circle K-specific)
- Island and dispenser count and layout identical across fuel canopy, UST,
  fire, and civil sheets.
- Canopy column layout consistent with foundation/structural and the project's
  established design (watch for revision history, e.g., column-count changes).
- UST tank pad and piping coordinate with civil grading and structural.
- Fire access, hydrants, and emergency shutoffs coordinate with civil utilities
  and the fueling layout.
- Vapor recovery components coordinate between UST/plumbing and the SCAQMD scope.

### Carwash
- Equipment power (electrical), support (structural), and utilities (plumbing/
  civil sewer + reclaim) all coordinate.
- Stacking/queue geometry on the site plan doesn't conflict with drive aisles or
  ROW.

## Reporting coordination findings

State both values and both locations so the conflict is undeniable and locatable:

> **[HIGH] Coordination — FFE conflict.** Architectural A-2.0 shows finished
> floor elevation 1487.50; civil grading C-3 shows pad/FF 1486.90 at the same
> building corner (grid A/1). These must reconcile — a 0.6 ft difference will
> drive grading, ADA approach slopes, and utility inverts. Design team to confirm
> the controlling elevation and revise the other sheet.
