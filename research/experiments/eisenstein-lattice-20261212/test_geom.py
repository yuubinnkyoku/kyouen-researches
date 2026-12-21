"""Unit tests for the Eisenstein-lattice experiment (plain unittest).

Run from this directory:  python test_geom.py

Covers: the two predicates (primary integer determinant vs the independent
lattice-cross-product + Q(sqrt(3)) circumcenter method) on every 4-subset for
n <= 4, the targeted controls from the spec (unit Eisenstein circle, the three
collinear directions, a known non-cocircular quadruple), the patch symmetry
group, and the game engine (Grundy / K_n / s_n) against an independent naive
reference implementation on small boards, plus the honest time/node guard.
"""

import unittest
from fractions import Fraction
from functools import lru_cache

import geom
import grundy


class TestPredicates(unittest.TestCase):
    def test_int_det(self):
        self.assertEqual(geom.int_det([[1, 0], [0, 1]]), 1)
        self.assertEqual(geom.int_det([[2, 3], [4, 5]]), -2)
        self.assertEqual(
            geom.int_det([[0, 0, 0, 1], [1, 2, 0, 1],
                          [1, 1, 1, 1], [3, 3, 1, 1]]), -2)

    def test_q3_arithmetic(self):
        r = geom.q3(0, 1)                      # sqrt(3)
        self.assertEqual(geom.q3_mul(r, r), (3, 0))
        self.assertEqual(geom.q3_mul(geom.q3(1), r), (0, 1))
        # (1 + sqrt(3))(1 - sqrt(3)) = -2
        self.assertEqual(
            geom.q3_mul(geom.q3(1, 1), geom.q3(1, -1)), (-2, 0))
        # division round-trip
        u = geom.q3(5, 2)
        v = geom.q3(1, 3)
        self.assertEqual(geom.q3_div(geom.q3_mul(u, v), v), u)
        self.assertTrue(geom.q3_is_zero(geom.q3(0, 0)))
        self.assertFalse(geom.q3_is_zero(geom.q3(0, 1)))

    def test_derivation_identities(self):
        # x^2 + y^2 = i^2 + i j + j^2,  2x = 2i + j,  y = (sqrt3/2) j
        from fractions import Fraction
        for i in range(-2, 3):
            for j in range(-2, 3):
                x, y = geom.eisenstein_xy(i, j)
                self.assertEqual(
                    geom.q3_add(geom.q3_mul(x, x), geom.q3_mul(y, y)),
                    (i * i + i * j + j * j, 0))
                self.assertEqual(geom.q3_add(x, x), (2 * i + j, 0))
                self.assertEqual(y, (Fraction(0), Fraction(j, 2)))

    def test_float_cross_check_n3(self):
        # primary predicate vs a float determinant in the original columns
        pts = geom.board_points(3)
        from itertools import combinations
        for quad in combinations(range(9), 4):
            q4 = [pts[k] for k in quad]
            int_zero = geom.primary_forbidden(q4, "eisenstein")
            rows = []
            for (i, j) in q4:
                x, y = geom.eisenstein_xy(i, j)
                xf = float(x[0]) + float(x[1]) * 3.0 ** 0.5
                yf = float(y[0]) + float(y[1]) * 3.0 ** 0.5
                rows.append([float(i * i + i * j + j * j), xf, yf, 1.0])
            self.assertEqual(abs(geom._float_det(rows)) < 1e-6, int_zero,
                             msg=str(q4))

    def test_primary_vs_independent_all_4subsets_n_le_4(self):
        """Zero discrepancies: both predicates on every 4-subset, n = 1..4."""
        from itertools import combinations
        total = 0
        for n in range(1, 5):
            pts = geom.board_points(n)
            for quad in combinations(range(n * n), 4):
                q4 = [pts[k] for k in quad]
                a = geom.primary_forbidden(q4, "eisenstein")
                b = geom.independent_forbidden(q4)
                self.assertEqual(a, b, msg="n=%d quad=%r" % (n, q4))
                total += 1
        self.assertEqual(total, sum(
            _binom(n * n, 4) for n in range(1, 5)))

    def test_unit_eisenstein_circle(self):
        """The 6 unit-norm Eisenstein points (shifted into a 3x3 patch):
        any 4 of them are cocircular (and never collinear)."""
        unit = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
        patch = [(i + 1, j + 1) for (i, j) in unit]
        from itertools import combinations
        for quad in combinations(patch, 4):
            self.assertFalse(geom.all_four_collinear(quad), msg=str(quad))
            self.assertTrue(geom.primary_forbidden(quad, "eisenstein"),
                            msg=str(quad))
            self.assertTrue(geom.independent_forbidden(quad), msg=str(quad))
            # and the primary determinant is exactly 0
            self.assertEqual(
                geom.int_det([geom.row_of(p, "eisenstein") for p in quad]), 0)

    def test_collinear_three_directions(self):
        """4 collinear points along each of the 3 lattice directions."""
        lines = [
            [(0, 0), (1, 0), (2, 0), (3, 0)],          # direction (1, 0)
            [(0, 0), (0, 1), (0, 2), (0, 3)],          # direction (0, 1)
            [(0, 3), (1, 2), (2, 1), (3, 0)],          # direction (1, -1)
        ]
        for line in lines:
            self.assertTrue(geom.all_four_collinear(line), msg=str(line))
            self.assertTrue(geom.primary_forbidden(line, "eisenstein"),
                            msg=str(line))
            self.assertTrue(geom.independent_forbidden(line), msg=str(line))
            self.assertEqual(
                geom.int_det([geom.row_of(p, "eisenstein")
                              for p in line]), 0)

    def test_known_non_cocircular_quadruple(self):
        quad = [(0, 0), (1, 0), (0, 1), (1, 1)]
        det = geom.int_det([geom.row_of(p, "eisenstein") for p in quad])
        self.assertEqual(det, -2)
        self.assertFalse(geom.primary_forbidden(quad, "eisenstein"))
        self.assertFalse(geom.independent_forbidden(quad))

    def test_circumcenter_right_triangle(self):
        # A = (0,0), B = (2,1), C = (2,-1): right angle at C, so the
        # circumcenter must be the midpoint of the hypotenuse AB, exactly.
        a, b, c = (geom.eisenstein_xy(*p)
                   for p in [(0, 0), (2, 1), (2, -1)])
        ctr = geom.circumcenter_q3(a, b, c)
        self.assertEqual(
            ctr,
            ((Fraction(5, 4), Fraction(0)), (Fraction(0), Fraction(1, 4))))

    def test_circumcenter_equidistant_various_triangles(self):
        triples = [
            [(0, 0), (1, 0), (0, 1)],        # acute (equilateral)
            [(0, 0), (2, 1), (2, -1)],       # right
            [(0, 0), (1, 0), (3, 1)],        # obtuse-ish
            [(0, 0), (3, 0), (1, 2)],        # scalene
            [(0, 0), (2, 0), (1, 1)],        # isosceles
        ]
        for tri in triples:
            pts = [geom.eisenstein_xy(*p) for p in tri]
            ctr = geom.circumcenter_q3(*pts)
            self.assertIsNotNone(ctr, msg=str(tri))
            d0 = geom.q3_dist2(pts[0], ctr)
            d1 = geom.q3_dist2(pts[1], ctr)
            d2 = geom.q3_dist2(pts[2], ctr)
            self.assertEqual(d0, d1, msg=str(tri))
            self.assertEqual(d0, d2, msg=str(tri))

    def test_collinear_triple_has_no_circumcenter(self):
        pts = [geom.eisenstein_xy(*p)
               for p in [(0, 0), (1, 0), (2, 0)]]
        self.assertIsNone(geom.circumcenter_q3(*pts))


class TestSymmetryGroup(unittest.TestCase):
    def test_order(self):
        self.assertEqual(len(geom.symmetry_group(1)), 1)
        for n in (2, 3, 4, 5, 6):
            group = geom.symmetry_group(n)
            self.assertEqual(len(group), 4, msg="n=%d" % n)
            # closure under composition
            for a in group:
                for b in group:
                    self.assertIn(geom.perm_comp(a, b), group)

    def test_generators(self):
        n = 3
        group = geom.symmetry_group(n)
        s = geom._perm_of(n, lambda i, j: (j, i))
        r = geom._perm_of(n, lambda i, j: (n - 1 - i, n - 1 - j))
        self.assertIn(s, group)
        self.assertIn(r, group)
        self.assertIn(geom.perm_comp(s, r), group)

    def test_preserves_forbidden_quads(self):
        for n in (2, 3, 4):
            group = geom.symmetry_group(n)
            fset = set(geom.forbidden_quads(n))
            for q in fset:
                for gperm in group:
                    self.assertIn(tuple(sorted(gperm[k] for k in q)), fset)

    def test_point_orbits_n3(self):
        # hand-derived: center, two corner diagonal pairs, edge midpoints
        group = geom.symmetry_group(3)
        keys = {geom.point_orbit_key(group, k) for k in range(9)}
        self.assertEqual(len(keys), 4)

    def test_mask_orbit_key_canonical(self):
        group = geom.symmetry_group(3)
        mask = 0b000010011  # points (0,0), (0,1), (1,0)
        key = geom.mask_orbit_key(group, mask)
        # the key is the lexicographically smallest image, and is fixed
        images = set()
        for gperm in group:
            img = 0
            for k in range(9):
                if mask >> k & 1:
                    img |= 1 << gperm[k]
            images.add(img)
        self.assertEqual(key, min(images))
        self.assertEqual(geom.mask_orbit_key(group, key), key)


class TestGameEngine(unittest.TestCase):
    def test_n1_exact(self):
        rep = grundy.analyze(1, group=geom.symmetry_group(1))
        self.assertEqual(rep["total_safe"], 2)
        self.assertEqual(rep["K"], 1)
        self.assertEqual(rep["s"], 1)
        self.assertEqual(rep["g_empty"], 1)
        self.assertEqual(rep["winner"], "first")
        self.assertEqual(rep["grundy_distribution"], {"0": 1, "1": 1})

    def test_n2_unrestricted_reference(self):
        # no forbidden quadruple: the game is "take the last point"
        rep = grundy.analyze(2, group=geom.symmetry_group(2))
        self.assertEqual(rep["n_forbidden"], 0)
        self.assertEqual(rep["total_safe"], 16)
        self.assertEqual(rep["K"], 4)
        self.assertEqual(rep["count_K"], 1)
        self.assertEqual(rep["s"], 4)
        self.assertEqual(rep["count_s"], 1)
        self.assertEqual(rep["g_empty"], 0)
        self.assertEqual(rep["winner"], "second")
        self.assertEqual(rep["grundy_distribution"], {"0": 8, "1": 8})
        self.assertEqual(rep["winning_first_moves"], [])

    def test_n3_against_naive_reference(self):
        g_empty, dist = _reference_grundy(3)
        rep = grundy.analyze(3, group=geom.symmetry_group(3))
        self.assertEqual(rep["g_empty"], g_empty)
        self.assertEqual({int(k): v for k, v in
                          rep["grundy_distribution"].items()}, dist)
        self.assertEqual(sum(dist.values()), rep["total_safe"])

    def test_n3_maximal_counts_bruteforce(self):
        rep = grundy.analyze(3, group=geom.symmetry_group(3))
        maximal, sizes = _bruteforce_maximal(3)
        self.assertEqual(rep["saturated_total"], len(maximal))
        self.assertEqual(rep["s"], min(sizes))
        self.assertEqual(rep["count_s"], sizes.count(min(sizes)))
        self.assertEqual(rep["K"], max(
            int(k) for k in rep["safe_by_size"]))

    def test_n4_pinned(self):
        rep = grundy.analyze(4, group=geom.symmetry_group(4))
        self.assertEqual(rep["n_forbidden"], 142)
        self.assertEqual(rep["total_safe"], 7477)
        self.assertEqual(rep["K"], 7)
        self.assertEqual(rep["count_K"], 316)
        self.assertEqual(rep["s"], 5)
        self.assertEqual(rep["g_empty"], 3)
        self.assertEqual(rep["winner"], "first")
        self.assertEqual(rep["max_grundy"], 5)

    def test_n5_pinned(self):
        rep = grundy.analyze(5, group=geom.symmetry_group(5))
        self.assertEqual(rep["n_forbidden"], 642)
        self.assertEqual(rep["total_safe"], 218524)
        self.assertEqual(rep["K"], 10)
        self.assertEqual(rep["count_K"], 14)
        self.assertEqual(rep["s"], 5)
        self.assertEqual(rep["count_s"], 4)
        self.assertEqual(rep["g_empty"], 0)
        self.assertEqual(rep["winner"], "second")
        self.assertEqual(rep["max_grundy"], 7)
        self.assertEqual(rep["winning_first_moves"], [])

    def test_budget_guard(self):
        with self.assertRaises(grundy.BudgetExceeded) as ctx:
            grundy.analyze(3, node_limit=5)
        stats = ctx.exception.stats
        self.assertLessEqual(stats["nodes"], 5 + 1024)
        self.assertLess(stats["total_safe"], 280)

    def test_bnb_matches_analyze_small(self):
        for n in (3, 4):
            rep = grundy.analyze(n)
            bnb = grundy.max_safe_bnb(n, time_limit=60.0)
            self.assertEqual(bnb["status"], "optimal", msg="n=%d" % n)
            self.assertEqual(bnb["K"], rep["K"], msg="n=%d" % n)
            m, rests, _, _ = grundy.build_structure(n)
            mask = 0
            pts = geom.board_points(n)
            idx = {p: k for k, p in enumerate(pts)}
            for p in bnb["witness"]:
                mask |= 1 << idx[tuple(p)]
            self.assertEqual(mask.bit_count(), bnb["K"])
            self.assertTrue(grundy.is_safe(mask, rests))

    def test_min_maximal_matches_analyze_small(self):
        for n in (3, 4):
            rep = grundy.analyze(n)
            res = grundy.min_maximal_search(n, time_limit=60.0)
            self.assertTrue(res["exact"], msg="n=%d" % n)
            self.assertEqual(res["s"], rep["s"], msg="n=%d" % n)
            m, rests, _, _ = grundy.build_structure(n)
            pts = geom.board_points(n)
            idx = {p: k for k, p in enumerate(pts)}
            mask = 0
            for p in res["witness"]:
                mask |= 1 << idx[tuple(p)]
            self.assertTrue(grundy.is_safe(mask, rests))
            self.assertTrue(grundy.is_saturated(mask, rests))

    def test_is_safe_and_saturated(self):
        m, rests, _, _ = grundy.build_structure(3)
        self.assertTrue(grundy.is_safe(0, rests))
        self.assertFalse(grundy.is_saturated(0, rests))
        full = (1 << m) - 1
        self.assertFalse(grundy.is_safe(full, rests))  # 3x3 board has quads


def _binom(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def _reference_grundy(n, kind="eisenstein"):
    """Independent naive implementation: memoised recursion, quad scan."""
    pts = geom.board_points(n, kind)
    m = len(pts)
    quad_masks = []
    for q in geom.forbidden_quads(n, kind):
        qm = 0
        for k in q:
            qm |= 1 << k
        quad_masks.append(qm)

    def safe(s):
        return not any((qm & s) == qm for qm in quad_masks)

    @lru_cache(maxsize=None)
    def g(mask):
        seen = set()
        for p in range(m):
            if (mask >> p) & 1:
                continue
            if safe(mask | (1 << p)):
                seen.add(g(mask | (1 << p)))
        v = 0
        while v in seen:
            v += 1
        return v

    dist = {}
    for s in range(1 << m):
        if safe(s):
            gv = g(s)
            dist[gv] = dist.get(gv, 0) + 1
    return g(0), dist


def _bruteforce_maximal(n, kind="eisenstein"):
    """Maximal safe sets by scanning all subsets (n = 3 only)."""
    m = geom.n_points(n)
    quad_masks = []
    for q in geom.forbidden_quads(n, kind):
        qm = 0
        for k in q:
            qm |= 1 << k
        quad_masks.append(qm)

    def safe(s):
        return not any((qm & s) == qm for qm in quad_masks)

    maximal = []
    sizes = []
    for s in range(1 << m):
        if not safe(s):
            continue
        if any(safe(s | (1 << p)) for p in range(m)
               if not ((s >> p) & 1)):
            continue
        maximal.append(s)
        sizes.append(s.bit_count())
    return maximal, sizes


if __name__ == "__main__":
    unittest.main(verbosity=2)
