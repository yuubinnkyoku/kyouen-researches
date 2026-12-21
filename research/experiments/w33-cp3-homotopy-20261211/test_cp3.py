"""Tests for round 78: exact integral homology and the CP^3 comparison.

The tests come in three groups, and the first two are the ones that matter.

  * The exact-homology machinery is calibrated on complexes whose homology is
    known by hand, including two with torsion.  If the Smith normal form or the
    assembly were wrong, RP^2 could not come out as Z/2.
  * The compressed rows are gated on round 66's critical and Betti vectors and
    on d^2 = 0, and the same complex is compressed by a second, different
    matching: the homology must not move.  That is the only check here that
    bears on the *compression*, as opposed to on the arithmetic.
  * The artifact is pinned by hash, so a silent change to the numbers is a
    failure rather than a new baseline.

One fixture deserves its own test: round 77's "torus" was 14 triangles with an
edge in four of them and one facet duplicated.  It was not a surface, and its
expected value had been read off the run rather than derived.  The test below
pins the defect so the fixture cannot come back under that name.
"""

import hashlib
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cp3 as C  # noqa: E402

# Load the driver by path: importing it as `run` resolves to whichever
# experiment directory some earlier module left on sys.path, and that is not
# this one.  The module name is unique for the same reason.
R = C._load("run78_for_tests", os.path.join(HERE, "run.py"))

ARTIFACT = os.path.join(HERE, "output", "cp3.json")
ARTIFACT_SHA256 = "b605915d475b53a43ee4745abbc80aaaeb2d32411463c2af3b4ff3866c1a8cc4"


def load_artifact():
    with open(ARTIFACT, encoding="utf-8") as fh:
        return json.load(fh)


class TestSmithNormalForm(unittest.TestCase):
    def test_diagonal(self):
        self.assertEqual(C.E.invariant_factors([[2, 0], [0, 6]]), [2, 6])

    def test_repeated_factor(self):
        self.assertEqual(C.E.invariant_factors(
            [[2, 0, 0], [0, 2, 0], [0, 0, 6]]), [2, 2, 6])

    def test_full_rank_without_torsion(self):
        self.assertEqual(C.E.invariant_factors([[1, 2], [3, 5]]), [1, 1])

    def test_zero_matrix_has_no_factors(self):
        self.assertEqual(C.E.invariant_factors([[0, 0], [0, 0]]), [])

    def test_rank_deficient_with_torsion(self):
        # coker of [[2,0],[0,0]] is Z/2 + Z
        self.assertEqual(C.E.invariant_factors([[2, 0], [0, 0]]), [2])


class TestHandComputedControls(unittest.TestCase):
    def homology(self, facets):
        return C.nonzero(C.simplicial_homology(C.masks_from_facets(facets)))

    def test_circle(self):
        self.assertEqual(self.homology([[0, 1], [1, 2], [2, 3], [3, 0]]),
                         [(0, 1, []), (1, 1, [])])

    def test_sphere(self):
        self.assertEqual(self.homology(
            [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]]),
            [(0, 1, []), (2, 1, [])])

    def test_torus_is_a_closed_surface_before_it_is_a_torus(self):
        facets = R._grid_torus()
        counts = R._edge_multiplicities(facets)
        self.assertEqual(dict(counts), {2: 27})
        self.assertEqual(len({tuple(sorted(t)) for t in facets}), len(facets))
        self.assertEqual(self.homology(facets),
                         [(0, 1, []), (1, 2, []), (2, 1, [])])

    def test_projective_plane_has_two_torsion(self):
        self.assertEqual(self.homology(
            [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
             [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]]),
            [(0, 1, []), (1, 0, [2])])

    def test_projective_plane_wedge_circle_is_mixed(self):
        self.assertEqual(self.homology(
            [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
             [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3],
             [0, 6], [6, 7], [7, 0]]),
            [(0, 1, []), (1, 1, [2])])


class TestRound77FixtureWasNotATorus(unittest.TestCase):
    """The defect, pinned: 14 triangles, an edge in four, one facet repeated."""

    FACETS = [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 6], [0, 6, 1],
              [1, 2, 5], [2, 3, 6], [3, 4, 1], [4, 5, 2], [5, 6, 3], [6, 1, 4],
              [2, 5, 4], [5, 4, 3]]

    def test_not_a_closed_surface(self):
        counts = R._edge_multiplicities(self.FACETS)
        self.assertNotEqual(set(counts), {2})
        self.assertIn(4, set(counts))

    def test_a_facet_is_duplicated(self):
        self.assertEqual(len({tuple(sorted(t)) for t in self.FACETS}), 13)

    def test_its_homology_is_not_the_torus(self):
        # The Euler characteristic is counted from the fixture itself, so b_1 = 2
        # is derived rather than read off a run: the complex is connected
        # (b_0 = 1), the two leaf triangles 2,5,4 and 5,4,3 hang off the single
        # edge 5-4, so there is no 2-cycle (b_2 = 0), and b_1 = b_0 + b_2 - chi.
        facets = {tuple(sorted(t)) for t in self.FACETS}
        verts = {v for t in facets for v in t}
        edges = {tuple(sorted((t[i], t[j])))
                 for t in facets for i in range(len(t)) for j in range(i + 1, len(t))}
        self.assertEqual(len(verts) - len(edges) + len(facets), -1)
        hom = C.nonzero(C.simplicial_homology(C.masks_from_facets(self.FACETS)))
        self.assertEqual({p: b for p, b, _t in hom}, {0: 1, 1: 2})
        self.assertNotIn((2, 1, []), hom)


class TestArtifactPins(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = load_artifact()

    def test_file_hash(self):
        with open(ARTIFACT, "rb") as fh:
            self.assertEqual(hashlib.sha256(fh.read()).hexdigest(), ARTIFACT_SHA256)

    def test_maximum_cap_complex_has_cp3_homology(self):
        row = self.a["boards"]["W(3,3)/M"]
        self.assertEqual(row["faces"], 39964)
        self.assertEqual(row["critical"], [1, 0, 48, 205, 396, 359, 123])
        self.assertEqual(row["betti"], [1, 0, 1, 0, 1, 0, 1])
        self.assertEqual(row["torsion"], [])
        self.assertEqual(self.a["cp3"]["homology"], self.a["cp3"]["target"])
        self.assertTrue(self.a["cp3"]["isomorphism"])
        # pi_1 and the degree are inputs, not outputs: they are quoted from
        # K2059 and K2067 and the artifact says so.  What is derived here is
        # that the compressed model has no 1-cells, which is a second route to
        # pi_1 = 1 and does not depend on either quotation.
        self.assertEqual(self.a["cp3"]["critical_1_cells"], 0)
        self.assertTrue(self.a["cp3"]["simply_connected_from_model"])
        self.assertFalse(self.a["inputs"]["simply_connected"]["recomputed_here"])
        self.assertEqual(self.a["inputs"]["degree_of_classifying_map"]["value"], -1)
        self.assertFalse(self.a["inputs"]["degree_of_classifying_map"]["recomputed_here"])
        self.assertFalse(self.a["inputs"]["closed_topological_6_manifold"]["recomputed_here"])

    def test_cap_complex_itself_is_not_cp3(self):
        row = self.a["boards"]["W(3,3)/delta"]
        self.assertEqual(row["faces"], 40054)
        self.assertEqual(row["critical"], [1, 0, 43, 297, 405, 354, 116])
        self.assertEqual(row["critical"], C.X.EXPECTED_CRITICAL[("W(3,3)", "delta")])
        self.assertEqual(row["betti"], [1, 0, 0, 89, 1, 0, 1])
        self.assertNotEqual(row["betti"], [1, 0, 1, 0, 1, 0, 1])

    def test_no_row_has_torsion(self):
        for key, row in self.a["boards"].items():
            with self.subTest(row=key):
                self.assertEqual(row["torsion"], [])

    def test_every_row_passes_its_euler_gate(self):
        for key, row in self.a["boards"].items():
            with self.subTest(row=key):
                self.assertEqual(row["euler_faces"], row["euler_betti"])

    def test_only_one_row_has_the_cp3_betti_vector(self):
        self.assertEqual(self.a["cp3"]["other_rows_with_cp3_betti"], [])
        rows = {k: v["betti"] for k, v in self.a["boards"].items()}
        self.assertEqual([k for k, b in rows.items() if b == [1, 0, 1, 0, 1, 0, 1]],
                         ["W(3,3)/M"])

    def test_second_matching_is_different_and_agrees(self):
        again = self.a["second_matching"]
        self.assertNotEqual(again["critical"], self.a["boards"]["W(3,3)/M"]["critical"])
        self.assertEqual(again["homology"], self.a["boards"]["W(3,3)/M"]["homology"])

    def test_controls_include_torsion(self):
        controls = self.a["controls"]
        self.assertTrue(controls["projective_plane"]["torsion"])
        self.assertTrue(controls["projective_plane_wedge_circle"]["torsion"])
        self.assertFalse(controls["torus"]["torsion"])
        self.assertEqual(controls["torus"]["edge_multiplicities"], {"2": 27})
        self.assertEqual([row for row in controls["torus"]["homology"]],
                         [[0, 1, []], [1, 2, []], [2, 1, []]])

    def test_the_scope_is_written_down(self):
        self.assertEqual(len(self.a["theorem"]["not_claimed"]), 2)
        self.assertTrue(any("Homeomorphism" in s
                            for s in self.a["theorem"]["not_claimed"]))


class TestPipelineIsCalibrated(unittest.TestCase):
    def test_a_wrong_expected_homology_is_rejected(self):
        # the gate in build_controls must fire, not silently pass
        original = R.CONTROLS["circle"]
        try:
            R.CONTROLS["circle"] = (original[0], [(0, 1, []), (1, 0, [])])
            with self.assertRaises(RuntimeError):
                R.build_controls()
        finally:
            R.CONTROLS["circle"] = original

    def test_masks_are_bitmasks_not_tuples(self):
        levels = C.masks_from_facets([[0, 1, 2]])
        self.assertEqual(levels[0], [1, 2, 4])
        self.assertEqual(levels[2], [7])


if __name__ == "__main__":
    unittest.main()
