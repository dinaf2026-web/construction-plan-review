# What the numbers mean

`analyze_voice.py` reports a lot. Four measurements carry most of the signal for
Dina's voice; the rest are context.

## The four that matter

**Mean sentence length, and the share under 12 words.** Her standing rule is
short sentences, one idea each. This is the number that proves whether a draft
obeyed it. The share under 12 words matters more than the mean, because a mean
can be hit by alternating very long and very short sentences, which is not what
she writes.

**Percentage of words with three or more syllables.** This is the vocabulary
upgrade detector. When Claude reaches for a formal word, this number climbs
before anything else does. A draft four points above her baseline has been
dressed up, even if no individual word looks wrong.

**Em dash count.** Zero in legal, construction, and correspondence. Her original
Rogers ruling had none; a draft introduced three and all three came out. This is
the cheapest possible check and it catches a real habit of the model.

**Uniform runs.** Four or more consecutive sentences within two words of each
other. Human writing is uneven. Model writing settles into a rhythm and stays
there, and it is the tell that survives every other cleanup.

## The rest, and what they are for

- **Contractions per 100 words** — separates her working voice from her judicial
  voice. Expect near zero in a ruling and much higher in email. If email comes
  back at zero, the draft is stiff.
- **Type-token ratio** — vocabulary variety. A low ratio is repetition. A high
  one in a short piece often means elegant variation, which is pattern 11 in
  `humanize-writing`: cycling synonyms for the same noun instead of reusing it.
- **Sentence openers** — three or more sentences opening on the same word is
  usually accidental. Her rule against starting multiple paragraphs with "I"
  lives here.
- **Rule-of-three count** — three-item lists built for rhythm. The regex
  over-reports, since real three-item lists exist. Treat every hit as a question,
  not a finding.
- **Signature vocabulary** — the words she actually reaches for. Useful when
  writing custom instructions, because naming five real words she uses does more
  than any adjective about tone.

## Reading the banned-term hits inside her own samples

The analyzer checks her samples against her own banned list. A hit is
information, not an error, and there are only two explanations:

1. The sample is off-voice, and it does not belong in the voice file.
2. The rule is too broad, and the word is fine in that context.

Raise it and let her decide. Do not quietly assume the rule wins. The rules were
derived from her writing in the first place, so her writing is the higher
authority when the two disagree.

## What none of this measures

Whether the writing is any good. Whether it is true. Whether the citation is
real. Whether the code section says what the draft claims it says.

The numbers catch a draft that sounds like a model. They say nothing about a
draft that is confidently wrong, and a voice-perfect ruling with an invented
citation is worse than a clumsy one with a real cite. `my-ai-brain` governs
accuracy and the `[VERIFY]` protocol. This skill does not touch it.
