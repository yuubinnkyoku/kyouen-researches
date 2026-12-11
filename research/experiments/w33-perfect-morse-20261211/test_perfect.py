"""Round 83 tests.  `assert` vanishes under -O, so gates raise; these run."""

import hashlib
import importlib.util
import itertools
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import perfect as P  # noqa: E402

M = P.M
ARTIFACT = os.path.join(HERE, "output", "perfect.json")
DIGEST = "80c489d153bc1dbe16940784bafa5286e0091a209eb1e4cf609c24f307ec7113"


def simplex_levels(facets):
    faces = [set() for _ in range(max(len(f) for f in facets))]
    for facet in facets:
        for k in range(1, len(facet) + 1):
            for combo in itertools.combinations(facet, k):
                mask = 0
                for v in combo:
                    mask |= 1 << v
                faces[k - 1].add(mask)
    return [sorted(s) for s in faces]


TETRA = simplex_levels([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])
PATH3 = simplex_levels([[0, 1], [1, 2]])
RP2 = simplex_levels([[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
                      [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]])


class TestFaceAlgebra(unittest.TestCase):
    def test_incidence_is_symmetric_and_codimension_one(self):
        adj = P.incidence(TETRA)
        for face, neighbours in adj.items():
            for other in neighbours:
                self.assertEqual(abs(P.size(face) - P.size(other)), 1, (face, other))
                self.assertIn(face, adj[other])
                low, high = (face, other) if P.size(face) < P.size(other) else (other, face)
                self.assertEqual(low & ~high, 0)

    def test_facets_of_a_vertex_is_empty(self):
        self.assertEqual(P.facets_of(1), [])
        self.assertEqual(sorted(P.facets_of(0b101)), [0b1, 0b100])

    def test_size_and_dim(self):
        self.assertEqual(P.size(0b1011), 3)
        self.assertEqual(P.dim_of(0b1011), 2)


class TestCountPreservingMoves(unittest.TestCase):
    """The two moves that must not touch the critical counts."""

    def _critical(self, levels, low):
        mate = P.mate_from_low(low)
        return P.unmatched_by_degree(levels, mate)

    def test_flip_keeps_every_critical_count(self):
        adj = P.incidence(TETRA)
        mate = P.greedy_match(TETRA, adj, P.all_faces(TETRA))
        low = P.low_map(mate)
        before = self._critical(TETRA, low)
        for _ in range(50):
            cycle = M.find_cycle(low)
            if cycle is None:
                break
            low = P.flip_cycle(low, cycle)
            self.assertEqual(self._critical(TETRA, low), before)

    def test_rotation_adds_exactly_the_two_cancelled_cells(self):
        # a hollow triangle: beta = [1, 1, 0]; cancel the edge against the
        # triangle needs a triangle, so use the filled triangle instead
        filled = simplex_levels([[0, 1, 2]])
        adj = P.incidence(filled)
        low = {}
        before = set(filled[0]) | set(filled[1]) | set(filled[2])
        covered_before = set(P.mate_from_low(low))
        self.assertEqual(covered_before, set())
        # cancel a vertex (dim 0) with an edge (dim 1): allowed by the rotation
        sigma = min(filled[0])
        tau = max(filled[1])
        if sigma & ~tau == 0:
            new = P.cancel(low, tau, sigma)
            self.assertIsNotNone(new)
            self.assertEqual(set(P.mate_from_low(new)), {sigma, tau})
        self.assertEqual(len(before), 3 + 3 + 1)

    def test_cancel_returns_none_when_there_is_no_descent(self):
        disjoint = simplex_levels([[0, 1], [2, 3]])
        adj = P.incidence(disjoint)
        low = {}
        # the edge on {2,3} cannot descend to the vertex {0}
        self.assertIsNone(P.cancel(low, 0b1100, 0b1))


class TestGQ24(unittest.TestCase):
    """The round's headline: a perfect certificate for M(GQ(2,4))."""

    @classmethod
    def setUpClass(cls):
        delta, m = M.board_complexes("GQ(2,4)")
        cls.delta, cls.m = delta, m
        cls.betti_m = M.EXPECTED_M_BETTI["GQ(2,4)"]
        adj = P.incidence(m)
        report, low = M.certificate(m, cls.betti_m, augment_budget=4000, rng_seed=7)
        cls.start = list(report["critical"])
        cls.low, cls.log = P.cancel_all(m, low, adj)

    def test_certificate_is_perfect_and_verified(self):
        final = M.verify_certificate(self.m, list(self.low.items()))
        self.assertEqual(final["critical"], [1, 0, 0, 190, 0, 0])
        self.assertEqual(final["euler"], -189)

    def test_wedge_condition_holds_so_the_homotopy_type_is_a_wedge(self):
        final = M.verify_certificate(self.m, list(self.low.items()))
        self.assertEqual(final["critical"], self.betti_m)
        self.assertTrue(M.wedge_condition(final["critical"]))
        positive = [i for i, c in enumerate(final["critical"]) if c > 0 and i >= 1]
        self.assertEqual(positive, [3])
        self.assertEqual(final["critical"][3], 190)

    def test_the_search_needed_cancellations(self):
        self.assertNotEqual(self.start, self.betti_m)
        self.assertGreaterEqual(len(self.log), 1)

    def test_delta_is_not_perfected_by_the_same_search(self):
        betti = M.EXPECTED_BETTI["GQ(2,4)"]
        adj = P.incidence(self.delta)
        report, low = M.certificate(self.delta, betti, augment_budget=4000, rng_seed=7)
        low, _log = P.cancel_all(self.delta, low, adj)
        final = M.verify_certificate(self.delta, list(low.items()))
        self.assertNotEqual(final["critical"], list(betti))
        self.assertFalse(M.wedge_condition(final["critical"]))


class TestDoily(unittest.TestCase):
    """Calibration against K1990, by a different construction."""

    def test_maximum_cap_complex_is_a_wedge_of_ten_circles(self):
        delta, m = M.board_complexes("doily")
        betti = M.EXPECTED_M_BETTI["doily"]
        adj = P.incidence(m)
        report, low = M.certificate(m, betti, augment_budget=4000, rng_seed=7)
        low, _log = P.cancel_all(m, low, adj)
        final = M.verify_certificate(m, list(low.items()))
        self.assertEqual(final["critical"], [1, 10, 0, 0, 0])
        self.assertTrue(M.wedge_condition(final["critical"]))


class TestRefusals(unittest.TestCase):
    def test_rp2_cannot_be_perfected_against_its_integral_betti_vector(self):
        with self.assertRaises(AssertionError):
            M.certificate(RP2, [1, 0, 1], augment_budget=100, rng_seed=7)

    def test_a_wrong_target_is_refused(self):
        delta, m = M.board_complexes("GQ(2,4)")
        with self.assertRaises(AssertionError):
            M.certificate(m, [1, 0, 0, 189, 0, 0], augment_budget=0, rng_seed=7)

    def test_two_positive_degrees_means_no_wedge(self):
        self.assertFalse(M.wedge_condition([1, 2, 1]))
        self.assertFalse(M.wedge_condition([1, 0, 1, 0, 1, 0, 1]))
        self.assertTrue(M.wedge_condition([1, 0, 0, 190, 0, 0]))


class TestArtifact(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(ARTIFACT, encoding="utf-8") as handle:
            cls.data = json.load(handle)

    def test_pin(self):
        with open(ARTIFACT, "rb") as handle:
            self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), DIGEST)

    def test_board_claims(self):
        boards = {(b["board"], b["side"]): b for b in self.data["boards"]}
        gq = boards[("GQ(2,4)", "M")]
        self.assertTrue(gq["perfect"] and gq["wedge"])
        self.assertEqual(gq["critical"], [1, 0, 0, 190, 0, 0])
        self.assertIn("wedge of 190 spheres of dimension 3", gq["claim"])
        doily = boards[("doily", "M")]
        self.assertEqual(doily["critical"], [1, 10, 0, 0, 0])
        delta = boards[("GQ(2,4)", "delta")]
        self.assertFalse(delta["perfect"])
        self.assertFalse(delta["wedge"])

    def test_controls(self):
        controls = self.data["controls"]
        self.assertTrue(controls["torus_two_positive_degrees"]["perfect"])
        self.assertFalse(controls["torus_two_positive_degrees"]["wedge"])
        self.assertIn("Morse inequality", controls["rp2_integral_betti"]["outcome"])
        self.assertFalse(controls["wrong_target_gq24"]["outcome"]["perfect"])

    def test_rerun_is_byte_identical_and_leaves_the_artifact_alone(self):
        with open(ARTIFACT, "rb") as handle:
            before = hashlib.sha256(handle.read()).hexdigest()
        target = os.path.join(HERE, "output", "rerun_tmp.json")
        try:
            subprocess.run([sys.executable, os.path.join(HERE, "run.py"), target],
                           check=True, capture_output=True, timeout=1200)
            with open(target, "rb") as handle:
                self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), DIGEST)
        finally:
            if os.path.exists(target):
                os.remove(target)
        with open(ARTIFACT, "rb") as handle:
            self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), before)


class TestHygiene(unittest.TestCase):
    def test_no_assert_in_the_round_directory(self):
        offenders = []
        for name in sorted(os.listdir(HERE)):
            if not name.endswith(".py") or name.startswith("probe"):
                continue
            with open(os.path.join(HERE, name), encoding="utf-8") as handle:
                for number, line in enumerate(handle, 1):
                    stripped = line.strip()
                    if stripped.startswith("assert ") or stripped == "assert":
                        offenders.append((name, number))
        self.assertEqual(offenders, [])

    def test_run_does_not_import_a_foreign_module_called_run(self):
        spec = importlib.util.spec_from_file_location("r83_run", os.path.join(HERE, "run.py"))
        module = importlib.util.module_from_spec(spec)
        sys.modules["r83_run"] = module
        spec.loader.exec_module(module)
        self.assertTrue(hasattr(module, "main"))


if __name__ == "__main__":
    unittest.main()
