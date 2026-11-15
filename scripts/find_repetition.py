"""List sentence pairs in an article that share wording.

Used by the writing skill's Repetition check: in a long draft, a point
made early can come back much later in nearly the same words. This
script finds pairs of sentences that share four-word sequences (at
least two of the four words must be non-stopwords) and prints them,
most overlap first, with their line numbers in the source file.

It only catches lexical echoes. A point restated in different words
still needs the reviewer's own inventory of points.

Usage: uv run scripts/find_repetition.py <index.md> [--top N]
"""

import argparse
import re

STOPWORDS = set(
    "a an and are as at be by for from has have i in is it its of on or "
    "our so that the their they this to was we were what which who with".split()
)
N = 4


def sentences(path):
    """Yield (line_number, sentence, words) for prose lines of the body."""
    lines = open(path, encoding="utf-8").read().split("\n")
    in_front_matter = lines[0].strip() == "---"
    for number, line in enumerate(lines, 1):
        if in_front_matter:
            if number > 1 and line.strip() == "---":
                in_front_matter = False
            continue
        if not line.strip() or line.startswith((">", "#")):
            continue
        line = re.sub(r"\]\([^)]*\)", "]", line)  # drop link URLs
        for sentence in re.split(r"(?<=[.?!])\s+", line):
            words = re.findall(r"[a-z0-9']+", sentence.lower())
            if len(words) >= N:
                yield number, sentence.strip(), words


def grams(words):
    return {
        tuple(words[i : i + N])
        for i in range(len(words) - N + 1)
        if sum(w not in STOPWORDS for w in words[i : i + N]) >= 2
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("path")
    parser.add_argument("--top", type=int, default=40)
    args = parser.parse_args()

    items = [(n, s, grams(w)) for n, s, w in sentences(args.path)]
    pairs = []
    for i, (line_a, text_a, grams_a) in enumerate(items):
        for line_b, text_b, grams_b in items[i + 1 :]:
            shared = grams_a & grams_b
            if shared:
                pairs.append((len(shared), line_a, line_b, text_a, text_b, shared))
    pairs.sort(key=lambda p: (-p[0], p[1], p[2]))

    for count, line_a, line_b, text_a, text_b, shared in pairs[: args.top]:
        phrases = "; ".join(" ".join(g) for g in sorted(shared)[:3])
        print(f"[{count}] L{line_a} <-> L{line_b}: {phrases}")
        print(f"  A: {text_a[:200]}")
        print(f"  B: {text_b[:200]}\n")


if __name__ == "__main__":
    main()
