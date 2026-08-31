"""Shared text measurement for the voice-profile skill. Stdlib only."""

import os
import re

ABBREV = {
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs", "v", "no", "cf",
    "etc", "e.g", "i.e", "approx", "dept", "inc", "ltd", "co", "corp", "fig",
    "al", "ed", "eds", "pp", "p", "ch", "sec", "art", "ex", "cal", "app",
}

CONTRACTIONS = re.compile(
    r"\b\w+'(?:s|t|re|ve|ll|d|m|clock)\b|\b(?:can't|won't|don't|isn't|it's|"
    r"that's|you're|we're|they're|i'm|i've|didn't|doesn't|wasn't|aren't)\b",
    re.I,
)

STOPWORDS = set("""
a about above after again against all am an and any are as at be because been
before being below between both but by can cannot could did do does doing down
during each few for from further had has have having he her here hers herself
him himself his how i if in into is it its itself just me more most my myself
no nor not now of off on once only or other our ours ourselves out over own
same she should so some such than that the their theirs them themselves then
there these they this those through to too under until up very was we were
what when where which while who whom why will with would you your yours
yourself yourselves will shall may might must one two also get got make made
said say says go goes went come came take took give gave know knew think
thought see saw want use used need
""".split())

WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")


def strip_front_matter(text):
    """Remove a leading YAML front-matter block, if present."""
    if text.lstrip().startswith("---"):
        text = text.lstrip()
        end = text.find("\n---", 3)
        if end != -1:
            nl = text.find("\n", end + 1)
            return text[nl + 1:] if nl != -1 else ""
    return text


def strip_markup(text):
    """Drop fenced code, headings, list bullets, and inline markdown noise."""
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"^\s{0,3}#{1,6}\s+.*$", "", text, flags=re.M)
    text = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", text, flags=re.M)
    text = re.sub(r"^\s*>\s?", "", text, flags=re.M)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\*\*|__|\*|_", "", text)
    text = re.sub(r"^\s*\|.*\|\s*$", "", text, flags=re.M)
    return text


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def sentences(text):
    """Split into sentences, guarding common abbreviations and initials."""
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    out, buf = [], []
    for tok in re.split(r"(?<=[.!?])\s+", text):
        buf.append(tok)
        stripped = tok.rstrip('."\')')
        last = stripped.rsplit(" ", 1)[-1].rstrip(".").lower()
        is_initial = len(last) == 1 and stripped.endswith(".")
        if last in ABBREV or is_initial:
            continue
        out.append(" ".join(buf).strip())
        buf = []
    if buf:
        out.append(" ".join(buf).strip())
    return [s for s in out if WORD_RE.search(s)]


def words(text):
    return WORD_RE.findall(text)


def syllables(word):
    w = word.lower().strip("'-")
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    return max(n, 1)


def pct(part, whole):
    return round(100.0 * part / whole, 1) if whole else 0.0


def median(values):
    if not values:
        return 0
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2.0


def percentile(values, p):
    if not values:
        return 0
    s = sorted(values)
    idx = min(int(round((p / 100.0) * (len(s) - 1))), len(s) - 1)
    return s[idx]


def load_banned(path):
    """Parse banned-terms.txt: `term` or `term => replacement`, # comments."""
    terms = []
    if not os.path.exists(path):
        return terms
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            term, _, repl = line.partition("=>")
            terms.append((term.strip(), repl.strip()))
    return terms


def banned_hits(text, terms):
    """Find banned terms in text, returning (term, replacement, line, excerpt)."""
    hits = []
    lines = text.splitlines()
    for term, repl in terms:
        pattern = re.compile(
            r"(?<!\w)" + re.escape(term).replace(r"\ ", r"\s+") + r"(?!\w)", re.I
        )
        for i, line in enumerate(lines, 1):
            for m in pattern.finditer(line):
                start = max(0, m.start() - 30)
                hits.append((term, repl, i, line[start:m.end() + 30].strip()))
    return hits


RULE_OF_THREE = re.compile(
    r"\b[\w'-]+(?:\s+[\w'-]+){0,2},\s+[\w'-]+(?:\s+[\w'-]+){0,2},\s+and\s+"
    r"[\w'-]+(?:\s+[\w'-]+){0,2}\b"
)


def measure(text):
    """Return the metric dict for one body of prose."""
    body = strip_markup(strip_front_matter(text))
    paras = paragraphs(body)
    sents = sentences(body)
    lengths = [len(words(s)) for s in sents]
    all_words = words(body)
    n_words = len(all_words)

    openers = [words(s)[0].lower() for s in sents if words(s)]
    opener_counts = {}
    for o in openers:
        opener_counts[o] = opener_counts.get(o, 0) + 1

    freq = {}
    for w in all_words:
        lw = w.lower()
        if lw in STOPWORDS or len(lw) < 3:
            continue
        freq[lw] = freq.get(lw, 0) + 1

    long_words = sum(1 for w in all_words if syllables(w) >= 3)
    uniform = uniform_runs(lengths)

    return {
        "counts": {
            "paragraphs": len(paras),
            "sentences": len(sents),
            "words": n_words,
        },
        "sentence_length": {
            "mean": round(sum(lengths) / len(lengths), 1) if lengths else 0,
            "median": median(lengths),
            "p10": percentile(lengths, 10),
            "p90": percentile(lengths, 90),
            "max": max(lengths) if lengths else 0,
            "pct_under_12": pct(sum(1 for n in lengths if n < 12), len(lengths)),
            "pct_over_25": pct(sum(1 for n in lengths if n > 25), len(lengths)),
        },
        "rhythm": {
            "uniform_runs": len(uniform),
            "longest_uniform_run": max((r[1] for r in uniform), default=0),
            "sentences_per_paragraph": round(
                len(sents) / len(paras), 1) if paras else 0,
        },
        "vocabulary": {
            "mean_word_length": round(
                sum(len(w) for w in all_words) / n_words, 2) if n_words else 0,
            "pct_3plus_syllables": pct(long_words, n_words),
            "type_token_ratio": round(
                len(set(w.lower() for w in all_words)) / n_words, 3
            ) if n_words else 0,
        },
        "habits": {
            "contractions_per_100w": round(
                100.0 * len(CONTRACTIONS.findall(body)) / n_words, 2
            ) if n_words else 0,
            "em_dashes": body.count("—"),
            "semicolons": body.count(";"),
            "colons": body.count(":"),
            "parentheticals": body.count("("),
            "questions": sum(1 for s in sents if s.rstrip().endswith("?")),
            "exclamations": sum(1 for s in sents if s.rstrip().endswith("!")),
            "rule_of_three": len(RULE_OF_THREE.findall(body)),
            "starts_with_but_and": pct(
                sum(1 for o in openers if o in ("but", "and", "so", "yet")),
                len(openers),
            ),
            "starts_with_i": pct(
                sum(1 for o in openers if o == "i"), len(openers)
            ),
        },
        "top_openers": sorted(
            opener_counts.items(), key=lambda kv: -kv[1])[:8],
        "top_words": sorted(freq.items(), key=lambda kv: -kv[1])[:25],
    }


def uniform_runs(lengths, tol=2, min_run=3):
    """Runs of >=min_run consecutive sentences within tol words of each other."""
    runs, i = [], 0
    while i < len(lengths):
        j = i + 1
        while j < len(lengths) and abs(lengths[j] - lengths[j - 1]) <= tol:
            j += 1
        if j - i >= min_run:
            runs.append((i, j - i))
        i = j if j > i + 1 else i + 1
    return runs
