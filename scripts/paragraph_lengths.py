"""List the prose paragraphs of an article that exceed a word count.

Used by the writing skill's Paragraphing check: a very long paragraph
usually carries more than one move in the argument. This script prints
the median paragraph length and every prose paragraph over the
threshold, longest first, with its line number and opening words.
Headings, blockquotes, lists, images, and shortcodes are skipped, and
link URLs are not counted as words.

Usage: uv run scripts/paragraph_lengths.py <index.md> [--max N]
"""

import argparse
import re
import statistics

SKIP = re.compile(r"^(#|>|[-*+] |\d+\. |!\[|\{\{|<)")


def paragraphs(path):
    """Yield (line_number, text) for each prose paragraph of the body."""
    lines = open(path, encoding="utf-8").read().split("\n")
    start = 0
    if lines and lines[0].strip() == "---":
        start = lines.index("---", 1) + 1
    block, first = [], None
    for number, line in enumerate(lines[start:], start + 1):
        if line.strip():
            if not block:
                first = number
            block.append(line)
            continue
        if block:
            yield first, " ".join(block)
            block = []
    if block:
        yield first, " ".join(block)


def word_count(text):
    return len(re.sub(r"\]\([^)]*\)", "]", text).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("path")
    parser.add_argument("--max", type=int, default=300)
    args = parser.parse_args()

    prose = [
        (n, word_count(t), t)
        for n, t in paragraphs(args.path)
        if not SKIP.match(t.lstrip())
    ]
    counts = [c for _, c, _ in prose]
    print(f"{len(prose)} prose paragraphs, median {statistics.median(counts):.0f} words")
    long = sorted((p for p in prose if p[1] > args.max), key=lambda p: -p[1])
    print(f"{len(long)} over {args.max} words:")
    for number, count, text in long:
        print(f"  line {number}: {count} words: {text[:70]}...")


if __name__ == "__main__":
    main()
