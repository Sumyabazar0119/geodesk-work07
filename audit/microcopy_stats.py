"""Before/After microcopy statistics (W07, US-7.4).

Run from the repository root:  python audit/microcopy_stats.py
Writes audit/microcopy.diff and prints the word-count and frequency tables.
"""
import difflib
import re
from collections import Counter
from pathlib import Path

AUDIT = Path(__file__).resolve().parent


def load(name):
    lines = (AUDIT / name).read_text(encoding="utf-8").splitlines()
    return {line.split("]")[0][1:]: line.split("] ", 1)[1] for line in lines}


def words(text):
    return re.findall(r"[\wөүӨҮ.>=]+", text.lower())


def main():
    before, after = load("microcopy_before.txt"), load("microcopy_after.txt")
    diff = difflib.unified_diff(
        (AUDIT / "microcopy_before.txt").read_text(encoding="utf-8").splitlines(),
        (AUDIT / "microcopy_after.txt").read_text(encoding="utf-8").splitlines(),
        "before", "after", lineterm="")
    (AUDIT / "microcopy.diff").write_text("\n".join(diff) + "\n", encoding="utf-8")
    print("touchpoint | words before | words after | chars before | chars after")
    for key in before:
        print(key, len(words(before[key])), len(words(after[key])),
              len(before[key]), len(after[key]), sep=" | ")
    for label, data in (("before", before), ("after", after)):
        frequency = Counter(word for text in data.values() for word in words(text))
        total = sum(frequency.values())
        print(label, "total", total, "unique", len(frequency), frequency.most_common(4))


if __name__ == "__main__":
    main()
