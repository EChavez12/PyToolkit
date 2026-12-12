#!/usr/bin/env python3
# MARK: - chapter4.py

"""Chapter 4: Lab functools Caching and Paritials"""
# MARK: - Imports
import argparse
import io
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from functools import lru_cache, partial, wraps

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
    cleaned_words = [
        w.lower().strip(".,!?") for w in words
    ]
    counter = Counter(w for w in cleaned_words if w)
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
# MARK: - chapter4.py functools Caching and Partials
@lru_cache(maxsize=32)
def cached_word_count(text):
    return len(text.split())
def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        return func(*args, **kwargs)
    return wrapper
# MARK: - Analize File with Caching and Logging
@log_call
def analyze_file(path, verbose=False):
    text = safe_read(path)
    if not text:
        return
    words = text.split()
    print(f"Words: {cached_word_count(text)}")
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
# MaRK: - chapter4.py partial function to create a version of analyze_file with verbose=False
analyze_short = partial(analyze_file, verbose=False)

# MARK: - chapter3.py Report Capture
def capture_report(path):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        print(f"Analyzing {path}")
    return buffer.getvalue()

# MARK: - Main Function
def main():
    args = build_parser().parse_args()
    if args.command == "analyze":
        if args.verbose:
            analyze_file(args.file, verbose=True)
        else:
            analyze_short(args.file)
    elif args.command == "read":
        content = safe_read(args.file)
        if content:
            print(content)
    elif args.command == "report":
        report = capture_report(args.file)
        print(report, end='')

if __name__ == "__main__":
    main()