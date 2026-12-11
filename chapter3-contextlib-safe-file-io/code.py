#!/usr/bin/env python3
# MARK: - chapter3.py

"""Chapter 3: Contextlib and Safe File I/O"""
# MARK: - Imports
import argparse
import io
from collections import Counter, defaultdict
from contextlib import redirect_stdout

# MARK: - chaper1.py Argsparse
def build_parser():
    parser = argparse.ArgumentParser(description="PyToolkit text utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Analyze a text file")
    analyze.add_argument("-f", "--file", required=True, help="Input file")
    analyze.add_argument("-v", "--verbose", action="store_true")
    read = sub.add_parser("read", help="Read a text file safely")
    read.add_argument("-f", "--file", required=True, help="Input file")
    report = sub.add_parser("report", help="Capture report of analysis")
    report.add_argument("-f", "--file", required=True, help="Input file")
    return parser

# MARK: - chapter2.py Collections and Word Stats
def word_stats(words):
    counter = Counter(w.lower().strip(".,!?") for w in words if w)
    by_prefix = defaultdict(list)
    for w in counter:
        by_prefix[w[0]].append(w)
    return counter, by_prefix

# MARK: - chapter3.py Safe File I/O
def safe_read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: {path} not found")
        return ""
def analyze_file(path, verbose=False):
    text = safe_read(path)
    if not text:
        return
    words = text.split()
    print(f"Words: {len(words)}")
    if verbose:
        print(f"Characters: {len(text)}")

# MARK: - chapter2.py Collections and Word Stats
        counter, by_prefix = word_stats(words)
        print(f"Unique words: {len(counter)}")
        print("Top 5 words:")
        for word, count in counter.most_common(5):
            print(f"  {word}: {count}")
        print("Words by prefix:")
        for prefix, grouped_words in by_prefix.items():
            print(f"  {prefix}: {', '.join(grouped_words)}")
def capture_report(path):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        print(f"Analyzing {path}")
    return buffer.getvalue()

# MARK: - Main Function
def main():
    args = build_parser().parse_args()
    if args.command == "analyze":
        analyze_file(args.file, args.verbose)
    elif args.command == "read":
        content = safe_read(args.file)
        if content:
            print(content)
    elif args.command == "report":
        report = capture_report(args.file)
        print(report, end='')

if __name__ == "__main__":
    main()