"""Tests for the arithmetic defect law.

Each test pins a fact the harness depends on, and the last group is a regression
for a defect that actually bit during the round.
"""

import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from fields import gf, is_prime_power                     # noqa: E402
from toolkit import points, lines                          # noqa: E402
import cubic as C                                          # noqa: E402
from run import build_with_shape, orbit_shape, pick        # noqa: E402


class LawArithmetic(unittest.TestCase):
    def test_rational_counts(self):
        self.assertEqual(C.rational_counts(), [0, 1, 2, 3, 4, 6])

    def test_five_rational_base_points_impossible(self):
        self.assertNotIn(5, C.rational_counts())
        # a Galois-stable set with five rational points would leave one point
        # whose orbit has size one, i.e. a sixth rational point
        for m in C.rational_counts():
            self.assertNotEqual(m, 5)

    def test_traces_exclude_six(self):
        self.assertEqual(C.allowed_traces(), [1, 2, 3, 4, 5, 7])
        self.assertNotIn(6, C.allowed_traces())

    def test_forbidden_count_never_admissible(self):
        for q in [4, 5, 7, 8, 9, 11, 13, 16, 25]:
            self.assertNotIn(C.forbidden_count(q), C.possible_counts(q))
            self.assertEqual(C.forbidden_count(q), q * q + 6 * q + 1)

    def test_bounds_attained_inside_family(self):
        for q in [4, 5, 7, 11]:
            cs = C.possible_counts(q)
            self.assertEqual(cs[0], q * q + q + 1)
            self.assertEqual(cs[-1], q * q + 7 * q + 1)

    def test_sharper_than_weil_lower_bound(self):
        for q in [7, 8, 9, 11, 13]:
            self.assertLess(C.weil_lower_bound(q), C.lower_bound(q))

    def test_prime_power_predicate(self):
        self.assertTrue(is_prime_power(49))
        self.assertTrue(is_prime_power(25))
        for q in [6, 10, 12, 14, 15, 18, 20, 21, 22]:
            self.assertFalse(is_prime_power(q))


class Fields(unittest.TestCase):
    def test_multiplication_bijective(self):
        for q in [4, 5, 8, 9, 16, 25]:
            F = gf(q)
            self.assertEqual(len({F.mul(F.one, a) for a in F.elements()}), q)

    def test_char_two_cube_is_nonzero_indicator(self):
        F = gf(4)
        for x in F.elements():
            self.assertEqual(F.cube(x), F.zero if x == F.zero else F.one)

    def test_fermat_at_four_counts_by_hand(self):
        # In F_4 every nonzero cube is 1, so the equation holds exactly when an
        # even number of coordinates is nonzero.  Vectors with even support:
        # 1 + 6*9 + 81 = 136, and the projective count is (136-1)/3 = 45.
        F = gf(4)
        coeffs = {tuple(3 if j == i else 0 for j in range(4)): F.one
                  for i in range(4)}
        self.assertEqual(C.count_points(F, coeffs), 45)

    def test_fermat_at_five_is_a_plane_count(self):
        # 3 does not divide q-1 = 4, so x -> x^3 is a bijection and the number of
        # solutions equals that of a nonzero linear form.
        F = gf(5)
        coeffs = {tuple(3 if j == i else 0 for j in range(4)): F.one
                  for i in range(4)}
        self.assertEqual(C.count_points(F, coeffs), 5 * 5 + 5 + 1)


class Geometry(unittest.TestCase):
    def test_point_counts(self):
        for q in [3, 4, 5]:
            self.assertEqual(len(points(gf(q), 4)), q ** 3 + q ** 2 + q + 1)

    def test_line_counts(self):
        for q in [2, 3, 4]:
            self.assertEqual(len(lines(gf(q))), (q * q + 1) * (q * q + q + 1))


class Constructions(unittest.TestCase):
    def test_every_m_is_built_and_counts(self):
        rng = random.Random(20261217)
        for q in [4, 5]:
            F = gf(q)
            for m in [0, 1, 2, 3, 4]:
                coeffs, _ = build_with_shape(F, orbit_shape(m), rng)
                self.assertIsNotNone(coeffs, "m=%d q=%d unbuilt" % (m, q))
                self.assertEqual(C.count_points(F, coeffs), C.point_count(q, m))

    def test_minimum_is_attained(self):
        F = gf(5)
        coeffs, _ = build_with_shape(F, orbit_shape(0), random.Random(7))
        self.assertEqual(C.count_points(F, coeffs), C.lower_bound(5))


class Bounds(unittest.TestCase):
    def test_t_minus_2_witness(self):
        # the sharp lower bound is (q-1)^2, attained by this explicit surface
        from run import TMINUS2
        F = gf(5)
        coeffs = {e: F.mul(F.one, c) for e, c in TMINUS2.items()}
        self.assertEqual(len(coeffs), 16)
        self.assertEqual(C.count_points(F, coeffs), (5 - 1) ** 2)
        self.assertTrue(C.is_smooth(F, coeffs, 1))


class Regressions(unittest.TestCase):
    def test_zero_vector_must_not_be_divided(self):
        # The diagonal fast path counts vectors, including the zero vector; the
        # projective count is (total - 1)/(q-1).  Dividing without subtracting 1
        # raised a divisibility error at q=4.
        F = gf(4)
        coeffs = {tuple(3 if j == i else 0 for j in range(4)): F.one
                  for i in range(4)}
        self.assertEqual(C._count_diagonal(F, coeffs), 45)

    def test_points_use_four_coordinates(self):
        # A version of count_points enumerated PG(2,q) instead of PG(3,q) and
        # reported 12 points for the Fermat at q=4.
        self.assertEqual(len(points(gf(4), 4)), 85)
        self.assertEqual(len(points(gf(4), 3)), 21)

    def test_mixed_orbits_evaluate_in_their_own_field(self):
        # Evaluating every orbit in the field of the last one built silently gave
        # the wrong surface; the per-orbit rows must reproduce the prediction.
        F = gf(5)
        rng = random.Random(3)
        coeffs, _ = build_with_shape(F, orbit_shape(1), rng)
        self.assertIsNotNone(coeffs)
        self.assertEqual(C.count_points(F, coeffs), C.point_count(5, 1))

    def test_collinear_base_points_are_rejected(self):
        # Dropping the general-position filter made every six-rational-point
        # construction singular, because three collinear base points give a
        # surface with a line of singularities.  Distinct-but-collinear is the
        # case that matters: six *identical* points are already caught by the
        # distinctness test, so a mutation that only drops the rank check would
        # survive against identical points alone.
        F = gf(5)
        E = C.Ext(F, 1)
        p = pick(E, random.Random(1))
        reps = [(E, p) for _ in range(6)]
        self.assertFalse(C.general_position(F, reps))

        def pt(a, b, c):
            return (E, (tuple([a]), tuple([b]), tuple([c])))

        line = [pt(1, 0, 0), pt(0, 1, 0), pt(1, 1, 0)]
        off = [pt(0, 0, 1), pt(1, 1, 1), pt(1, 2, 1)]
        self.assertFalse(C.general_position(F, line + off),
                         "three distinct collinear points must be rejected")
        # found independently: this six-set has no collinear triple in PG(2,5)
        general = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3), (1, 3, 4)]
        self.assertTrue(C.general_position(F, [pt(*v) for v in general]),
                        "a general six-set must be accepted")

    def test_law_is_not_universal(self):
        # A surface with no Galois-stable sixer can fall below q^2+q+1; the
        # harness records such a witness so the scoping cannot drift.
        import json
        path = os.path.join(HERE, "output", "model.json")
        if not os.path.exists(path):
            self.skipTest("run.py has not been run")
        with open(path, encoding="utf-8") as fh:
            model = json.load(fh)
        below = model["random_below_lower_bound"]
        self.assertTrue(below, "no sub-lower-bound witness recorded")
        for row in below:
            self.assertLess(row["points"], C.lower_bound(row["q"]))
            self.assertLess(row["trace"], 1)


if __name__ == "__main__":
    unittest.main()
