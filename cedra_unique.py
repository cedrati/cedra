"""
When is diffraction enough? Pieces of the window, phases of the peaks, and how many twins.

Author: Olivier Cedrati
License: CC BY-NC 4.0
Repository: https://github.com/cedrati/cedra

A window made of cells of width e = 1/cells is given by a set of integers. Its number of
pieces can be read in the correlations; with one piece there is no twin (Theorem F). The
twins of Theorem E, in a narrower window, have exactly one twin each (Theorem G). Other
windows give 2, 4, 8, ... quasicrystals with one diffraction (docs/unique-or-not.md).

Usage: python3 cedra_unique.py [N]   (default 1000000)
"""

from cmath import exp, phase
from collections import Counter
from itertools import product
from math import degrees, pi
import sys

from cedra import ALPHA_DEC
from cedra_twins import twin_sets

_BITS = 160
_ALPHA_INT = int(ALPHA_DEC * (1 << _BITS))

RECORD = ([0, 1, 2, 3, 4, 6, 7, 8, 11], [0, 1, 4, 5, 6, 7, 8, 9, 11])     # three pieces each
FOUR = ([0, 1, 3, 4, 5, 8, 10, 11, 13, 14, 15, 20, 22, 26],
        [0, 1, 3, 4, 7, 9, 10, 11, 12, 14, 16, 21, 22, 26],
        [0, 1, 5, 10, 11, 12, 13, 15, 17, 19, 20, 22, 23, 26],
        [0, 1, 7, 9, 11, 12, 13, 16, 18, 19, 21, 22, 23, 26])


def model_word(points, cells, n_points):
    """Word of {n : {n alpha} in the window}, n = 1..n_points, in exact integer arithmetic."""
    chosen, mask, x, out = set(points), (1 << _BITS) - 1, _ALPHA_INT, []
    for _ in range(n_points):
        out.append(int(((x * cells) >> _BITS) in chosen))
        x = (x + _ALPHA_INT) & mask
    return out


def pieces(points):
    """Number of runs of consecutive cells."""
    s = set(points)
    return sum(x + 1 not in s for x in s)


def differences(points):
    """Multiset of distances: two windows have the same covariogram when these agree."""
    return Counter(q - p for p in points for q in points if q > p)


def canonical(points):
    """Same tuple for a set, its shifts and its reflections."""
    lo, hi = min(points), max(points)
    return min(tuple(sorted(x - lo for x in points)), tuple(sorted(hi - x for x in points)))


def measured_pieces(word, q=47):
    """Pieces of the window from the density of mismatches w(n) != w(n + q), equal to 2 p ||q alpha||."""
    d = float(abs(q * ALPHA_DEC - round(q * ALPHA_DEC)))
    return sum(x != y for x, y in zip(word, word[q:])) / (len(word) - q) / (2 * d)


def peak_phase(j, cells):
    """Theorem H: phase of the peak j of B minus phase of the peak j of A, in degrees."""
    y = exp(-2j * pi * j / cells)
    return degrees(phase((1 - y + y ** 3) / (1 - y ** 2 + y ** 3)))


def amplitude(word, j):
    """Mean of w(n) e(-j n alpha)."""
    step, mask, x, total = j * _ALPHA_INT, (1 << _BITS) - 1, 0, 0
    for bit in word:
        x = (x + step) & mask
        if bit:
            total += exp(-2j * pi * (x / (1 << _BITS)))
    return total / len(word)


def many(k):
    """2^(k-1) different sets with the same distances: sums of k tiles {0,1,3} or {0,2,3}, scaled by powers of 8."""
    found = set()
    for choice in product(((0, 1, 3), (0, 2, 3)), repeat=k):
        s = [0]
        for i, tile in enumerate(choice):
            s = [x + 8 ** i * t for x in s for t in tile]
        found.add(canonical(s))
    return sorted(found)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    a, b = twin_sets(10)
    print(f"Pieces of the window, counted by the near-period 47 (N = {n:,})")
    for name, pts, cells in (("one interval", range(20), 64), ("record pair, A", RECORD[0], 64),
                             ("record pair, B", RECORD[1], 64), ("twins s = 10, A", a, 64), ("twins s = 10, B", b, 64)):
        print(f"  {name:<16} pieces {pieces(pts)}   measured {measured_pieces(model_word(pts, cells, n)):.3f}")

    print("\nPeaks of the twins s = 10, 64 cells: same intensity, different phase")
    wa, wb = model_word(a, 64, n), model_word(b, 64, n)
    print("    j   intensity A   intensity B   phase shift measured   formula")
    for j in (1, 2, 3, 5, 6, 10):
        fa, fb = amplitude(wa, j), amplitude(wb, j)
        print(f"  {j:>3}   {abs(fa) ** 2:.3e}     {abs(fb) ** 2:.3e}   {degrees(phase(fb / fa)):>12.2f} deg   {peak_phase(j, 64):>8.2f} deg")

    print("\nDifferent windows with one covariogram")
    print(f"  four sets of 14 cells: {len({canonical(s) for s in FOUR})} different,"
          f" {len({tuple(sorted(differences(s).items())) for s in FOUR})} list of distances")
    for k in (2, 3, 4):
        sets = many(k)
        print(f"  {k} tiles: {len(sets)} different, {len({tuple(sorted(differences(s).items())) for s in sets})} list of distances")


if __name__ == "__main__":
    main()
