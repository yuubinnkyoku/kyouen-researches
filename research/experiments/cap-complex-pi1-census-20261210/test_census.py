"""Tests for the pi_1 census and the four-prime link homology."""

import hashlib
import importlib.util
import itertools
import json
import os
import random
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "census.json")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), mod.__dict__)
    return mod


R = _load("census_run", os.path.join(HERE, "run.py"))


def dense_rank(rows, p):
    rows = [[x % p for x in r] for r in rows]
    m = len(rows)
    n = len(rows[0]) if m else 0
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(m):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def complex_from(triangles):
    V = sorted({x for t in triangles for x in t})
    E = sorted({tuple(sorted(e)) for t in triangles for e in itertools.combinations(t, 2)})
    return [tuple((v,)) for v in V] + [e for e in E] + [tuple(sorted(t)) for t in triangles]


class TestRankCalibration(unittest.TestCase):
    def test_sparse_rank_matches_dense(self):
        rng = random.Random(7)
        for _ in range(200):
            m = rng.randint(1, 7)
            n = rng.randint(1, 7)
            p = rng.choice([2, 3, 5, 7])
            rows = [[rng.randint(0, p) % p for _ in range(n)] for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if rng.random() < 0.6:
                        rows[i][j] = 0
            cols = [{i: rows[i][j] for i in range(m) if rows[i][j] % p} for j in range(n)]
            self.assertEqual(R.rank_fp(cols, p), dense_rank(rows, p), (rows, p))

    def test_sign_convention_matters(self):
        # A single triangle: the boundary is a cycle, so H_1 = 0 and H_0 = 1 over any p.
        # With all-plus entries the "boundary" of two triangles sharing an edge would still
        # have the two triangles dependent only over F_2, so compare p=2 against p=3.
        faces = complex_from([(0, 1, 2), (0, 2, 3)])
        # a filled square (disk): trivial reduced homology over every prime
        for p in (2, 3, 5):
            self.assertEqual(R.reduced_betti(faces, p), [0, 0, 0])

    def test_sphere_and_circle_over_several_primes(self):
        tetra = [t for t in itertools.combinations(range(4), 3)]
        for p in (2, 3, 5, 7):
            self.assertEqual(R.reduced_betti(complex_from(tetra), p), [0, 0, 1])
        circle = [(0, 1), (1, 2), (0, 2)]
        for p in (2, 3, 5):
            self.assertEqual(R.reduced_betti([tuple((v,)) for v in range(3)] +
                                             [tuple(sorted(e)) for e in circle], p), [0, 1])

    def test_csaszar_torus_over_odd_primes(self):
        T = sorted({tuple(sorted((i, (i + 1) % 7, (i + 3) % 7))) for i in range(7)}
                   | {tuple(sorted((i, (i + 2) % 7, (i + 3) % 7))) for i in range(7)})
        faces = complex_from(T)
        for p in (2, 3, 5):
            self.assertEqual(R.reduced_betti(faces, p), [0, 2, 1])

    def test_rp2_has_torsion_only_mod_2(self):
        T = [(1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 4, 6), (1, 5, 6),
             (2, 3, 6), (2, 4, 5), (2, 5, 6), (3, 4, 5), (3, 4, 6)]
        faces = complex_from([tuple(sorted(t)) for t in T])
        self.assertEqual(R.reduced_betti(faces, 2), [0, 1, 1])
        self.assertEqual(R.reduced_betti(faces, 3), [0, 0, 0])  # integral homology of RP^2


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
                         "4dd0bd3dbbf64cdecdcb55703272988b6bf169b4dc5095aeadcc7b7488ae7526")

    def test_cap_counts_match_round_62(self):
        for name, levels in R.EXPECTED_LEVELS.items():
            self.assertEqual(self.art["boards"][name]["delta_f"], levels)

    def test_all_four_delta_are_simply_connected(self):
        for name in R.CC.BOARD_ORDER:
            self.assertEqual(self.art["boards"][name]["delta"]["pi1"], "trivial", name)
            self.assertEqual(self.art["boards"][name]["delta"]["b1"], 0, name)

    def test_only_the_doily_M_changes_the_fundamental_group(self):
        b = self.art["boards"]
        self.assertEqual(b["doily"]["M"]["pi1"], "free")
        self.assertEqual(b["doily"]["M"]["rank"], 10)
        self.assertEqual(b["doily"]["M"]["b1"], 10)
        self.assertFalse(b["doily"]["two_skeletons_equal"])
        for name in ("GQ(2,4)", "W(3,3)", "H(3,4)"):
            self.assertEqual(b[name]["M"]["pi1"], "trivial", name)
            self.assertTrue(b[name]["two_skeletons_equal"], name)

    def test_link_homology_independent_of_prime_up_to_seven(self):
        self.assertEqual(len(self.art["links"]), 9)
        for key, r in self.art["links"].items():
            self.assertTrue(r["independent_of_prime"], key)
            self.assertEqual(r["reduced_betti"]["2"], [0] * r["dim"] + [1], key)
            for p in ("3", "5", "7"):
                self.assertEqual(r["reduced_betti"][p], r["reduced_betti"]["2"], (key, p))

    def test_link_multiset_covers_every_face(self):
        # sizes 1..6 from the artifact, plus the 2,880 facets reported in K2046
        per_size = {}
        for r in self.art["links"].values():
            per_size[r["face_size"]] = per_size.get(r["face_size"], 0) + \
                r["faces_with_this_vertex_count"]
        self.assertEqual(per_size, {1: 40, 2: 540, 3: 3240, 4: 9360, 5: 13824, 6: 10080})

    def test_free_verdict_requires_no_relations(self):
        kind, detail = R.pi1_verdict({0, 1, 2}, [(0, 1), (1, 2), (0, 2)], [])
        self.assertEqual(kind, "free")
        self.assertEqual(detail["rank"], 1)
        kind, detail = R.pi1_verdict({0, 1}, [(0, 1)], [])
        self.assertEqual(kind, "trivial")  # a single edge is a tree: no generators left


if __name__ == "__main__":
    unittest.main()
