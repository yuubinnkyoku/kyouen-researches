"""Round 76 tests: the join-factorization engine and the pinned census.

The engine tests use small fixtures whose join structure is known by hand, so a
positive result is a proof and a negative one is a counterexample.  The census
tests read output/joinprime.json, which run.py regenerates.
"""

import hashlib
import io
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import joinprime as J  # noqa: E402


def complex_of(facets):
    return J.faces_of({frozenset(f) for f in facets})


def simplex_boundary(n):
    """Boundary of the (n-1)-simplex: n vertices, n facets of size n-1.

    The inner tuple must be built eagerly: a generator closes over the loop
    variable k and every one of them then yields the last facet.  That is the
    first thing this round's fixtures got wrong.
    """
    return [tuple(i for i in range(n) if i != k) for k in range(n)]


def cross_polytope(k):
    """The boundary of the k-cross-polytope: (S^0)^*k, 2k vertices, 2^k facets."""
    import itertools
    out = []
    for bits in itertools.product([0, 1], repeat=k):
        out.append([2 * i + b for i, b in enumerate(bits)])
    return out


def cycle(n):
    return [[i, (i + 1) % n] for i in range(n)]


def torus_3x3():
    """The 3x3 grid torus: 9 vertices, 18 triangles, chi = 0."""
    def v(x, y):
        return (x % 3) * 3 + (y % 3)
    out = []
    for x in range(3):
        for y in range(3):
            out.append([v(x, y), v(x + 1, y), v(x + 1, y + 1)])
            out.append([v(x, y), v(x + 1, y + 1), v(x, y + 1)])
    return out


def rp2_6():
    """The 6-vertex triangulation of the real projective plane (10 triangles)."""
    return [[0, 1, 2], [0, 1, 3], [0, 2, 4], [0, 3, 5], [0, 4, 5],
            [1, 2, 5], [1, 3, 4], [1, 4, 5], [2, 3, 4], [2, 3, 5]]


class TestFacets(unittest.TestCase):
    def test_facets_are_inclusion_maximal(self):
        # tuple comparison would be lexicographic and return every face
        faces = complex_of([[0, 1, 2], [0, 1]])
        self.assertEqual(J.facets_of(faces), {frozenset({0, 1, 2})})

    def test_f_vector_counts_faces_by_dimension(self):
        self.assertEqual(J.f_vector(complex_of([[0, 1, 2]])), (3, 3, 1))


class TestMinimalNonFaces(unittest.TestCase):
    def test_cross_polytope_has_exactly_the_antipodal_pairs(self):
        faces = complex_of(cross_polytope(4))
        mnf = J.minimal_nonfaces(J.facets_of(faces), faces)
        # cross_polytope pairs the vertices as {2i, 2i+1}
        self.assertEqual(mnf, {frozenset({2 * i, 2 * i + 1}) for i in range(4)})

    def test_every_non_face_contains_a_minimal_one(self):
        faces = complex_of([[0, 1, 2], [0, 1, 3], [0, 2, 4]])
        mnf = J.minimal_nonfaces(J.facets_of(faces), faces)
        import itertools
        for k in range(1, 6):
            for s in itertools.combinations(range(5), k):
                s = frozenset(s)
                if s in faces:
                    continue
                self.assertTrue(any(m <= s for m in mnf), sorted(s))

    def test_simplex_boundary_is_join_prime(self):
        faces = complex_of(simplex_boundary(4))
        self.assertEqual(len(J.join_factors(faces)[0]), 1)

    def test_16_cell_is_four_s0_factors(self):
        faces = complex_of(cross_polytope(4))
        factors, mnf, exact = J.join_check(faces)
        self.assertTrue(exact)
        self.assertEqual(sorted(len(c) for c in factors), [2, 2, 2, 2])

    def test_octahedron_is_three_factors(self):
        self.assertEqual(sorted(len(c) for c in J.join_factors(complex_of(cross_polytope(3)))[0]),
                         [2, 2, 2])

    def test_c4_is_two_factors_and_c5_is_prime(self):
        self.assertEqual(sorted(len(c) for c in J.join_factors(complex_of(cycle(4)))[0]), [2, 2])
        self.assertEqual(len(J.join_factors(complex_of(cycle(5)))[0]), 1)

    def test_join_check_rejects_a_false_split(self):
        # a 6-cycle is not a join of two 3-cycles, and the reconstruction says so
        faces = complex_of(cycle(6))
        factors, _, exact = J.join_check(faces)
        self.assertTrue(exact)
        self.assertEqual(len(factors), 1)


class TestPseudomanifold(unittest.TestCase):
    def test_torus_is_a_closed_pseudomanifold(self):
        ok, dim, _ = J.is_pseudomanifold(complex_of(torus_3x3()))
        self.assertTrue(ok)
        self.assertEqual(dim, 2)

    def test_single_triangle_is_not(self):
        self.assertFalse(J.is_pseudomanifold(complex_of([[0, 1, 2]]))[0])

    def test_two_spheres_sharing_one_vertex_are_not_a_pseudomanifold(self):
        # pure of dimension 2, but every edge lies in exactly one triangle
        faces = complex_of([[0, 1, 2], [0, 3, 4]])
        self.assertFalse(J.is_pseudomanifold(faces)[0])


class TestOrientability(unittest.TestCase):
    def test_sphere_is_orientable(self):
        self.assertTrue(J.is_orientable(complex_of(simplex_boundary(4)), 2))

    def test_torus_is_orientable(self):
        self.assertTrue(J.is_orientable(complex_of(torus_3x3()), 2))

    def test_projective_plane_is_not(self):
        faces = complex_of(rp2_6())
        self.assertTrue(J.is_pseudomanifold(faces)[0])
        self.assertFalse(J.is_orientable(faces, 2))


class TestSphereCertificate(unittest.TestCase):
    def test_controls(self):
        cases = [
            ("S0", complex_of([[0], [1]]), "S0"),
            ("C4", complex_of(cycle(4)), "cycle"),
            ("C5", complex_of(cycle(5)), "cycle"),
            ("tetrahedron", complex_of(simplex_boundary(4)), "surface"),
            ("octahedron", complex_of(cross_polytope(3)), "surface"),
            ("16-cell", complex_of(cross_polytope(4)), "poincare_dim3"),
        ]
        for name, faces, kind in cases:
            got = J.certify_sphere(faces, {})
            self.assertTrue(got["sphere"], (name, got))
            self.assertEqual(got["kind"], kind, (name, got))

    def test_negative_controls(self):
        for name, faces in (("torus", complex_of(torus_3x3())),
                            ("rp2", complex_of(rp2_6())),
                            ("triangle", complex_of([[0, 1, 2]]))):
            got = J.certify_sphere(faces, {})
            self.assertFalse(got["sphere"], (name, got))

    def test_a_circle_and_a_sphere_are_not_a_sphere(self):
        faces = complex_of(cycle(3) + [[10, 11, 12], [11, 12, 13], [10, 12, 13], [10, 11, 13]])
        self.assertFalse(J.certify_sphere(faces, {})["sphere"])


class TestCensus(unittest.TestCase):
    """The pinned numbers of the round, read from the artifact."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "joinprime.json")
        cls.raw = io.open(path, encoding="utf-8", newline="").read()
        cls.art = json.loads(cls.raw)

    def test_artifact_digest_and_M(self):
        self.assertEqual(hashlib.sha256(self.raw.encode()).hexdigest(),
                         "008d2199a11ddbdee66cfcbf0a750d6a13afe02c0b049d8438be75e1dbd990bf")
        self.assertEqual(self.art["M"]["faces"], 39964)
        self.assertEqual(self.art["M"]["facets"], 2880)
        self.assertEqual(self.art["M"]["trapped"], 90)

    def test_nine_link_types_and_their_multiplicities(self):
        types = self.art["types"]
        self.assertEqual(len(types), 9)
        self.assertEqual(self.art["link_total"], 37084)
        want = {"1/27": 40, "2/18": 540, "3/12": 2880, "3/8": 360,
                "4/8": 6480, "4/6": 2880, "5/4": 8640, "5/5": 5184, "6/2": 10080}
        self.assertEqual({k: v["multiplicity"] for k, v in types.items()}, want)

    def test_three_nontrivial_joins_five_primes_and_s0(self):
        types = self.art["types"]
        # round 71 found four suspensions; here 3/8, 4/6, 5/4 are nontrivial
        # joins of S^0's and 6/2 is S^0 itself, a single join factor.
        rank1 = sorted(k for k, v in types.items() if v["join_rank"] == 1)
        self.assertEqual(rank1, ["1/27", "2/18", "3/12", "4/8", "5/5", "6/2"])
        primes_with_vertices = [k for k in rank1 if types[k]["vertices"] > 2]
        self.assertEqual(primes_with_vertices, ["1/27", "2/18", "3/12", "4/8", "5/5"])
        for k, v in types.items():
            self.assertTrue(v["join_exact"], k)
        self.assertEqual(sorted(types["3/8"]["join_factor_sizes"]), [2, 2, 2, 2])
        self.assertEqual(sorted(types["4/6"]["join_factor_sizes"]), [2, 2, 2])
        self.assertEqual(sorted(types["5/4"]["join_factor_sizes"]), [2, 2])
        self.assertEqual(types["6/2"]["join_rank"], 1)

    def test_link_chain(self):
        chain = self.art["chain"]
        self.assertEqual([c["vertices"] for c in chain["1/27"]], [18])
        self.assertEqual(sorted(c["vertices"] for c in chain["2/18"]), [8, 12])
        self.assertEqual(sorted(c["vertices"] for c in chain["3/12"]), [6, 8])
        self.assertEqual(sorted(c["vertices"] for c in chain["4/8"]), [4, 5])
        self.assertEqual([c["vertices"] for c in chain["5/5"]], [2])
        self.assertEqual([c["vertices"] for c in chain["5/4"]], [2])

    def test_sphere_certificates(self):
        types = self.art["types"]
        for key in ("1/27", "2/18", "3/12", "3/8", "4/6", "4/8", "5/5", "6/2"):
            self.assertTrue(types[key]["certificate"]["sphere"], key)
        self.assertEqual(types["1/27"]["certificate"]["kind"], "smale_dim5")
        self.assertTrue(types["1/27"]["certificate"].get("torsion_open"))
        self.assertEqual(types["2/18"]["certificate"]["kind"], "freedman_dim4")
        self.assertEqual(types["3/12"]["certificate"]["kind"], "poincare_dim3")

    def test_every_link_is_certified(self):
        census = self.art["link_census"]
        self.assertEqual(census["links"], 37084)
        self.assertEqual(census["failures"], [])
        self.assertEqual(census["by_kind"], {
            "0:S0": 10080, "1:cycle": 13824, "2:surface": 9360,
            "3:poincare_dim3": 3240, "4:freedman_dim4": 540, "5:smale_dim5": 40})

    def test_cap_complex_is_join_prime(self):
        for name in ("M", "Delta"):
            self.assertEqual(self.art["boards"][name]["join_factor_sizes"], [40])
            self.assertTrue(self.art["boards"][name]["join_exact"])


if __name__ == "__main__":
    unittest.main()
