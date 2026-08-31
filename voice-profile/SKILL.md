---
name: voice-profile
description: "Build, measure, test, and maintain Dina's voice profile from real writing samples. Use when she wants to add a writing sample, build or rebuild the voice profile, check whether a draft actually sounds like her, run a cold test, or log a correction so it sticks. Trigger on 'does this sound like me', 'check this against my voice', 'add this to my voice file', 'build my voice profile', 'run a cold test', 'log a correction', 'that is not how I would say it', or 'why does this still sound like AI'. This is the measurement and memory layer: humanize-writing does the rewriting, my-ai-brain holds the standing rules, and this skill holds the samples, the numbers, and the correction history that keep both honest."
---

# Voice Profile

The rules in `my-ai-brain` and `humanize-writing` were derived from analysis of
past work, but the work itself was never kept. That means the rules cannot be
re-derived, re-checked, or proven. This skill closes that gap. It stores the
samples, measures them, and checks drafts against the measurement.

Three jobs, in order of how often they come up:

1. **Check a draft** against the profile before it goes out.
2. **Log a correction** when Dina rewrites something, so the rule survives.
3. **Build or rebuild the profile** when samples are added.

## Where this sits

| Layer | Skill | What it holds |
| --- | --- | --- |
| Rules | `my-ai-brain` | Standing voice rules, world routing, integrity rules |
| Rewriting | `humanize-writing` | Scrub sequence, 29 patterns, kill list, personas |
| Register | `devyn-arden-voice` | Memoir-specific voice |
| **Evidence** | **this skill** | **Samples, measured numbers, corrections, cold tests** |

Do not restate the other skills' rules here. When a draft needs rewriting, run
the check, then hand the findings to `humanize-writing`. When a rule conflicts
with a measurement, Dina decides and the correction gets logged.

**Standing rule, inherited from `my-ai-brain`:** Dina's stated preference
outranks every file, including this one. When she says "that is not something I
would say," she is right. Fix the file. Never argue the file back at her.

## Mode 1 — Check a draft

Run before anything goes to a city, a court, a reader, or a feed.

```bash
python3 scripts/check_draft.py path/to/draft.md --profile voice-profile.json
# legal, construction, or correspondence: em dashes are a hard fail
python3 scripts/check_draft.py path/to/draft.md --strict-em-dash
```

Findings come back ranked. Fix in this order:

- **BANNED** — a term from `references/banned-terms.txt`. Not negotiable unless
  Dina overrides it, in which case remove the term from the list and log why.
- **SPLIT** — one sentence carrying two ideas. Her rule is one idea per
  sentence. Split it.
- **LONG** — over the cap derived from her own samples.
- **RHYTHM** — four or more sentences of near-identical length. Break the run.
- **DRIFT** — the draft's numbers moved away from her measured baseline.

A clean exit code is not a pass by itself. The script measures shape, not
truth. Accuracy, citation, and code-verification rules in `my-ai-brain` still
govern, and `[VERIFY]` still applies to every regulatory or legal claim.

## Mode 2 — Log a correction (the feedback loop)

This is the part that compounds, and the part that is easiest to skip. Every
time Dina changes a word, that change is training data that disappears unless
it is written down.

When she rewrites anything Claude drafted:

1. Ask nothing. Just capture it.
2. Append a row to `references/corrections-log.md` in the format that file
   specifies: what was written, what she changed it to, and the rule behind it.
3. Decide where the rule belongs:
   - A specific word or phrase to stop using -> add to
     `references/banned-terms.txt` as `term => replacement`
   - A structural habit -> add to `templates/custom-instructions.md`
   - A measurement that was wrong -> note it, and rebuild the profile after the
     next sample is added
4. If the correction contradicts a rule already in `my-ai-brain` or
   `humanize-writing`, say so plainly and tell her which file needs editing.
   Do not silently keep both.

Ten logged corrections are worth more than a hundred pages of style guidance,
because they are hers and they are specific.

## Mode 3 — Add samples and build the profile

The profile is only as good as what goes in the voice file. See
`voice-file/README.md` for what qualifies and what to leave out.

```bash
# whole corpus
python3 scripts/analyze_voice.py voice-file/ --json voice-profile.json

# one world at a time, which is usually what you want
python3 scripts/analyze_voice.py voice-file/ --world judicial --json profiles/judicial.json
python3 scripts/analyze_voice.py voice-file/ --world construction --json profiles/construction.json
```

Build per-world profiles, not one blended profile. A ruling and an Instagram
caption have almost nothing in common at the sentence level, and averaging them
produces a profile that matches neither. The blended run is only useful for
spotting habits that cross every world, like em dash usage.

After a build, read the report and do three things:

1. **Check the banned-term hits inside her own samples.** A banned word in
   writing she chose to keep means either the sample is off-voice or the rule is
   wrong. Raise it. Do not assume the rule wins.
2. **Write the profile** into `templates/voice-profile.md`, filling the measured
   numbers into the prose sections. The numbers are evidence; the prose is what
   Claude actually reads at drafting time.
3. **Regenerate `templates/custom-instructions.md`** so the targets match.

## Mode 4 — Cold test

A profile that only works in a long thread is not a profile, it is context. Run
`references/cold-test.md` after every rebuild. If it fails, the profile is
describing writing rather than producing it, and the fix is more samples and
sharper custom instructions, not a longer rules file.

## Files

```
voice-file/            the samples themselves, one per file, front-mattered
voice-profile.json     measured output, regenerated, not hand-edited
templates/
  voice-profile.md     the profile Claude reads before drafting
  custom-instructions.md  paste-ready block for a Claude Project or skill
references/
  banned-terms.txt     machine-readable, drives both scripts
  banned-list.md       why each entry is there
  corrections-log.md   the feedback loop
  cold-test.md         the blind test protocol
  pattern-analysis.md  what the numbers mean and which ones matter
scripts/
  analyze_voice.py     samples in, profile out
  check_draft.py       draft in, findings out
  voicelib.py          shared measurement
```

## What this skill will not do

- It will not claim a draft sounds like Dina based on reading it. Voice claims
  need the measurement or a sample to compare against.
- It will not invent a sample, a number, or a correction.
- It will not treat a passing script run as editorial approval.
