"""Tests for the Eckardt census.  Every test is a calibration, not a rerun.

The negative result of the round (no correlation carries tritangent planes to
Eckardt points) is only worth anything if the correlation solver finds
correlations that do exist, so the solver gets a positive control, a
permutation control, and an inconsistent control.  The census logic is
calibrated on abstract line sets whose answer can be written down by hand,
and the cap spectrum on graphs whose independence polynomial is known.
"""

import itertools
import unittest

import caps
import census
import pg3
import polarity

GF4 = pg3.GF(2, 2, [1, 1, 1])
GF7 = pg3.GF(7)


class TestField(unittest.TestCase):
    def test_gf4_table(self):
        self.assertEqual(GF4.mul(2, 2), 3)          # x * x = x + 1
        self.assertEqual(GF4.mul(2, 3), 1)          # x * (x+1) = x^2 + x = 1
        self.assertEqual(GF4.add(2, 3), 1)
        self.assertEqual(GF4.mul(3, 3), 2)

    def test_gf4_is_a_field(self):
        for a in range(4):
            for b in range(4):
                self.assertEqual(GF4.mul(a, b), GF4.mul(b, a))
        for a in range(1, 4):
            self.assertEqual(GF4.mul(a, GF4.inv(a)), 1)
        for a in range(4):
            self.assertEqual(GF4.mul(a, 1), a)

    def test_distributivity_gf4(self):
        for a, b, c in itertools.product(range(4), repeat=3):
            self.assertEqual(GF4.mul(a, GF4.add(b, c)),
                             GF4.add(GF4.mul(a, b), GF4.mul(a, c)))

    def test_frobenius_is_a_bijection_gf4_and_gf16(self):
        for F in (GF4, pg3.GF(2, 4, [1, 1, 0, 0, 1])):
            images = {F.mul(x, x) for x in range(F.q)}
            self.assertEqual(len(images), F.q)

    def test_gf7_subtraction_is_not_integer_subtraction(self):
        self.assertEqual(GF7.sub(1, 3), 5)
        self.assertEqual(GF7.sub(0, 0), 0)


class TestProjectiveSpace(unittest.TestCase):
    def test_counts(self):
        for p, m, mod, q in [(2, 2, [1, 1, 1], 4), (7, 1, None, 7), (3, 1, None, 3)]:
            F = pg3.GF(p, m, mod)
            pts = pg3.points(F)
            self.assertEqual(len(pts), (q ** 4 - 1) // (q - 1))
            self.assertEqual(len(pg3.lines(F)), (q * q + 1) * (q * q + q + 1))

    def test_every_line_has_q_plus_one_points_and_no_repeats(self):
        F = pg3.GF(3)
        lines = pg3.lines(F)
        for L in lines:
            self.assertEqual(len(L), F.q + 1)
        self.assertEqual(len(lines), len(set(lines)))

    def test_two_distinct_lines_meet_in_at_most_one_point(self):
        F = GF4
        lines = pg3.lines(F)
        for a, b in itertools.combinations(range(0, 60), 2):
            self.assertLessEqual(len(lines[a] & lines[b]), 1)

    def test_dot_is_not_python_sum(self):
        # in GF(4), 1 + 1 = 0 but sum([1, 1]) = 2; the plane test must use F.add
        self.assertEqual(GF4.add(1, 1), 0)
        self.assertEqual(pg3._dot(GF4, (1, 1, 0, 0), (1, 1, 0, 0)), 0)


class TestFermat(unittest.TestCase):
    def test_twenty_seven_lines_over_gf4_and_gf7(self):
        for F in (GF4, GF7):
            self.assertEqual(len(pg3.fermat_lines(F, pg3.lines(F))), 27, F.q)

    def test_three_lines_when_there_is_no_cube_root_of_unity(self):
        for F in (pg3.GF(5), pg3.GF(2, 3, [1, 1, 0, 1])):
            self.assertEqual(len(pg3.fermat_lines(F, pg3.lines(F))), 3, F.q)

    def test_characteristic_three_collapses_to_a_triple_plane(self):
        # x^3+y^3+z^3+t^3 = (x+y+z+t)^3 in characteristic 3, so the zero set is
        # a plane and every one of its lines lies on it
        F = pg3.GF(3, 2, [1, 0, 1])
        self.assertEqual(len(pg3.fermat_lines(F, pg3.lines(F))), (9 ** 3 - 1) // 8)
        self.assertFalse(pg3.fermat_smooth(pg3.GF(3)))
        self.assertTrue(pg3.fermat_smooth(GF4))

    def test_surface_point_count_matches_the_blow_up(self):
        # a smooth cubic with 27 rational lines is the blow-up of the plane at
        # six rational points, so it has (q^2+q+1) + 6q points
        for F in (GF4, GF7):
            pts = pg3.points(F)
            self.assertEqual(sum(1 for p in pts if pg3.fermat_value(F, p) == 0),
                             F.q ** 2 + 7 * F.q + 1)


class TestCensusLogic(unittest.TestCase):
    """The census on abstract line sets whose answer is known by hand."""

    def test_three_lines_through_one_point(self):
        L = [frozenset({"P", "a"}), frozenset({"P", "b"}), frozenset({"P", "c"})]
        c = census.census(L)
        self.assertEqual(c["edges"], 3)
        self.assertEqual(c["triple_points"], 1)
        self.assertEqual(len(c["triangles"]), 1)
        self.assertEqual(c["m_histogram"], {2: 1})
        self.assertEqual(c["lambda_histogram"], {1: 3})
        self.assertEqual(c["incidences"], 6)   # 3 lines x 2 points

    def test_three_lines_forming_a_triangle(self):
        L = [frozenset({"A", "B"}), frozenset({"B", "C"}), frozenset({"A", "C"})]
        c = census.census(L)
        self.assertEqual(c["edges"], 3)
        self.assertEqual(c["triple_points"], 0)
        self.assertEqual(len(c["triangles"]), 1)
        self.assertEqual(c["m_histogram"], {1: 3})

    def test_two_disjoint_lines(self):
        c = census.census([frozenset({"A"}), frozenset({"B"})])
        self.assertEqual(c["edges"], 0)
        self.assertEqual(c["triangles"], set())

    def test_per_line_sum_is_the_number_of_meetings(self):
        L = [frozenset({"P", "a"}), frozenset({"P", "b"}), frozenset({"P", "c"})]
        c = census.census(L)
        for profile in c["per_line"]:
            self.assertEqual(sum(profile), 2)


class TestCapSpectrum(unittest.TestCase):
    def test_empty_graph(self):
        self.assertEqual(caps.cap_spectrum(3, [[False] * 3 for _ in range(3)]), [1, 3, 3, 1])

    def test_complete_graph(self):
        n = 4
        adj = [[i != j for j in range(n)] for i in range(n)]
        self.assertEqual(caps.cap_spectrum(n, adj), [1, 4])

    def test_five_cycle(self):
        n = 5
        adj = [[False] * n for _ in range(n)]
        for i in range(n):
            adj[i][(i + 1) % n] = adj[(i + 1) % n][i] = True
        self.assertEqual(caps.cap_spectrum(n, adj), [1, 5, 5])

    def test_trailing_zeros_are_trimmed(self):
        self.assertEqual(caps.cap_spectrum(2, [[False, False], [False, False]])[-1], 1)


class TestIsomorphism(unittest.TestCase):
    def test_identity(self):
        n = 4
        adj = [[False] * n for _ in range(n)]
        adj[0][1] = adj[1][0] = adj[2][3] = adj[3][2] = True
        self.assertEqual(caps.isomorphic(n, adj, adj), [0, 1, 2, 3])

    def test_relabelling(self):
        n = 4
        perm = [2, 0, 3, 1]
        adj = [[False] * n for _ in range(n)]
        adj[0][1] = adj[1][0] = adj[2][3] = adj[3][2] = True
        other = [[adj[perm[i]][perm[j]] for j in range(n)] for i in range(n)]
        self.assertIsNotNone(caps.isomorphic(n, adj, other))

    def test_different_degree_is_rejected(self):
        n = 3
        a = [[False] * n for _ in range(n)]
        a[0][1] = a[1][0] = True
        b = [[False] * n for _ in range(n)]
        self.assertIsNone(caps.isomorphic(n, a, b))


class TestPolaritySolver(unittest.TestCase):
    """Controls.  A solver that never finds anything would make the round's
    negative result vacuous, so it has to recover correlations that exist."""

    def planes(self):
        F = GF7
        return [pg3.canonical(F, v) for v in
                [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 1), (2, 3, 1, 5)]]

    def test_identity_is_found(self):
        F = GF7
        basis = polarity.correlations(F, [(u, u) for u in self.planes()])
        self.assertEqual(len(basis), 1)
        A = [list(basis[0][i * 4:(i + 1) * 4]) for i in range(4)]
        self.assertNotEqual(polarity.determinant(F, A), 0)

    def test_permutation_is_found(self):
        F = GF7
        P = [[F.zero] * 4 for _ in range(4)]
        for i, j in enumerate([1, 2, 3, 0]):
            P[i][j] = F.one
        pairs = [(u, pg3.canonical(F, polarity.applies_to(F, P, u))) for u in self.planes()]
        basis = polarity.correlations(F, pairs)
        found = any(polarity.determinant(F, [list(b[i * 4:(i + 1) * 4]) for i in range(4)]) != 0
                    for b in basis)
        self.assertTrue(found)

    def test_an_impossible_system_has_only_the_zero_matrix(self):
        F = GF7
        planes = self.planes()
        # one plane cannot go to two different points
        basis = polarity.correlations(F, [(planes[0], planes[0]), (planes[0], planes[1]),
                                          (planes[0], planes[2]), (planes[0], planes[3])])
        self.assertFalse(any(polarity.determinant(F, [list(b[i * 4:(i + 1) * 4]) for i in range(4)]) != 0
                             for b in basis))

    def test_determinant_of_a_singular_matrix(self):
        F = GF7
        M = [[F.one, F.one, F.zero, F.zero],
             [F.one, F.one, F.zero, F.zero],
             [F.zero, F.zero, F.one, F.zero],
             [F.zero, F.zero, F.zero, F.one]]
        self.assertEqual(polarity.determinant(F, M), 0)


class TestTheBoards(unittest.TestCase):
    """The published numbers of the round, recomputed here so that a mutation
    of the driver cannot pass unnoticed."""

    def test_gf4_census(self):
        F = GF4
        pts = pg3.points(F)
        on = pg3.fermat_lines(F, pg3.lines(F))
        c = census.census(on)
        self.assertEqual(c["edges"], 135)
        self.assertEqual(c["degree_histogram"], {10: 27})
        self.assertEqual(c["m_histogram"], {2: 45})
        self.assertEqual(len(c["triangles"]), 45)
        self.assertEqual(c["lambda_histogram"], {1: 135})
        planes = census.line_planes(F, on, pts)
        self.assertEqual(len(planes), 45)
        plane_triples = {tuple(sorted(v)) for v in planes.values()}
        self.assertEqual(plane_triples, c["concurrent_triples"])

    def test_gf7_census(self):
        F = GF7
        pts = pg3.points(F)
        on = pg3.fermat_lines(F, pg3.lines(F))
        c = census.census(on)
        self.assertEqual(c["m_histogram"], {1: 81, 2: 18})
        self.assertEqual(c["lambda_histogram"], {1: 135})
        planes = census.line_planes(F, on, pts)
        plane_triples = {tuple(sorted(v)) for v in planes.values()}
        self.assertEqual(len(plane_triples), 45)
        self.assertNotEqual(plane_triples, c["concurrent_triples"])
        self.assertTrue(c["concurrent_triples"] < plane_triples)


if __name__ == "__main__":
    unittest.main()
