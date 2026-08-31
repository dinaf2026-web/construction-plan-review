# The voice file

One sample per file. `.md` or `.txt`. Filenames starting with `_` are ignored,
which is how the template stays out of the analysis.

## What goes in

The carousel says 5-10 pieces that already got replies or engagement. For Dina
the standard is narrower and more useful: **writing she would send again exactly
as it stands.** Engagement is the test for social. For a ruling, the test is
whether it survived review. For a city letter, whether it got the answer she
wanted.

Aim for 5-10 per world, not 5-10 total. The worlds do not average:

| World | Good samples |
| --- | --- |
| `judicial` | A ruling, a tentative, a statement of decision, an order |
| `construction` | A city letter, a dispute email, an RFI response, a change-order position |
| `oxford` | A chapter or scene that stayed through revision |
| `devyn` | A memoir chapter that reads the way the book should |
| `social` | Posts that actually performed |
| `email` | Ordinary working email, which is where the real voice lives |

## What stays out

- **Anything Claude drafted**, unless she rewrote it enough to own it. Feeding
  AI prose back in is how a profile drifts toward the model instead of toward
  her. This is the single easiest way to ruin the file.
- Anything she was unhappy with.
- Anything written to someone else's template or house style.
- Raw dictation. Wispr Flow output is input, not voice. Use the cleaned version
  she approved.

## Confidentiality

Judicial and construction samples carry real names, case numbers, addresses, and
party detail. Before a file goes in the voice file:

- Replace party names with initials or role labels. Voice lives in sentence
  shape and word choice, not in who was sued.
- Strip case numbers, permit numbers, and addresses.
- Leave nothing here that could not sit in a repository.

Redaction does not change the measurement. It changes what is at risk.

## Front matter

Every sample starts with this block. `world` drives `--world`; the rest is for
your own sorting.

```
---
world: construction
format: letter
date: 2026-03-14
performance: got the reinstatement approved in four days
---
```

## After adding samples

```bash
python3 ../scripts/analyze_voice.py . --world construction --json ../profiles/construction.json
```

Then update `templates/voice-profile.md` from the report, and run the cold test.
