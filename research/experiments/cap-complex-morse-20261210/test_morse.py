"""Tests for the Morse certificates.

The oracles are independent of the code under test wherever that is
possible: a definition-level V-path enumerator for acyclicity, a
from-scratch reconstruction of the critical counts, and the Morse
inequalities themselves, which a broken matching cannot satisfy.
"""

import itertools
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import morse  # noqa: E402


def masks_for(vertices, size):
    return [sum(bits) for bits in itertools.combinations(vertices, size)]


def triangle_boundary():
    v = [1, 2, 4]
    return [v, masks_for(v, 2)]


def tetrahedron_boundary():
    v = [1, 2, 4, 8]
    return [v, masks_for(v, 2), masks_for(v, 3)]


def cone_over_triangle():
    v = [1, 2, 4]
    levels = [v + [16], masks_for(v, 2) + [16 | x for x in v],
              [16 | t for t in masks_for(v, 2)]]
    return levels


def brute_has_cycle(low):
    """Definition-level search for a closed V-path, over pairs, not masks."""
    pairs = sorted(low.items())
    index = {a: (a, b) for a, b in pairs}
    edges = {}
    for a, b in pairs:
        out = []
        for fab in morse.facets(b):
            if fab != a and fab in index:
                out.append(index[fab])
        edges[(a, b)] = out
    seen = set()

    def walk(start, node, depth):
        for nxt in edges[node]:
            if nxt == start and depth >= 0:
                return True
            if nxt in seen:
                continue
            seen.add(nxt)
            if walk(start, nxt, depth + 1):
                return True
            seen.discard(nxt)
        return False

    for p in edges:
        seen = {p}
        if walk(p, p, 0):
            return True
    return False


class TestFacetsAndCoFaces(unittest.TestCase):
    def test_facets(self):
        self.assertEqual(sorted(morse.facets(0b111)), [0b011, 0b101, 0b110])
        self.assertEqual(morse.facets(0b1), [0])

    def test_cofaces_match_level_set(self):
        levels = tetrahedron_boundary()
        sets = [set(l) for l in levels]
        universe = morse.universe_of(levels)
        got = sorted(morse.cofaces(0b0011, universe, sets[2]))
        self.assertEqual(got, sorted([0b0111, 0b1011]))


class TestValidate(unittest.TestCase):
    def test_face_matched_twice_is_rejected(self):
        levels = triangle_boundary()
        with self.assertRaises(AssertionError):
            morse.validate(levels, {1: 3, 2: 3})

    def test_non_face_is_rejected(self):
        levels = triangle_boundary()
        with self.assertRaises(AssertionError):
            morse.validate(levels, {1: 2})

    def test_codimension_is_checked(self):
        levels = tetrahedron_boundary()
        with self.assertRaises(AssertionError):
            morse.validate(levels, {1: 0b1110})


class TestAcyclicity(unittest.TestCase):
    def test_v_cycle_is_found(self):
        # (v1,e12), (v2,e23), (v3,e31) on the triangle boundary is a cycle.
        low = {1: 3, 2: 6, 4: 5}
        self.assertFalse(morse.acyclic(low))
        cycle = morse.find_cycle(low)
        self.assertIsNotNone(cycle)
        self.assertGreaterEqual(len(cycle), 3)

    def test_acyclic_pairing(self):
        levels = triangle_boundary()
        low = {1: 3, 2: 6}
        self.assertTrue(morse.acyclic(low))
        morse.validate(levels, low)

    def test_definition_level_oracle(self):
        """Random matchings on small complexes: masks vs V-path enumerator."""
        levels = tetrahedron_boundary()
        sets = [set(l) for l in levels]
        universe = morse.universe_of(levels)
        rng = random.Random(11)
        tested = 0
        for _ in range(60):
            low = morse.default_facet(levels, sets, universe)
            # thin it at random so both cyclic and acyclic cases appear
            for a in list(low):
                if rng.random() < 0.35:
                    del low[a]
            if not low:
                continue
            self.assertEqual(morse.acyclic(low), not brute_has_cycle(low), low)
            tested += 1
        self.assertGreater(tested, 30)

    def test_every_present_cycle_is_real(self):
        levels = tetrahedron_boundary()
        sets = [set(l) for l in levels]
        universe = morse.universe_of(levels)
        rng = random.Random(3)
        for _ in range(25):
            low = morse.default_facet(levels, sets, universe)
            for a in list(low):
                if rng.random() < 0.3:
                    del low[a]
            cycle = morse.find_cycle(low)
            if cycle is None:
                continue
            # each step must be a genuine V-path step
            for i, a in enumerate(cycle):
                b = low[a]
                nxt = cycle[(i + 1) % len(cycle)]
                self.assertIn(nxt, morse.facets(b))
                self.assertNotEqual(nxt, a)


class TestRepair(unittest.TestCase):
    def test_repair_makes_acyclic_and_only_deletes(self):
        levels = triangle_boundary()
        sets = [set(l) for l in levels]
        universe = morse.universe_of(levels)
        low = morse.default_facet(levels, sets, universe)
        before = morse.critical(levels, morse.validate(levels, low))
        fixed, removed = morse.repair(dict(low), random.Random(5))
        self.assertTrue(morse.acyclic(fixed))
        self.assertGreaterEqual(removed, 0)
        covered = morse.validate(levels, fixed)
        after = morse.critical(levels, covered)
        self.assertGreaterEqual(sum(after), sum(before))
        self.assertEqual(sum(after) + 2 * len(fixed),
                         sum(len(l) for l in levels))


class TestHandComplexes(unittest.TestCase):
    def test_triangle_boundary_is_a_circle(self):
        levels = triangle_boundary()
        report, low = morse.certificate(levels, [1, 1])
        self.assertTrue(report["perfect"])
        self.assertEqual(report["critical"], [1, 1])
        again = morse.verify_certificate(levels, sorted(low.items()))
        self.assertEqual(again["critical"], [1, 1])

    def test_sphere_boundary(self):
        levels = tetrahedron_boundary()
        report, low = morse.certificate(levels, [1, 0, 1])
        self.assertTrue(report["perfect"])
        self.assertEqual(report["critical"], [1, 0, 1])
        morse.verify_certificate(levels, sorted(low.items()))

    def test_cone_is_contractible(self):
        levels = cone_over_triangle()
        report, low = morse.certificate(levels, [1, 0, 0])
        self.assertTrue(report["perfect"])
        self.assertEqual(report["critical"], [1, 0, 0])

    def test_two_isolated_points(self):
        levels = [[1, 2]]
        report, low = morse.certificate(levels, [2])
        self.assertTrue(report["perfect"])
        self.assertEqual(report["critical"], [2])


class TestDoily(unittest.TestCase):
    """The one board where the certificate is perfect on both sides."""

    @classmethod
    def setUpClass(cls):
        cls.levels, cls.m_levels = morse.board_complexes("doily")

    def test_delta_is_a_wedge_of_ten_spheres(self):
        report, low = morse.certificate(self.levels, morse.EXPECTED_BETTI["doily"])
        self.assertTrue(report["perfect"])
        self.assertTrue(report["wedge"])
        self.assertEqual(report["critical"], [1, 0, 10, 0, 0])
        again = morse.verify_certificate(self.levels, sorted(low.items()))
        self.assertEqual(again["pairs"], report["pairs"])
        self.assertEqual(again["critical"], [1, 0, 10, 0, 0])

    def test_m_is_a_wedge_of_ten_circles(self):
        report, low = morse.certificate(self.m_levels,
                                        morse.EXPECTED_M_BETTI["doily"])
        self.assertTrue(report["perfect"])
        self.assertTrue(report["wedge"])
        self.assertEqual(report["critical"], [1, 10, 0, 0, 0])
        morse.verify_certificate(self.m_levels, sorted(low.items()))

    def test_relabelling_preserves_the_gates(self):
        # Most relabellings make the default matching cyclic, so only a few
        # survive; every survivor must still satisfy the gates.
        checked = morse.permutation_crosscheck(self.levels,
                                               morse.EXPECTED_BETTI["doily"],
                                               trials=60)
        self.assertGreaterEqual(checked, 3)


class TestBoards(unittest.TestCase):
    """Every board: the gates that must hold whether or not it is perfect."""

    def check(self, levels, betti, tag):
        report, low = morse.certificate(levels, betti, augment_budget=0)
        total = sum(len(l) for l in levels)
        self.assertEqual(sum(report["critical"]) + 2 * report["pairs"], total)
        self.assertEqual(report["euler_faces"], report["euler_critical"], tag)
        self.assertTrue(report["morse_ok"], tag)
        again = morse.verify_certificate(levels, sorted(low.items()))
        self.assertEqual(again["critical"], report["critical"], tag)

    def test_gq24(self):
        levels, m_levels = morse.board_complexes("GQ(2,4)")
        self.check(levels, morse.EXPECTED_BETTI["GQ(2,4)"], "GQ(2,4)/delta")
        self.check(m_levels, morse.EXPECTED_M_BETTI["GQ(2,4)"], "GQ(2,4)/M")


class TestCertificateParsing(unittest.TestCase):
    """A corrupt certificate must be rejected, not silently shrunk."""

    def test_duplicate_lower_end(self):
        levels = triangle_boundary()
        with self.assertRaises(AssertionError):
            morse.verify_certificate(levels, [(1, 3), (1, 5)])

    def test_duplicate_upper_end(self):
        levels = triangle_boundary()
        with self.assertRaises(AssertionError):
            morse.verify_certificate(levels, [(1, 3), (2, 3)])

    def test_empty_face_is_not_a_face(self):
        with self.assertRaises(AssertionError):
            morse.validate([[0b1], [0b0]], {0b1: 0b0})

    def test_empty_complex_is_refused(self):
        with self.assertRaises(AssertionError):
            morse.certificate([], [])

    def test_stored_doily_certificates_pass_the_definition_oracle(self):
        """The artifact's own pairs, checked by the V-path enumerator."""
        import json
        path = os.path.join(HERE, "output", "morse.json")
        if not os.path.exists(path):
            self.skipTest("artifact not built")
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        levels, m_levels = morse.board_complexes("doily")
        for tag, lv in (("delta", levels), ("M", m_levels)):
            raw = data["certificates"]["doily"][tag]
            pairs = [tuple(int(x, 16) for x in s.split(":")) for s in raw]
            low = dict(pairs)
            self.assertFalse(brute_has_cycle(low), tag)
            again = morse.verify_certificate(lv, pairs)
            self.assertEqual(again["critical"],
                             data["boards"]["doily"][tag]["critical"], tag)


class TestWedgeCondition(unittest.TestCase):
    """The corollary's hypothesis, including the case that motivates it."""

    def test_single_positive_degree(self):
        self.assertTrue(morse.wedge_condition([1, 0, 10, 0, 0]))
        self.assertTrue(morse.wedge_condition([1, 10]))
        self.assertTrue(morse.wedge_condition([1]))

    def test_hopf_attachment_is_not_a_wedge(self):
        # S^2 u_eta e^4: zero differential, Betti (1,0,1,0,1), not a wedge.
        self.assertFalse(morse.wedge_condition([1, 0, 1, 0, 1]))

    def test_two_positive_degrees(self):
        self.assertFalse(morse.wedge_condition([1, 0, 0, 89, 1, 0, 1]))

    def test_torus_vector_is_not_a_wedge(self):
        # A triangulated torus has an acyclic matching with c = beta = (1,2,1)
        # and is not S^1 v S^1 v S^2: pi_1 = Z^2.
        self.assertFalse(morse.wedge_condition([1, 2, 1]))


class TestMorseInequalities(unittest.TestCase):
    def test_perfect_rows_pass(self):
        self.assertTrue(morse.morse_ok([1, 0, 10, 0, 0], [1, 0, 10, 0, 0]))
        self.assertTrue(morse.morse_ok([1, 10], [1, 10]))

    def test_weak_violation_fails(self):
        self.assertFalse(morse.morse_ok([1, 0, 9], [1, 0, 10]))

    def test_length_mismatch_fails(self):
        self.assertFalse(morse.morse_ok([1, 2], [1]))


class TestBudget(unittest.TestCase):
    def test_budget_decreases_with_size(self):
        small = morse.budget_for(100)
        mid = morse.budget_for(10_000)
        big = morse.budget_for(1_000_000)
        self.assertGreater(small["augment"], mid["augment"])
        self.assertGreater(mid["augment"], big["augment"])
        self.assertEqual(big["augment"], 0)


if __name__ == "__main__":
    unittest.main()
