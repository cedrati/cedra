"""
Homometric twins: two different Cedra quasicrystals with the same diffraction.

Author: Olivier Cedrati
License: CC BY-NC 4.0
Repository: https://github.com/cedrati/cedra

Two finite sets A, B of integers with the same differences give two windows
    W_A = union of [a e, (a + 1) e) for a in A,   W_B = the same with B.
The model sets {n : {n alpha} in W_A} and {n : {n alpha} in W_B} then have the
same autocorrelation, hence the same diffraction (docs/homometric-twins.md).

The pairs (A, B) are the "family with seven triples" of the companion project
https://github.com/cedrati/Homometry

Usage: python3 cedra_twins.py [N]   (default 1000000)
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations
import sys

from cedra import ALPHA_DEC

_BITS = 160
_ALPHA_INT = int(ALPHA_DEC * (1 << _BITS))     # alpha * 2^160, error far below 1e-40


def twin_sets(size):
    """The homometric pair (A, B) with `size` >= 10 points and diameter size + 5."""
    if size < 10:
        raise ValueError("the family starts at 10 points")
    core = {0, size - 1, size, size + 5} | set(range(3, size - 3))
    return sorted(core | {1, size + 1}), sorted(core | {size - 2, size + 4})


def cells(size):
    """Number of cells of width e on the circle: the window fills half of it."""
    return 2 * (size + 6)


def cell_sequence(n_points, size, start=1):
    """Cell floor({n alpha} / e) visited at each time n, in exact integer arithmetic."""
    k, mask, x = cells(size), (1 << _BITS) - 1, (start * _ALPHA_INT) & ((1 << _BITS) - 1)
    out = []
    for _ in range(n_points):
        out.append((x * k) >> _BITS)
        x = (x + _ALPHA_INT) & mask
    return out


def twin_words(n_points, size=10):
    """Binary words of the two model sets, n = 1..n_points."""
    a, b = (set(s) for s in twin_sets(size))
    seq = cell_sequence(n_points, size)
    return [int(c in a) for c in seq], [int(c in b) for c in seq]


def pair_covariogram(points, t):
    """Covariogram of the window (in units of e) at a real shift t: sum of tents over the differences."""
    return sum(max(0, 1 - abs(t - (q - p))) for p in points for q in points)


def triple_covariogram(points, s, t):
    """Measure of W & (W - s) & (W - t), in units of e."""
    return sum(max(0, 1 - max(0, s - (q - p), t - (r - p)) + min(0, s - (q - p), t - (r - p)))
               for p in points for q in points for r in points)


def triple_support(size):
    """Pairs of differences (q - p, r - p), p != q != r, that A and B do not contain equally often."""
    count = Counter()
    for points, sign in zip(twin_sets(size), (1, -1)):
        for p, q, r in permutations(points, 3):
            count[q - p, r - p] += sign
    return {k: v for k, v in count.items() if v}


def differing_lags_bound(size):
    """Upper bound for the density of lags (m1, m2) where the three-point correlations differ."""
    return Fraction(3 * len(triple_support(size)), cells(size) ** 2)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    a, b = twin_sets(10)
    print(f"A = {a}\nB = {b}\ncell width e = 1/{cells(10)}")
    wa, wb = twin_words(n, 10)
    print("first points of the twins:")
    for name, w in (("A", wa), ("B", wb)):
        print(f"  {name}: {[i + 1 for i, bit in enumerate(w[:80]) if bit]}")

    k, alpha = cells(10), float(ALPHA_DEC)
    print(f"\nTwo-point correlations, N = {n:,} (they must agree)")
    for m in (1, 2, 3, 5, 8, 13, 34, 47):
        ea = sum(x & y for x, y in zip(wa, wa[m:])) / (n - m)
        eb = sum(x & y for x, y in zip(wb, wb[m:])) / (n - m)
        t = (m * alpha + 0.5) % 1 - 0.5
        print(f"  m = {m:>3}: A {ea:.5f}  B {eb:.5f}  theory {pair_covariogram(a, t * k) / k:.5f}")

    print("\nThree-point correlations at the smallest lags where they differ clearly")
    shown = 0
    for m2 in range(2, 200):
        for m1 in range(1, m2):
            s, t = (((m * alpha + 0.5) % 1 - 0.5) * k for m in (m1, m2))
            ta, tb = triple_covariogram(a, s, t) / k, triple_covariogram(b, s, t) / k
            if abs(ta - tb) > 0.015:
                ea, eb = (sum(x & y & z for x, y, z in zip(w, w[m1:], w[m2:])) / (n - m2) for w in (wa, wb))
                print(f"  ({m1}, {m2}): A {ea:.5f} (theory {ta:.5f})   B {eb:.5f} (theory {tb:.5f})")
                shown += 1
                if shown == 4:
                    break
        if shown == 4:
            break

    print("\nLarger twins: nearly the same quasicrystal, exactly the same diffraction")
    print("   size   points in common   lags with different three-point correlation")
    for size in (10, 20, 50, 100):
        common = len(set.intersection(*map(set, twin_sets(size)))) / size
        print(f"  {size:>5}   {100 * common:>14.1f} %   at most {100 * float(differing_lags_bound(size)):.3f} %")


if __name__ == "__main__":
    main()
