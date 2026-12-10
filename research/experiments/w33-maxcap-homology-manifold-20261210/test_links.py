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

    def test_lower_dimensional_facet_breaks_purity(self):
        # a triangle plus a free edge attached at a vertex
        _, failures = L.link_census([0b111, 0b1000])
        self.assertTrue(failures)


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
        """Independent arithmetic: chi(S^d) = 1 + (-1)^d, read off the f-vector.

        This never touches the linear algebra, so a transcribed f-vector or a
        mis-assembled link shows up here even if the Betti numbers were pasted
        from elsewhere.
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
