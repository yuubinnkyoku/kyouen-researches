"""Tests for the suspension/join decomposition and the wider prime range."""

import hashlib
import itertools
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "joins.json")


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


R = _load("joins_run", os.path.join(HERE, "run.py"))


def faces_of(facets):
    out = set()
    for f in facets:
        for k in range(len(f) + 1):
            out.update(itertools.combinations(sorted(f), k))
    return out


class TestSuspensionMachine(unittest.TestCase):
    def test_facets_of_is_inclusion_based(self):
        # regression: f < g on tuples is lexicographic, which reported every face as maximal
        faces = faces_of([(0, 1, 2)])
        self.assertEqual(R.facets_of(faces), [(0, 1, 2)])
        self.assertEqual(R.facets_of(faces_of([(0, 1), (0, 1, 2)])), [(0, 1, 2)])
        self.assertEqual(R.facets_of(faces_of([(0, 1), (1, 2)])), [(0, 1), (1, 2)])

    def test_cycle_of_even_length_is_a_suspension_and_odd_is_not(self):
        c4 = faces_of([(0, 1), (1, 2), (2, 3), (0, 3)])
        step, residue = R.join_decomposition(c4)
        self.assertEqual(len(step), 2)  # S^0 * S^0 * S^0
        c5 = faces_of([(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)])
        self.assertEqual(R.join_decomposition(c5)[0], [])

    def test_octahedron_and_sixteen_cell_decompose_into_s0_factors(self):
        octa = faces_of([(0, 2, 4), (0, 4, 3), (0, 3, 5), (0, 5, 2),
                         (2, 4, 1), (4, 3, 1), (3, 5, 1), (5, 2, 1)])
        self.assertEqual(len(R.join_decomposition(octa)[0]), 3)
        # boundary of the 4-cross-polytope: 8 vertices in 4 antipodal pairs, one facet per
        # transversal = S^0 * S^0 * S^0 * S^0
        pairs = [(0, 1), (2, 3), (4, 5), (6, 7)]
        sixteen = faces_of([tuple(sorted(c)) for c in itertools.product(*pairs)])
        self.assertEqual(len(R.join_decomposition(sixteen)[0]), 4)

    def test_simplex_is_not_a_suspension(self):
        self.assertEqual(R.join_decomposition(faces_of([(0, 1, 2)]))[0], [])

    def test_suspension_apices_returns_the_empty_complex_equator_guard(self):
        # a single vertex has no equator, so no apex pair may be reported
        self.assertEqual(R.suspension_apices(faces_of([(0,)])), [])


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
                         "e3ef2857352ce6826827aaf5ac826859e760fd8ce5b0a9b8472de02c24c48d7a")

    def test_depths_are_pinned(self):
        depths = {k: v["suspension_depth"] for k, v in self.art["links"].items()}
        self.assertEqual(depths, {"1/27": 0, "2/18": 0, "3/8": 4, "3/12": 0,
                                  "4/6": 3, "4/8": 0, "5/4": 2, "5/5": 0, "6/2": 1})

    def test_decomposable_types_end_in_a_point(self):
        for k, v in self.art["links"].items():
            if v["suspension_depth"]:
                self.assertEqual(v["residue_vertices"], 0, k)
                self.assertEqual(v["residue_dim"], -1, k)

    def test_five_types_are_not_suspensions(self):
        nons = sorted(k for k, v in self.art["links"].items() if not v["suspension_depth"])
        self.assertEqual(nons, ["1/27", "2/18", "3/12", "4/8", "5/5"])

    def test_eight_vertex_two_sphere_is_not_the_suspension_of_a_six_cycle(self):
        # the f-vector (8,18,12) also matches Sigma(C_6); the link is not that complex
        v = self.art["links"]["4/8"]
        self.assertEqual(tuple(v["residue_f_vector"]), (8, 18, 12, 0))
        self.assertEqual(v["suspension_depth"], 0)

    def test_primes_are_exactly_those_up_to_97(self):
        self.assertEqual(self.art["primes"], R.PRIMES)
        self.assertEqual(len(self.art["primes"]), 25)
        self.assertEqual(self.art["primes"][-1], 97)

    def test_no_prime_disagrees_for_the_hard_types(self):
        self.assertEqual(sorted(self.art["hard_types"]),
                         ["1/27", "2/18", "3/12", "4/8", "5/5"])
        for k, v in self.art["hard_types"].items():
            self.assertEqual(v["primes_disagreeing"], [], k)
            self.assertEqual(v["primes_tested"], 25, k)
            self.assertEqual(v["betti"], [0] * v["dim"] + [1], k)

    def test_multiset_covers_every_face(self):
        per = {}
        for v in self.art["links"].values():
            per[v["face_size"]] = per.get(v["face_size"], 0) + v["faces_with_this_vertex_count"]
        self.assertEqual(per, {1: 40, 2: 540, 3: 3240, 4: 9360, 5: 13824, 6: 10080})


if __name__ == "__main__":
    unittest.main()
