"""Tests for the flag closure of the maximum-cap complex (round 111).

The driver module is named by ``FLAG_MODULE`` (default ``run``) so that
``mutate.py`` can re-run the same tests against a gutted copy and check that every
gate is actually driven.
"""
import importlib
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RUN = importlib.import_module(os.environ.get("FLAG_MODULE", "run"))
LK = RUN.LK

_CENSUS = {}
_BOARDS = {}


def results():
    """The census, computed once for the whole session."""
    if not _CENSUS:
        for name in RUN.BOARDS:
            _CENSUS[name] = RUN.analyse(name)
    return _CENSUS


def board(name):
    """Board data, computed once."""
    if name not in _BOARDS:
        _BOARDS[name] = LK.board_faces(name)
    return _BOARDS[name]


class TestEnumeration(unittest.TestCase):
    def test_skeleton_takes_edges_from_level_1(self):
        """``levels[k]`` holds faces of size ``k+1``, so edges are ``levels[1]``.

        A complex with one triangle only: the 1-skeleton is the 3-cycle.  Reading
        ``levels[2]`` instead would give no edges at all, which is the defect this
        test exists to pin.
        """
        levels = [[0b111], [0b011, 0b101, 0b110], [0b111]]
        adj, vertices = RUN.skeleton(levels, 3)
        self.assertEqual(vertices, 0b111)
        self.assertEqual(adj, [0b110, 0b101, 0b011])

    def test_skeleton_of_a_single_triangle_used_to_be_empty(self):
        levels = [[0b111], [], []]
        adj, _ = RUN.skeleton(levels, 3)
        self.assertEqual(adj, [0, 0, 0])

    def test_maximal_cliques_matches_brute_force(self):
        rng = random.Random(20261216)
        for trial in range(60):
            n = rng.randint(1, 9)
            adj = [0] * n
            for u in range(n):
                for v in range(u + 1, n):
                    if rng.random() < 0.45:
                        adj[u] |= 1 << v
                        adj[v] |= 1 << u
            found = {mask for mask in RUN.maximal_cliques(adj, (1 << n) - 1)}
            expected = set()
            for mask in range(1, 1 << n):
                vertices = [u for u in range(n) if mask >> u & 1]
                clique = all(adj[u] >> v & 1 for position, u in enumerate(vertices)
                             for v in vertices[position + 1:])
                if not clique:
                    continue
                # extendable exactly when some vertex outside the mask is adjacent
                # to all of it; an isolated vertex has no such witness, so it stays
                # a maximal clique.
                if any(w not in vertices and adj[w] & mask == mask for w in range(n)):
                    continue
                expected.add(mask)
            self.assertEqual(found, expected, "trial %d, adj=%r" % (trial, adj))

    def test_maximal_cliques_known_graphs(self):
        # a 4-cycle: the two diagonals are not edges, so the maximal cliques are the edges
        adj = [0] * 4
        edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        found = {mask for mask in RUN.maximal_cliques(adj, 0b1111)}
        self.assertEqual(found, {(1 << u) | (1 << v) for u, v in edges})
        # complete graph on 5 vertices
        adj = [0] * 5
        for u in range(5):
            for v in range(5):
                if u != v:
                    adj[u] |= 1 << v
        self.assertEqual(RUN.maximal_cliques(adj, 0b11111), [0b11111])

    def test_is_maximal_cap_hand_example(self):
        """On the doily: a maximum cap is a maximal cap, and a 2-cap extends."""
        data = board("doily")
        n, alpha = data["n"], data["alpha"]
        delta = data["delta"]
        faces = RUN.face_set(delta)
        maximum = data["maxcaps"][0]
        self.assertEqual(maximum.bit_count(), alpha)
        self.assertTrue(RUN.is_maximal_cap(maximum, faces, n))
        pair = delta[1][0]
        self.assertEqual(pair.bit_count(), 2)
        self.assertFalse(RUN.is_maximal_cap(pair, faces, n))
        # an artificial face set with no extension: {0,1} alone is maximal
        self.assertTrue(RUN.is_maximal_cap(0b11, {0b11}, 4))
        self.assertFalse(RUN.is_maximal_cap(0b11, {0b11, 0b111}, 4))


class TestCensus(unittest.TestCase):
    def test_sandwich_on_all_boards(self):
        for name, entry in results().items():
            with self.subTest(board=name):
                self.assertTrue(entry["M_inside_F"], name)
                self.assertTrue(entry["F_inside_delta"], name)
                self.assertTrue(entry["skel1_M_equals_skel1_delta"], name)
                self.assertTrue(entry["F_equals_delta"], name)

    def test_M_is_not_flag_anywhere(self):
        for name, entry in results().items():
            with self.subTest(board=name):
                self.assertFalse(entry["M_is_flag"], name)
                self.assertGreater(entry["defect_cliques"], 0, name)
                self.assertLess(entry["faces_M"], entry["faces_F"], name)

    def test_defect_is_the_maximal_non_maximum_caps(self):
        for name, entry in results().items():
            with self.subTest(board=name):
                self.assertTrue(entry["defect_are_maximal_non_maximum_caps"], name)
                self.assertTrue(entry["every_maximum_cap_is_a_maximal_clique"], name)

    def test_witnesses_are_caps_outside_M(self):
        for name, entry in results().items():
            with self.subTest(board=name):
                data = board(name)
                faces = RUN.face_set(data["delta"])
                witness = entry["witness"]
                mask = 0
                for vertex in witness["vertices"]:
                    mask |= 1 << vertex
                self.assertEqual(mask.bit_count(), witness["size"])
                self.assertIn(mask, faces)
                self.assertNotIn(mask, RUN.face_set(data["M"]))

    def test_published_counts(self):
        """Rows that a prior item pins: W(3,3) 90 four-caps and 2,970 facets."""
        w33 = results()["W(3,3)"]
        self.assertEqual(w33["defect_by_size"], {"4": 90})
        self.assertEqual(w33["maximal_cliques_of_skel1_M"], 2970)
        self.assertEqual(w33["maximum_caps"], 2880)
        self.assertEqual(len(board("W(3,3)")["delta"][1]), 540)
        self.assertEqual(results()["doily"]["defect_by_size"], {"3": 20})
        self.assertEqual(results()["GQ(2,4)"]["defect_by_size"], {"5": 216})
        self.assertEqual(results()["H(3,4)"]["defect_by_size"], {"5": 216, "7": 4320})

    def test_betti_of_F_equals_betti_of_delta(self):
        for name, entry in results().items():
            with self.subTest(board=name):
                self.assertEqual(entry["betti_f2_F"], entry["betti_f2_delta"], name)

    def test_M_betti_differs_from_delta(self):
        """The closure is not homologically invisible: each M differs from Delta."""
        differing = [name for name, entry in results().items()
                     if entry["betti_f2_M"] != entry["betti_f2_delta"]]
        self.assertEqual(sorted(differing), sorted(RUN.BOARDS))

    def test_w33_M_has_cp3_betti(self):
        """External gate: H_*(M(W(3,3));F_2) is CP^3's (K2033/K2094)."""
        self.assertEqual(results()["W(3,3)"]["betti_f2_M"], [1, 0, 1, 0, 1, 0, 1])


class TestHypothesis(unittest.TestCase):
    def test_hypothesis_is_essential_c6(self):
        """``muse-ember-1.1-free``'s C_6 model: M flag without the skeleton hypothesis.

        Collinearity graph C_6 on six points, caps = independent sets, so
        ``Delta`` is the clique complex of the complement.  Then ``M`` is two
        disjoint triangles, hence flag, while ``{0,3}`` is a maximal cap of size
        2 that is contained in no maximum cap.
        """
        n = 6
        col = [0] * n
        for u in range(n):
            for v in ((u + 1) % n, (u - 1) % n):
                col[u] |= 1 << v
        full = (1 << n) - 1
        noncol = [~col[u] & full & ~(1 << u) for u in range(n)]
        delta = LK.clique_complex(full, noncol)
        faces = RUN.face_set(delta)
        alpha = max(face.bit_count() for face in faces)
        maxcaps = sorted(face for face in faces if face.bit_count() == alpha)
        self.assertEqual(alpha, 3)
        self.assertEqual(maxcaps, [0b010101, 0b101010])
        M = LK.generated_complex(maxcaps)
        m_faces = RUN.face_set(M)
        adj_m, verts_m = RUN.skeleton(M, n)
        adj_d, _ = RUN.skeleton(delta, n)
        defect = [c for c in RUN.maximal_cliques(adj_m, verts_m) if c not in m_faces]
        # M is flag although a non-maximum maximal cap exists
        self.assertEqual(defect, [])
        self.assertNotEqual(adj_m, adj_d)
        self.assertNotEqual(RUN.face_set(LK.clique_complex(verts_m, adj_m)), faces)
        # {0,3} is a maximal cap, not maximum, and trapped
        pair = 0b1001
        self.assertIn(pair, faces)
        self.assertNotIn(pair, m_faces)
        self.assertTrue(RUN.is_maximal_cap(pair, faces, n))
        self.assertLess(pair.bit_count(), alpha)


class TestArtifact(unittest.TestCase):
    def test_artifact_matches_a_fresh_run(self):
        path = os.path.join(HERE, "output", "flagclosure.json")
        with open(path, encoding="utf-8") as handle:
            stored = json.load(handle)
        self.assertEqual(stored["round"], 111)
        for entry in stored["boards"]:
            fresh = results()[entry["board"]]
            for key in ("defect_cliques", "faces_F", "faces_delta", "M_is_flag",
                        "skel1_M_equals_skel1_delta", "F_equals_delta"):
                self.assertEqual(entry[key], fresh[key],
                                 "%s %s" % (entry["board"], key))


if __name__ == "__main__":
    unittest.main()
