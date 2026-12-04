#!/usr/bin/env python3
"""Finite evaluations of published bounds, using exact rational arithmetic."""
from fractions import Fraction

N = 30
# Indexed by length. At length 1 the sum of the two normalized
# base partition sizes is one, so its unnormalized numerator is two.
SHORT_MAXIMA = (
    0, 2, 1, 1, 1, 2, 3, 5, 8, 14, 24, 44, 81, 149, 274, 504,
    927, 1705, 3160, 5969, 11272, 21287, 40202, 76424, 147312, 283953,
    547337, 1055026, 2033628, 3919944,
)


def density(n):
    return Fraction((n - 1) ** (n - 1), n ** n)


def known_density(n):
    return Fraction(SHORT_MAXIMA[n], 2 ** n)


def best_blackburn_finite(bound_for_partition_size):
    """Combine Blackburn Lemmas 7 and 8 with bounds on a_i + b_i."""
    candidates = []
    half = N // 2
    for cutoff in range(1, N):
        coeff = sum(
            bound_for_partition_size(i) * bound_for_partition_size(N - i)
            for i in range(N - cutoff, half)
        )
        if cutoff >= half:
            coeff += bound_for_partition_size(half) ** 2 / 4
        bound = 2 ** (N - 1) * (density(cutoff + 1) + coeff)
        candidates.append((bound, cutoff))
    bound, cutoff = min(candidates)
    return bound.numerator // bound.denominator, cutoff


def main():
    if len(SHORT_MAXIMA) != N:
        raise ValueError("expected values indexed through 29")
    levenshtein = 2 ** N * density(N)
    print("Levenshtein:", levenshtein.numerator // levenshtein.denominator)
    print("Bajic–Loncar-Turukalo variance:", 2 ** N // (2 * N - 1))
    print("Blackburn finite with lambda controls:", best_blackburn_finite(
        lambda i: Fraction(1) if i == 1 else density(i)))
    print("Blackburn finite with known short optima:", best_blackburn_finite(known_density))


if __name__ == "__main__":
    main()
