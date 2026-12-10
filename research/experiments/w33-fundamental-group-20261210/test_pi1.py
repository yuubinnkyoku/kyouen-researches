"""Tests for the fundamental-group round: Tietze calibration (both directions), the
W(3,3) gates, the pinned link table, and the artifact hash."""

import hashlib
import itertools
import json
import os
import unittest

import pi1
import w33

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "fundamental.json")

TETRA_V = [0, 1, 2, 3]
TETRA_E = list(itertools.combinations(TETRA_V, 2))
TETRA_T = list(itertools.combinations(TETRA_V, 3))

TORUS_T = sorted({tuple(sorted((i, (i + 1) % 7, (i + 3) % 7))) for i in range(7)})
TORUS_E = sorted({tuple(sorted(e)) for t in TORUS_T for e in itertools.combinations(t, 2)})

RP2_T = sorted(tuple(sorted(t)) for t in [
    (1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 4, 6), (1, 5, 6),
    (2, 3, 6), (2, 4, 5), (2, 5, 6), (3, 4, 5), (3, 4, 6)])
RP2_E = sorted({tuple(sorted(e)) for t in RP2_T for e in itertools.combinations(t, 2)})
RP2_V = sorted({x for t in RP2_T for x in t})

SUSP_T = sorted(set(RP2_T)
                | {tuple(sorted((7, a, b))) for a, b in RP2_E}
                | {tuple(sorted((8, a, b))) for a, b in RP2_E})
SUSP_E = sorted({tuple(sorted(e)) for t in SUSP_T for e in itertools.combinations(t, 2)})

# octahedron = suspension of a 4-cycle
OCTA_V = list(range(6))
# octahedron: all pairs except the three antipodal ones
OCTA_E = sorted({tuple(sorted(e)) for e in itertools.combinations(OCTA_V, 2)
                 if e not in ((0, 1), (2, 3), (4, 5))})
OCTA_T = sorted({tuple(sorted(t)) for t in [
    (0, 2, 4), (0, 4, 3), (0, 3, 5), (0, 5, 2), (2, 4, 1), (4, 3, 1), (3, 5, 1), (5, 2, 1)]})


class TestTietzeCalibration(unittest.TestCase):
    """The machine must answer correctly on complexes whose pi_1 is known both ways."""

    def test_sphere_boundaries_are_trivial(self):
        self.assertEqual(pi1.fundamental_group_status(TETRA_V, TETRA_E, TETRA_T)[0], "trivial")
        v = list(range(5))
        self.assertEqual(pi1.fundamental_group_status(
            v, list(itertools.combinations(v, 2)), list(itertools.combinations(v, 3)))[0],
            "trivial")

    def test_octahedron_suspension_is_trivial(self):
        self.assertEqual(pi1.fundamental_group_status(OCTA_V, OCTA_E, OCTA_T)[0], "trivial")

    def test_suspension_of_rp2_is_trivial(self):
        # pi_1 of a suspension vanishes, but the 2-skeleton is far from a simplex
        self.assertEqual(len(SUSP_E), 27)
        self.assertEqual(len(SUSP_T), 40)
        self.assertEqual(pi1.fundamental_group_status(RP2_V + [7, 8], SUSP_E, SUSP_T)[0],
                         "trivial")

    def test_torus_stalls(self):
        status, live, _rels, _lw = pi1.fundamental_group_status(list(range(7)), TORUS_E, TORUS_T)
        self.assertEqual(status, "stalled")
        self.assertGreater(live, 0)

    def test_rp2_stalls(self):
        # pi_1 = Z/2: no elimination sequence may ever report "trivial"
        self.assertEqual(pi1.fundamental_group_status(RP2_V, RP2_E, RP2_T)[0], "stalled")

    def test_circle_stalls(self):
        self.assertEqual(pi1.fundamental_group_status(
            [0, 1, 2], [(0, 1), (1, 2), (0, 2)], [])[0], "stalled")

    def test_pendant_edge_on_a_cycle_stalls(self):
        # pi_1 = Z: a 3-cycle with a pendant edge
        self.assertEqual(pi1.fundamental_group_status(
            [0, 1, 2, 3], [(0, 1), (1, 2), (0, 2), (0, 3)], [])[0], "stalled")

    def test_abstract_presentations(self):
        self.assertEqual(pi1.tietze(1, [(1,)])[0], "trivial")
        self.assertEqual(pi1.tietze(2, [(1, 2), (2,)])[0], "trivial")
        self.assertEqual(pi1.tietze(1, [(1, 1, 1)])[0], "stalled")      # Z/3
        self.assertEqual(pi1.tietze(2, [(1, 2)])[0], "stalled")          # Z
        self.assertEqual(pi1.tietze(2, [(1, 2, -1, -2)])[0], "stalled")  # Z^2

    def test_certificate_is_stable_and_counts_substitutions(self):
        out = pi1.tietze_certificate(2, [(1, 2), (2,)])
        self.assertEqual(out[0], "trivial")
        self.assertEqual(out[5], 2)
        self.assertEqual(out[4], pi1.tietze_certificate(2, [(1, 2), (2,)])[4])
        self.assertEqual(len(out[4]), 64)


class TestW33Gates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pts = w33.points()
        cls.lines = w33.lines(cls.pts)
        cls.caps = w33.enumerate_caps(cls.pts)
        cls.by = {}
        for c in cls.caps:
            cls.by.setdefault(len(c), []).append(c)
        cls.maximal = w33.maximal_caps(cls.caps)
        cls.trapped = [c for c in cls.maximal if len(c) == 4]
        cls.M = w33.M_faces(cls.caps, cls.trapped)
        cls.Mfac = w33.facets(cls.M)

    def test_points_and_lines(self):
        self.assertEqual(len(self.pts), 40)
        self.assertEqual(len(set(self.pts)), 40)
        self.assertEqual(len(self.lines), 40)
        self.assertTrue(all(len(l) == 4 for l in self.lines))
        # W(3,3) is self-dual: as many lines as points
        self.assertEqual(len(self.lines), len(self.pts))
        # every point lies on exactly four lines, every line is a clique of the form
        for p in range(40):
            self.assertEqual(sum(1 for l in self.lines if p in l), 4)

    def test_cap_counts(self):
        self.assertEqual(len(self.caps), 40054)
        self.assertEqual([len(self.by[k]) for k in range(1, 8)],
                         [40, 540, 3240, 9450, 13824, 10080, 2880])

    def test_maximal_caps(self):
        self.assertEqual(len(self.maximal), 2970)
        self.assertEqual(sorted(len(c) for c in self.maximal), sorted([4] * 90 + [7] * 2880))

    def test_M_is_delta_minus_ninety(self):
        self.assertEqual(len(self.M), 39964)
        self.assertEqual(len(self.Mfac), 2880)
        self.assertTrue(all(len(f) == 7 for f in self.Mfac))
        self.assertEqual(set(self.M), set(self.caps) - set(self.trapped))

    def test_trapped_caps_have_no_five_cap(self):
        self.assertEqual(len(self.trapped), 90)
        for t in self.trapped:
            self.assertFalse(any(set(t) < set(c) for c in self.by[5]))

    def test_layer4_spectrum_matches_K1890(self):
        # n_4 = number of maximal caps (7-caps) containing a 4-cap: 8, 12, or 0 (trapped)
        counts = {}
        for c in self.by[4]:
            n = sum(1 for f in self.Mfac if set(c) <= set(f))
            counts[n] = counts.get(n, 0) + 1
        counts[0] = sum(1 for c in self.trapped)
        self.assertEqual(counts, {8: 2880, 12: 6480, 0: 90})


class TestPublished(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(ARTIFACT, encoding="utf-8") as fh:
            cls.text = fh.read()
        cls.art = json.loads(cls.text)

    def test_pi1_of_M_is_trivial(self):
        pm = self.art["pi1_M"]
        self.assertEqual(pm["status"], "trivial")
        self.assertEqual((pm["generators"], pm["relations"], pm["tree_edges"]), (501, 3240, 39))
        self.assertEqual(pm["b1_from_boundary"], 0)
        self.assertEqual(pm["b1_from_presentation"], 0)
        self.assertEqual(pm["substitutions"], 501)
        self.assertEqual(pm["max_word_length"], 733)
        self.assertEqual(pm["certificate_sha256"],
                         "9f0c7540d1df1526b1111b3a60e2d61c4b2b69b1c08cb7ca6a4aa0624097a7d5")

    def test_link_table_pinned(self):
        rows = [(r["face_size"], r["dim"], r["multiplicity"], tuple(r["f_vector"]))
                for r in self.art["links"]]
        self.assertEqual(rows, [
            (1, 5, 40, (27, 243, 936, 1728, 1512, 504)),
            (2, 4, 540, (18, 104, 256, 280, 112)),
            (3, 3, 360, (8, 24, 32, 16)),
            (3, 3, 2880, (12, 45, 66, 33)),
            (4, 2, 2880, (6, 12, 8)),
            (4, 2, 6480, (8, 18, 12)),
            (5, 1, 8640, (4, 4)),
            (5, 1, 5184, (5, 5)),
            (6, 0, 8640, (2,)),
            (6, 0, 1440, (2,)),
        ])

    def test_multiplicities_cover_every_face(self):
        for s in range(1, 7):
            total = sum(r["multiplicity"] for r in self.art["links"] if r["face_size"] == s)
            self.assertEqual(total, self.art["gates"]["M_faces_by_size"][str(s)])

    def test_every_link_is_a_homotopy_sphere(self):
        for r in self.art["links"]:
            self.assertTrue(r["homotopy_sphere"], r)
            self.assertEqual(r["betti_f2"], [0] * r["dim"] + [1])
            if r["dim"] >= 2:
                self.assertEqual(r["pi1_status"], "trivial")
                self.assertEqual(r["pi1_generators_left"], 0)

    def test_vertex_link_matches_K2033(self):
        v = [r for r in self.art["links"] if r["face_size"] == 1][0]
        self.assertEqual(tuple(v["f_vector"]), (27, 243, 936, 1728, 1512, 504))
        self.assertEqual(v["two_skeleton"], [27, 243, 936])

    def test_artifact_is_canonical_and_self_consistent(self):
        self.assertNotIn("seconds", self.art)
        self.assertEqual(self.text, json.dumps(self.art, sort_keys=True, indent=1,
                                               ensure_ascii=False) + "\n")
        self.assertEqual(hashlib.sha256(self.text.encode("utf-8")).hexdigest(),
                         "07c9707781074200ad7c04be3f5d93931089bba7e53aa2795181abf85cf38fff")

    def test_conclusion_flags(self):
        c = self.art["conclusion"]
        self.assertTrue(c["pi1_M_trivial"])
        self.assertTrue(c["all_links_homotopy_spheres"])
        self.assertEqual(c["link_orbits"], 10)
        self.assertEqual(c["distinct_f_vectors"], 9)


def _dfs_tree(n_vertices, edges):
    adj = {v: [] for v in range(n_vertices)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    tree = set()
    stack = [(0, iter(sorted(adj[0])))]
    while stack:
        v, it = stack[-1]
        for w in it:
            if w not in seen:
                seen.add(w)
                tree.add((v, w) if v < w else (w, v))
                stack.append((w, iter(sorted(adj[w]))))
                break
        else:
            stack.pop()
    return tree


class TestTreeIndependence(unittest.TestCase):
    """The verdict must not depend on the spanning tree used for the presentation."""

    def test_vertex_link_verdict_is_tree_independent(self):
        caps = w33.enumerate_caps(w33.points())
        trapped = [c for c in w33.maximal_caps(caps) if len(c) == 4]
        Mfac = w33.facets(w33.M_faces(caps, trapped))
        F = (0,)
        fs = {tuple(x for x in Q if x not in set(F)) for Q in Mfac if set(F) <= set(Q)}
        V, E, T = pi1.skeleton_2(w33.faces_of(fs))
        labels = {v: i for i, v in enumerate(sorted(V))}
        ed = [(labels[u], labels[v]) for u, v in E]
        tr = [(labels[a], labels[b], labels[c]) for a, b, c in T]
        for tree in (None, _dfs_tree(len(labels), ed)):
            n, rels, tree_used = pi1.presentation(len(labels), ed, tr, tree=tree)
            self.assertEqual(pi1.tietze(n, rels)[0], "trivial")
            self.assertEqual(len(tree_used), len(labels) - 1)

    def test_M_verdict_depends_on_the_tree_and_that_is_pinned(self):
        # The edge-path group does not depend on the maximal tree, so both presentations
        # present the same group.  The greedy eliminator nevertheless proves triviality
        # for the BFS tree and stalls for a DFS tree: a stall is never evidence of
        # nontriviality, and the published claim rests on the certificate alone.
        caps = w33.enumerate_caps(w33.points())
        by = {}
        for c in caps:
            by.setdefault(len(c), []).append(c)
        V, E, T = set(range(40)), set(by[2]), set(by[3])
        statuses = []
        for tree in (None, _dfs_tree(40, E)):
            n, rels, _ = pi1.presentation(40, E, T, tree=tree)
            statuses.append(pi1.tietze(n, rels)[0])
        self.assertEqual(statuses, ["trivial", "stalled"])


class TestLinkTypesByDirectConstruction(unittest.TestCase):
    """Rebuild two link types from their facets without going through run.py."""

    def test_triangle_links_are_spheres_of_two_sizes(self):
        caps = w33.enumerate_caps(w33.points())
        trapped = [c for c in w33.maximal_caps(caps) if len(c) == 4]
        M = w33.M_faces(caps, trapped)
        Mfac = w33.facets(M)
        sizes = {}
        for F in [c for c in M if len(c) == 3]:
            fs = {tuple(x for x in Q if x not in set(F)) for Q in Mfac if set(F) <= set(Q)}
            faces = w33.faces_of(fs)
            sizes[len({x for f in faces for x in f})] = sizes.get(
                len({x for f in faces for x in f}), 0) + 1
            self.assertEqual(max(len(f) for f in faces), 4)
        self.assertEqual(sizes, {8: 360, 12: 2880})

    def test_the_360_are_exactly_the_triangles_inside_trapped_caps(self):
        caps = w33.enumerate_caps(w33.points())
        trapped = [c for c in w33.maximal_caps(caps) if len(c) == 4]
        inside = set()
        for t in trapped:
            inside.update(w33._subsets(t, 3))
        self.assertEqual(len(inside), 360)
        M = set(w33.M_faces(caps, trapped))
        Mfac = w33.facets(M)
        for F in [c for c in M if len(c) == 3]:
            fs = {tuple(x for x in Q if x not in set(F)) for Q in Mfac if set(F) <= set(Q)}
            nv = len({x for f in w33.faces_of(fs) for x in f})
            self.assertEqual(nv == 8, F in inside, F)


if __name__ == "__main__":
    unittest.main()
