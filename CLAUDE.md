# CLAUDE.md

Guidance for AI assistants (Claude Code and similar) working in this repository.

## What this repository is

This is **not an application**. It is a **Claude plugin/marketplace** that packages
a single Claude **skill**: `construction-plan-review`. The "product" is prose
instructions plus three Python helper scripts — Claude *is* the runtime. When a
user asks Claude to review construction plans, Claude loads `SKILL.md`, pulls in
the reference files as each phase needs them, and optionally runs the scripts to
render PDFs and generate `.docx`/`.xlsx` deliverables.

There is no build, no server, no test suite, no package manifest to install. Edits
here change *what Claude does* when the skill triggers, not the behavior of a
compiled program.

## Repository layout

```
.
├── .claude-plugin/
│   ├── marketplace.json          # marketplace "dina-skills" → lists this plugin
│   └── plugin.json               # plugin manifest (name, version, metadata)
├── skills/
│   └── construction-plan-review/
│       ├── SKILL.md              # THE skill: frontmatter + phased workflow
│       ├── references/           # progressive-disclosure detail, loaded per phase
│       │   ├── active-project-review.md   # document-control modes for a live job
│       │   ├── coordination-checks.md     # cross-sheet coordination matrix
│       │   ├── discipline-checklists.md   # per-discipline reading prompts
│       │   ├── moval-agencies.md          # worked CA agency map + Title 24 framing
│       │   ├── output-templates.md        # exact deliverable structures
│       │   ├── owner-rep-modes.md         # document-driven owner's-rep modes
│       │   └── plan-reading-primer.md     # how to actually read a sheet
│       └── scripts/
│           ├── pdf_intake.py              # render PDF pages + build sheet register
│           ├── build_review_docx.py       # review JSON → formatted .docx
│           └── build_issue_log_xlsx.py    # findings JSON → trackable .xlsx/.csv
├── README.md                     # human-facing overview + install steps
├── LICENSE                       # MIT, © Dina Farhat
└── .gitignore
```

## How the skill is structured (mental model)

`SKILL.md` is the entry point and is intentionally self-contained enough to run
without loading every reference. It uses **progressive disclosure**: the top-level
workflow lives in `SKILL.md`, and depth is pushed into `references/*.md` that
Claude reads only when the relevant phase needs them. When editing, preserve this —
keep `SKILL.md` orienting and scannable; put long checklists and templates in
references.

The skill branches on **job phase** before anything else:

1. **Permit-set review** — checking a whole set (or sheet) before/at approval. Runs
   three review *gates* → Phases 1–6 → deliverables. This is the heavy path.
2. **Active-project document control** — a live, permitted job; the input is a
   single doc flowing against the approved set (revised sheet, ASI, bulletin, RFI
   response, shop drawing, site photo). Compact, self-contained workflow near the
   top of `SKILL.md`; full detail in `references/active-project-review.md`. Delivers
   an inline action list, not a formal report.

Within permit-set review there are **effort tiers** (quick look / standard / full)
— match depth to the ask; don't force a full multi-discipline review on a one-sheet
question.

## Non-negotiable domain principles (do not weaken these when editing)

These are the skill's integrity spine. If you touch `SKILL.md` or the references,
every change must keep them true:

- **Read only what is on the sheet.** Never invent, infer, or guess at plan
  content that cannot be seen. An unreadable/missing sheet is a *finding*, not a
  reason to assume.
- **Flag every regulatory item `[VERIFY]`.** Never state a code requirement as
  settled fact; never write that a design "complies," "meets code," or "will be
  approved." Use "appears consistent with" / "should be verified against," and name
  the source to check.
- **Independent accuracy & deficiency check is mandatory** on the permit-set path —
  never merely confirm "did they answer the city?" City comments are the floor, not
  the ceiling.
- **Every finding must be locatable** to a sheet and, where possible, a grid line /
  detail / note callout.
- **Deliverable file types are fixed:** narrative → `.docx`; tracking logs →
  `.xlsx`/`.csv`; quick active-project checks → inline action list. **Never ship
  `.md` as a final deliverable.**

## The scripts

All three are plain `python3 script.py <args>` CLIs with the schema/usage in their
docstring header — read the header before changing behavior. They are **optional
helpers**; the skill still works if a script can't run (read the PDF directly,
write the doc by hand).

| Script | Purpose | Dependency | Fallback |
|---|---|---|---|
| `pdf_intake.py <plans.pdf> <outdir> [--dpi 200]` | Render each page to PNG + write `sheet_register.csv` | **PyMuPDF** (`import fitz`) — not in every runtime | Exits with install guidance; read the PDF pages directly instead |
| `build_review_docx.py <input.json> <out.docx>` | Structured review JSON → formatted `.docx` | `python-docx` | — |
| `build_issue_log_xlsx.py <input.json> <out.xlsx>` | Findings JSON → trackable issue log | `openpyxl` | Falls back to `.csv` automatically |

Conventions the scripts share and that new/edited code must preserve:

- **Fail loud, not silent** on a missing dependency: print actionable install
  guidance (and a fallback) to `stderr`, then a non-zero exit — see `pdf_intake.py`.
  Do not let a missing optional dep produce empty or misleading output.
- **`.docx` formatting defaults are canonical:** Arial; body 12pt; headings 14pt+;
  title 16–17pt; bullets 11pt min; 8pt space-after. Change them in one place
  (`build_review_docx.py` constants), not ad hoc.
- **Severity vocabulary is shared** across scripts and templates:
  `CRITICAL / HIGH / MEDIUM / LOW / VERIFY`, each with a fixed color/fill. Keep the
  set and the color mapping consistent if you touch one.
- **Issue-log columns are a contract:** id, severity, **risk type**, discipline,
  sheet, location, issue, action, responsible, due, status, city comment #, agency.
  The `risk_type` field (permit delay / field RFI / change order / inspection fail /
  rework / procurement / payment) is what makes the log a forecast — don't drop it.
- Read/write files as `utf-8-sig` (the scripts already do) so Excel opens CSVs
  cleanly.

## Editing conventions

- **`SKILL.md` frontmatter matters.** The YAML `name` and `description` drive skill
  triggering. If you broaden or narrow what the skill covers, update the
  `description`'s trigger phrases — and keep `name` in sync with the directory name
  (`construction-plan-review`) and `plugin.json`.
- **Keep three things in sync when they change:** the skill directory name, the
  `name` in `SKILL.md` frontmatter, and `plugin.json` / `marketplace.json`.
- **Bump the version deliberately.** `plugin.json` `version` (currently `0.1.0`)
  follows semver. Commit messages in history use the form
  `Construction Plan Review skill v0.1.0` — mirror that style for releases.
- **Prose style:** the existing files are written as instructions *to Claude*,
  second person, dense but scannable, with `[VERIFY]` used literally. Match that
  register; don't turn instructions into marketing copy.
- **The MOVAL / Riverside / Circle K material is a worked example, not a hard
  dependency.** `references/moval-agencies.md` uses one CA jurisdiction and a
  gas-station/carwash project to show a complex multi-agency case; the skill works
  for any project and jurisdiction. Keep example-specific content quarantined in
  that reference so the rest stays general.

## Validation (no test suite — check these instead)

There is nothing to `npm test` / `pytest`. Before committing, sanity-check:

- **JSON is valid** in any `plugin.json` / `marketplace.json` edit
  (`python3 -m json.tool <file>`).
- **`SKILL.md` frontmatter parses** and `name` still matches the directory.
- **Scripts still run** on a tiny sample if you touched them, e.g.
  `python3 skills/construction-plan-review/scripts/build_review_docx.py sample.json /tmp/out.docx`.
  `pdf_intake.py` needs PyMuPDF; skip it where `fitz` is absent.
- **Reference links resolve** — `SKILL.md` points to `references/*.md` and
  `scripts/*.py` by path; if you rename a file, update every reference to it.

## Git / workflow

- Active development branch for this task: **`claude/claude-md-docs-pwnu10`**.
  Develop, commit, and push here; the default branch is `master`.
- Commit with clear, descriptive messages. Do **not** open a pull request unless
  the user explicitly asks.
- Distribution is via the Claude/Cowork marketplace, not a package registry: users
  add the marketplace (`github.com/dinaf2026-web/construction-plan-review`), sync,
  and install. Anything not committed and pushed does not ship.
