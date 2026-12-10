"""Tests for round 75: the dual side of the cap complex.

Two kinds of test live here.

*Controls* pin the construction against facts known independently of it: the
doily is self-dual, so its two sides must be isomorphic as complexes; and the
dual of H(3,4) is GQ(2,4), so each must reproduce the other's saturation
spectrum.  A discrepancy on W(3,3) is only meaningful if these hold.

*Trap tests* pin the mistakes this round actually made or nearly made: a
boundary built with all +1 coefficients instead of (-1)^j, a conversion from
unreduced to reduced Betti numbers that shifts degrees, and a line count taken
to equal the point count (true only when s == t).

Everything here runs in seconds: the search whose answers are quoted lives in
run.py, and no test re-derives the 102,125-face board.
"""

import itertools
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dualside as D  # noqa: E402


class BoardTests(unittest.TestCase):
    def test_line_count_formula(self):
        # A GQ(s,t) has (t+1)(st+1) lines, which equals the point count only
        # for s == t.  The doily and W(3,3) are square; the other two are not.
        for name, s, t, _spec in D.POINT_BOARDS:
            d = D.dual_board(D.board(name))
            self.assertEqual(d["n"], (t + 1) * (s * t + 1), name)
            self.assertEqual(d["n"], len(D.line_masks(D.board(name))), name)

    def test_line_table_gate(self):
        # Where the builder carries an explicit line table, the clique
        # enumeration must reproduce it set for set.
        for name in ("W(3,3)", "H(3,4)"):
            b = D.board(name)
            self.assertIsNotNone(b.get("lines"), name)
            given = {frozenset(g) for g in b["lines"]}
            mine = {frozenset(D.mask_to_tuple(m)) for m in D.line_masks(b)}
            self.assertEqual(given, mine, name)

    def test_doily_lines_are_partitions(self):
        # The doily's points are the 2-subsets of a 6-set and its lines are the
        # 15 partitions of that set into 3 pairs.  Built here from scratch, not
        # from the board's own line table.
        index = {(a, b): i for i, (a, b) in
                 enumerate((a, b) for a in range(6) for b in range(a + 1, 6))}
        hand = set()
        for a, b in itertools.combinations(range(6), 2):
            rest = [x for x in range(6) if x not in (a, b)]
            # the three ways to split the remaining four elements into two pairs
            c = rest[0]
            for partner in (rest[1], rest[2], rest[3]):
                other = [x for x in rest if x not in (c, partner)]
                blocks = ((a, b), (c, partner), tuple(other))
                hand.add(frozenset(index[bl] for bl in blocks))
        self.assertEqual(len(hand), 15)
        got = {frozenset(D.mask_to_tuple(m)) for m in D.line_masks(D.board("doily"))}
        self.assertEqual(got, hand)

    def test_dual_is_strongly_regular(self):
        # The dual's point graph is SRG((t+1)(st+1), t(s+1), t-1, s+1).
        for name, s, t, _spec in D.POINT_BOARDS:
            d = D.dual_board(D.board(name))
            v, deg = d["n"], t * (s + 1)
            self.assertEqual(v, (t + 1) * (s * t + 1), name)
            adj = d["adj"]
            self.assertEqual(D.popcount(adj[0]), deg, name)
            lam = mu = None
            for x, y in itertools.combinations(range(v), 2):
                common = D.popcount(adj[x] & adj[y])
                if (adj[x] >> y) & 1:
                    lam = common
                else:
                    mu = common
                if lam is not None and mu is not None:
                    break
            self.assertEqual(lam, t - 1, name)
            self.assertEqual(mu, s + 1, name)

    def test_cliques_are_lines(self):
        # In a GQ, pairwise collinear points lie on one line, so the (s+1)-
        # cliques are exactly the lines -- this is what line_masks relies on.
        b = D.board("W(3,3)")
        for m in D.line_masks(b)[:50]:
            pts = D.mask_to_tuple(m)
            for x, y in itertools.combinations(pts, 2):
                self.assertTrue((b["adj"][x] >> y) & 1)


class EnumerationTests(unittest.TestCase):
    def brute_caps(self, adj, n, size):
        good = []
        for sub in itertools.combinations(range(n), size):
            if all(not (adj[a] >> b) & 1 for a, b in itertools.combinations(sub, 2)):
                good.append(sub)
        return set(good)

    def test_cap_enumeration_matches_brute_force(self):
        # The doily's dual has 15 vertices, so 2^15 subsets is exhaustive.
        d = D.dual_board(D.board("doily"))
        for size in range(1, 6):
            got, _ = D.LX.caps_of_size(d["adj"], d["n"], size)
            mine = {D.mask_to_tuple(m) for m in got}
            self.assertEqual(mine, self.brute_caps(d["adj"], d["n"], size), size)

    def test_ovoid_bound_is_attained_or_hollow(self):
        # cap_layers_to_top raises if no empty layer appears by st+1, so simply
        # running it is the check that no cap exceeds the ovoid bound.
        for name in ("doily", "W(3,3)"):
            d = D.dual_board(D.board(name))
            levels, alpha = D.cap_layers_to_top(d["adj"], d["n"], d["s"] * d["t"] + 1)
            self.assertLessEqual(alpha, d["s"] * d["t"] + 1)
            self.assertEqual(len(levels), alpha)

    def test_top_layer_census(self):
        # K1826/K1827 via K1716: the doily has 6 ovoids, W(3,3) has 36 spreads.
        self.assertEqual(len(D.cap_layers_to_top(
            D.dual_board(D.board("doily"))["adj"], 15, 5)[0][-1]), 6)
        d = D.dual_board(D.board("W(3,3)"))
        levels, alpha = D.cap_layers_to_top(d["adj"], d["n"], 10)
        self.assertEqual(alpha, 10)
        self.assertEqual(len(levels[-1]), 36)


class DualityTests(unittest.TestCase):
    def test_doily_is_self_dual_as_a_complex(self):
        b = D.board("doily")
        d = D.dual_board(b)
        lv_p, _ = D.cap_layers_to_top(b["adj"], b["n"], 5)
        lv_d, _ = D.cap_layers_to_top(d["adj"], d["n"], 5)
        self.assertEqual([len(x) for x in lv_p], [len(x) for x in lv_d])
        mapping = D.graph_isomorphism(D.one_skeleton(lv_p), D.one_skeleton(lv_d))
        self.assertIsNotNone(mapping)
        moved = {tuple(sorted(mapping[v] for v in f)) for lv in lv_p for f in lv}
        self.assertEqual(moved, {f for lv in lv_d for f in lv})

    def test_gq24_and_h34_are_dual(self):
        # Each side's f-vector must be the other side's saturation spectrum.
        specs = {e[0]: e[3] for e in D.POINT_BOARDS}
        for a, b_ in (("GQ(2,4)", "H(3,4)"), ("H(3,4)", "GQ(2,4)")):
            d = D.dual_board(D.board(a))
            levels, _ = D.cap_layers_to_top(d["adj"], d["n"], d["s"] * d["t"] + 1)
            self.assertEqual([len(x) for x in levels], specs[b_], a)

    def test_w33_sides_are_not_isomorphic(self):
        # Same 40 vertices, same SRG parameters (40,12,2,4) on the point side of
        # each, different complexes.
        b = D.board("W(3,3)")
        d = D.dual_board(b)
        lv_p, _ = D.cap_layers_to_top(b["adj"], 40, 10)
        lv_d, _ = D.cap_layers_to_top(d["adj"], 40, 10)
        self.assertEqual(len(lv_p), 7)
        self.assertEqual(len(lv_d), 10)
        self.assertNotEqual([len(x) for x in lv_p], [len(x) for x in lv_d])


class HomologyTests(unittest.TestCase):
    def tetrahedron(self):
        tris = [t for t in itertools.combinations(range(4), 3)]
        levels = [sorted((v,) for v in range(4)),
                  sorted(itertools.combinations(range(4), 2)),
                  sorted(tris)]
        return levels

    def test_tetrahedron_is_a_sphere(self):
        red = D.reduced_betti_f2(self.tetrahedron())
        self.assertEqual(red, [0, 0, 1])

    def test_rank_matches_dense_elimination(self):
        # Round 70's lesson: never trust a sparse rank that was not calibrated.
        rnd = random.Random(75)
        for p in (2, 3, 5, 7):
            for _trial in range(40):
                rows, cols = rnd.randint(1, 6), rnd.randint(1, 6)
                dense = [[rnd.randrange(p) for _ in range(cols)] for _ in range(rows)]
                sparse = [{c: dense[r][c] for c in range(cols) if dense[r][c]}
                          for r in range(rows)]
                self.assertEqual(D.CC.rank_mod_p(sparse, p), dense_rank(dense, p), p)

    def test_signs_matter(self):
        # With all +1 coefficients the putative boundary of the tetrahedron has
        # d^2 != 0 and its "rank" is wrong.  This is the defect the signed
        # routine exists to avoid, pinned so it cannot come back silently.
        levels = self.tetrahedron()
        signed = D.boundary_ranks_mod(levels, 3)
        self.assertEqual(signed[1], 3)
        self.assertEqual(signed[2], 3)
        f = levels[2][0]
        unsigned_col = {levels[1].index(f[:j] + f[j + 1:]): 1 for j in range(3)}
        self.assertEqual(len(unsigned_col), 3)

    def test_euler_agrees_two_ways(self):
        for name in ("doily", "W(3,3)"):
            d = D.dual_board(D.board(name))
            levels, _ = D.cap_layers_to_top(d["adj"], d["n"], d["s"] * d["t"] + 1)
            red = D.reduced_betti_f2(levels)
            self.assertEqual(D.euler_from_faces(levels), D.euler_from_betti(red) + 1, name)

    def test_w33_dual_homology_is_one_degree(self):
        # The headline of the round: the dual of W(3,3) has homology in degree 4
        # only, whereas the point side has three nonzero Betti numbers.
        d = D.dual_board(D.board("W(3,3)"))
        levels, _ = D.cap_layers_to_top(d["adj"], d["n"], 10)
        red = D.reduced_betti_f2(levels)
        self.assertEqual(red, [0, 0, 0, 0, 282, 0, 0, 0, 0, 0])
        for p in (3, 5):
            self.assertEqual(D.reduced_betti_mod(levels, p), red, p)


class NerveAndPi1Tests(unittest.TestCase):
    def test_nerve_lemma_on_w33_dual(self):
        # The 10-dimensional subcomplex generated by the 36 spreads and its
        # 36-vertex nerve have the same homology.  This is the nerve lemma
        # applied to a case small enough to check both ways.
        d = D.dual_board(D.board("W(3,3)"))
        levels, _ = D.cap_layers_to_top(d["adj"], d["n"], 10)
        tops = levels[-1]
        direct = D.reduced_betti_f2(D.subcomplex_generated(tops))
        nerve, widest = D.nerve_faces(tops)
        self.assertEqual(widest, 9)
        self.assertIsNotNone(nerve)
        trim = lambda r: r[:len(r) - sum(1 for x in reversed(r) if x == 0) or 1]
        self.assertEqual(trim(D.reduced_betti_f2(nerve)), trim(direct))
        self.assertEqual(direct[:2], [0, 0])
        self.assertTrue(any(direct))

    def test_nerve_refuses_when_too_wide(self):
        # The width is measured before the enumeration, not after.
        d = D.dual_board(D.board("GQ(2,4)"))
        levels, _ = D.cap_layers_to_top(d["adj"], d["n"], 9)
        nerve, widest = D.nerve_faces(levels[-1], widest_cap=8)
        self.assertIsNone(nerve)
        self.assertGreater(widest, 8)

    def test_pi1_sphere_is_trivial(self):
        levels = [[(0,), (1,), (2,), (3,)],
                  sorted(itertools.combinations(range(4), 2)),
                  sorted(itertools.combinations(range(4), 3))]
        status, gens, rels, _longest = D.pi1_status(levels, max_len=10_000)
        self.assertEqual((status, gens, rels), ("trivial", 0, 0))

    def test_pi1_free_group_branch(self):
        # A 3-cycle graph: 3 vertices, 3 edges, no triangles -> <g | > = Z.
        levels = [[(0,), (1,), (2,)],
                  [(0, 1), (0, 2), (1, 2)]]
        status, gens, rels, _longest = D.pi1_status(levels, max_len=10_000)
        self.assertEqual(status, "stalled")
        self.assertEqual((gens, rels), (1, 0))

    def test_pi1_sees_a_relation(self):
        # A solid triangle (2-simplex) is contractible: the loop is filled.
        levels = [[(0,), (1,), (2,)], [(0, 1), (0, 2), (1, 2)], [(0, 1, 2)]]
        status, gens, rels, _longest = D.pi1_status(levels, max_len=10_000)
        self.assertEqual((status, gens, rels), ("trivial", 0, 0))


def dense_rank(matrix, p):
    rows = [list(r) for r in matrix]
    n_rows, n_cols = len(rows), len(rows[0])
    rank = 0
    for col in range(n_cols):
        pivot = next((r for r in range(rank, n_rows) if rows[r][col] % p), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][col], -1, p)
        rows[rank] = [(x * inv) % p for x in rows[rank]]
        for r in range(n_rows):
            if r != rank and rows[r][col] % p:
                f = rows[r][col]
                rows[r] = [(a - f * b) % p for a, b in zip(rows[r], rows[rank])]
        rank += 1
    return rank


class StructureTests(unittest.TestCase):
    def test_pseudomanifold_detects_a_fan(self):
        # An open fan: the middle ridge lies in two facets, the outer ones in
        # one, so it is not a pseudomanifold even though it is pure.
        levels = [[(0,), (1,), (2,), (3,)],
                  [(0, 1), (1, 2), (2, 3)],
                  [(0, 1, 2), (1, 2, 3)]]
        self.assertTrue(D.is_pure(levels))
        self.assertFalse(D.is_pseudomanifold(levels))
        self.assertEqual(D.dual_graph_components(levels), 1)

    def test_dual_graph_components_counts_right(self):
        # Two disjoint triangles: two facets, two components.
        levels = [[(0,), (1,), (2,), (3,), (4,), (5,)],
                  [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)],
                  [(0, 1, 2), (3, 4, 5)]]
        self.assertEqual(D.dual_graph_components(levels), 2)

    def test_graph_isomorphism_round_trip(self):
        a = [0b110, 0b101, 0b011]
        self.assertIsNotNone(D.graph_isomorphism(a, a))
        self.assertIsNone(D.graph_isomorphism(a, [0] * 3))


if __name__ == "__main__":
    unittest.main()
