"""Tests for the cubic-surface bridge.  Run: python -m unittest test_cubic -v"""

import itertools
import unittest
from fractions import Fraction

import caps
import cubic
import fermat
import pg2
import run as runner
import srg40


class TestField(unittest.TestCase):
    def test_prime_field(self):
        F = pg2.GF(5)
        for a in range(5):
            for b in range(5):
                self.assertEqual(F.add(a, b), (a + b) % 5)
                self.assertEqual(F.mul(a, b), (a * b) % 5)
        for a in range(1, 5):
            self.assertEqual(F.mul(a, F.inv(a)), 1)

    def test_extension_field(self):
        F = pg2.GF(2, 2, mod=(1, 1, 1))
        self.assertEqual(F.q, 4)
        # x^2 = x + 1, so 2*2 = 3 and 2*3 = 1
        self.assertEqual(F.mul(2, 2), 3)
        self.assertEqual(F.mul(2, 3), 1)
        self.assertEqual(F.add(2, 2), 0)

    def test_gf9(self):
        F = pg2.GF(3, 2, mod=(1, 0, 1))
        self.assertEqual(F.q, 9)
        for a in range(1, 9):
            self.assertEqual(F.mul(a, F.inv(a)), 1)

    def test_sub(self):
        F = pg2.GF(7)
        for a in range(7):
            for b in range(7):
                self.assertEqual(F.sub(a, b), (a - b) % 7)


class TestPlane(unittest.TestCase):
    def test_point_counts(self):
        fields = [(3, pg2.GF(3)), (4, pg2.GF(2, 2, mod=(1, 1, 1))), (5, pg2.GF(5))]
        for q, F in fields:
            pts, lns, inc = pg2.pg2(F)
            self.assertEqual(len(pts), q * q + q + 1)
            self.assertEqual(len(lns), q * q + q + 1)
            self.assertEqual(set(len(m) for m in inc.values()), {q + 1})

    def test_two_points_determine_a_line(self):
        F = pg2.GF(2, 2, mod=(1, 1, 1))
        pts, _, inc = pg2.pg2(F)
        for a, b in itertools.combinations(range(len(pts)), 2):
            u = pg2.solve_nullspace(F, [pts[a], pts[b]], 3)[0]
            self.assertEqual(len(u), 1)
            cov = pg2.canonical(F, u[0])
            self.assertIn(a, inc[cov])
            self.assertIn(b, inc[cov])

    def test_conic_has_q_plus_1_points(self):
        F = pg2.GF(2, 2, mod=(1, 1, 1))
        pts, _, _ = pg2.pg2(F)
        zeros, _ = pg2.conic_through(F, pts, [0, 1, 5, 10, 16])
        self.assertEqual(len(zeros), F.q + 1)
        self.assertTrue({0, 1, 5, 10, 16} <= zeros)


class TestGeneralPosition(unittest.TestCase):
    def test_over_gf4(self):
        F = pg2.GF(2, 2, mod=(1, 1, 1))
        pts, _, inc = pg2.pg2(F)
        coll = set()
        for _, mem in inc.items():
            for t in itertools.combinations(mem, 3):
                coll.add(tuple(sorted(t)))
        S = cubic.general_position_six(F, pts, coll)
        self.assertIsNotNone(S)
        for t in itertools.combinations(S, 3):
            self.assertNotIn(tuple(sorted(t)), coll)

    def test_every_six_arc_over_gf5_is_a_conic(self):
        """Segre: a (q+1)-arc in PG(2,q) with q odd is a conic, q=5 here."""
        F = pg2.GF(5)
        pts, _, inc = pg2.pg2(F)
        coll = set()
        for _, mem in inc.items():
            for t in itertools.combinations(mem, 3):
                coll.add(tuple(sorted(t)))
        arcs = [S for S in itertools.combinations(range(len(pts)), 6)
                if all(tuple(sorted(t)) not in coll
                       for t in itertools.combinations(S, 3))]
        self.assertGreater(len(arcs), 0)
        self.assertTrue(all(cubic.on_a_conic(F, pts, S) for S in arcs))
        self.assertIsNone(cubic.general_position_six(F, pts, coll))


class TestDivisorClasses(unittest.TestCase):
    def test_self_intersections_are_minus_one(self):
        for name, (a, b) in cubic.divisor_classes().items():
            self.assertEqual(a * a - sum(x * x for x in b), -1, name)

    def test_degrees_are_ten(self):
        classes = cubic.divisor_classes()
        names = list(classes)
        meet = cubic._meet_numbers(classes, names)
        for i in range(len(names)):
            self.assertEqual(sum(meet[i]), 10, names[i])

    def test_specific_incidences(self):
        classes = cubic.divisor_classes()
        names = list(classes)
        meet = cubic._meet_numbers(classes, names)
        ix = {n: i for i, n in enumerate(names)}
        self.assertEqual(meet[ix["L01"]][ix["C0"]], 1)
        self.assertEqual(meet[ix["L01"]][ix["C1"]], 1)
        self.assertEqual(meet[ix["L01"]][ix["C2"]], 0)
        self.assertEqual(meet[ix["L01"]][ix["L23"]], 1)
        self.assertEqual(meet[ix["L01"]][ix["L02"]], 0)
        self.assertEqual(meet[ix["C0"]][ix["C1"]], 0)
        self.assertEqual(meet[ix["E0"]][ix["E1"]], 0)
        self.assertEqual(meet[ix["E0"]][ix["L01"]], 1)
        self.assertEqual(meet[ix["E0"]][ix["L12"]], 0)
        self.assertEqual(meet[ix["E0"]][ix["C0"]], 0)
        self.assertEqual(meet[ix["E0"]][ix["C1"]], 1)


class TestBridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.F4 = pg2.GF(2, 2, mod=(1, 1, 1))
        cls.names, cls.meet, cls.aux = cubic.build(cls.F4)
        cls.A = cubic.adjacency_from_meet(cls.meet)

    def test_srg_parameters(self):
        self.assertEqual(cubic.srgb_params(self.A)[0], (27, 10, 1, 5))

    def test_isomorphic_to_gq24(self):
        _, H = cubic.h34_graph(self.F4)
        self.assertEqual(cubic.srgb_params(H)[0], (45, 12, 3, 3))
        _, B = cubic.dual_graph(H, 5)
        self.assertEqual(len(B), 27)
        self.assertIsNotNone(cubic.find_isomorphism(self.A, B))

    def test_other_fields_give_the_same_graph(self):
        for p, m, mod in ((7, 1, None), (2, 3, (1, 1, 0, 1)), (3, 2, (1, 0, 1))):
            F = pg2.GF(p, m, mod=mod)
            _, meet, _ = cubic.build(F)
            G = cubic.adjacency_from_meet(meet)
            self.assertEqual(cubic.srgb_params(G)[0], (27, 10, 1, 5))
            self.assertIsNotNone(cubic.find_isomorphism(self.A, G))

    def test_tritangent_planes_and_cap_spectrum(self):
        adj = [{b for b in range(27) if self.A[a][b]} for a in range(27)]
        tri = [t for t in itertools.combinations(range(27), 3)
               if all(b in adj[a] for a, b in itertools.combinations(t, 2))]
        self.assertEqual(len(tri), 45)
        spectrum, _ = caps.cap_counts(self.A)
        self.assertEqual(spectrum, [1, 27, 216, 720, 1080, 648, 72])

    def test_sixers_and_double_sixes(self):
        self.assertEqual(caps.num_sixers_and_double_sixes(self.A), (72, 36))

    def test_euler(self):
        spectrum, _ = caps.cap_counts(self.A)
        self.assertEqual(1 - caps.euler_from_poly(spectrum), 27)

    def test_tangency_census(self):
        dis, tot, cases = cubic.tangency_census(self.aux, self.names, self.meet)
        self.assertEqual(tot, 210)
        self.assertEqual(dis, 30)
        for a, b, _, _ in cases:
            self.assertEqual(a[0], "L")
            self.assertEqual(b[0], "C")


class TestFermat(unittest.TestCase):
    def test_monomial_encoding(self):
        mons = fermat.monomials()
        self.assertEqual(len(mons), 20)
        self.assertEqual(fermat.fermat_coeffs(mons)[mons.index((3, 0, 0, 0))], 1)
        self.assertEqual(fermat.fermat_coeffs(mons)[mons.index((1, 1, 1, 0))], 0)

    def test_cubic_value(self):
        F = pg2.GF(2, 2, mod=(1, 1, 1))
        mons = fermat.monomials()
        coe = fermat.fermat_coeffs(mons)
        self.assertEqual(fermat.eval_cubic(F, coe, mons, (1, 0, 0, 0)), 1)
        self.assertEqual(fermat.eval_cubic(F, coe, mons, (0, 0, 0, 1)), 1)

    def test_gf4_has_27_lines(self):
        F = pg2.GF(2, 2, mod=(1, 1, 1))
        pts, lines = fermat.pg3_lines(F)
        self.assertEqual(len(pts), 85)
        self.assertEqual(len(lines), 357)
        mons = fermat.monomials()
        on = fermat.lines_on(F, fermat.fermat_coeffs(mons), mons, lines)
        self.assertEqual(len(on), 27)
        self.assertEqual(cubic.srgb_params(fermat.graph_from_lines(on))[0], (27, 10, 1, 5))

    def test_gf5_needs_cube_roots(self):
        F = pg2.GF(5)
        _, lines = fermat.pg3_lines(F)
        mons = fermat.monomials()
        on = fermat.lines_on(F, fermat.fermat_coeffs(mons), mons, lines)
        self.assertEqual(len(on), 3)


class TestPoly(unittest.TestCase):
    def test_cap_counts_small_graphs(self):
        # C_5: independent sets are the empty set, 5 vertices, 5 non-edges
        A = [[False] * 5 for _ in range(5)]
        for a in range(5):
            A[a][(a + 1) % 5] = A[(a + 1) % 5][a] = True
        c, _ = caps.cap_counts(A)
        self.assertEqual(c, [1, 5, 5])

    def test_cap_counts_edgeless(self):
        A = [[False] * 3 for _ in range(3)]
        c, _ = caps.cap_counts(A)
        self.assertEqual(c, [1, 3, 3, 1])

    def test_sturm(self):
        self.assertEqual(caps.num_real_roots([-1, 0, 1]), 2)       # x^2 - 1
        self.assertEqual(caps.num_real_roots([1, 0, 1]), 0)        # x^2 + 1
        self.assertEqual(caps.num_real_roots([6, 11, 6, 1]), 3)    # (x+1)(x+2)(x+3)

    def test_log_concavity(self):
        ok, ratios = caps.log_concavity([1, 5, 10, 10, 5, 1])
        self.assertTrue(ok)
        ok2, _ = caps.log_concavity([1, 1, 10])
        self.assertFalse(ok2)

    def test_euler_from_poly(self):
        self.assertEqual(caps.euler_from_poly([1, 5, 5]), 1)

    def test_rational_roots(self):
        self.assertEqual(caps._rational_roots([2, 3, -2]), [Fraction(-1, 2), Fraction(2)])


class TestSeparation(unittest.TestCase):
    def test_cospectral_pair(self):
        F3 = pg2.GF(3)
        _, WA = srg40.w33(F3)
        _, QA = srg40.q43(F3)
        self.assertEqual(cubic.srgb_params(WA)[0], (40, 12, 2, 4))
        self.assertEqual(cubic.srgb_params(QA)[0], (40, 12, 2, 4))
        cw, _ = caps.cap_counts(WA)
        cq, _ = caps.cap_counts(QA)
        self.assertEqual(cw[1:6], cq[1:6])
        self.assertEqual((cw[6], cq[6]), (10080, 10800))


class TestGates(unittest.TestCase):
    """The gate counters, so that a weakened gate cannot pass silently."""

    def test_all_gates_pass_and_count(self):
        rc = runner.main()
        self.assertEqual(rc, 0)
        self.assertEqual(len(runner.gates), 60)
        self.assertEqual(sum(1 for g in runner.gates if not g["ok"]), 0)


if __name__ == "__main__":
    unittest.main()
