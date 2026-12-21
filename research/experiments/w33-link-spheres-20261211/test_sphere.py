"""Tests for round 77: exact integral homology and the sphere-link certificate.

Run: uv run --locked python -m unittest test_sphere -v
"""

import hashlib
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(EXP, "cap-complex-morse-compression-20261210"))
sys.path.insert(0, os.path.join(EXP, "cap-complex-morse-20261210"))
sys.path.insert(0, os.path.join(EXP, "w33-link-join-primes-20261211"))

import compression as C  # noqa: E402
import exact as E  # noqa: E402
import morse as M65  # noqa: E402
import sphere as S  # noqa: E402


def masks_of(by_dim):
    verts = sorted({v for cells in by_dim.values() for c in cells for v in c})
    idx = {v: i for i, v in enumerate(verts)}
    levels = []
    for d in range(max(by_dim) + 1):
        lev = set()
        for c in by_dim.get(d, ()):
            m = 0
            for v in c:
                m |= 1 << idx[v]
            lev.add(m)
        levels.append(sorted(lev))
    return levels, idx


def homology_of(facets, seed=0):
    by = S.faces_from_facets(facets)
    levels, idx = masks_of(by)
    partner = S.greedy_matching(by, random.Random(seed))

    def mask(cell):
        m = 0
        for v in cell:
            m |= 1 << idx[v]
        return m

    low = {mask(a): mask(b) for a, b in partner.items() if len(b) == len(a) + 1}
    while True:
        cyc = M65.find_cycle(low)
        if cyc is None:
            break
        del low[cyc[0]]
    diff, crit = C.boundary_matrices(levels, low)
    counts = [len(c) for c in crit]
    return [(p, b, tuple(t)) for p, b, t in E.homology(counts, diff)]


def nonzero(hom):
    return [h for h in hom if h[1] or h[2]]


class TestSmithNormalForm(unittest.TestCase):
    def test_diagonal(self):
        self.assertEqual(E.invariant_factors([[2, 0], [0, 3]]), [1, 6])

    def test_swap_needs_off_diagonal_operations(self):
        self.assertEqual(E.invariant_factors([[0, 2], [2, 0]]), [2, 2])

    def test_determinant_8(self):
        # det = -8, entries have gcd 2, so the invariants are 2 and 4
        self.assertEqual(E.invariant_factors([[2, 4], [6, 8]]), [2, 4])

    def test_zero_and_identity(self):
        self.assertEqual(E.invariant_factors([[0, 0], [0, 0]]), [])
        self.assertEqual(E.invariant_factors([[1, 0], [0, 1]]), [1, 1])

    def test_rank_is_the_factor_count(self):
        self.assertEqual(len(E.invariant_factors([[1, 2, 3], [2, 4, 6]])), 1)


class TestAcyclicMatching(unittest.TestCase):
    def test_cycle_is_detected(self):
        # the boundary of a triangle, each vertex paired with the next edge:
        # v0 -> low[e01] = v0, and the other vertex v1 of e01 is a lower end too,
        # so the V-path digraph has the cycle v0 -> v2 -> v1 -> v0
        by = S.faces_from_facets([[0, 1], [1, 2], [0, 2]])
        partner = {(0,): (0, 1), (0, 1): (0,),
                   (1,): (1, 2), (1, 2): (1,),
                   (2,): (0, 2), (0, 2): (2,)}
        self.assertTrue(S.has_cycle(S.vortex_edges(partner)))
        ok, reasons, _ = S.check_certificate(by, partner)
        self.assertFalse(ok)
        self.assertTrue(any("V-path" in r for r in reasons))

    def test_acyclic_example(self):
        by = S.faces_from_facets([[0, 1], [1, 2]])
        partner = {(0,): (0, 1), (0, 1): (0,), (2,): (1, 2), (1, 2): (2,)}
        self.assertFalse(S.has_cycle(S.vortex_edges(partner)))

    def test_wrong_critical_vector_is_rejected(self):
        # a path of two edges: pairing only the first leaves two critical edges
        by = S.faces_from_facets([[0, 1], [1, 2]])
        partner = {(0,): (0, 1), (0, 1): (0,)}
        ok, reasons, vec = S.check_certificate(by, partner)
        self.assertEqual(vec, [2, 1])
        self.assertFalse(ok)


class TestEulerObstruction(unittest.TestCase):
    def test_target_has_two_cells_not_one(self):
        by = S.faces_from_facets([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])
        self.assertEqual(S.target_vector(by), [1, 0, 1])
        # chi(S^2) = 2, so a single critical 2-cell would violate sum (-1)^d c_d
        self.assertEqual(S.euler(by), 2)
        vec = S.target_vector(by)
        self.assertEqual(sum((-1) ** d * vec[d] for d in range(len(vec))), S.euler(by))

    def test_quota_counts_are_forced(self):
        by = S.faces_from_facets([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])
        # f = (4, 6, 4), target (1, 0, 1): p1 = 3, p2 = 6 - 3 = 3, and
        # 4 - 3 = 1 critical triangle
        self.assertEqual(S.quota_vector(by), [0, 3, 3])


class TestIntegralHomology(unittest.TestCase):
    def test_circle(self):
        self.assertEqual(nonzero(homology_of([[0, 1], [1, 2], [2, 3], [3, 0]])),
                         [(0, 1, ()), (1, 1, ())])

    def test_two_sphere(self):
        hom = nonzero(homology_of([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]]))
        self.assertEqual(hom, [(0, 1, ()), (2, 1, ())])

    def test_torus(self):
        # Correction (round 78).  The fixture that stood here was 14 triangles
        # with one facet repeated and one edge in four triangles: not a closed
        # surface, and its expected homology had been read off the run rather
        # than derived, so it certified nothing.  This is the 3 x 3 grid torus:
        # 9 vertices, 27 edges, 18 triangles, every edge in exactly two.
        def v(i, j):
            return 3 * (i % 3) + (j % 3)

        facets = []
        for i in range(3):
            for j in range(3):
                facets.append([v(i, j), v(i + 1, j), v(i, j + 1)])
                facets.append([v(i + 1, j), v(i + 1, j + 1), v(i, j + 1)])
        hom = nonzero(homology_of(facets))
        self.assertEqual(hom, [(0, 1, ()), (1, 2, ()), (2, 1, ())])

    def test_projective_plane_has_two_torsion(self):
        hom = nonzero(homology_of(
            [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
             [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]]))
        self.assertEqual(hom, [(0, 1, ()), (1, 0, (2,))])

    def test_rp2_wedge_circle_is_mixed(self):
        hom = nonzero(homology_of(
            [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
             [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3],
             [0, 6], [6, 7], [7, 0]]))
        self.assertEqual(hom, [(0, 1, ()), (1, 1, (2,))])


class TestVertexLink(unittest.TestCase):
    """The one complex the round exists for: the link of a point of M(W(3,3))."""

    @classmethod
    def setUpClass(cls):
        import joinprime as J
        cls.J = J
        faces, facets, _trapped = J.w33_M()
        v = min(J.vertices(faces))
        cls.facets = [tuple(sorted(f - {v})) for f in facets if v in f]

    def test_f_vector_and_pseudomanifold(self):
        by = S.faces_from_facets(self.facets)
        self.assertEqual(S.f_vector(by), [27, 243, 936, 1728, 1512, 504])
        self.assertEqual(S.euler(by), 0)

    def test_is_a_homology_five_sphere(self):
        self.assertEqual(nonzero(homology_of(self.facets)), [(0, 1, ()), (5, 1, ())])


class TestArtifactPin(unittest.TestCase):
    """The artifact must be the output of this code, pinned by its bytes."""

    PATH = os.path.join(HERE, "output", "link-spheres.json")
    SHA256 = "b7221951ecfe8260c96bd3380ccbbb7c8b456a6951f63d271f2187cc827ad5e0"

    def test_hash(self):
        with open(self.PATH, "rb") as fh:
            raw = fh.read()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), self.SHA256)

    def test_contents_match_the_claim(self):
        with open(self.PATH, "r", encoding="utf-8") as fh:
            d = json.load(fh)
        self.assertEqual(d["links_total"], 37084)
        self.assertEqual(d["links_certified"], 37084)
        self.assertEqual(d["failures"], [])
        self.assertEqual(d["types_by_f_vector"], 9)
        self.assertTrue(d["all_controls_ok"])
        self.assertTrue(d["all_links_spheres"])
        self.assertNotIn("elapsed_s", d)
        self.assertEqual(sum(v["multiplicity"] for v in d["link_types"].values()), 37084)
        self.assertEqual(sum(v["spheres"] for v in d["link_types"].values()), 37084)

    def test_vertex_link_row(self):
        with open(self.PATH, "r", encoding="utf-8") as fh:
            d = json.load(fh)
        row = d["link_types"]["5/27"]
        self.assertEqual(row["multiplicity"], 40)
        self.assertEqual(row["faces"], 4950)
        self.assertEqual(row["critical"], [2, 29, 182, 343, 195, 7])
        self.assertEqual(row["pairs"], 2096)
        self.assertEqual(row["drops"], 333)


if __name__ == "__main__":
    unittest.main()
