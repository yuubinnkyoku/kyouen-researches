"""Tests for the global (f-vector only) tests: purity, pseudomanifold, orientability,
generalized Dehn-Sommerville."""

import hashlib
import itertools
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "global.json")


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


R = _load("global_run", os.path.join(HERE, "run.py"))


def faces_of(facets):
    out = set()
    for f in facets:
        for k in range(len(f) + 1):
            out.update(itertools.combinations(sorted(f), k))
    return out


class TestHVectorCalibration(unittest.TestCase):
    def test_simplex_and_sphere(self):
        # a 2-simplex: f = (3,3,1) -> h = (1,0,0,0)
        self.assertEqual(R.h_vector([3, 3, 1]), [1, 0, 0, 0])
        # boundary of a tetrahedron: f = (4,6,4) -> h = (1,1,1,1)
        self.assertEqual(R.h_vector([4, 6, 4]), [1, 1, 1, 1])

    def test_torus_h_vector(self):
        # Csaszar torus: f = (7,21,14), chi = 0
        h = R.h_vector([7, 21, 14])
        self.assertEqual(h, [1, 4, 10, -1])

    def test_generalized_dehn_sommerville_on_the_torus(self):
        # d = 3, chi(S^2) - chi = 2 - 0 = 2, so h_0 - h_3 = 2 and h_1 - h_2 = -6
        h = R.h_vector([7, 21, 14])
        self.assertEqual(h[0] - h[3], 2)
        self.assertEqual(h[1] - h[2], -6)
        self.assertEqual(h[0] - h[3], (1 + (-1) ** 2) - 0)

    def test_symmetric_form_is_the_chi_two_special_case(self):
        sphere = R.h_vector([4, 6, 4])
        self.assertEqual(sphere, sphere[::-1])


class TestOrientability(unittest.TestCase):
    def test_tetrahedron_boundary_is_orientable(self):
        ok, comps, conflict = R.orientable([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)])
        self.assertTrue(ok)
        self.assertEqual(comps, 1)

    def test_mobius_strip_band_is_not_orientable(self):
        # a triangulated Moebius band: 5 vertices, 5 triangles, boundary edges have one
        # triangle so it is not a pseudomanifold -> the test must refuse, not guess
        fac = [(0, 1, 2), (1, 2, 3), (2, 3, 4), (0, 3, 4), (0, 1, 4)]
        ok, comps, _ = R.orientable(fac)
        self.assertIsNone(ok)

    def test_projective_plane_band_is_refused_for_purity(self):
        ok, comps, _ = R.orientable([(0, 1, 2), (0, 1, 3)])
        self.assertIsNone(ok)


class TestPublished(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(ARTIFACT, encoding="utf-8") as fh:
            cls.text = fh.read()
        cls.art = json.loads(cls.text)

    def test_artifact_hash_and_canonical_form(self):
        self.assertEqual(self.text, json.dumps(self.art, sort_keys=True, indent=1,
                                               ensure_ascii=False) + "\n")
        self.assertEqual(hashlib.sha256(self.text.encode()).hexdigest(),
                         "a2e0632dad0ae1f9906c0e83f20bb5469b9a79225d5cde4e2a89231246fc2590")

    def test_only_w33_M_is_a_pseudomanifold(self):
        pseudo = {k for k, v in self.art.items() if v["pseudomanifold"]}
        self.assertEqual(pseudo, {"W(3,3)/M"})

    def test_delta_is_never_pure(self):
        for k, v in self.art.items():
            if k.endswith("/delta"):
                self.assertFalse(v["pure"], k)

    def test_w33_M_is_orientable_and_has_chi_four(self):
        v = self.art["W(3,3)/M"]
        self.assertTrue(v["orientable"])
        self.assertEqual(v["dual_components"], 1)
        self.assertEqual(v["euler_characteristic"], 4)

    def test_w33_M_satisfies_generalized_dehn_sommerville(self):
        v = self.art["W(3,3)/M"]
        self.assertTrue(v["dehn_sommerville"])
        self.assertEqual(v["ds_residuals"], [0] * 8)
        self.assertFalse(v["symmetric_h"])  # chi = 4, not 2
        self.assertEqual(v["h_vector"], [1, 33, 321, 1105, 1035, 363, 19, 3])

    def test_other_M_complexes_fail_the_ridge_condition(self):
        for k in ("doily/M", "GQ(2,4)/M", "H(3,4)/M"):
            self.assertTrue(self.art[k]["pure"], k)
            self.assertFalse(self.art[k]["every_ridge_in_two"], k)
            self.assertFalse(self.art[k]["pseudomanifold"], k)


if __name__ == "__main__":
    unittest.main()
