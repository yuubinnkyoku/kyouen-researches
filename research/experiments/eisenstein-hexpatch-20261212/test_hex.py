"""Tests for hexagonal Eisenstein patches."""

import itertools
import unittest

import engine
import geom_hex


def norm2(p):
    i, j = p
    return i * i + i * j + j * j


def bilinear(a, b):
    # B((i,j),(k,l)) for Gram [[1, 1/2],[1/2, 1]] scaled by 2 to stay integral:
    # 2*B = 2ik + il + jk + 2jl... use (B(a,b)+B(b,a)) form via polarization:
    return norm2((a[0] + b[0], a[1] + b[1])) - norm2(a) - norm2(b)


class TestPointsAndGroup(unittest.TestCase):
    def test_counts(self):
        self.assertEqual([len(geom_hex.hex_points(R)) for R in range(4)], [1, 7, 19, 37])
        for R in range(4):
            self.assertIn((0, 0), geom_hex.hex_points(R))

    def test_group_order_and_isometry(self):
        for R in (1, 2, 3):
            pts = geom_hex.hex_points(R)
            perms = geom_hex.symmetric_closure(
                [geom_hex.perm_of(pts, geom_hex.rot60), geom_hex.perm_of(pts, geom_hex.swap)],
                len(pts),
            )
            self.assertEqual(len(perms), 12)
        e1, e2 = (1, 0), (0, 1)
        for fn in (geom_hex.rot60, geom_hex.swap):
            self.assertEqual(norm2(fn(e1)), norm2(e1))
            self.assertEqual(norm2(fn(e2)), norm2(e2))
            self.assertEqual(bilinear(fn(e1), fn(e2)), bilinear(e1, e2))
            s = (e1[0] + e2[0], e1[1] + e2[1])
            self.assertEqual(norm2(fn(s)), norm2(s))

    def test_group_preserves_patch_and_quads(self):
        for R in (1, 2):
            pts = geom_hex.hex_points(R)
            pset = set(pts)
            for fn in (geom_hex.rot60, geom_hex.swap):
                self.assertEqual({fn(p) for p in pts}, pset)
            quads = set(geom_hex.forbidden_quads(pts, geom_hex.primary_forbidden))
            idx = {p: k for k, p in enumerate(pts)}
            for fn in (geom_hex.rot60, geom_hex.swap):
                for q in quads:
                    img = tuple(sorted(idx[fn(pts[p])] for p in q))
                    self.assertIn(img, quads)


class TestPredicatesAgree(unittest.TestCase):
    def test_primary_vs_independent_R_le_2(self):
        for R in (1, 2):
            pts = geom_hex.hex_points(R)
            qp = geom_hex.forbidden_quads(pts, geom_hex.primary_forbidden)
            qi = geom_hex.forbidden_quads(pts, geom_hex.independent_forbidden)
            self.assertEqual(qp, qi)

    def test_R1_forbidden_exactly_ring_quads(self):
        pts = geom_hex.hex_points(1)
        ring = [p for p in pts if p != (0, 0)]
        self.assertEqual(len(ring), 6)
        quads = geom_hex.forbidden_quads(pts, geom_hex.primary_forbidden)
        self.assertEqual(len(quads), 15)  # C(6,4): all ring 4-subsets cocircular
        idx = {p: k for k, p in enumerate(pts)}
        for q in quads:
            self.assertNotIn(idx[(0, 0)], q)


class TestEngineSmallCases(unittest.TestCase):
    def test_R0_trivial(self):
        pts = geom_hex.hex_points(0)
        blockers = engine.build_blockers([], 1)
        safe, exhausted = engine.enumerate_safe(1, blockers)
        self.assertTrue(exhausted)
        g = engine.grundy_all(safe, 1)
        self.assertEqual(g[0], 1)
        self.assertEqual(g[1], 0)

    def test_R1_winner_and_capacity(self):
        pts = geom_hex.hex_points(1)
        quads = geom_hex.forbidden_quads(pts, geom_hex.primary_forbidden)
        blockers = engine.build_blockers(quads, len(pts))
        safe, exhausted = engine.enumerate_safe(len(pts), blockers)
        self.assertTrue(exhausted)
        g = engine.grundy_all(safe, len(pts))
        K = max(bin(x).count("1") for x in safe)
        # center + 3 ring points can be safe? center with any 3 ring is safe
        # (checked above: no forbidden quad contains center), so K >= 4.
        # Any 4 ring points forbidden, center+3 ring = 4 safe; can we add a
        # 4th ring point? that creates ring quad -> no. So K = 4 exactly.
        self.assertEqual(K, 4)
        self.assertEqual(g[0], 0)  # second player win claim to be checked by run_all print


if __name__ == "__main__":
    unittest.main(verbosity=2)
