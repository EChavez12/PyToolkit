import argparse
import io
import importlib
from contextlib import redirect_stdout
from collections import Counter, defaultdict
from .stats import word_stats, read_lines, count_lines
from functools import lru_cache, wraps, partial

# MARK: - chaper6.py importlib Plugin Loader
def load_plugin(name):
    module = importlib.import_module(f"pytoolkit.plugins.{name}")
    return module.apply

# MARK: - chaper1.py Argsparse
def build_parser():
    parser = argparse.ArgumentParser(description="PyToolkit text utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Analyze a text file")
    analyze.add_argument("-f", "--file", required=True, help="Input file")
    analyze.add_argument("-v", "--verbose", action="store_true")
    analyze.add_argument("-p", "--plugin", help="Plugin to apply to text")
    read = sub.add_parser("read", help="Read a text file safely")
    read.add_argument("-f", "--file", required=True, help="Input file")
    report = sub.add_parser("report", help="Capture report of analysis")
    report.add_argument("-f", "--file", required=True, help="Input file")
    return parser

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
def analyze_file(path, verbose=False, plugin=None):
    counter = Counter()
    by_prefix = defaultdict(set)
    line_count = 0
    word_count = 0
    char_count = 0

    try:
        line_count = count_lines(path)

        if plugin:
            apply_plugin = load_plugin(plugin)
        for line in read_lines(path):
            if plugin:
                print(f"before plugin: {line}")
                line = apply_plugin(line)
                print(f"after plugin: {line}")
            words = line.split()
            word_count += cached_word_count(line)
            char_count += len(line)

            line_counter, line_prefixes = word_stats(words)
            counter.update(line_counter)

            for prefix, grouped_words in line_prefixes.items():
                by_prefix[prefix].update(grouped_words)
    except FileNotFoundError:
        print(f"Error: {path} not found")
        return
    print(f"Lines: {line_count}")
    print(f"Words: {word_count}")
    if verbose:
        print(f"Characters: {char_count}")
    print(f"Unique words: {len(counter)}")
    print("Top 5 words:")
    for word, count in counter.most_common(5):
        print(f"  {word}: {count}")
    print("Words by prefix:")
    for prefix, grouped_words in by_prefix.items():
        print(f"  {prefix}: {', '.join(sorted(grouped_words))}")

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
            analyze_file(args.file, verbose=True, plugin=args.plugin)
        else:
            analyze_short(args.file, plugin=args.plugin)
    elif args.command == "read":
        content = safe_read(args.file)
        if content:
            print(content)
    elif args.command == "report":
        report = capture_report(args.file)
        print(report, end='')

if __name__ == "__main__":
    main()