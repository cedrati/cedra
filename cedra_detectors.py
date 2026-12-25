"""
What tells the twins apart? Primes, electrons, and the edge of chaos.

Author: Olivier Cedrati
License: CC BY-NC 4.0
Repository: https://github.com/cedrati/cedra

The two quasicrystals of Theorem E have one diffraction. Prime numbers in arithmetic
progression (Theorem I) and an electron on a chain (Theorem J) tell them apart. A last part
measures how well the rotation number of Cedra resists chaos, next to the golden ratio
(docs/what-sees-the-twins.md).

Usage: python3 cedra_detectors.py [N]   (default 1000000)
"""

from fractions import Fraction
from math import cos, floor, pi, sin
import sys

from cedra import ALPHA_DEC
from cedra_twins import twin_sets
from cedra_unique import model_word

ALPHA = Fraction(ALPHA_DEC)
A, B = twin_sets(10)
CELLS = 32


def pattern_density(points, lags, cells=CELLS):
    """Density of the n with n + m in the quasicrystal for all lags m (measure of an intersection of arcs)."""
    chosen = set(points)
    cuts = sorted({(Fraction(k, cells) - m * ALPHA) % 1 for k in range(cells) for m in lags} | {Fraction(0), Fraction(1)})
    return sum(v - u for u, v in zip(cuts, cuts[1:])
               if all(floor(((u + v) / 2 + m * ALPHA) % 1 * cells) in chosen for m in lags))


# --- primes ---------------------------------------------------------------------------------

def primes_mask(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\0\0"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return s


def progression_density(points, cells=CELLS):
    """Exact share of the three-term progressions n, n+d, n+2d that lie in the quasicrystal."""
    weight = {k: _progression_weight(k) for k in (-1, 0, 1)}
    total = sum(weight.get((p + r - 2 * q + cells // 2) % cells - cells // 2, 0)
                for p in points for q in points for r in points)
    return total / cells ** 2


def _progression_weight(k):
    """Integral over y in [0,1] of the density of x + z at 2y - k, for x, z uniform in [0,1]."""
    def tri(v):
        return v if 0 <= v <= 1 else 2 - v if 1 <= v <= 2 else Fraction(0)
    half = Fraction(1, 2)                       # tri(2y - k) is linear on both halves of [0,1]
    return sum(half * (tri(2 * u - k) + tri(2 * (u + half) - k)) / 2 for u in (Fraction(0), half))


def prime_progressions(word, n):
    """Progressions p, p+d, p+2d of odd primes up to n: total, and number inside the word."""
    s = primes_mask(n)
    ps = [p for p in range(3, n + 1) if s[p]]
    mine, total, inside = [p for p in ps if word[p - 1]], 0, 0
    for i, p in enumerate(ps):
        total += sum(s[2 * q - p] for q in ps[i + 1:] if 2 * q - p <= n)
    for i, p in enumerate(mine):
        inside += sum(1 for q in mine[i + 1:] if 2 * q - p <= n and s[2 * q - p] and word[2 * q - p - 1])
    return total, inside


# --- the electron ---------------------------------------------------------------------------

def moments(points, strength, top):
    """Moments 1..top of the density of states of H = left shift + right shift + strength * (indicator).

    Exact: a closed walk of m steps only sees finitely many sites, so each moment is a finite sum of
    pattern densities. Returned as Fractions (of the 60-digit value of alpha)."""
    out, cache = [], {}
    for m in range(1, top + 1):
        walks = {(0, ()): 1}                    # (position, sites where the walk stayed) -> count
        for _ in range(m):
            new = {}
            for (x, seen), c in walks.items():
                for key in ((x + 1, seen), (x - 1, seen), (x, tuple(sorted(seen + (x,))))):
                    new[key] = new.get(key, 0) + c
            walks = new
        total = Fraction(0)
        for (x, seen), c in walks.items():
            if x:
                continue
            lags = sorted(set(seen))
            lags = tuple(v - lags[0] for v in lags)
            if lags not in cache:
                cache[lags] = pattern_density(points, lags) if lags else Fraction(1)
            total += c * strength ** len(seen) * cache[lags]
        out.append(total)
    return out


def states_below(word, strength, energy):
    """Share of the energy levels below `energy` on a long chain (Sturm sequence)."""
    d, count = 1.0, 0
    for w in word:
        d = energy - strength * w - 1 / d
        if d == 0:
            d = 1e-300
        if d > 0:
            count += 1
    return count / len(word)


def gap(word, strength, j, eps=3e-5):
    """Edges of the gap where the share of states is {j alpha}."""
    level, edges = float(j * ALPHA % 1), []
    for side in (-1, 1):
        lo, hi = -2.1, 2.1 + strength
        for _ in range(22):
            mid = (lo + hi) / 2
            if states_below(word, strength, mid) < level + side * eps:
                lo = mid
            else:
                hi = mid
        edges.append((lo + hi) / 2)
    return edges


# --- the edge of chaos ----------------------------------------------------------------------

def _half_orbit(y, k, p, q):
    """Standard map from x = 0 for half a period; the zero of the first value is a periodic orbit p/q."""
    x = xp = dx = dxp = 0.0
    dy, c = 1.0, k / (2 * pi)
    for _ in range((q + 1) // 2):
        xp, dxp = x, dx
        y, dy = y - c * sin(2 * pi * x), dy - k * cos(2 * pi * x) * dx
        x, dx = x + y, dx + dy
    return (x + xp - p, dx + dxp) if q % 2 else (x - p / 2, dx)


def residue(y, k, p, q):
    """Greene's residue of the periodic orbit through (0, y)."""
    x, a, b, c, d = 0.0, 1.0, 0.0, 0.0, 1.0
    for _ in range(q):
        y -= k / (2 * pi) * sin(2 * pi * x)
        t = k * cos(2 * pi * x)
        c, d = c - t * a, d - t * b
        a, b, x = a + c, b + d, x + y
    return (2 - a - d) / 4


def threshold(p, q, target=0.25):
    """Strength k at which the residue of the p/q orbit reaches 1/4 (double precision: q up to about 200)."""
    k, y, k0, y0, step = 0.0, p / q, 0.0, p / q, 0.02
    while step > 1e-9:
        k1 = k + step
        guess = y1 = y + (y - y0) * (k1 - k) / (k - k0) if k > k0 else y
        for _ in range(12):
            f, d = _half_orbit(y1, k1, p, q)
            y1 -= f / d
        r = residue(y1, k1, p, q)
        if abs(y1 - guess) < 0.2 / q ** 2 and -1e-9 < r <= target:
            k0, y0, k, y = k, y, k1, y1
        else:
            step /= 2
    return k


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    words = [model_word(s, CELLS, n) for s in (A, B)]

    print("1. Patterns (density in A, density in B)")
    for lags in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (0, 16, 48)):
        print("  ", lags, *("%.5f" % float(pattern_density(s, lags)) for s in (A, B)))

    print("\n2. Primes")
    s = primes_mask(n)
    ps = [p for p in range(2, n + 1) if s[p]]
    print("   share of the primes in A and B:", *("%.4f" % (sum(w[p - 1] for p in ps) / len(ps)) for w in words))
    trip = [p for p in ps if p + 48 <= n and s[p + 16] and s[p + 48]]
    print("   prime triples p, p+16, p+48: %d;  in A: %d;  in B: %d"
          % (len(trip), *(sum(w[p - 1] & w[p + 15] & w[p + 47] for p in trip) for w in words)))
    print("   progressions, exact share: A = %s, B = %s" % (progression_density(A), progression_density(B)))
    m = min(n, 60_000)
    for name, w in zip("AB", words):
        total, inside = prime_progressions(w, m)
        print("   progressions of odd primes up to %d: %d, share in %s = %.4f" % (m, total, name, inside / total))

    print("\n3. The electron, strength 1: moments of the density of states")
    for i, (x, y) in enumerate(zip(moments(A, 1, 9), moments(B, 1, 9)), 1):
        print("   %d  %.6f  %.6f  difference %.6f" % (i, x, y, y - x))
    chain = [w[:200_000] for w in words]
    print("   gaps at strength 1/2 (share of states below, width in A, width in B)")
    for j in range(1, 7):
        (a0, a1), (b0, b1) = (gap(w, 0.5, j) for w in chain)
        print("   j = %d  %.4f   %.4f   %.4f" % (j, float(j * ALPHA % 1), a1 - a0, b1 - b0))

    print("\n4. The edge of chaos (standard map, residue 1/4)")
    for name, orbits in (("golden", ((21, 34), (34, 55), (55, 89), (89, 144))), ("Cedra", ((5, 8), (8, 13), (29, 47)))):
        print("  ", name, "  ".join("%d/%d: %.4f" % (p, q, threshold(p, q)) for p, q in orbits))
