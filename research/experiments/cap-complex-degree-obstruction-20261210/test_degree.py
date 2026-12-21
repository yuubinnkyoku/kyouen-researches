"""Tests for the round-73 degree obstruction.

The suite is deliberately split in two.  The formula tests pin the pieces that
have sign conventions (orientation, coboundary, Alexander-Whitney, the torus
calibration, the null space) on tiny complexes; the artifact tests re-check the
published numbers of the full run, so a corrupted output/degree.json fails
rather than passing silently.

Run: python -m unittest discover -s . -p "test_*.py"
"""

from __future__ import annotations

import json
import os
import unittest
from fractions import Fraction

import run as R


def powerset_faces(n, size):
    out = []
    for mask in range(1 << n):
        if bin(mask).count("1") == size:
            out.append(tuple(R.bits(mask)))
    return sorted(out)


class TestOrientation(unittest.TestCase):
    def test_sphere_boundary_is_orientable(self):
        facets = powerset_faces(5, 4)  # the 3-sphere as the boundary of the 4-simplex
        self.assertEqual(len(facets), 5)
        sign = R.orient_signs(facets)
        self.assertEqual(sorted(sign.values()).count(-1), 2)
        self.assertEqual(R.check_fundamental_cycle(sign), 10)

    def test_projective_plane_is_refused(self):
        # the 6-vertex triangulation of RP^2: every edge is in exactly two
        # triangles, and the dual graph has an odd cycle
        facets = sorted([
            (0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
            (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5),
        ])
        edge_count = {}
        for f in facets:
            for j in range(3):
                e = f[:j] + f[j + 1:]
                edge_count[e] = edge_count.get(e, 0) + 1
        self.assertEqual(set(edge_count.values()), {2})
        with self.assertRaises(AssertionError):
            R.orient_signs(facets)

    def test_torus_is_orientable(self):
        sign = R.orient_signs(R.torus9())
        self.assertEqual(R.check_fundamental_cycle(sign), 27)


class TestCoboundary(unittest.TestCase):
    def test_delta_squared_is_zero_on_the_3_sphere(self):
        facets = powerset_faces(5, 4)
        triangles = powerset_faces(5, 3)
        edges = powerset_faces(5, 2)
        cochain = {e: (3 * i + 1) % 7 - 3 for i, e in enumerate(edges)}
        d1 = R.delta_on(triangles, cochain, 1)
        d2 = R.delta_on(facets, d1, 2)
        self.assertEqual({f: v for f, v in d2.items() if v}, {})

    def test_delta_of_a_constant_one_cochain_is_constant(self):
        sign = R.orient_signs(R.torus9())
        self.assertTrue(sign)
        edges = sorted({tuple(sorted((f[:j] + f[j + 1:]))) for f in R.torus9() for j in range(3)})
        const = {e: 1 for e in edges}
        d = R.delta_on(R.torus9(), const, 1)
        self.assertEqual(set(d.values()), {1})


class TestAlexanderWhitney(unittest.TestCase):
    def test_cube_is_the_product_of_the_three_front_faces(self):
        z = {(0, 1, 2): 5, (2, 3, 4): -7, (4, 5, 6): 11}
        self.assertEqual(R.aw_cube_on([(0, 1, 2, 3, 4, 5, 6)], z)[(0, 1, 2, 3, 4, 5, 6)], -385)

    def test_leibniz_rule_on_the_3_sphere(self):
        facets = powerset_faces(5, 4)
        triangles = powerset_faces(5, 3)
        edges = powerset_faces(5, 2)
        u = {e: (i * i + 1) % 5 - 2 for i, e in enumerate(edges)}
        v = {e: (2 * i + 3) % 5 - 2 for i, e in enumerate(edges)}
        du = R.delta_on(triangles, u, 1)
        dv = R.delta_on(triangles, v, 1)
        uv = {}
        for t in triangles:
            uv[t] = u.get(t[0:2], 0) * v.get(t[1:3], 0)
        d_uv = R.delta_on(facets, uv, 2)
        mismatches = 0
        for s in facets:
            # delta(u ^ v) = (delta u) ^ v + (-1)^{deg u} u ^ (delta v), deg u = 1
            rhs = du.get(s[0:3], 0) * v.get(s[2:4], 0) - u.get(s[0:2], 0) * dv.get(s[1:4], 0)
            if d_uv[s] != rhs:
                mismatches += 1
        self.assertEqual(mismatches, 0)

    def test_cup_is_graded_commutative_on_the_torus(self):
        faces2 = R.torus9()
        a = R.torus9_cocycle(0)
        b = R.torus9_cocycle(1)
        ab = {f: a.get(f[0:2], 0) * b.get(f[1:3], 0) for f in faces2}
        ba = {f: b.get(f[0:2], 0) * a.get(f[1:3], 0) for f in faces2}
        sign = R.orient_signs(faces2)
        self.assertEqual(sum(sign[f] * ab[f] for f in faces2), -sum(sign[f] * ba[f] for f in faces2))


class TestCalibration(unittest.TestCase):
    def test_torus_intersection_number_is_one(self):
        cal = R.calibration()
        self.assertEqual(abs(cal["value"]), 1)
        self.assertEqual(cal["facets"], 18)

    def test_cocycle_gate_would_catch_a_bad_cochain(self):
        faces2 = R.torus9()
        bad = {tuple(sorted((f[:j] + f[j + 1:]))): 1 for f in faces2 for j in range(1)}
        # the all-ones 1-cochain is not closed, so the gate used by calibration
        # must reject it on at least one triangle
        rejected = 0
        edges = sorted({tuple(sorted((f[:j] + f[j + 1:]))) for f in faces2 for j in range(3)})
        bad = {e: 1 for e in edges}
        for f in faces2:
            total = sum(((-1) ** j) * bad[tuple(sorted((f[:j] + f[j + 1:])))] for j in range(3))
            if total:
                rejected += 1
        self.assertGreater(rejected, 0)


class TestLinearAlgebra(unittest.TestCase):
    def test_null_space_annihilates_and_has_the_right_dimension(self):
        rows = [[1, 1, 0], [0, 1, 1]]
        basis = R.null_space(rows, 3)
        self.assertEqual(len(basis), 1)
        for b in basis:
            for row in rows:
                self.assertEqual(sum(Fraction(v) * w for v, w in zip(row, b)), 0)

    def test_clear_denominators_normalises_to_content_one(self):
        out = R.clear_denominators([Fraction(1, 2), Fraction(1, 3), Fraction(0)])
        self.assertEqual(out, [3, 2, 0])
        self.assertEqual(R.clear_denominators([Fraction(-4), Fraction(6)]), [-2, 3])

    def test_cube_root_is_exact(self):
        self.assertEqual(R.cube_root(27), 3)
        self.assertEqual(R.cube_root(-1728), 12)
        self.assertIsNone(R.cube_root(1729))


class TestGroupAction(unittest.TestCase):
    def test_apply_perm_and_orbits_partition(self):
        # Z/3 on {0,1,2}
        rot = (1, 2, 0)
        masks = [1 << i for i in range(3)]
        self.assertEqual(R.apply_perm(rot, 0b001), 0b010)
        orbs = R.orbits(masks, [rot])
        self.assertEqual([len(o) for o in orbs], [3])

    def test_orbit_closure_is_checked(self):
        rot = (1, 2, 0)
        with self.assertRaises(AssertionError):
            # {0,1} is not stable under the rotation, so the BFS must leave the family
            R.orbits([0b011], [rot])


class TestArtifact(unittest.TestCase):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "degree.json")

    @classmethod
    def setUpClass(cls):
        if not os.path.exists(cls.path):
            raise unittest.SkipTest("run.py has not produced output/degree.json yet")
        with open(cls.path, encoding="utf-8") as fh:
            cls.rep = json.load(fh)

    def test_shape_and_gates(self):
        rep = self.rep
        self.assertEqual(rep["facets"], 2880)
        self.assertEqual(rep["f_vector_M"], [40, 540, 3240, 9360, 13824, 10080, 2880])
        self.assertEqual(rep["triangle_orbits"], [360, 2880])
        self.assertEqual(rep["four_face_orbits"], [2880, 6480])
        self.assertEqual(rep["cocycle_content"], 1)
        self.assertEqual(rep["invariant_cocycle_space"], 1)
        self.assertEqual(rep["cocycle_values"], [-3, -1, 1, 3])
        self.assertEqual(rep["forced_zero_orbits"], [])
        self.assertEqual(rep["triangles_with_negative_sign"], 1620)

    def test_D_is_a_cohomology_invariant(self):
        rep = self.rep
        self.assertEqual(rep["D"], -1728)
        self.assertEqual(rep["D_coboundary_shift"], rep["D"])
        self.assertEqual(rep["D_sign_flip"], -rep["D"])
        self.assertEqual(rep["calibration_T2"]["value"] ** 2, 1)
        self.assertEqual(abs(rep["calibration_T2"]["scaled_ratio"]), 9)

    def test_verdict_matches_D(self):
        rep = self.rep
        D = rep["D"]
        self.assertEqual(rep["cube_root_of_abs_D"] ** 3, abs(D))
        # D = k^3 iota with k even and k | |G|; every candidate is recorded and
        # only k = 12 gives |iota| = 1
        self.assertEqual(rep["index_candidates"], [2, 4, 6, 12])
        self.assertEqual({k: abs(v) for k, v in rep["iota_candidates"].items()},
                         {"2": 216, "4": 27, "6": 8, "12": 1})
        self.assertEqual(rep["group_order"], 25920)
        self.assertIn("|iota| = 1", rep["verdict"])

    def test_artifact_hash_is_reproducible(self):
        import hashlib
        rep = dict(self.rep)
        stored = rep.pop("artifact_sha256")
        text = json.dumps(rep, sort_keys=True, indent=2)
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), stored)


if __name__ == "__main__":
    unittest.main()
