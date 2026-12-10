"""Tests for round 79: collapse certificates and the PL statement.

Three groups, and the first carries the weight.

  * The collapse engine is calibrated on complexes whose collapsibility is known
    by hand: a simplex collapses, a closed surface does not, the 3 x 3 grid
    torus does not, and the boundary of a 5-simplex minus one facet (a genuine
    4-ball) does.
  * The *negative* control for the sphere certificate is the torus: deleting a
    facet from a closed non-sphere must fail.  Without it, "every link passed"
    would say nothing, because a test that always returns True would pass too.
  * The artifact is pinned by hash and its table is gated on K2090's
    multiplicities, so a silent change of numbers is a failure.

The vertex link is recomputed from scratch in one test, so the artifact cannot
drift away from the code that produced it.
"""

import hashlib
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import pl as P  # noqa: E402

# Load the driver by path: importing it as `run` can resolve to whichever
# experiment directory an earlier module left on sys.path.
R = P._load("run79_for_tests", os.path.join(HERE, "run.py"))

ARTIFACT = os.path.join(HERE, "output", "pl.json")
ARTIFACT_SHA256 = "6e5d37e3624143a01fc88ee87d104a63a6490e0e78156c6757dbbe06d63d0dcd"

_CACHE = {}


def artifact():
    with open(ARTIFACT, encoding="utf-8") as fh:
        return json.load(fh)


def board():
    if "facets" not in _CACHE:
        facets, idx = R.collect()
        _CACHE["facets"] = facets
        _CACHE["idx"] = idx
    return _CACHE["facets"], _CACHE["idx"]


def simplex(n):
    """The n-simplex on the vertices 0..n as a set of faces."""
    return P.faces_of([tuple(range(n + 1))])


def grid_torus():
    def v(i, j):
        return 3 * (i % 3) + (j % 3)
    gens = []
    for i in range(3):
        for j in range(3):
            gens.append((v(i, j), v(i + 1, j), v(i, j + 1)))
            gens.append((v(i + 1, j), v(i + 1, j + 1), v(i, j + 1)))
    return P.faces_of(gens)


class CollapseEngine(unittest.TestCase):
    def test_simplex_collapses(self):
        ok, steps = P.collapse_to_point(simplex(3))
        self.assertTrue(ok)
        self.assertEqual(steps, 7)

    def test_sphere_does_not_collapse(self):
        ok, _ = P.collapse_to_point(simplex(3) - {frozenset((0, 1, 2, 3))})
        self.assertFalse(ok)

    def test_grid_torus_does_not_collapse(self):
        torus = grid_torus()
        ok, _ = P.collapse_to_point(torus)
        self.assertFalse(ok)

    def test_closed_sphere5_does_not_collapse(self):
        ok, _ = P.collapse_to_point(P.faces_of([tuple(range(6))]) - {frozenset(range(6))})
        self.assertFalse(ok)

    def test_four_ball_collapses(self):
        # The boundary of a 5-simplex is a closed 4-sphere; deleting one of its
        # own facets leaves a genuine 4-ball, which must collapse.
        blk = (P.faces_of([tuple(range(6))])
               - {frozenset(range(6)), frozenset(range(5))})
        ok, steps = P.collapse_to_point(blk)
        self.assertTrue(ok)
        self.assertEqual(steps, len(blk) // 2)

    def test_sphere2_passes_the_sphere_certificate(self):
        sph = simplex(3) - {frozenset((0, 1, 2, 3))}
        ok, tried, _steps, _left = P.sphere_by_deletion(sph)
        self.assertTrue(ok)
        self.assertEqual(tried, 1)

    def test_torus_fails_the_sphere_certificate(self):
        ok, tried, _steps, left = P.sphere_by_deletion(grid_torus())
        self.assertFalse(ok)
        self.assertEqual(tried, 18)
        self.assertGreater(left, 1)

    def test_cone_over_the_torus_is_rejected_by_the_vertex_link_clause(self):
        """Two independent things, both worth pinning.

        A cone over T^2 is collapsible in the mathematical sense, but the
        greedy free-face search here does *not* find a collapse after deleting a
        facet -- so the certificate is sound and incomplete, and "does not
        collapse" is not a proof of anything.  That matters for reading the
        round: the 37,084 passes are unaffected (a collapse sequence is a
        certificate), but failures cannot be read as non-spheres.

        Independently, the apex link of the cone is T^2, so the vertex-link
        clause of run.py:114 rejects it whatever the collapse clause says.  This
        is the only negative control of that clause.
        """
        torus = grid_torus()
        apex = max(v for f in torus for v in f) + 1
        cone = torus | {frozenset(f) | {apex} for f in torus}
        ok, tried, _steps, _left = P.sphere_by_deletion(cone)
        self.assertFalse(ok, "the engine is expected to miss this collapse")
        self.assertEqual(tried, 18)
        gens = [frozenset(f) - {apex} for f in cone if apex in f]
        self.assertEqual(P.faces_of(gens), torus)
        link_ok, _t, _s, _l = P.sphere_by_deletion(torus)
        self.assertFalse(link_ok, "the apex link is T^2, so the vertex clause must fail")


class LocalChecks(unittest.TestCase):
    def test_cycle_check(self):
        c4 = P.faces_of([(0, 1), (1, 2), (2, 3), (3, 0)])
        self.assertTrue(P.cycle_check(c4))
        path = P.faces_of([(0, 1), (1, 2), (2, 3)])
        self.assertFalse(P.cycle_check(path))
        two = P.faces_of([(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)])
        self.assertFalse(P.cycle_check(two))

    def test_f_vector_and_euler(self):
        sph = simplex(3) - {frozenset((0, 1, 2, 3))}
        self.assertEqual(P.f_vector(sph), [4, 6, 4])
        self.assertEqual(P.euler(sph), 2)
        self.assertEqual(P.euler(simplex(3) - {frozenset((0, 1, 2, 3))}), 2)

    def test_purity(self):
        gens = [frozenset((0, 1)), frozenset((1, 2))]
        faces = P.faces_of(gens)
        self.assertTrue(P.is_pure(gens, faces, 1))
        mixed = [frozenset((0, 1)), frozenset((2, 3, 4))]
        self.assertFalse(P.is_pure(mixed, P.faces_of(mixed), 1))

    def test_gates_raise_rather_than_assert(self):
        with self.assertRaises(RuntimeError):
            R.gates([], [frozenset(range(7))])


class Artifact(unittest.TestCase):
    def test_file_hash(self):
        # The pin is the hash of the file itself, so `sha256sum output/pl.json`
        # reproduces it.  There is deliberately no digest field inside the
        # payload: a self-referential one cannot be checked by hashing the file.
        with open(ARTIFACT, "rb") as fh:
            self.assertEqual(hashlib.sha256(fh.read()).hexdigest(), ARTIFACT_SHA256)
        self.assertNotIn("sha256", artifact())

    def test_types_are_k2090s(self):
        payload = artifact()
        got = {(row["dim"], row["vertices"]): row["multiplicity"]
               for row in payload["types"]}
        self.assertEqual(got, P.EXPECTED_TYPES)
        self.assertEqual(sum(got.values()), 37084)
        self.assertEqual(payload["links_classified"] + payload["facets"],
                         payload["faces"])

    def test_every_link_is_a_sphere(self):
        for row in artifact()["types"]:
            self.assertEqual(row["verdict"], "PL sphere")
            self.assertEqual(row["euler"], 1 + (-1) ** row["dim"])

    def test_search_is_load_bearing(self):
        payload = artifact()
        self.assertGreater(payload["max_facets_tried"], 1)
        self.assertLess(sum(row["first_choice_worked"] for row in payload["types"]),
                        payload["links_classified"])


class Recomputation(unittest.TestCase):
    def test_one_vertex_link(self):
        facets, idx = board()
        sigma = frozenset((min(min(f) for f in facets),))
        gens = P.link_of(idx, sigma)
        L = P.faces_of(gens)
        self.assertEqual(len(L), 4950)
        ok, _tried, steps, _left = P.sphere_by_deletion(L)
        self.assertTrue(ok)
        self.assertGreater(steps, 2000)

    def test_one_edge_link_needs_a_retry(self):
        facets, idx = board()
        seen = 0
        for sigma in sorted((f for f in idx if len(f) == 2), key=P.key):
            L = P.faces_of(P.link_of(idx, sigma))
            ok, tried, _steps, _left = P.sphere_by_deletion(L)
            self.assertTrue(ok)
            if tried > 1:
                seen += 1
                break
        self.assertEqual(seen, 1)


if __name__ == "__main__":
    unittest.main()
