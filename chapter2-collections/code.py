# Chapter 2: Collections and Word Stats
# MARK: - pytoolkit.py

import argparse
from collections import Counter, defaultdict


def word_stats(words):
    counter = Counter(w.lower().strip(".,!?") for w in words if w)
    by_prefix = defaultdict(list)
    for w in counter:
        by_prefix[w[0]].append(w)
    return counter, by_prefix

def build_parser():
    parser = argparse.ArgumentParser(description="PyToolkit text utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Analyze a text file")
    analyze.add_argument("-f", "--file", required=True, help="Input file")
    analyze.add_argument("-v", "--verbose", action="store_true")
    return parser

def analyze_file(path, verbose=False):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()

    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return

    words = text.split()
    print(f"Words: {len(words)}")

    if verbose:
        print(f"Characters: {len(text)}")
        counter, by_prefix = word_stats(words)
        print(f"Unique words: {len(counter)}")
        print("Top 5 words:")
        for word, count in counter.most_common(5):
            print(f"  {word}: {count}")
        print("Words by prefix:")
        for prefix, grouped_words in by_prefix.items():
            print(f"  {prefix}: {', '.join(grouped_words)}")


def main():
    args = build_parser().parse_args()
    if args.command == "analyze":
        analyze_file(args.file, args.verbose)

if __name__ == "__main__":
    main()