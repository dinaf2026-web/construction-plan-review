#!/usr/bin/env python3
"""Measure a folder of writing samples and emit a voice profile.

Usage:
  python3 analyze_voice.py voice-file/                 # markdown report
  python3 analyze_voice.py voice-file/ --json out.json # machine-readable
  python3 analyze_voice.py voice-file/ --world judicial

Reads .md and .txt files. A sample may carry YAML front matter:
  ---
  world: judicial | construction | oxford | devyn | social | email
  format: ruling | letter | chapter | post | email
  date: 2026-03-14
  performance: high        # optional: why this sample is worth imitating
  ---
"""

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voicelib as V  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BANNED = os.path.join(HERE, "..", "references", "banned-terms.txt")


def read_front_matter(text):
    meta = {}
    if not text.lstrip().startswith("---"):
        return meta
    text = text.lstrip()
    end = text.find("\n---", 3)
    if end == -1:
        return meta
    for line in text[3:end].splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            meta[k.strip().lower()] = v.strip()
    return meta


def collect(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                for n in sorted(names):
                    if not n.lower().endswith((".md", ".txt")):
                        continue
                    if n.startswith("_") or n.lower() == "readme.md":
                        continue
                    files.append(os.path.join(root, n))
        elif os.path.isfile(p):
            files.append(p)
    return files


def fmt_range(lo, hi):
    return "{}-{}".format(lo, hi)


def report(profile, samples):
    m = profile
    sl, rh, vo, hb = (m["sentence_length"], m["rhythm"],
                      m["vocabulary"], m["habits"])
    out = []
    add = out.append
    add("# Measured voice profile\n")
    add("Built from {} sample(s), {} words, {} sentences.\n".format(
        len(samples), m["counts"]["words"], m["counts"]["sentences"]))

    add("## Sentence length\n")
    add("| Metric | Value |")
    add("| --- | --- |")
    add("| Mean words per sentence | {} |".format(sl["mean"]))
    add("| Median | {} |".format(sl["median"]))
    add("| Typical range (p10-p90) | {} |".format(
        fmt_range(sl["p10"], sl["p90"])))
    add("| Longest sentence | {} |".format(sl["max"]))
    add("| Under 12 words | {}% |".format(sl["pct_under_12"]))
    add("| Over 25 words | {}% |".format(sl["pct_over_25"]))
    add("")

    add("## Rhythm\n")
    add("- Sentences per paragraph: **{}**".format(rh["sentences_per_paragraph"]))
    add("- Uniform runs (3+ sentences of near-equal length): **{}**"
        " — longest run {} sentences".format(
            rh["uniform_runs"], rh["longest_uniform_run"]))
    add("")

    add("## Vocabulary\n")
    add("- Mean word length: **{}** characters".format(vo["mean_word_length"]))
    add("- Words of 3+ syllables: **{}%**".format(vo["pct_3plus_syllables"]))
    add("- Type-token ratio: **{}**".format(vo["type_token_ratio"]))
    add("")

    add("## Punctuation and habits\n")
    add("| Habit | Count / rate |")
    add("| --- | --- |")
    add("| Contractions per 100 words | {} |".format(hb["contractions_per_100w"]))
    add("| Em dashes | {} |".format(hb["em_dashes"]))
    add("| Semicolons | {} |".format(hb["semicolons"]))
    add("| Colons | {} |".format(hb["colons"]))
    add("| Parentheticals | {} |".format(hb["parentheticals"]))
    add("| Questions | {} |".format(hb["questions"]))
    add("| Exclamations | {} |".format(hb["exclamations"]))
    add("| Rule-of-three lists | {} |".format(hb["rule_of_three"]))
    add("| Sentences opening But/And/So/Yet | {}% |".format(
        hb["starts_with_but_and"]))
    add("| Sentences opening with I | {}% |".format(hb["starts_with_i"]))
    add("")

    add("## Repeated sentence openers\n")
    for word, n in m["top_openers"]:
        add("- `{}` x{}".format(word, n))
    add("")

    add("## Signature vocabulary\n")
    add(", ".join("{} ({})".format(w, n) for w, n in m["top_words"]))
    add("")

    if m.get("banned"):
        add("## Banned-term hits in your own samples\n")
        add("These are words your rules ban that appear in writing you kept.")
        add("Either the sample is off-voice or the rule is wrong. Decide which.\n")
        for term, repl, sample, line, excerpt in m["banned"]:
            add("- **{}** -> {} — `{}:{}` — ...{}...".format(
                term, repl or "(no replacement listed)", sample, line, excerpt))
        add("")
    else:
        add("## Banned-term hits in your own samples\n")
        add("None. Your samples are clean against the banned list.\n")

    add("## Targets to enforce on new drafts\n")
    add("- Mean sentence length within **{}** words".format(
        fmt_range(max(1, int(sl["mean"]) - 3), int(sl["mean"]) + 3)))
    add("- Flag any sentence over **{}** words".format(int(sl["p90"]) + 5))
    add("- Keep at least **{}%** of sentences under 12 words".format(
        max(0, int(sl["pct_under_12"]) - 10)))
    add("- Contractions near **{}** per 100 words".format(
        hb["contractions_per_100w"]))
    add("- Em dashes: **{}**".format(
        "0 (you do not use them here)" if hb["em_dashes"] == 0
        else "at most {} per piece of this length".format(hb["em_dashes"])))
    add("- No uniform run longer than **{}** sentences".format(
        max(3, rh["longest_uniform_run"])))
    add("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="sample files or a directory")
    ap.add_argument("--json", metavar="FILE", help="also write profile JSON")
    ap.add_argument("--world", help="only analyze samples with this world")
    ap.add_argument("--banned", default=BANNED, help="banned-terms file")
    args = ap.parse_args()

    files = collect(args.paths)
    if not files:
        sys.exit("No .md or .txt samples found in: " + ", ".join(args.paths))

    terms = V.load_banned(args.banned)
    corpus, used, hits = [], [], []
    for path in files:
        with open(path, encoding="utf-8") as fh:
            raw = fh.read()
        meta = read_front_matter(raw)
        if args.world and meta.get("world", "").lower() != args.world.lower():
            continue
        body = V.strip_front_matter(raw)
        if not body.strip():
            continue
        corpus.append(body)
        used.append({"file": os.path.relpath(path), "meta": meta,
                     "words": len(V.words(V.strip_markup(body)))})
        name = os.path.basename(path)
        for term, repl, line, excerpt in V.banned_hits(raw, terms):
            hits.append((term, repl, name, line, excerpt))

    if not corpus:
        sys.exit("No samples matched" +
                 (" world=" + args.world if args.world else ""))

    profile = V.measure("\n\n".join(corpus))
    profile["banned"] = hits
    profile["samples"] = used
    if args.world:
        profile["world"] = args.world

    print(report(profile, used))

    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(profile, fh, indent=2)
        print("\nWrote {}".format(args.json), file=sys.stderr)

    if len(used) < 5:
        print("\nNote: {} sample(s). The carousel says 5-10; under 5 the "
              "numbers are noisy.".format(len(used)), file=sys.stderr)


if __name__ == "__main__":
    main()
