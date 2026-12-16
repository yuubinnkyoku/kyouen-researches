"""Calibrations: each test fails if one of the modules breaks, not merely if it is
untested.  Two of them are regressions for defects that this round actually hit.
"""

import unittest

import cubic
import fields
import law
import pg3


class LawArithmetic(unittest.TestCase):
    def test_profile_satisfies_its_three_moments(self):
        for q in range(4, 20):
            for e in (0, 3, 9, 10, 18, 45):
                m = law.profile(q, e)
                self.assertEqual(sum(m.values()), law.points(q))
                self.assertEqual(m[1] + 2 * m[2] + 3 * m[3],
                                 law.LINES * (q + 1))
                self.assertEqual(m[2] + 3 * m[3], law.PAIRS)

    def test_uncovered_closed_form_matches_the_difference(self):
        for q in range(4, 40):
            for e in range(0, 46):
                self.assertEqual(law.uncovered(q, e),
                                 law.uncovered_closed(q, e))

    def test_quadratic_is_a_square_completion(self):
        # The whole point: the two factorisations in K2525 are one identity,
        # (q-10)^2 - (e-9), evaluated at e = 18 and e = 45.
        self.assertEqual(law.uncovered_closed(19, 18), 72)
        self.assertEqual((19 - 4) * (19 - 16), 45)   # not the same number
        self.assertEqual(law.uncovered_closed(7, 18), 0)
        self.assertEqual(law.uncovered_closed(13, 18), 0)
        self.assertEqual(law.uncovered_closed(4, 45), 0)
        self.assertEqual(law.uncovered_closed(16, 45), 0)
        for q in (7, 13):
            self.assertEqual(law.uncovered_closed(q, 18), (q - 7) * (q - 13))
        for q in (4, 16):
            self.assertEqual(law.uncovered_closed(q, 45), (q - 4) * (q - 16))

    def test_required_e_is_symmetric_about_ten(self):
        for q in range(4, 17):
            self.assertEqual(law.required_e(q), law.required_e(20 - q))

    def test_window_edges(self):
        self.assertEqual(law.covering_window()[0], 4)
        self.assertEqual(law.covering_window()[-1], 16)
        self.assertEqual(law.covering_window(law.char_zero_bound())[0], 7)
        self.assertEqual(law.covering_window(law.char_zero_bound())[-1], 13)
        self.assertEqual(law.combinatorial_bound(), 45)


class FieldSizes(unittest.TestCase):
    def test_prime_power_filter(self):
        # Regression: the first version compared the power p^e with 1 instead of
        # checking that q had been fully divided out, so every q failed.
        self.assertEqual([q for q in range(2, 21) if law.is_prime_power(q)],
                         [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19])
        self.assertFalse(law.is_prime_power(6))
        self.assertFalse(law.is_prime_power(10))
        self.assertFalse(law.is_prime_power(12))
        self.assertTrue(law.is_prime_power(16))

    def test_covering_fields_are_fields(self):
        # q = 10 is not a field order, so it must never appear in the table.
        for q, _ in law.covering_fields_attainable(law.ATTAINABLE_E_CHAR2):
            self.assertTrue(law.is_prime_power(q))
        self.assertEqual([q for q, _ in law.covering_fields_attainable()],
                         [7, 9, 11, 13])
        self.assertEqual([q for q, _ in law.covering_fields_attainable(
            law.ATTAINABLE_E_CHAR2)], [4, 7, 9, 11, 13, 16])
        self.assertEqual(law.covering_window(), [4, 5, 7, 8, 9, 11, 13, 16])


class Fields(unittest.TestCase):
    def test_gf4_cube_roots_of_minus_one(self):
        F = fields.binary(*fields.GF4)
        roots = cubic.cube_roots_of(F, F.neg(F.one))
        self.assertEqual(sorted(roots), [1, 2, 3])

    def test_gf16_has_fifteen_units(self):
        F = fields.binary(*fields.GF16)
        self.assertEqual(len({F.mul(a, F.inv(a)) for a in range(1, 16)}), 1)
        self.assertEqual(F.mul(3, 5), F.mul(5, 3))

    def test_wrong_degree_modulus_is_rejected(self):
        with self.assertRaises(ValueError):
            fields.binary(4, 0b111)


class Geometry(unittest.TestCase):
    def test_line_count_of_pg3_4(self):
        F = fields.binary(*fields.GF4)
        self.assertEqual(len(pg3.points(F)), 85)
        self.assertEqual(len(pg3.lines(F)), (16 + 1) * (16 + 4 + 1))

    def test_two_distinct_lines_meet_in_at_most_one_point(self):
        F = fields.prime(7)
        lin = pg3.lines(F)
        for i in range(0, 40, 7):
            for j in range(1, 40, 5):
                if i != j:
                    self.assertLessEqual(len(lin[i] & lin[j]), 1)


class ClebschRegression(unittest.TestCase):
    def test_diagonal_terms_cancel(self):
        # Regression: an earlier version kept +1 on x_i^3 without subtracting the
        # (sum x_i)^3 contribution, so it measured 2*sum x_i^3 - (sum x_i)^3.
        F = fields.prime(7)
        for c in cubic.clebsch(F):
            self.assertLessEqual(max(c), 2)

    def test_clebsch_is_smooth_over_f7(self):
        F = fields.prime(7)
        pts = pg3.points(F)
        self.assertEqual(cubic.singular_points(F, cubic.clebsch(F), pts), [])

    def test_clebsch_has_27_lines_over_f11(self):
        F = fields.prime(11)
        pts = pg3.points(F)
        coeffs = cubic.clebsch(F)
        on = {p: cubic.evaluate(F, coeffs, p) == F.zero for p in pts}
        lin = cubic.lines_on(F, coeffs, pg3.lines(F), on)
        self.assertEqual(len(lin), 27)
        cen = cubic.census_of_lines(F, lin)
        self.assertEqual(cen["e"], 10)
        self.assertEqual(cen["covered"], 199)
        self.assertEqual(law.uncovered_closed(11, 10), 0)


class CensusRegression(unittest.TestCase):
    def test_points_on_no_line_are_recorded(self):
        # Regression: the multiplicity histogram used to drop m = 0, which made
        # the uncovered count unmeasurable exactly where coverage fails.
        F = fields.prime(19)
        pts = pg3.points(F)
        coeffs = cubic.fermat(F)
        cen = cubic.census(F, coeffs, pts, pg3.lines(F))
        self.assertEqual(cen["multiplicity"].get(0), 72)
        self.assertEqual(cen["uncovered"], 72)
        self.assertEqual(law.uncovered_closed(19, cen["e"]), 72)

    def test_fermat_closed_form_agrees_with_enumeration_at_q4(self):
        F = fields.binary(*fields.GF4)
        pts = pg3.points(F)
        coeffs = cubic.fermat(F)
        closed = cubic.fermat_lines_closed(F)
        self.assertEqual(len(closed), 27)
        enumerated = cubic.lines_on(
            F, coeffs, pg3.lines(F), {p: cubic.evaluate(F, coeffs, p) == F.zero
                                      for p in pts})
        self.assertEqual({frozenset(x) for x in closed},
                         {frozenset(x) for x in enumerated})


if __name__ == "__main__":
    unittest.main()
