#!/usr/bin/env python3
"""Check a draft against the measured voice profile and the banned list.

Usage:
  python3 check_draft.py draft.md
  python3 check_draft.py draft.md --profile voice-profile.json
  python3 check_draft.py draft.md --strict-em-dash     # legal/construction

Exit code 0 = pass, 1 = drift found. Reports specific lines, not vibes.
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voicelib as V  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BANNED = os.path.join(HERE, "..", "references", "banned-terms.txt")
PROFILE = os.path.join(HERE, "..", "voice-profile.json")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--profile", default=PROFILE)
    ap.add_argument("--banned", default=BANNED)
    ap.add_argument("--strict-em-dash", action="store_true",
                    help="fail on any em dash (legal, construction, letters)")
    args = ap.parse_args()

    with open(args.draft, encoding="utf-8") as fh:
        raw = fh.read()
    body = V.strip_markup(V.strip_front_matter(raw))
    m = V.measure(raw)

    prof = None
    if os.path.exists(args.profile):
        with open(args.profile, encoding="utf-8") as fh:
            prof = json.load(fh)

    findings = []

    # 1. Banned terms - always checked, profile or not.
    for term, repl, line, excerpt in V.banned_hits(raw, V.load_banned(args.banned)):
        findings.append(("BANNED", "line {}: '{}' -> {}  ...{}...".format(
            line, term, repl or "cut or rephrase", excerpt)))

    # 2. Em dashes.
    if m["habits"]["em_dashes"]:
        level = "BANNED" if args.strict_em_dash else "DRIFT"
        findings.append((level, "{} em dash(es). Use commas, periods, or "
                                "restructure.".format(m["habits"]["em_dashes"])))

    # 3. Rule of three.
    if m["habits"]["rule_of_three"]:
        findings.append(("DRIFT", "{} three-item list(s) that may be built for "
                                  "rhythm. Collapse to two or expand.".format(
                                      m["habits"]["rule_of_three"])))

    # 4. Long sentences and uniform rhythm.
    sents = V.sentences(body)
    lengths = [len(V.words(s)) for s in sents]
    cap = int(prof["sentence_length"]["p90"]) + 5 if prof else 30
    for s, n in zip(sents, lengths):
        if n > cap:
            findings.append(("LONG", "{} words (cap {}): {}".format(
                n, cap, s[:110] + ("..." if len(s) > 110 else ""))))

    for start, run in V.uniform_runs(lengths):
        if run >= 4:
            findings.append(("RHYTHM", "sentences {}-{} are all about the same "
                                       "length. Break the pattern.".format(
                                           start + 1, start + run)))

    # 5. Two-idea sentences (a plain-vocabulary tell in her rules).
    for s, n in zip(sents, lengths):
        if n > 20 and s.count(",") >= 3:
            findings.append(("SPLIT", "likely two ideas in one sentence: {}".format(
                s[:110] + ("..." if len(s) > 110 else ""))))

    # 6. Profile drift.
    if prof:
        want = prof["sentence_length"]["mean"]
        got = m["sentence_length"]["mean"]
        if abs(got - want) > 4:
            findings.append(("DRIFT", "mean sentence length {} vs your {} "
                                      "in the samples.".format(got, want)))

        want_c = prof["habits"]["contractions_per_100w"]
        got_c = m["habits"]["contractions_per_100w"]
        if want_c and abs(got_c - want_c) > max(1.0, want_c * 0.6):
            findings.append(("DRIFT", "contractions {} per 100w vs your {}."
                             .format(got_c, want_c)))

        want_s = prof["vocabulary"]["pct_3plus_syllables"]
        got_s = m["vocabulary"]["pct_3plus_syllables"]
        if got_s > want_s + 4:
            findings.append(("DRIFT", "{}% of words are 3+ syllables vs your "
                                      "{}%. The vocabulary got upgraded."
                             .format(got_s, want_s)))
    else:
        print("No profile at {} — running banned-list and rule checks only.\n"
              "Build one: python3 analyze_voice.py voice-file/ --json "
              "../voice-profile.json\n".format(args.profile), file=sys.stderr)

    # Output.
    print("# Voice check: {}\n".format(os.path.basename(args.draft)))
    print("{} words, {} sentences, mean {} words per sentence.\n".format(
        m["counts"]["words"], m["counts"]["sentences"],
        m["sentence_length"]["mean"]))

    if not findings:
        print("PASS. Nothing drifted.")
        return 0

    order = {"BANNED": 0, "SPLIT": 1, "LONG": 2, "RHYTHM": 3, "DRIFT": 4}
    findings.sort(key=lambda f: order.get(f[0], 9))
    print("{} finding(s):\n".format(len(findings)))
    for kind, msg in findings:
        print("- **{}** — {}".format(kind, msg))
    print("\nFix the BANNED and SPLIT items first. Then log any correction you "
          "make by hand in references/corrections-log.md.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
