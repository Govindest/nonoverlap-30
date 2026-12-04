#!/usr/bin/env python3
"""Certify the number of maximum codes, counting distinct sets of labelled words."""
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = 30
HALF = N // 2
MAXIMUM = 7_555_935
PENULTIMATE_SIZE = 3_919_944
EARLY_PROFILES = {
    (1, 0, 0, 0, 1, 1, 2, 4, 8, 15, 29, 56, 108, 208, 401),
    (1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def available(left, right, depth):
    return sum(left[j] * right[depth - j] for j in range(1, depth))


def certify_profile(early):
    """Verify one-sided levels and an arbitrary final split for this profile."""
    left = [0, *early]
    right = [0, 1]
    for i in range(2, HALF + 1):
        size = available(left, right, i)
        require(left[i] in (0, size), f"Nontrivial early partition at {i}")
        right.append(size - left[i])
    require(left[HALF] + right[HALF] == 401, "Unexpected midpoint size")

    # For all tails below, the printed objective bound telescopes to
    # equality exactly when the larger multiplier gets all available words.
    gain = {N: 1}
    comparison = {}
    for i in range(N - 1, HALF, -1):
        limit = min(HALF, N - i)
        left_gain = sum(right[j] * gain[i + j] for j in range(1, limit + 1))
        right_gain = sum(left[j] * gain[i + j] for j in range(1, limit + 1))
        gain[i] = max(left_gain, right_gain)
        comparison[i] = left_gain - right_gain
    require({i for i, delta in comparison.items() if delta == 0} == {N - 1},
            "Additional tied split levels")

    for i in range(HALF + 1, N):
        size = available(left, right, i)
        left.append(size if comparison[i] > 0 else 0)
        right.append(size - left[i])
    require(left[-1] + right[-1] == PENULTIMATE_SIZE, "Unexpected final partition size")
    require(available(left, right, N) == MAXIMUM, "Profile does not attain the maximum")
    print("One-sided through degree 28, unique tie at 29:", early)


def main():
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "search"
        subprocess.run(
            ["g++", "-O3", "-Wall", "-Wextra", "-Werror", "-std=c++17",
             str(ROOT / "independent_verifier.cpp"), "-o", str(exe)],
            check=True,
        )
        receipt = subprocess.run(
            [str(exe), "--retain-ties"], check=True, capture_output=True, text=True,
        ).stdout
    print(receipt, end="")
    profiles = [tuple(map(int, line.split()))
                for line in re.findall(r"^TIE early left (.*)$", receipt, re.MULTILINE)]
    require(len(profiles) == 2 and set(profiles) == EARLY_PROFILES,
            "Unexpected set of tie profiles")
    for early in profiles:
        certify_profile(early)

    # SMM Proposition 9: the exceptional duplicate representation requires
    # one word available at the midpoint. Here there are 401.
    print(f"N(2,{N}) = 4 * 2^{PENULTIMATE_SIZE} = 2^{PENULTIMATE_SIZE + 2}")


if __name__ == "__main__":
    main()
