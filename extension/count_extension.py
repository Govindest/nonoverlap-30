#!/usr/bin/env python3
"""Check attaining split profiles against two exhaustive receipts."""
from pathlib import Path
import re
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def available(left, right, i):
    return sum(left[j] * right[i-j] for j in range(1, i))


def count_profile(n, early, optimal):
    left = [0, *early]
    right = [0, 1]
    midpoint = n // 2
    for i in range(2, midpoint+1):
        size = available(left, right, i)
        require(left[i] in (0, size), f"nontrivial split through level {i}")
        right.append(size - left[i])
    available_midpoint = left[midpoint] + right[midpoint]
    require(n % 2 or available_midpoint > 1,
            "even-length exception needs individual representation audit")
    gain = {n: 1}
    diff = {}
    for i in range(n-1, midpoint, -1):
        stop = min(midpoint, n-i)
        a = sum(right[j] * gain[i+j] for j in range(1, stop+1))
        b = sum(left[j] * gain[i+j] for j in range(1, stop+1))
        gain[i], diff[i] = max(a, b), a-b
    require({i for i, d in diff.items() if not d} == {n-1},
            "unexpected tied split length")
    for i in range(midpoint+1, n):
        size = available(left, right, i)
        left.append(size if diff[i] > 0 else 0)
        right.append(size - left[i])
    require(available(left, right, n) == optimal, "bad optimal continuation")
    swapped = tuple(right[1:midpoint+1])
    require(swapped != early, "swap did not generate a second profile")
    require(early > swapped, "receipt did not retain canonical orientation")
    penultimate = left[-1]+right[-1]
    print(f"length {n} midpoint size {available_midpoint}; unique tie at {n-1}; penultimate size {penultimate}")
    print("tail coefficient differences", tuple(diff[i] for i in range(midpoint+1, n)))
    print(f"N(2,{n}) = 4 * 2^{penultimate} = 2^{penultimate+2}")


if __name__ == '__main__':
    n, optimal = int(sys.argv[1]), int(sys.argv[2])
    logs = [Path(arg).read_text() for arg in sys.argv[3:]]
    require(len(logs) >= 2, "supply two exhaustive transcripts")
    lines = []
    for log in logs:
        require(re.search(rf"^EXHAUSTED visited \d+, incumbent {optimal}$", log, re.MULTILINE),
                "missing exhaustion receipt")
        lines.append({
            tuple(map(int, x.split()))
            for x in re.findall(rf"^AT LEAST {optimal} midpoint left (.*)$", log, re.MULTILINE)
        })
    require(len(lines[0]) == 1 and all(line == lines[0] for line in lines),
            "not a unique shared canonical maximizing prefix")
    count_profile(n, next(iter(lines[0])), optimal)
