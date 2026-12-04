#!/usr/bin/env python3
"""Rebuild and run the exact code-size certificate without cached artifacts."""
import re
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LENGTH = 30
SIZE = 7_555_935
ROOTS = 107_924
RECEIPT = re.compile(
    r"^ranks \[0,(\d+)\) depth (\d+) incumbent (\d+) scoped_ceiling "
    r"(\d+) unscanned_ceiling (\d+) eliminated_roots (\d+) reduced_roots (\d+)$",
    re.MULTILINE,
)


def construction_size():
    # Concatenating blocks 0^a1, for 0 <= a <= 3, counts the marker tails.
    counts = [1]
    for right in range(1, LENGTH - 4):
        counts.append(sum(counts[max(0, right - 4):right]))
    return counts[-1]


def main():
    if construction_size() != SIZE:
        raise SystemExit("The explicit construction does not reach the claimed size.")
    replay = subprocess.run(
        [sys.executable, str(ROOT / "refine.py"), "15"],
        check=True, capture_output=True, text=True, cwd=ROOT,
    )
    print(replay.stdout, end="")
    summaries = RECEIPT.findall(replay.stdout)
    expected = (ROOTS, 15, SIZE, SIZE, 0, ROOTS, ROOTS)
    if len(summaries) != 1 or tuple(map(int, summaries[0])) != expected:
        raise SystemExit("The exhaustive depth-15 traversal did not return the claimed ceiling.")
    print(f"Verified S_{LENGTH}(2) = {SIZE:,} by exact arithmetic.")


if __name__ == "__main__":
    main()
