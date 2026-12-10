"""Tests for the link census of round 68.

The calibration is two-sided and lives on hand complexes whose answer is known
without any of this code: a cycle is a 1-manifold, a path is not; the boundary of
a triangle is a 1-manifold, a single triangle is not; the boundary of a
tetrahedron is a 2-manifold, a disc is not.  Only then is the census applied to
the cap complexes, where the answer was not known in advance.
"""

import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import links as L  # noqa: E402

C = L.C

_CACHE = {}


def _octahedron_facets():
    """Boundary of the octahedron: three pairs, one vertex chosen from each."""
    return [(1 << a) | (1 << (2 + b)) | (1 << (4 + c))
            for a in range(2) for b in range(2) for c in range(2)]


def _simplex_boundary(n):
    """Facets of the boundary of the (n-1)-simplex on vertices 0..n-1."""
    return [((1 << n) - 1) ^ (1 << drop) for drop in range(n)]


def _join(facets_a, facets_b, shift):
    """Facets of the join, with b's vertices shifted by ``shift``."""
    return [a | (b << shift) for a in facets_a for b in facets_b]


def census(name):
    """Census of a board, cached: the M pass alone takes about ten seconds."""
    if name not in _CACHE:
        levels, m_levels, d_facets, m_facets = L.board(name)
        _CACHE[name] = {
            "levels": levels,
            "m_levels": m_levels,
            "delta_facets": d_facets,
            "m_facets": m_facets,
            "m_census": L.link_census(m_facets, name + "/M"),
            "delta_census": L.link_census(d_facets, name + "/delta"),
        }
    return _CACHE[name]


class TestSubsetsAndLinks(unittest.TestCase):
    def test_subsets_are_all_and_unique(self):
        self.assertEqual(sorted(L.subsets(0b1011)), [0, 1, 2, 3, 8, 9, 10, 11])

    def test_link_of_a_single_facet_is_empty(self):
        alone = L.link_facets([0b111])
        self.assertEqual(alone[0b111], {0})
        self.assertEqual(L.link_levels(alone[0b111]), [])

    def test_link_of_a_triangle_recovers_the_opposite_edge(self):
        # the link of vertex 0 in the 2-simplex 012 is the edge 12
        table = L.link_facets([0b111])
        self.assertEqual(table[0b001], {0b110})

    def test_closure_is_downward_closed(self):
        cl = L.closure([0b0011])
        self.assertEqual(cl, {0b0001, 0b0010, 0b0011})


class TestSpherePredicate(unittest.TestCase):
    def test_empty_complex_is_s_minus_one(self):
        self.assertTrue(L.is_sphere([], -1))
        self.assertFalse(L.is_sphere([1], -1))

    def test_two_points_is_s_zero(self):
        self.assertTrue(L.is_sphere([2], 0))
        self.assertFalse(L.is_sphere([1], 0))     # one point is not S^0
        self.assertFalse(L.is_sphere([3], 0))     # three points are not S^0

    def test_circle_and_path(self):
        self.assertTrue(L.is_sphere([1, 1], 1))   # a cycle
        self.assertFalse(L.is_sphere([1, 0], 1))  # a path: contractible
        self.assertFalse(L.is_sphere([1, 2], 1))  # a wedge of two circles

    def test_sphere_and_ball(self):
        self.assertTrue(L.is_sphere([1, 0, 1], 2))   # S^2
        self.assertFalse(L.is_sphere([1, 0, 0], 2))  # a disc
        self.assertTrue(L.is_sphere([1, 0, 0, 0, 1], 4))   # S^4
        self.assertFalse(L.is_sphere([1, 0, 9, 0, 0, 1], 5))  # S^5 v 9 S^2


class TestCensusOnHandComplexes(unittest.TestCase):
    def test_cycle_is_a_one_manifold(self):
        # triangle boundary: facets are the three edges
        by_size, failures = L.link_census([0b011, 0b101, 0b110])
        self.assertEqual(failures, [])
        self.assertEqual(by_size[1]["betti"], {(2,): 3})
        self.assertEqual(by_size[2]["betti"], {(): 3})

    def test_path_is_not_a_manifold(self):
        by_size, failures = L.link_census([0b011, 0b110])
        # the two end vertices have a one-point link
        self.assertEqual(len(failures), 2)
        self.assertEqual({f["size"] for f in failures}, {1})

    def test_single_triangle_is_not_a_manifold(self):
        _, failures = L.link_census([0b111])
        self.assertEqual(len(failures), 6)   # 3 vertices + 3 edges

    def test_tetrahedron_boundary_is_a_two_manifold(self):
        facets = [0b1110, 0b1101, 0b1011, 0b0111]
        _, failures = L.link_census(facets)
        self.assertEqual(failures, [])

    def test_join_of_two_spheres_is_a_six_manifold(self):
        """A 6-dimensional control, which the first version of this suite lacked.

        ``S^2 * S^3`` is a simplicial ``S^6``: 40 facets, 11 vertices, and the
        link of a vertex is ``S^1 * S^3 = S^5``, so the positive control has the
        non-trivial link structure the cap complex has, not just simplices.
        Dropping one facet gives a genuine negative control in the same
        dimension, and it fails at every face size.
        """
        facets = _join(_octahedron_facets(), _simplex_boundary(5), 6)
        self.assertEqual(len(facets), 40)
        self.assertEqual(max(bin(f).count("1") for f in facets), 7)
        _, failures = L.link_census(facets)
        self.assertEqual(failures, [])
        levels = []
        for k in range(7):
            levels.append(sorted({s for f in facets for s in L.subsets(f)
                                  if s and s.bit_count() == k + 1}))
        self.assertEqual(C.Complex(levels, "S2*S3").betti(),
                         [1, 0, 0, 0, 0, 0, 1])
        _, broken = L.link_census(facets[:-1])
        self.assertEqual({f["size"] for f in broken}, {1, 2, 3, 4, 5, 6})
        # the 126 nonempty proper sub-faces of the deleted facet, one failure each
        self.assertEqual(len(broken), 126)

    def test_lower_dimensional_facet_breaks_purity(self):
        # a triangle plus a free edge sharing vertex 0: both are facets, and the
        # edge has dimension 1 in a complex of dimension 2
        _, failures = L.link_census([0b111, 0b1001])
        self.assertEqual({f["face"] for f in failures},
                         {0b001, 0b010, 0b100, 0b1000, 0b011, 0b101, 0b110, 0b1001})


class TestBoardBetti(unittest.TestCase):
    """The gate: this round's F_2 computation against round 66's artifact."""

    def test_betti_matches_round_66(self):
        path = os.path.join(L.EXP,
                            "cap-complex-morse-compression-20261210",
                            "output", "morse-complex.json")
        with open(path, encoding="utf-8") as fh:
            stored = json.load(fh)["boards"]
        for name in L.BOARD_ORDER:
            data = census(name)
            for tag, levels in (("delta", data["levels"]), ("M", data["m_levels"])):
                betti = C.Complex(levels, name).betti()
                self.assertEqual(betti, stored[name][tag]["betti_mod"]["2"],
                                 (name, tag))


class TestMaximumCapComplex(unittest.TestCase):
    def test_link_euler_characteristics_match_the_spheres(self):
        """Consistency of the two recorded numbers of each link: chi(S^d) = 1 + (-1)^d.

        Both the f-vector and the Betti vector come from the same assembled
        link, and chi(f) = sum (-1)^i beta_i is an identity of any rank
        computation, so this catches a recording mismatch -- not a mis-assembled
        link, and not an f-vector change that preserves the alternating sum (a
        reversal does).  The pinned table in LINK_F_VECTORS below is what closes
        that gap.
        """
        by_size, _ = census("W(3,3)")["m_census"]
        for size, slot in by_size.items():
            want = 1 + (-1) ** (6 - size)
            for fv, count in slot["f_vector"].items():
                chi = sum((-1) ** i * n for i, n in enumerate(fv))
                self.assertEqual(chi, want, (size, fv, count))

    def test_every_link_is_a_sphere(self):
        by_size, failures = census("W(3,3)")["m_census"]
        self.assertEqual(failures, [])
        self.assertEqual(sum(sum(b["f_vector"].values()) for b in by_size.values()),
                         39964)

    def test_betti_patterns_by_face_size(self):
        by_size, _ = census("W(3,3)")["m_census"]
        expected = {1: {(1, 0, 0, 0, 0, 1): 40},
                    2: {(1, 0, 0, 0, 1): 540},
                    3: {(1, 0, 0, 1): 3240},
                    4: {(1, 0, 1): 9360},
                    5: {(1, 1): 13824},
                    6: {(2,): 10080},
                    7: {(): 2880}}
        for size, pattern in expected.items():
            self.assertEqual(by_size[size]["betti"], pattern, size)

    def test_link_f_vectors_by_face_size(self):
        """The published f-vector table, pinned exactly.

        Reversal of an f-vector preserves chi and every Betti number, so this is
        the only test that can catch it.
        """
        expected = {
            1: {(27, 243, 936, 1728, 1512, 504): 40},
            2: {(18, 104, 256, 280, 112): 540},
            3: {(8, 24, 32, 16): 360, (12, 45, 66, 33): 2880},
            4: {(6, 12, 8): 2880, (8, 18, 12): 6480},
            5: {(4, 4): 8640, (5, 5): 5184},
            6: {(2,): 10080},
            7: {(): 2880},
        }
        by_size, _ = census("W(3,3)")["m_census"]
        for size, table in expected.items():
            self.assertEqual(by_size[size]["f_vector"], table, size)

    def test_vertex_link(self):
        by_size, _ = census("W(3,3)")["m_census"]
        self.assertEqual(list(by_size[1]["f_vector"]),
                         [(27, 243, 936, 1728, 1512, 504)])

    def test_vertex_link_has_the_homology_of_s5(self):
        # the link of the point 0: the seven-caps through it, with 0 removed
        facets = [q ^ 1 for q in census("W(3,3)")["m_facets"] if q & 1]
        self.assertEqual(len(facets), 504)
        self.assertEqual(C.Complex(L.link_levels(facets), "lk").betti(),
                         [1, 0, 0, 0, 0, 1])

    def test_every_six_cap_lies_in_two_maximum_caps(self):
        data = census("W(3,3)")
        multi = {}
        for q in data["m_facets"]:
            r, bits = q, []
            while r:
                low = r & -r
                r ^= low
                bits.append(low)
            for low in bits:
                six = q ^ low
                multi[six] = multi.get(six, 0) + 1
        self.assertEqual(set(multi.values()), {2})
        self.assertEqual(len(multi), len(data["m_levels"][5]))

    def test_pd_test_passes_only_here(self):
        for name in L.BOARD_ORDER:
            data = census(name)
            for tag, levels in (("delta", data["levels"]), ("M", data["m_levels"])):
                ok = L.pd_test(C.Complex(levels, name).betti())
                self.assertEqual(ok, (name, tag) == ("W(3,3)", "M"), (name, tag))

    def test_pd_test_is_necessary_not_sufficient(self):
        # CP^3 and S^2 x S^4 share this Betti vector and both pass
        self.assertTrue(L.pd_test([1, 0, 1, 0, 1, 0, 1]))

    def test_the_ring_supplies_the_pairing(self):
        # Poincare duality needs a non-zero pairing H^2 x H^4 -> H^6; the cup
        # product of round 67 is exactly that, and it is non-zero.
        data = census("W(3,3)")
        K = C.Complex(data["m_levels"], "M")
        rows = K.product_matrix(2, 4)
        self.assertTrue(any(rows))
        self.assertEqual(C.rank_of_rows(rows), 1)


class TestEulerConsistency(unittest.TestCase):
    def test_f_vector_and_betti_agree_on_the_euler_characteristic(self):
        """chi from the face counts must equal chi from the Betti numbers.

        An independent path to the same integer on all eight complexes: no
        linear algebra beyond the Betti vector, and no link census at all.
        """
        for name in L.BOARD_ORDER:
            data = census(name)
            for tag, levels in (("delta", data["levels"]), ("M", data["m_levels"])):
                chi_f = sum((-1) ** d * len(level)
                            for d, level in enumerate(levels))
                beta = C.Complex(levels, name).betti()
                chi_b = sum((-1) ** i * b for i, b in enumerate(beta))
                self.assertEqual(chi_f, chi_b, (name, tag, chi_f, chi_b))


def driver():
    """Load this directory's run.py by path.

    Plain ``import run`` is wrong here and does not fail loudly: importing
    ``links`` pulls in the round 60-67 modules, one of which imports a *different*
    ``run`` module from another experiment, and ``import run`` then hands back
    that one -- a module without `census_payload`.
    """
    import importlib.util
    name = "run68_driver"
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, "run.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestLinksArtifact(unittest.TestCase):
    """The published artifact, recomputed and hashed.

    Without this class a corrupted `output/links.json` passes the whole suite:
    every other test recomputes from `links.py` and never reads the file.
    """

    DIGEST = "8ba562fa13ed212ab15663cd40a472b69de4f123d599a9ffb6a1830a9c025f11"

    def setUp(self):
        import hashlib
        self.run = driver()
        self.path = os.path.join(HERE, "output", "links.json")
        with open(self.path, "rb") as fh:
            self.raw = fh.read()
        self.data = json.loads(self.raw.decode("utf-8"))
        self.hashes = {p: hashlib.sha256(open(os.path.join(HERE, p), "rb").read()).hexdigest()
                       for p in ("output/links.json",)}

    def test_digest(self):
        self.assertEqual(self.hashes["output/links.json"], self.DIGEST)

    def test_boards_block(self):
        for name in L.BOARD_ORDER:
            levels, m_levels, d_facets, m_facets = L.board(name)
            for tag, lv, facets in (("delta", levels, d_facets), ("M", m_levels, m_facets)):
                betti = C.Complex(lv, name).betti()
                stored = self.data["boards"][name][tag]
                self.assertEqual(stored["faces"],
                                 sum(len(level) for level in lv), (name, tag))
                self.assertEqual(stored["f_vector"],
                                 [len(level) for level in lv], (name, tag))
                self.assertEqual(stored["betti"], betti, (name, tag))
                self.assertEqual(stored["dimension"], len(lv) - 1, (name, tag))
                self.assertEqual(stored["facets"], len(facets), (name, tag))
                self.assertEqual(stored["pd_test"], L.pd_test(betti), (name, tag))

    def test_w33_block(self):
        data = census("W(3,3)")
        for tag, key in (("M", "m_census"), ("delta", "delta_census")):
            # JSON turns the integer keys of failure_sizes into strings
            payload = json.loads(json.dumps(self.run.census_payload(*data[key])))
            stored = self.data["w33"][tag]
            for field in ("by_size", "failures", "failure_sizes", "failure_modes"):
                self.assertEqual(stored[field], payload[field], (tag, field))


class TestDeltaFailsExactlyAtTheTrappedCaps(unittest.TestCase):
    def test_failure_count_and_sizes(self):
        _, failures = census("W(3,3)")["delta_census"]
        self.assertEqual(len(failures), 1030)
        sizes = {}
        for f in failures:
            sizes[f["size"]] = sizes.get(f["size"], 0) + 1
        self.assertEqual(sizes, {1: 40, 2: 540, 3: 360, 4: 90})

    def test_failures_are_the_closure_of_the_trapped_four_caps(self):
        data = census("W(3,3)")
        trapped = set(data["levels"][3]) - set(data["m_levels"][3])
        self.assertEqual(len(trapped), 90)
        _, failures = data["delta_census"]
        self.assertEqual(set(f["face"] for f in failures), L.closure(trapped))

    def test_vertex_link_of_delta_gains_nine_two_spheres(self):
        by_size, _ = census("W(3,3)")["delta_census"]
        self.assertEqual(by_size[1]["betti"], {(1, 0, 9, 0, 0, 1): 40})
        self.assertEqual(list(by_size[1]["f_vector"]),
                         [(27, 243, 945, 1728, 1512, 504)])

    def test_m_is_delta_minus_exactly_the_ninety_caps(self):
        data = census("W(3,3)")
        diff = sum(len(data["levels"][d]) - len(data["m_levels"][d])
                   for d in range(len(data["m_levels"])))
        self.assertEqual(diff, 90)
        self.assertEqual(len(data["delta_facets"]), 2880 + 90)


if __name__ == "__main__":
    unittest.main()
