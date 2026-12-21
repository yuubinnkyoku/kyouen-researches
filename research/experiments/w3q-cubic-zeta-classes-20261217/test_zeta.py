"""Unit tests for round 132.

Run:  python -m unittest test_zeta -v

The tests are written to fail on wrong answers, not merely to exercise code: every
claim the round makes has a test that a plausible wrong version of the code would
break.  Two of them pin down traps that were actually hit while writing it (the
monic-divisor hang, and the direction of a polynomial divisibility test).
"""

import unittest

import gf
import zeta


class FieldTests(unittest.TestCase):
    def test_moduli_are_irreducible_and_cube_map_law(self):
        for q in (2, 4, 5, 7, 8, 9, 16, 25, 49, 125):
            F = gf.GF(q)
            self.assertEqual(F.q, q)
            p = gf.is_prime_power(q)
            self.assertIsNotNone(p)
            self.assertTrue(gf.is_irreducible(F.modulus, F.p), (q, F.modulus))
            # x -> x^3 is a bijection on F_q iff gcd(3, q-1) == 1
            bijective = len(set(F.cube_t)) == q
            self.assertEqual(bijective, (q - 1) % 3 != 0, q)

    def test_monic_normalisation_terminates(self):
        """A constant divisor must not cycle forever.

        Without making the divisor monic, pdivmod subtracts multiples of the leading
        coefficient from a constant divisor and cycles through the nonzero residues;
        the gcd in Rabin's test then hangs rather than failing.  This is the measured
        regression.
        """
        self.assertEqual(gf.pgcd([0, 3], [2, 0, 1], 5), [1])
        self.assertEqual(gf.pdivmod([1, -2, 1], [-1, 1], 5)[1], [])
        self.assertEqual(gf.pmod([0, 0, 1], [2, 0, 1], 5), [3])

    def test_projective_points_count(self):
        for q in (2, 4, 5):
            self.assertEqual(len(gf.projective_points(q)), q**3 + q**2 + q + 1, q)

    def test_line_enumeration_hits_every_line(self):
        """The zero cubic contains every line, so this tests the enumeration itself."""
        for q in (2, 3, 4):
            F = gf.GF(q)
            self.assertEqual(gf.count_lines(F, {}), gf.number_of_lines(q), q)

    def test_fermat_count_chain_over_F2(self):
        poly = gf.diagonal([1, 1, 1, 1])
        got = []
        for q in (2, 4, 8, 16):
            n = gf.count_points(gf.GF(q), poly)
            got.append((n - 1 - q * q) // q)
        self.assertEqual(got, [1, 7, 1, 7])

    def test_singular_detector_is_not_vacuous(self):
        F = gf.GF(5)
        # x^3+y^3+z^3 (no w) is a cone over a plane cubic: singular at (0,0,0,1).
        cone = {(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1}
        self.assertIsNotNone(gf.singular_over(F, cone))
        # ... and the Fermat cubic is smooth.
        self.assertIsNone(gf.singular_over(F, gf.diagonal([1, 1, 1, 1])))

    def test_diagonal_cubics_over_F5_are_all_the_same_type(self):
        F5, F25 = gf.GF(5), gf.GF(25)
        for a in ((1, 1, 1, 1), (1, 1, 1, 2), (1, 2, 3, 4)):
            poly = gf.diagonal(list(a))
            n1 = gf.count_points(F5, poly)
            n2 = gf.count_points(F25, poly)
            self.assertEqual((n1 - 1 - 25) // 5, 1, a)
            self.assertEqual((n2 - 1 - 625) // 25, 7, a)

    def test_witness_pair(self):
        """Equal over F_5, different over F_25: the point count is not the arithmetic."""
        F5, F25 = gf.GF(5), gf.GF(25)
        X = gf.diagonal([1, 1, 1, 1])
        Y = dict(X)
        Y[(2, 1, 0, 0)] = 1
        self.assertEqual(gf.count_points(F5, X), 31)
        self.assertEqual(gf.count_points(F5, Y), 31)
        self.assertEqual(gf.count_points(F25, X), 801)
        self.assertEqual(gf.count_points(F25, Y), 651)
        for poly in (X, Y):
            self.assertIsNone(gf.singular_over(F5, poly))
            self.assertIsNone(gf.singular_over(F25, poly))

    def test_rational_line_counts_match_cycle_types(self):
        F5 = gf.GF(5)
        X = gf.diagonal([1, 1, 1, 1])
        Y = dict(X)
        Y[(2, 1, 0, 0)] = 1
        self.assertEqual(gf.count_lines(F5, X), 3)   # involution with 3 fixed points
        self.assertEqual(gf.count_lines(F5, Y), 0)   # order 6, no fixed point
        self.assertEqual(gf.count_lines(gf.GF(4), X), 27)


class LatticeTests(unittest.TestCase):
    def test_27_lines_form_the_srg(self):
        ls = zeta.lines()
        self.assertEqual(len(ls), 27)
        self.assertEqual(sorted({zeta.dot(a, a) for a in ls}), [-1])
        meet = [[zeta.dot(a, b) for b in ls] for a in ls]
        self.assertEqual(sorted({sum(1 for j in range(27) if j != i and meet[i][j] == 1)
                                 for i in range(27)}), [10])

    def test_h_and_its_72_roots(self):
        h = zeta.h_class()
        self.assertEqual(zeta.dot(h, h), 3)
        rs = zeta.roots()
        self.assertEqual(len(rs), 72)
        for r in rs:
            self.assertEqual(zeta.dot(r, h), 0)
            self.assertEqual(zeta.dot(r, r), -2)

    def test_every_reflection_permutes_the_lines(self):
        ls = zeta.lines()
        for alpha in zeta.roots():
            self.assertIsNotNone(zeta.perm_of_map(lambda v, a=alpha: zeta.reflect(a, v), ls))


class IsometryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gens = zeta.generators()
        cls.G = zeta.enumerate_group(cls.gens)
        cls.elements = list(cls.G)
        cls.h = list(zeta.h_class())

    def test_group_order(self):
        self.assertEqual(len(self.G), 51840)

    def test_isometry_is_integral_and_fixes_h(self):
        for p in self.elements[:40]:
            U = zeta.isometry_matrix(p)
            self.assertEqual(zeta.mat_vec(U, self.h), self.h)

    def test_char_poly_matches_cofactor_determinant(self):
        """Two different algorithms: Faddeev-LeVerrier versus cofactor expansion.

        cs is stored descending for chi and ascending for Q, but they are the same
        list: chi(x) = sum c_k x^(n-k) and Q(z) = det(I - zU) = sum c_k z^k.
        """
        for p in self.elements[:20]:
            U = zeta.isometry_matrix(p)
            cs = zeta.char_poly(U)
            self.assertEqual(cs, zeta.det_one_minus_x_times(U))

    def test_newton_recovers_the_char_poly(self):
        for p in self.elements[:20]:
            U = zeta.isometry_matrix(p)
            cs = zeta.char_poly(U)
            self.assertEqual(zeta.char_poly_from_power_sums(zeta.power_sums(U, 7), 7), cs)

    def test_char_poly_is_reciprocal_up_to_det(self):
        for p in self.elements[:20]:
            U = zeta.isometry_matrix(p)
            self.assertTrue(zeta.chi_is_reciprocal(zeta.char_poly(U), zeta.bareiss_det(U)))

    def test_matrix_order_equals_permutation_order(self):
        for p in self.elements[:20]:
            self.assertEqual(zeta.matrix_order(zeta.isometry_matrix(p), 64), zeta.perm_order(p))

    def test_divisibility_direction_and_multiplicity_trap(self):
        """chi | (x^o - 1)^7 is the right criterion; chi | x^o - 1 is not.

        The order-8 characteristic polynomial is (x^4+1)(x-1)^2(x+1).  Its roots are
        eighth roots of unity, so it divides (x^8-1)^7.  It does not divide x^8-1,
        because (x-1) occurs with multiplicity 2 there and only 1 in x^8-1.  Both
        wrong criteria are asserted to fail, so this test bites in both directions.
        """
        cs = [1, -1, -1, 1, 1, -1, -1, 1]
        self.assertTrue(zeta.char_poly_supported_on_order_th_roots(cs, 8))
        # the order is exactly 8: not all roots are 4th roots of unity
        self.assertFalse(zeta.char_poly_supported_on_order_th_roots(cs, 4))
        # the wrong criterion chi | x^8 - 1: reduction of the dividend by chi is nonzero
        self.assertNotEqual(zeta.poly_mod_int([-1] + [0] * 7 + [1], list(cs)[::-1]), [])
        # a genuine false case: x^2+1 is not supported on square roots of unity
        self.assertFalse(zeta.char_poly_supported_on_order_th_roots([1, 0, 1], 2))

    def test_minimal_period(self):
        self.assertEqual(zeta.minimal_period([1, 7, 1, 7]), 2)
        self.assertEqual(zeta.minimal_period([1, 1, 1]), 1)
        self.assertEqual(zeta.minimal_period([1, 2, 3]), 3)


class ClassTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gens = zeta.generators()
        cls.classes, cls.elements, cls.G = zeta.conjugacy_classes(cls.gens)
        cls.rows = []
        for comp in cls.classes:
            p = cls.elements[comp[0]]
            U = zeta.isometry_matrix(p)
            cls.rows.append(
                {
                    "size": len(comp),
                    "order": zeta.perm_order(p),
                    "trace": zeta.trace_int(U),
                    "cs": tuple(zeta.char_poly(U)),
                    "seq": tuple(zeta.power_sums(U, 12)),
                }
            )

    def test_25_classes_cover_the_group(self):
        self.assertEqual(len(self.classes), 25)
        self.assertEqual(sum(len(c) for c in self.classes), 51840)

    def test_trace_multiplicities(self):
        mult = {}
        for r in self.rows:
            mult[r["trace"]] = mult.get(r["trace"], 0) + r["size"]
        self.assertEqual(mult, {-2: 80, -1: 3465, 0: 11664, 1: 20820,
                                2: 13104, 3: 2430, 4: 240, 5: 36, 7: 1})

    def test_all_25_char_polys_distinct(self):
        self.assertEqual(len({r["cs"] for r in self.rows}), 25)

    def test_ambiguity_of_the_point_count(self):
        by_trace = {}
        for r in self.rows:
            by_trace.setdefault(r["trace"], set()).add(r["cs"])
        table = {k: len(v) for k, v in by_trace.items()}
        self.assertEqual(table, {-2: 1, -1: 4, 0: 3, 1: 6, 2: 5, 3: 3, 4: 1, 5: 1, 7: 1})
        self.assertEqual(sorted(k for k, v in table.items() if v == 1), [-2, 4, 5, 7])

    def test_max_order_and_distinct_sequences(self):
        self.assertEqual(max(r["order"] for r in self.rows), 12)
        self.assertEqual(len({r["seq"] for r in self.rows}), 25)
        for r in self.rows:
            self.assertEqual(zeta.minimal_period(r["seq"]), r["order"])

    def test_6_is_not_a_trace(self):
        self.assertNotIn(6, {r["trace"] for r in self.rows})


if __name__ == "__main__":
    unittest.main()
