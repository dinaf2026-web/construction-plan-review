# Voice Profile

A Claude skill that keeps the evidence behind a personal writing voice: the real
samples, the measured numbers, and the corrections that accumulate over time.

It is built around a simple problem. Voice rules written from memory drift, and
nobody notices, because there is nothing to check them against. Rules derived
from analysis of past work cannot be re-derived once the work is gone.

This skill keeps the work.

## What it does

- **Stores samples.** One file per piece, tagged by world, redacted before it
  lands.
- **Measures them.** Sentence length distribution, vocabulary weight, rhythm,
  punctuation habits, signature words. Numbers, not adjectives.
- **Checks drafts.** Banned terms with line numbers, sentences over the cap,
  uniform rhythm runs, and drift from the measured baseline. Exit code 1 when
  something moved.
- **Captures corrections.** A defined format so a rewrite becomes a rule instead
  of evaporating.
- **Cold-tests.** A fresh chat with no context, which is the only honest check
  that a profile produces the voice rather than describing it.

## Quick start

```bash
# 1. Drop 5-10 pieces into voice-file/, one per file, with front matter.
#    See voice-file/README.md for what qualifies.

# 2. Measure them, one world at a time.
python3 scripts/analyze_voice.py voice-file/ --world construction \
    --json profiles/construction.json

# 3. Fill templates/voice-profile.md and templates/custom-instructions.md
#    from the report.

# 4. Check every draft before it goes out.
python3 scripts/check_draft.py draft.md \
    --profile profiles/construction.json --strict-em-dash
```

## Requirements

Python 3.8 or later. Standard library only. No install, no network.

## How it fits with the other skills

| Layer | Skill |
| --- | --- |
| Standing rules and world routing | `my-ai-brain` |
| Rewriting and de-AI passes | `humanize-writing` |
| Memoir register | `devyn-arden-voice` |
| Samples, measurement, corrections | this one |

It does not restate the others. It gives them something to check against.

## What it deliberately does not do

It does not rewrite text, and it does not judge whether writing is good or true.
It measures shape. A draft can pass every check and still be wrong on the facts,
and on anything legal, regulatory, or code-related the verification rules in
`my-ai-brain` govern.
