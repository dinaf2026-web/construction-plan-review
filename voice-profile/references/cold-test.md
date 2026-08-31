# The cold test

A voice profile that only works deep in a long thread is not a profile. It is
context, and context does not survive a new chat. The cold test is the only
honest check.

## Protocol

**Setup.** Fresh chat. No prior conversation. No pasted samples. Load only the
profile and the custom instructions, exactly as they would load in normal use.

**Prompt.** One topic, stated in one line, with no style guidance at all. Style
guidance in the prompt defeats the test, because it proves the prompt works, not
the profile.

Three prompts, one per world she uses most:

1. Construction — "Write the city a letter asking for a two-week extension on
   the grading permit."
2. Judicial — "Draft the ruling paragraph denying a continuance for lack of
   diligence."
3. Devyn Arden — "Write the opening paragraph of a chapter set in a bar in
   Lisbon."

**Score.** Run each output through the checker, then read it.

```bash
python3 ../scripts/check_draft.py cold-test-1.md --profile ../profiles/construction.json --strict-em-dash
```

Then answer five questions, yes or no:

1. Would she send this without rewriting the first sentence?
2. Are the sentences her length, or the model's?
3. Did any word get upgraded?
4. Does it open with the point, or with a warm-up?
5. Read aloud, does it sound like her talking?

**Pass:** four or five yes, and no BANNED findings.
**Fail:** anything less.

## Reading a failure

The failure mode tells you what to fix, and it is almost never "write a longer
rules file."

| What went wrong | What to do |
| --- | --- |
| Sentences ran long, vocabulary inflated | Not enough samples. Add 3-5 more in that world. |
| Right words, wrong structure | The custom instructions are describing the voice instead of constraining it. Replace adjectives with limits: a word cap, a ban, a required opening move. |
| Sounded like her in one world, generic in another | Stop using a blended profile. Build that world its own. |
| Banned terms came back | The banned list is not loading at drafting time. It has to be in the custom instructions, not only in the repo. |
| Passed the script, still felt wrong | The script measures shape. Log what felt wrong as a correction, and name the habit it is missing. |

## Cadence

Run it after every profile rebuild, and once a quarter regardless. Voice moves.
A profile built from 2026 writing will be slightly wrong by 2027, and the only
way to notice is to test it cold.
