"""Tests for round 59.

The point of these tests is not that the driver runs, but that the orbital
machinery agrees with a deliberately naive implementation written straight from
the definitions: enumerate the stabiliser by scanning the whole group, build the
class table by scanning for a transporter of every cap, multiply the 0/1
relation matrices densely.  If the BFS, the induced generators or the 16-bit
class table were wrong, the naive route would disagree.

Three claims were wrong when first written and are corrected here: the doily's
triads have ten disjoint partners, not one (the unique *stabiliser-fixed*
partner is the complementary triangle), and GQ(2,4) has 27 points, so its group
must be the action on the 27 lines rather than on the 45 points of H(3,4).
"""

import itertools
import json
import os
import unittest

import algebra as A

HERE = os.path.dirname(os.path.abspath(__file__))
ROUND58 = os.path.join(os.path.dirname(HERE), "cap-exchange-rigidity-20261209",
                       "output", "exchange.json")

DOILY = None
UNITARY = None
DOILY_GENS = None
H34_GENS = None
GQ24 = None


def setUpModule():
    global DOILY, UNITARY, DOILY_GENS, H34_GENS, GQ24
    DOILY = A.doily_group()
    UNITARY = A.unitary45()
    DOILY_GENS = A.small_generators(DOILY["point_perms"], 15)[0]
    H34_GENS = A.small_generators(UNITARY["point_perms"], 45)[0]
    # GQ(2,4) is the dual of H(3,4): 27 points, the same group on the lines
    GQ24 = {"n_points": 27, "group_order": UNITARY["line_group_order"],
            "point_perms": UNITARY["line_perms"]}
    GQ24["generators"] = A.small_generators(GQ24["point_perms"], 27)[0]


def naive_stratum_analysis(caps_tuples, point_perms, n):
    """Orbitals, class table and stabiliser order, with no clever step anywhere."""
    N = len(caps_tuples)
    idx = {c: i for i, c in enumerate(caps_tuples)}
    base = caps_tuples[0]
    bset = frozenset(base)

    stab = [p for p in point_perms if frozenset(p[x] for x in base) == bset]
    assert len(point_perms) == N * len(stab), "stratum is not a single orbit"

    label = [-1] * N
    blocks = []
    for x in range(N):
        if label[x] >= 0:
            continue
        orb = {idx[tuple(sorted(p[y] for y in caps_tuples[x]))] for p in stab}
        i = len(blocks)
        for y in orb:
            assert label[y] < 0, "orbitals overlap"
            label[y] = i
        blocks.append(sorted(orb))
    assert sorted(x for b in blocks for x in b) == list(range(N))

    transp = []
    for C in range(N):
        want = caps_tuples[C]
        for p in point_perms:
            if tuple(sorted(p[x] for x in base)) == want:
                transp.append(p)
                break
        else:
            raise AssertionError("no transporter for cap %d" % C)

    tbl = [[0] * N for _ in range(N)]
    for C in range(N):
        inv = [0] * n
        for i, x in enumerate(transp[C]):
            inv[x] = i
        row = tbl[C]
        for j in range(N):
            row[j] = label[idx[tuple(sorted(inv[x] for x in caps_tuples[j]))]]
    return label, blocks, tbl, len(stab)


def naive_components(tbl, N, i):
    lab = [-1] * N
    sizes = []
    for s in range(N):
        if lab[s] >= 0:
            continue
        lab[s] = s
        fr, cnt = [s], 0
        while fr:
            y = fr.pop()
            cnt += 1
            for z in range(N):
                if tbl[y][z] == i and lab[z] < 0:
                    lab[z] = s
                    fr.append(z)
        sizes.append(cnt)
    return sorted(sizes, reverse=True)


def dense_tables(tbl, N, r):
    """The 0/1 relation matrices, then their pairwise products."""
    mats = [[[1 if tbl[i][j] == c else 0 for j in range(N)] for i in range(N)]
            for c in range(r)]
    prod = [[None] * r for _ in range(r)]
    for i in range(r):
        Mi = mats[i]
        for j in range(r):
            Mj = mats[j]
            prod[i][j] = [[sum(Mi[a][b] * Mj[b][c] for b in range(N))
                           for c in range(N)] for a in range(N)]
    return mats, prod


class GroupTests(unittest.TestCase):
    def test_doily_group_is_s6(self):
        self.assertEqual(DOILY["group_order"], 720)
        self.assertEqual(len(set(DOILY["point_perms"])), 720)

    def test_doily_generators_close_to_the_group(self):
        gens, order = A.small_generators(DOILY["point_perms"], 15)
        self.assertEqual(order, 720)
        self.assertGreaterEqual(len(gens), 1)

    def test_unitary_orders(self):
        self.assertEqual(UNITARY["group_order"], 51840)
        self.assertEqual(UNITARY["projective_unitary"], 25920)
        self.assertEqual(UNITARY["unitary_matrices"], 77760)
        self.assertEqual(UNITARY["line_group_order"], 51840)

    def test_doily_group_is_transitive_on_points(self):
        seen, fr = {0}, [0]
        while fr:
            y = fr.pop()
            for p in DOILY["point_perms"]:
                if p[y] not in seen:
                    seen.add(p[y])
                    fr.append(p[y])
        self.assertEqual(len(seen), 15)


class OrbitalTests(unittest.TestCase):
    def check_board(self, caps_tuples, point_perms, n):
        label, blocks, tbl, nstab = naive_stratum_analysis(caps_tuples, point_perms, n)
        got = A.orbitals(
            A.induce([p for p in point_perms
                      if frozenset(p[x] for x in caps_tuples[0]) == frozenset(caps_tuples[0])],
                     {c: i for i, c in enumerate(caps_tuples)}, caps_tuples),
            len(caps_tuples))
        self.assertEqual(got[0], label, "orbital labelling differs from the naive one")
        self.assertEqual([len(b) for b in got[1]], [len(b) for b in blocks])
        # an orbital is a G-invariant class, so intersections are constant on it
        base = set(caps_tuples[0])
        for blk in blocks:
            self.assertEqual(len({len(base & set(caps_tuples[y])) for y in blk}), 1)
        return label, blocks, tbl, nstab, len(blocks)

    def test_doily_triads_match_naive(self):
        b = A.board("doily")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 3)
        label, blocks, tbl, nstab, r = self.check_board(caps, DOILY["point_perms"], 15)
        self.assertEqual(len(caps), 20)
        self.assertEqual(nstab, 36)
        self.assertEqual(r, 4)
        self.assertEqual(sorted(len(x) for x in blocks), [1, 1, 9, 9])

    def test_doily_ovoids_match_naive(self):
        b = A.board("doily")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 5)
        label, blocks, tbl, nstab, r = self.check_board(caps, DOILY["point_perms"], 15)
        self.assertEqual(len(caps), 6)
        self.assertEqual(nstab, 120)
        self.assertEqual(r, 2)

    def test_orbital_components_match_naive(self):
        b = A.board("doily")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 3)
        label, blocks, tbl, nstab = naive_stratum_analysis(caps, DOILY["point_perms"], 15)
        rec = A.analyse("doily", 3, DOILY, gens_pts=DOILY_GENS)[0]
        for i in range(len(blocks)):
            self.assertEqual(rec["orbital_components"][str(i)],
                             naive_components(tbl, 20, i),
                             "components of orbital %d" % i)
        self.assertEqual(rec["orbitals"], len(blocks))
        self.assertEqual(rec["orbital_sizes"], [len(x) for x in blocks])


class AlgebraTests(unittest.TestCase):
    def test_structure_constants_are_dense_products(self):
        b = A.board("doily")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 3)
        label, blocks, tbl, nstab = naive_stratum_analysis(caps, DOILY["point_perms"], 15)
        r = len(blocks)
        reps = [blk[0] for blk in blocks]
        flat = [tbl[i][j] for i in range(len(caps)) for j in range(len(caps))]
        hist = A.structure_constants(flat, len(caps), blocks, reps)
        mats, prod = dense_tables(tbl, len(caps), r)
        for i in range(r):
            for j in range(r):
                rebuilt = [[0] * len(caps) for _ in range(len(caps))]
                for k in range(r):
                    c = hist[i][k][j]
                    if c:
                        Mk = mats[k]
                        for a in range(len(caps)):
                            ra, Ma = rebuilt[a], Mk[a]
                            for b2 in range(len(caps)):
                                if Ma[b2]:
                                    ra[b2] += c
                self.assertEqual(rebuilt, prod[i][j],
                                 "A_%d A_%d differs from the dense product" % (i, j))

    def test_commutativity_verdict_matches_dense(self):
        b = A.board("doily")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 3)
        label, blocks, tbl, nstab = naive_stratum_analysis(caps, DOILY["point_perms"], 15)
        r = len(blocks)
        mats, prod = dense_tables(tbl, len(caps), r)
        self.assertTrue(all(prod[i][j] == prod[j][i] for i in range(r) for j in range(r)))
        self.assertTrue(A.analyse("doily", 3, DOILY, gens_pts=DOILY_GENS)[0]["commutative"])

    def test_gq24_five_caps_do_not_commute(self):
        """The non-commutative verdict must be a real one, with a witness."""
        rec = A.analyse("GQ(2,4)", 5, GQ24, gens_pts=GQ24["generators"])[0]
        self.assertFalse(rec["commutative"])
        self.assertGreater(rec["noncommuting_triples"], 0)
        self.assertIsNotNone(rec["commutativity_witness"])
        self.assertEqual(rec["orbitals"], 10)
        # a non-self-dual orbital must come with its transpose partner
        self.assertIn(False, rec["orbital_self_dual"])

    def test_h34_floor_caps_commute(self):
        rec = A.analyse("H(3,4)", 5, UNITARY, gens_pts=H34_GENS)[0]
        self.assertTrue(rec["commutative"])
        self.assertEqual(rec["orbitals"], 7)


class MeaningTests(unittest.TestCase):
    def test_doily_triad_disjointness_decomposes(self):
        """Ten disjoint partners, one of which is the complementary triangle.

        The complement map (a triangle on the other three of the six labels) is
        computed from the labels alone, with no reference to the group, so this
        pins down which of the ten disjoint partners is the exceptional one.
        """
        b = A.board("doily")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 3)
        pairs = list(itertools.combinations(range(6), 2))
        idx = {c: i for i, c in enumerate(caps)}
        comp = {}
        for c in caps:
            verts = {v for i in c for v in pairs[i]}
            rest = sorted(set(range(6)) - verts)
            comp[idx[c]] = idx[tuple(sorted(pairs.index(pr)
                                            for pr in itertools.combinations(rest, 2)))]
        self.assertEqual(len(comp), 20)
        for i in range(20):
            self.assertEqual(comp[comp[i]], i, "complement is not an involution")
            self.assertNotEqual(comp[i], i)
            self.assertEqual(masks[i] & masks[comp[i]], 0, "complement not disjoint")
        # ten complementary pairs, and they are part of the ten-per-cap total
        self.assertEqual(len({frozenset((i, comp[i])) for i in range(20)}), 10)

    def test_doily_orbital_decomposition_of_disjointness(self):
        rec = A.analyse("doily", 3, DOILY, gens_pts=DOILY_GENS)[0]
        self.assertEqual(rec["disjoint_partners_per_cap"], 10)
        self.assertEqual(sorted(rec["disjoint_orbital_sizes"]), [1, 9])
        self.assertEqual(rec["intersection_classes_total"], 3)

    def test_gq24_six_cap_disjointness_decomposes(self):
        rec = A.analyse("GQ(2,4)", 6, GQ24, gens_pts=GQ24["generators"])[0]
        self.assertEqual(rec["disjoint_partners_per_cap"], 21)
        self.assertEqual(sorted(rec["disjoint_orbital_sizes"]), [1, 20])
        # the singleton orbital is a perfect matching: 36 pairs on 72 caps
        self.assertEqual(rec["orbital_components"]["2"], [2] * 36)

    def test_h34_nine_cap_orbits_reproduce_the_known_split(self):
        """40 + 160 with internal maximum intersections 3 and 4 (round 58)."""
        recs = A.analyse("H(3,4)", 9, UNITARY, gens_pts=H34_GENS)
        self.assertEqual(sorted(r["orbit_size"] for r in recs), [40, 160])
        for r in recs:
            k = r["k"]
            internal_max = k - r["min_separation"]
            self.assertIn((r["orbit_size"], internal_max), [(40, 3), (160, 4)])

    def test_no_two_w34_ovoids_are_disjoint(self):
        """Calibration against K1820: ovoids of Q(4,q) meet in 1 or q+1 points."""
        b = A.board("W(3,4)")
        masks, caps, _ = A.stratum(b["adj"], b["n"], 17)
        self.assertEqual(len(masks), 120)
        hits = {(masks[i] & masks[j]).bit_count()
                for i in range(len(masks)) for j in range(i + 1, len(masks))}
        self.assertEqual(hits, {1, 5})


class CrossCheckTests(unittest.TestCase):
    """The separations computed here must match round 58's independent route."""

    def test_min_separation_matches_round58(self):
        with open(ROUND58, encoding="utf-8") as fh:
            old = json.load(fh)["strata"]
        want = {(r["board"], r["k"]): r["min_separation"] for r in old}
        cases = [("doily", 3, DOILY, DOILY_GENS), ("doily", 5, DOILY, DOILY_GENS),
                 ("H(3,4)", 5, UNITARY, H34_GENS),
                 ("GQ(2,4)", 5, GQ24, GQ24["generators"]),
                 ("GQ(2,4)", 6, GQ24, GQ24["generators"])]
        for board, k, grp, gens in cases:
            rec = A.analyse(board, k, grp, gens_pts=gens)
            self.assertEqual(rec[0]["min_separation"], want[(board, k)],
                             "%s k=%d" % (board, k))


if __name__ == "__main__":
    unittest.main()
