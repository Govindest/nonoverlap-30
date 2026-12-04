#!/usr/bin/env python3
"""Exact binary enumeration controls and lexicographic tail optimization."""

from collections import Counter
from itertools import product
from math import comb

from midpoint import prefixes, tail_value


def distribution(n):
    """Return optimal size, weighted prefix counts, and midpoint pinch flag."""
    best = -1
    weights = Counter()
    midpoints = set()
    for a, b in prefixes([0, 1], [0, 1], n // 2):
        optimum = tail_value(n, a, b)
        if optimum < best:
            continue
        if optimum > best:
            best = optimum
            weights.clear()
            midpoints.clear()
        if not n % 2 and a[-1] + b[-1] == 1:
            midpoints.add((tuple(a[:-1]), a[-1]))

        def visit(left, right, multiplicity):
            i = len(left)
            size = sum(left[j] * right[i - j] for j in range(1, i))
            if i == n - 1:
                value = size + sum(left[j] * right[n - j] for j in range(2, n - 1))
                if value == best:
                    weights[size] += multiplicity
                return
            for k in range(size + 1):
                visit(left + [k], right + [size - k], multiplicity * comb(size, k))

        start = 1
        for x, y in zip(a[2:], b[2:]):
            start *= comb(x + y, x)
        visit(a, b, start)
    may_collide = any((p, 0) in midpoints and (p, 1) in midpoints for p, _ in midpoints)
    return best, weights, may_collide


def optimize_tail(n, left, right, direction):
    """Maximize (S_n, direction*S_(n-1)) lexicographically from a fixed midpoint."""
    m = n // 2
    assert len(left) == len(right) == m + 1 and direction in (1, -1)
    constants = [0] * (n + 1)
    for i, j in product(range(1, m + 1), repeat=2):
        if i + j <= n:
            constants[i + j] += left[i] * right[j]
    first = [0] * (n + 1)
    second = [0] * (n + 1)
    first[n], second[n - 1] = 1, direction
    differences = {}
    for i in range(n - 1, m, -1):
        terms = range(1, min(m, n - i) + 1)
        a = (sum(right[j] * first[i + j] for j in terms),
             sum(right[j] * second[i + j] for j in terms))
        b = (sum(left[j] * first[i + j] for j in terms),
             sum(left[j] * second[i + j] for j in terms))
        add1, add2 = max(a, b)
        first[i] += add1
        second[i] += add2
        differences[i] = a[0] - b[0]
    return (sum(x * y for x, y in zip(first, constants)),
            direction * sum(x * y for x, y in zip(second, constants)), differences)


if __name__ == '__main__':
    comparisons = 0
    previous = 1
    for n in range(3, 11):
        maximum, weights, may_collide = distribution(n)
        candidates = 2 * sum(multiplicity * (1 << k) for k, multiplicity in weights.items())
        print(n, maximum, sorted(weights.items()), candidates, may_collide, 1 << (previous + 2))
        previous = maximum
        if n < 4:
            continue
        for a, b in prefixes([0, 1], [0, 1], n // 2):
            outcomes = []
            for l, r in prefixes(a, b, n - 2):
                s = sum(l[j] * r[n-1-j] for j in range(1, n-1))
                outcomes.append((s + sum(l[j] * r[n-j] for j in range(2, n-1)), s))
            for direction in (-1, 1):
                value = max(outcomes, key=lambda p: (p[0], direction * p[1]))
                assert optimize_tail(n, a, b, direction)[:2] == value
                comparisons += 1
    print(f'Lexicographic completion matched {comparisons} exhaustive tail comparisons')
