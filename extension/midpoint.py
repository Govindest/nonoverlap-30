#!/usr/bin/env python3
"""Exact one-step-earlier bound for fixed split prefixes."""
from itertools import product


def best_parabola(f, size):
    """Optimize integral, strictly concave quadratic f on [0,size]."""
    t = f(0)
    s = f(1) - t
    curvature_twice = 2 * f(1) - t - f(2)
    assert curvature_twice > 0
    x = max(0, min(size, (2 * s + curvature_twice) // (2 * curvature_twice)))
    locations = {x, min(size, x + 1)}
    best = max(f(x) for x in locations)
    return best, {x for x in locations if f(x) == best}


def bound(n, left, right):
    """Exact conditional maximum and midpoint left sizes at which it is attained."""
    m = n // 2
    d = m - 1
    assert m >= 2 and len(left) >= m and len(right) >= m and min(left[1], right[1]) > 0
    odd = n % 2
    fixed = [0] * (n + 1)
    for j, k in product(range(1, d + 1), repeat=2):
        if j + k <= n:
            fixed[j + k] += left[j] * right[k]
    g = [0] * (n + 1)
    g[n] = 1
    stop = m + odd
    def coeff(i, direction):
        return sum(direction[j] * g[i + j] for j in range(1, min(d, n - i) + 1))
    for i in range(n - 1, stop, -1):
        g[i] = max(coeff(i, left), coeff(i, right))
    base = sum(g[i] * fixed[i] for i in range(stop + 1, n + 1))
    size = fixed[m]
    def core(x):
        return base + coeff(m, right) * x + coeff(m, left) * (size - x) + g[2*m] * x * (size - x)
    if not odd:
        return best_parabola(core, size)
    def avail(x):
        return fixed[m+1] + left[1] * (size - x) + right[1] * x
    def left_branch(x):
        return core(x) + avail(x) * (coeff(m+1, right) + size - x)
    def right_branch(x):
        return core(x) + avail(x) * (coeff(m+1, left) + x)
    a, xs = best_parabola(left_branch, size)
    b, ys = best_parabola(right_branch, size)
    if a > b:
        return a, xs
    if b > a:
        return b, ys
    return a, xs | ys


def prefixes(left, right, stop):
    """Generic exhaustive count-profile generator."""
    i = len(left)
    if i > stop:
        yield left, right
    else:
        size = sum(left[j] * right[i-j] for j in range(1, i))
        for x in range(size + 1):
            yield from prefixes(left + [x], right + [size - x], stop)


def tail_value(n, left, right):
    """Known exact completion when lengths through floor(n/2) are fixed."""
    d = n // 2
    assert len(left) == len(right) == d + 1
    residual = [0] * (n + 1)
    for j, k in product(range(1, d + 1), repeat=2):
        if j + k <= n:
            residual[j + k] += left[j] * right[k]
    g = [0] * (n + 1)
    g[n] = 1
    for i in range(n - 1, d, -1):
        size = min(d, n - i) + 1
        g[i] = max(sum(l[j] * g[i+j] for j in range(1, size)) for l in (left, right))
    return sum(x*y for x, y in zip(g, residual))


if __name__ == '__main__':
    comparisons = 0
    for n in range(4, 17):
        for l1, r1 in [(1, 1), (1, 2), (2, 1), (2, 2)]:
            if n > 9 and l1+r1>2:
                continue
            for left, right in prefixes([0, l1], [0, r1], n//2 - 1):
                results = [tail_value(n, a, b) for a, b in prefixes(left, right, n//2)]
                expected = max(results)
                assert bound(n, left, right) == (expected, {x for x, y in enumerate(results) if y == expected})
                comparisons += 1
    print(f"Passed {comparisons} exact comparisons against exhausted midpoint splits")
