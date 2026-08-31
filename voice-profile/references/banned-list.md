# Banned list — why each group is there

The machine-readable list is `banned-terms.txt`. Both scripts read it. This file
explains the groups so the list can be edited with judgment instead of guessed
at.

## Format

```
term => replacement
term
```

Case-insensitive, whole-word, whitespace-flexible, so `pursuant to` matches
`Pursuant  to`. The replacement is a hint for whoever fixes the hit, not an
automatic substitution. Nothing rewrites text on its own.

## The groups

**Formal-clothes phrasing** (from `my-ai-brain`, "Never write these"). Ordinary
ideas dressed up. `pursuant to`, `prior to`, `thereafter`, `shall be deemed`.
Every one came from a real correction to a real ruling. These are the highest
confidence entries in the file.

**The kill list** (from `humanize-writing`). Model vocabulary: `delve`,
`leverage`, `seamless`, `robust`, `tapestry`. Not wrong words in general, but
words that signal the writing came from a model rather than from her.

**AI filler vocabulary.** The broader set: `crucial`, `pivotal`, `comprehensive`,
`nuanced`, `showcase`. These earn a look, not an automatic cut. If the word is
the most precise choice, it stays and the hit is noise.

**Chatbot artifacts.** `I hope this helps`, `let me know if`, `great question`.
These have no business in anything she sends. No judgment needed.

**LinkedIn and social tells.** `Excited to share`, `Humbled to announce`. Dead
on arrival in her feed.

## Terms of art are not banned and never will be

`adjudicated`, `community property`, `reserved jurisdiction`, `without
prejudice`, `time rule`, `successor in interest`, `defined benefit plan`,
`nonmember spouse`.

Simplifying these is worse than the problem it fixes. If one ever lands in this
file, that is a bug. The rule targets ordinary ideas in formal clothes, not
technical accuracy.

## Adding and removing

**Add** when a correction produces a word she rejected. Log it in
`corrections-log.md` first, then add the line. The log is the evidence; the list
is the enforcement.

**Remove** when a term fires on writing she kept. Her usage outranks the list.
Delete the line, note it in the log, and move on. A banned list that produces
false positives gets ignored, and an ignored list stops working entirely.
