"""Unit tests: python -m unittest test_cedra"""

import cmath
from decimal import Decimal
from fractions import Fraction
import math
import random
import unittest

from cedra import (CONJUGATES_DEC, LOG_CONJUGATES_DEC, halton, kronecker_nd, l2_star_discrepancy, ALPHA_DEC, autocorrelation, bragg_intensity, fourier_bohr, sadic_word, substitution, CEDRA_DEC, INV_PHI_DEC, MINIMAL_POLYNOMIAL,
                   continued_fraction, convergent_denominators, distance_to_integer,
                   eval_poly, factor_complexity, frac, kronecker, mismatch_density,
                   mismatch_positions, model_set, star_discrepancy, window_word)
from cedra_biquadratic import CedraSolver
from cedra_twins import differing_lags_bound, twin_sets, twin_words
from cedra_detectors import moments, pattern_density, prime_progressions, primes_mask, progression_density, threshold
from cedra_unique import (FOUR, RECORD, amplitude, canonical, differences, many, measured_pieces, model_word, peak_phase,
                          pieces)


class TestConstant(unittest.TestCase):
    def test_value(self):
        self.assertAlmostEqual(float(CEDRA_DEC), 1.8533711511285199, places=15)

    def test_three_terms(self):
        simplified = Decimal(3).sqrt() + Decimal(3) / 2 * Decimal(2).sqrt() - 2
        self.assertLess(abs(CEDRA_DEC - simplified), Decimal("1e-55"))

    def test_minimal_polynomial(self):
        self.assertLess(abs(eval_poly(MINIMAL_POLYNOMIAL, CEDRA_DEC)), Decimal("1e-50"))

    def test_delta_identity_is_tautological(self):
        # 2 sqrt(3) + 3 sqrt(2) - 4 == 2C, hence C * delta == phi for any C
        lhs = 2 * Decimal(3).sqrt() + 3 * Decimal(2).sqrt() - 4
        self.assertLess(abs(lhs - 2 * CEDRA_DEC), Decimal("1e-55"))

    def test_continued_fraction(self):
        self.assertEqual(continued_fraction(ALPHA_DEC, 9), [0, 1, 1, 1, 1, 1, 1, 3, 29])


class TestQuasicrystal(unittest.TestCase):
    N = 5000

    def test_frac_negative(self):
        self.assertEqual(frac(Decimal("-0.25")), Decimal("0.75"))

    def test_model_set_complexity_2n(self):
        word = window_word(self.N, INV_PHI_DEC)
        for k in (5, 20, 60):
            self.assertEqual(factor_complexity(word, k), 2 * k)

    def test_sturmian_complexity_n_plus_1(self):
        word = window_word(self.N, ALPHA_DEC)
        for k in (5, 20, 60):
            self.assertEqual(factor_complexity(word, k), k + 1)

    def test_convergent_denominators(self):
        self.assertEqual(convergent_denominators(ALPHA_DEC, 11),
                         [1, 1, 2, 3, 5, 8, 13, 47, 1376, 1423, 5645])

    def test_29_over_47_is_a_convergent(self):
        self.assertLess(abs(ALPHA_DEC - Decimal(29) / 47), Decimal(1) / (47 * 1376))

    def test_near_period_mismatch_rate(self):
        # Shifting by q changes a bit only near the two window edges: rate = 2 ||q alpha||
        word = window_word(50000, INV_PHI_DEC)
        for q in (47, 1423):
            rate = sum(word[i] != word[i + q] for i in range(len(word) - q)) / (len(word) - q)
            self.assertAlmostEqual(rate / (2 * float(distance_to_integer(q * ALPHA_DEC))), 1, delta=0.1)

    def test_gaps(self):
        pts = model_set(self.N)
        self.assertEqual({b - a for a, b in zip(pts, pts[1:])}, {1, 2})


class TestNearPeriods(unittest.TestCase):
    N = 100000

    def test_theorem_a(self):
        for window in (INV_PHI_DEC, ALPHA_DEC):
            word = window_word(self.N, window)
            for q in (3, 4, 13, 47, 100, 1376):
                measured = len(mismatch_positions(word, q)) / (self.N - q)
                self.assertAlmostEqual(measured / float(mismatch_density(q, window)), 1, delta=0.1)

    def test_theorem_b_sturmian_first_mismatch(self):
        word = window_word(10000, ALPHA_DEC)
        # (q_k, first mismatch): q_{k+1} when q_k alpha - p_k > 0, else 1
        for q, first in ((5, 8), (8, 1), (13, 47), (47, 1), (1376, 1423), (1423, 1)):
            self.assertEqual(mismatch_positions(word, q)[0], first)


class TestDiffraction(unittest.TestCase):
    N = 50000

    def test_bragg_peaks(self):
        word, xs = window_word(self.N, INV_PHI_DEC), kronecker(self.N)
        for j in (1, 2, 4):
            measured = abs(fourier_bohr(word, xs, j=j)) ** 2
            self.assertAlmostEqual(measured / bragg_intensity(j, INV_PHI_DEC), 1, delta=0.01)

    def test_off_module_is_zero(self):
        word = window_word(self.N, INV_PHI_DEC)
        self.assertLess(abs(fourier_bohr(word, None, k=0.3)) ** 2, 1e-7)

    def test_total_intensity_is_density(self):
        tau = float(INV_PHI_DEC)
        total = bragg_intensity(0) + 2 * sum(bragg_intensity(j) for j in range(1, 100001))
        self.assertAlmostEqual(total, tau, delta=2e-6)

    def test_autocorrelation(self):
        word = window_word(self.N, ALPHA_DEC)
        for m in (1, 13, 47):
            measured = sum(word[i] and word[i + m] for i in range(self.N - m)) / (self.N - m)
            self.assertAlmostEqual(measured, float(autocorrelation(m, ALPHA_DEC)), delta=2e-3)


class TestSAdic(unittest.TestCase):
    def test_fibonacci_substitution(self):
        self.assertEqual(substitution(1, '10'), '101')
        self.assertEqual(substitution(3, '10'), '11101')

    def test_sturmian_word_is_sadic(self):
        n = 100000
        word = ''.join(map(str, window_word(n + 1, ALPHA_DEC)))
        self.assertEqual(word, '0' + sadic_word(n))

    def test_common_prefix_with_fibonacci(self):
        c, fib = sadic_word(200), sadic_word(200, INV_PHI_DEC)
        self.assertEqual(c[:32], fib[:32])
        self.assertNotEqual(c[32], fib[32])


class TestHigherDimensions(unittest.TestCase):
    def test_conjugates_are_roots(self):
        for c in CONJUGATES_DEC:
            self.assertLess(abs(eval_poly(MINIMAL_POLYNOMIAL, c)), Decimal("1e-45"))

    def test_norm_and_splitting_of_167(self):
        norm = 16 * CONJUGATES_DEC[0] * CONJUGATES_DEC[1] * CONJUGATES_DEC[2] * CONJUGATES_DEC[3]
        self.assertLess(abs(norm + 668), Decimal("1e-40"))
        roots = [x for x in range(167) if eval_poly(MINIMAL_POLYNOMIAL, x) % 167 == 0]
        self.assertEqual(roots, [0, 39, 124, 163])

    def test_c4_is_minus_c1_minus_4(self):
        self.assertLess(abs(CONJUGATES_DEC[3] + CONJUGATES_DEC[0] + 4), Decimal("1e-50"))

    def test_warnock_one_point(self):
        # one point at 1/2 in dimension 1: L2 star discrepancy^2 = 1/12
        self.assertAlmostEqual(l2_star_discrepancy([(0.5,)]) ** 2, 1 / 12)

    def test_4d_equidistribution_box(self):
        pts = kronecker_nd(20000, LOG_CONJUGATES_DEC)
        inside = sum(all(x < 0.5 for x in p) for p in pts) / len(pts)
        self.assertAlmostEqual(inside, 1 / 16, delta=0.005)

    def test_halton_first_points(self):
        self.assertEqual(halton(3, (2, 3)), [(0.5, 1 / 3), (0.25, 2 / 3), (0.75, 1 / 9)])


class TestLittlewood(unittest.TestCase):
    def test_witnesses_decrease(self):
        from cedra_littlewood import convergent_witnesses
        rec = convergent_witnesses(400)
        self.assertEqual([k for k, _, _ in rec][:5], [1, 5, 7, 30, 135])
        self.assertAlmostEqual(rec[3][2], 2.588e-4, delta=1e-7)
        self.assertEqual(rec[3][1], 14)

    def test_brute_force_cedra_best_at_47(self):
        from cedra_littlewood import brute_force_records
        rec = brute_force_records(LOG_CONJUGATES_DEC[0], LOG_CONJUGATES_DEC[1], 100000)
        self.assertEqual(rec[-1][0], 47)


class TestTwins(unittest.TestCase):
    """Theorem E: homometric twins (docs/homometric-twins.md)."""

    def test_same_differences_not_congruent(self):
        for size in range(10, 40):
            a, b = twin_sets(size)
            self.assertEqual(len(a), size)
            diffs = [sorted(q - p for p in s for q in s if q > p) for s in (a, b)]
            self.assertEqual(diffs[0], diffs[1])
            self.assertNotEqual(a, b)
            self.assertNotEqual(a, sorted(size + 5 - x for x in b))

    def test_points_in_common(self):
        for size in (10, 17, 50):
            a, b = twin_sets(size)
            self.assertEqual(len(set(a) & set(b)), size - 2)

    def test_same_two_point_correlations(self):
        n, (wa, wb) = 200000, twin_words(200000, 10)
        for m in (1, 2, 3, 5, 13, 47):
            ea, eb = (sum(x & y for x, y in zip(w, w[m:])) / (n - m) for w in (wa, wb))
            self.assertAlmostEqual(ea, eb, delta=3e-4)

    def test_forbidden_pattern(self):
        wa, wb = twin_words(100000, 10)
        self.assertEqual(sum(x & y & z for x, y, z in zip(wa, wa[2:], wa[3:])), 0)
        self.assertAlmostEqual(sum(x & y & z for x, y, z in zip(wb, wb[2:], wb[3:])) / 1e5, 0.01599, delta=5e-4)

    def test_lag_bound(self):
        for size in range(10, 30):
            self.assertLessEqual(differing_lags_bound(size), Fraction(90, (size + 6) ** 2))


class TestUnique(unittest.TestCase):
    """When is diffraction enough? (docs/unique-or-not.md)."""

    def test_near_period_counts_pieces(self):
        for points in (range(20), *RECORD, *twin_sets(10)):
            word = model_word(points, 64, 200000)
            self.assertAlmostEqual(measured_pieces(word), pieces(points), delta=0.05)

    def test_record_pair(self):
        a, b = RECORD
        self.assertEqual([pieces(a), pieces(b)], [3, 3])
        self.assertEqual(differences(a), differences(b))
        self.assertNotEqual(canonical(a), canonical(b))

    def test_no_twin_with_one_or_two_pieces(self):
        for width in range(1, 15):
            groups = {}
            for m in range(1 << (width - 1)):
                bits = 1 | m << 1 | 1 << width
                points = [i for i in range(width + 1) if bits >> i & 1]
                if pieces(points) <= 2:
                    key = tuple(sorted(differences(points).items()))
                    groups.setdefault(key, set()).add(canonical(points))
            self.assertTrue(all(len(g) == 1 for g in groups.values()))

    def test_many(self):
        self.assertEqual(len({canonical(s) for s in FOUR}), 4)
        self.assertTrue(all(differences(s) == differences(FOUR[0]) for s in FOUR))
        for k in (2, 3, 4):
            sets = many(k)
            self.assertEqual(len(sets), 2 ** (k - 1))
            self.assertTrue(all(differences(s) == differences(sets[0]) for s in sets))

    def test_phase_of_the_peaks(self):
        wa, wb = (model_word(s, 64, 100000) for s in twin_sets(10))
        for j in (1, 2, 3):
            fa, fb = amplitude(wa, j), amplitude(wb, j)
            self.assertAlmostEqual(abs(fa), abs(fb), delta=2e-4)
            self.assertAlmostEqual(math.degrees(cmath.phase(fb / fa)), peak_phase(j, 64), delta=0.3)


class TestDiscrepancy(unittest.TestCase):
    def test_golden_ratio_beats_cedra(self):
        n = 10000
        self.assertLess(star_discrepancy(kronecker(n, INV_PHI_DEC)),
                        star_discrepancy(kronecker(n, ALPHA_DEC)))

    def test_known_value(self):
        self.assertAlmostEqual(star_discrepancy([0.5]), 0.5)


class TestDetectors(unittest.TestCase):
    A, B = twin_sets(10)

    def test_forbidden_pattern(self):
        self.assertEqual(pattern_density(self.B, (0, 16, 48)), 0)
        self.assertAlmostEqual(float(pattern_density(self.A, (0, 16, 48))), 0.02255, places=5)
        s, w = primes_mask(200_000), model_word(self.B, 32, 200_000)
        self.assertFalse(any(w[p - 1] and w[p + 15] and w[p + 47] for p in range(2, 199_000) if s[p]))

    def test_progressions(self):
        self.assertEqual(progression_density(self.A), Fraction(1, 32))
        self.assertEqual(progression_density(self.B), Fraction(17, 512))
        shares = []
        for points in (self.A, self.B):
            total, inside = prime_progressions(model_word(points, 32, 20_000), 20_000)
            shares.append(inside / total)
        self.assertLess(shares[0], shares[1])

    def test_electron(self):
        a, b = moments(self.A, 1, 9), moments(self.B, 1, 9)
        self.assertEqual(a[:8], b[:8])
        self.assertEqual(b[8] - a[8], 18 * (2 * pattern_density(self.B, (0, 1, 3)) - pattern_density(self.A, (0, 1, 3))))
        self.assertAlmostEqual(float(b[8] - a[8]), 0.15694, places=5)

    def test_standard_map(self):
        self.assertAlmostEqual(threshold(55, 89), 0.97165, places=4)
        self.assertAlmostEqual(threshold(29, 47), 0.96643, places=4)

    def test_cube(self):
        c = float(CEDRA_DEC)
        self.assertAlmostEqual(c + 2, math.sqrt(1.5) * (math.sqrt(2) + math.sqrt(3)), places=12)
        self.assertAlmostEqual(4 * (c + 2) ** 4 - 60 * (c + 2) ** 2 + 9, 0, places=9)

    def test_trip(self):
        v = math.sqrt(2 / 3)
        gamma = 1 / math.sqrt(1 - v * v)
        self.assertAlmostEqual(gamma / v + gamma, float(CEDRA_DEC) + 2, places=12)
        self.assertAlmostEqual(math.sqrt((1 + v) / (1 - v)), math.sqrt(2) + math.sqrt(3), places=12)

    def test_golden_speed(self):
        def seen(v):
            return math.sqrt((1 + v) / (1 - v)) / v
        g = (math.sqrt(5) - 1) / 2
        best = min(range(1, 1000), key=lambda k: seen(k / 1000))
        self.assertEqual(best, 618)
        self.assertAlmostEqual(seen(g), g ** -2.5, places=12)

    def test_tile(self):
        def tile(p, q):
            return (1 / (math.tan(math.pi / p) * math.tan(math.pi / q)), math.cos(math.pi / q) / math.sin(math.pi / p),
                    2 * (math.cos(math.pi / p) / math.sin(math.pi / q)) ** 2 - 1)
        for x, y in zip(tile(6, 4), (math.sqrt(3), math.sqrt(2), 2)):
            self.assertAlmostEqual(x, y, places=12)
        same = [(p, q) for p in range(3, 60) for q in range(3, 60) if (p - 2) * (q - 2) > 4
                and abs(tile(p, q)[0] - math.sqrt(3)) < 1e-9 and abs(tile(p, q)[1] - math.sqrt(2)) < 1e-9]
        self.assertEqual(same, [(6, 4)])
        corner, middle, side = tile(6, 4)
        self.assertAlmostEqual(corner + middle + math.sqrt(1 - 1 / middle ** 2) - side, float(CEDRA_DEC), places=12)

    def test_lucas(self):
        a, b = 1, 3
        for _ in range(6):
            a, b = b, a + b
        self.assertEqual((a, b), (29, 47))
        self.assertAlmostEqual(float(47 * ALPHA_DEC), 29 - 0.000707, places=6)


class TestSolver(unittest.TestCase):
    def test_scale_invariance(self):
        s = CedraSolver()
        for scale in (1e-20, 1.0, 1e20):
            got = s.solve(scale, -5 * scale, 4 * scale)
            self.assertEqual(len(got), 4)
            for x, expected in zip(got, (-2, -1, 1, 2)):
                self.assertAlmostEqual(x, expected, places=12)

    def test_special_case_counter(self):
        s = CedraSolver()
        s.solve(1, -5, 4)
        self.assertEqual(s.get_stats()['special_cases'], 0)
        s.solve(1, -2, 1)
        self.assertEqual(s.get_stats()['special_cases'], 1)

    def test_zero_root(self):
        self.assertEqual(CedraSolver().solve(1, -4, 0), [-2.0, 0.0, 2.0])

    def test_all_zero(self):
        with self.assertRaises(ValueError):
            CedraSolver().solve(0, 0, 0)

    def test_random_against_residual(self):
        s, rng = CedraSolver(), random.Random(0)
        for _ in range(2000):
            a, b, c = (rng.uniform(-10, 10) for _ in range(3))
            for x in s.solve(a, b, c):
                self.assertLess(abs(a * x**4 + b * x**2 + c), 1e-9 * max(1, x**4))


if __name__ == "__main__":
    unittest.main()
