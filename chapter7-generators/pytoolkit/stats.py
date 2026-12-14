"""Word statistics functions"""

from collections import Counter, defaultdict

def word_stats(words):
    cleaned_words = [
        w.lower().strip(".,!?") for w in words
    ]
    counter = Counter(w for w in cleaned_words if w)
    by_prefix = defaultdict(list)
    for w in counter:
        by_prefix[w[0]].append(w)
    return counter, by_prefix

#MARK: - chapter7.py Generators
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")

def count_lines(path):
    return sum(1 for _ in read_lines(path))