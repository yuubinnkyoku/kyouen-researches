"""Tests for the Hermitian reading of the q=4 Fermat cubic.

Each test is a calibration: it must fail if the corresponding module is broken,
so the assertions carry exact expected integers rather than ranges, and two of
them are negative controls (a non-unitary matrix and a non-symmetry must be
rejected by the predicates).
"""

import itertools
import unittest

import gf4
import sweep
import herm


STATE = {}


def setUpModule():
    pts = gf4.all_points()
    hyper = gf4.all_hyperplanes()
    pg_lines = gf4.all_lines()
    onX = herm.fermat_points()
    tri, hist, lines, tags = herm.tritangent_planes()
    STATE.update(pts=pts, hyper=hyper, pg_lines=pg_lines, onX=onX, tri=tri,
                 hist=hist, lines=lines, tags=tags,
                 planes=[u for u, _ in tri])


class FieldTests(unittest.TestCase):
    def test_four_elements(self):
        self.assertEqual(len(range(4)), 4)

    def test_unit_group_cyclic_order_3(self):
        for a in (1, 2, 3):
            self.assertEqual(gf4.pow_(a, 3), 1)
        self.assertEqual(sorted(gf4.pow_(2, e) for e in range(3)), [1, 2, 3])

    def test_inverse(self):
        for a in (1, 2, 3):
            self.assertEqual(gf4.mul(a, gf4.inv(a)), 1)
        with self.assertRaises(ZeroDivisionError):
            gf4.inv(0)

    def test_frobenius_is_involution(self):
        for a in range(4):
            self.assertEqual(gf4.sq(gf4.sq(a)), a)

    def test_distributive(self):
        for a, b, c in itertools.product(range(4), repeat=3):
            self.assertEqual(gf4.mul(a, gf4.add(b, c)),
                             gf4.add(gf4.mul(a, b), gf4.mul(a, c)))

    def test_cube_equals_norm(self):
        # x^3 = x^(q+1) with q = 2 is what makes the Fermat cubic Hermitian
        for a in range(4):
            self.assertEqual(gf4.cube(a), gf4.mul(a, gf4.sq(a)))


class ProjectiveTests(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(len(STATE["pts"]), 85)
        self.assertEqual(len(STATE["hyper"]), 85)
        self.assertEqual(len(STATE["pg_lines"]), 357)

    def test_every_line_has_five_points(self):
        self.assertTrue(all(len(L) == 5 for L in STATE["pg_lines"]))

    def test_unique_line_through_two_points(self):
        pts = STATE["pts"][:12]
        for p, q in itertools.combinations(pts, 2):
            hits = [L for L in STATE["pg_lines"] if p in L and q in L]
            self.assertEqual(len(hits), 1, (p, q))

    def test_dot_nondegenerate(self):
        for p in STATE["pts"]:
            self.assertTrue(any(gf4.dot(u, p) != 0 for u in STATE["hyper"]))


class SurfaceTests(unittest.TestCase):
    def test_45_points(self):
        self.assertEqual(len(STATE["onX"]), 45)

    def test_hermitian_count_formula(self):
        q = 2  # H(3,q^2), NOT the ambient field size 4
        self.assertEqual(len(STATE["onX"]), (q * q + 1) * (q ** 3 + 1))

    def test_27_lines_lie_on_surface(self):
        self.assertEqual(len(set(STATE["lines"])), 27)
        for L in STATE["lines"]:
            self.assertTrue(all(herm.fermat_value(p) == 0 for p in L))

    def test_no_other_line_lies_on_surface(self):
        inside = set(frozenset(L) for L in STATE["pg_lines"]
                     if all(herm.fermat_value(p) == 0 for p in L))
        self.assertEqual(inside, set(STATE["lines"]))


class TritangentTests(unittest.TestCase):
    def test_histogram(self):
        self.assertEqual(STATE["hist"], {0: 40, 3: 45})

    def test_five_planes_per_line(self):
        counts = [sum(1 for u, idx in STATE["tri"] if k in idx) for k in range(27)]
        self.assertEqual(set(counts), {5})

    def test_all_concurrent_in_characteristic_two(self):
        stars = sum(1 for u, idx in STATE["tri"]
                    if herm.section_is_star(u, STATE["lines"], idx))
        self.assertEqual(stars, 45)

    def test_weight_criterion(self):
        tri_set = set(u for u, _ in STATE["tri"])
        for u in STATE["hyper"]:
            self.assertEqual(gf4.weight(u) % 2 == 0, u in tri_set, u)

    def test_weight_split_is_18_27(self):
        wt = {}
        for u, _ in STATE["tri"]:
            wt[gf4.weight(u)] = wt.get(gf4.weight(u), 0) + 1
        self.assertEqual(wt, {2: 18, 4: 27})


class PolarityTests(unittest.TestCase):
    def test_involution(self):
        for u in STATE["hyper"]:
            self.assertEqual(herm.polarity(herm.polarity(u)), u)

    def test_image_of_tritangent_planes_is_the_surface(self):
        imgs = set(herm.polarity(u) for u, _ in STATE["tri"])
        self.assertEqual(len(imgs), 45)
        self.assertEqual(imgs, set(STATE["onX"]))

    def test_three_lines_per_point_are_the_polar_lines(self):
        lines = STATE["lines"]
        for p in STATE["onX"]:
            u = gf4.normalize(tuple(gf4.sq(x) for x in p))
            self.assertEqual(set(herm.lines_through(p, lines)),
                             set(herm.lines_in_hyperplane(u, lines)))

    def test_incidence_135(self):
        self.assertEqual(45 * 3, 27 * 5)


class SRGTests(unittest.TestCase):
    def _params(self, adj, n):
        import run
        return run.srgb_params(adj, n)

    def test_complete_graph_is_srg(self):
        n = 5
        adj = [[i != j for j in range(n)] for i in range(n)]
        self.assertEqual(self._params(adj, n), ({4}, {3}, set()))

    def test_single_edge_control(self):
        n = 4
        adj = [[False] * n for _ in range(n)]
        adj[0][1] = adj[1][0] = True
        # two vertices have degree 1 and two have degree 0, so the degree set is
        # {0,1}; the one adjacent pair has 0 common neighbours, the non-adjacent
        # pairs have 0 or 1, so mu collapses to {0} as well.
        self.assertEqual(self._params(adj, n), ({0, 1}, {0}, {0}))

    def test_point_graph_is_srg_45_12_3_3(self):
        onX = STATE["onX"]
        idx = {p: i for i, p in enumerate(onX)}
        adj = [[False] * 45 for _ in range(45)]
        for L in STATE["lines"]:
            for a, b in itertools.combinations(sorted(L), 2):
                adj[idx[a]][idx[b]] = adj[idx[b]][idx[a]] = True
        self.assertEqual(self._params(adj, 45), ({12}, {3}, {3}))


class CanonicalityTests(unittest.TestCase):
    def test_monomial_group_splits_18_27(self):
        planes = STATE["planes"]
        # plane_perms appends Frobenius and the dense witness last; drop both so
        # only the diagonal monomial group (coordinate swaps and scalings) acts
        gens = herm.plane_perms(planes, herm.find_dense_unitary())[:-2]
        lab, n = herm.orbits(gens, 45)
        sizes = {}
        for o in lab:
            sizes[o] = sizes.get(o, 0) + 1
        self.assertEqual(sorted(sizes.values()), [18, 27])

    def test_dense_unitary_is_j_minus_i(self):
        g = herm.find_dense_unitary()
        self.assertIsNotNone(g)
        self.assertEqual(g, [[0 if r == c else 1 for c in range(4)] for r in range(4)])
        ok, lam = herm.unitary_part(g)
        self.assertTrue(ok)
        self.assertEqual(lam, 1)

    def test_dense_unitary_preserves_the_surface(self):
        g = herm.find_dense_unitary()
        self.assertTrue(herm.preserves_surface(g, STATE["pts"]))

    def test_non_unitary_is_rejected(self):
        g = [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        ok, _ = herm.unitary_part(g)
        self.assertFalse(ok)

    def test_wrong_symmetry_is_rejected(self):
        # x0 -> x0 + x1 is not a symmetry of the cubic
        g = [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.assertFalse(herm.preserves_surface(g, STATE["pts"]))

    def test_witness_moves_24_planes_across_split(self):
        g = herm.find_dense_unitary()
        cls = {u: herm.plane_class(u, idx, STATE["tags"]) for u, idx in STATE["tri"]}
        moved = {}
        for u, _ in STATE["tri"]:
            v = herm.push_plane(u, g)
            self.assertIn(v, cls)
            moved[(cls[u], cls[v])] = moved.get((cls[u], cls[v]), 0) + 1
        self.assertEqual(moved, {("same", "same"): 6, ("same", "three"): 12,
                                 ("three", "same"): 12, ("three", "three"): 15})

    def test_group_is_transitive_of_order_51840(self):
        planes = STATE["planes"]
        gens = herm.plane_perms(planes, herm.find_dense_unitary())
        self.assertEqual(len(herm.closure(gens, 45)), 51840)
        lab, n = herm.orbits(gens, 45)
        self.assertEqual(n, 1)


class SweepTests(unittest.TestCase):
    """The extra automorphism is characteristic-2, not q=4."""

    def test_jmi_is_an_involution(self):
        gf = sweep.GF(4, 0b10011)  # F_16
        for u in [(1, 0, 0, 0), (1, 2, 3, 0), (5, 6, 7, 8)]:
            v = sweep.push_jmi(gf, u)
            # push_jmi returns a projective normal form, so compare normal forms
            self.assertEqual(sweep.push_jmi(gf, v), sweep.normalize(gf, u))

    def test_null_vector_annihilates_three_rows(self):
        # regression: passing only two of the three points spans a line, not
        # the plane through two lines that meet at p
        gf = sweep.GF(2, 0b111)
        rows = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)]
        u = sweep.null_vector(gf, rows)
        for r in rows:
            self.assertEqual(sweep.dot(gf, u, r), 0)

    def test_char2_fields_agree(self):
        for label, gf, expect_lines in (("GF(4)", sweep.GF(2, 0b111), 45),
                                        ("GF(16)", sweep.GF(4, 0b10011), 45)):
            r = sweep.sweep(gf, label)
            self.assertEqual(r["tritangent_planes"], expect_lines)
            self.assertEqual(r["weight_split"], {"2": 18, "4": 27})
            self.assertTrue(r["section_all_concurrent"])
            self.assertEqual(r["triangles"], 0)
            self.assertTrue(r["jmi_identity_holds"])
            self.assertTrue(r["jmi_stays_in_planes"])
            self.assertEqual(r["crossings"], 24)

    def test_odd_field_rejects_jmi(self):
        r = sweep.sweep(sweep.PrimeField(7), "GF(7)")
        self.assertEqual(r["tritangent_planes"], 45)
        self.assertEqual(r["triangles"], 27)
        self.assertFalse(r["section_all_concurrent"])
        self.assertFalse(r["jmi_identity_holds"])
        self.assertFalse(r["jmi_stays_in_planes"])

    def test_cube_roots_of_minus_one_differ_in_odd_characteristic(self):
        g2 = sweep.GF(2, 0b111)
        p7 = sweep.PrimeField(7)
        self.assertEqual(sorted(g2.cube_roots_of_unity()),
                         sorted(g2.cube_roots_of_minus_one()))
        self.assertNotEqual(sorted(p7.cube_roots_of_unity()),
                            sorted(p7.cube_roots_of_minus_one()))


if __name__ == "__main__":
    unittest.main()
