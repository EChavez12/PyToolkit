# MARK: - hello.py

# Contents of the hello.py 

"""Chapter 0: VS Code and Python Setup"""

print("Hello from PyToolkit!")

# MARK: - pytoolkit.py

# Contents of the pytoolkit.py

""" Chapter 1: PyToolkit CLI """
#!/usr/bin/env python3
import argparse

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
        

def main():
    args = build_parser().parse_args()
    if args.command == "analyze":
        analyze_file(args.file, args.verbose)

if __name__ == "__main__":
    main()