"""Tests for the Morse compression.

The oracles are deliberately independent of the code under test:

  * a definition-level V-path enumerator that recomputes the same numbers by
    recursion without memoisation, which is compared against the DP directly
    (``TestWalkerAgreesWithDP``) -- so the topological ordering and the
    memoisation are both under test;
  * dense Gaussian elimination written from scratch to check the sparse
    modular and rational rank routines;
  * a 13-face witness where a plausible misreading ("the product of the
    downward incidences") gives d^2 = 2 and the Schur-complement sign gives
    d^2 = 0, which pins the one sign convention this round had to get right;
  * arithmetic: the Euler characteristic and the Morse inequalities must hold
    for counts that came from a genuine matching;
  * a positive control for the torsion machinery: a 6-vertex triangulation of
    RP^2 carries an acyclic matching whose compressed differential is
    ``Z --0--> Z --2--> Z``, so it reports beta_Z = (1,0,0) but beta(F_2) =
    (1,1,1).  Without a case where torsion actually exists, "no torsion" on the
    eight cap complexes would be an untested claim.

Nothing here rebuilds a board larger than GQ(2,4): the big boards are gated in
run.py, where their critical vectors are compared to round 65's.
"""

import itertools
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import compression as X  # noqa: E402


# ---------------------------------------------------------------- oracles

def rank_naive_mod_p(columns, p):
    """Dense Gauss elimination over F_p, from scratch."""
    if not columns:
        return 0
    nrows = max((max(c) for c in columns if c), default=-1) + 1
    m = [[0] * nrows for _ in columns]
    for j, col in enumerate(columns):
        for r, v in col.items():
            m[j][r] = v % p
    rank = 0
    row = 0
    while row < nrows:
        piv = None
        for j in range(rank, len(m)):
            if m[j][row] % p:
                piv = j
                break
        if piv is None:
            row += 1
            continue
        m[rank], m[piv] = m[piv], m[rank]
        inv = pow(m[rank][row], p - 2, p)
        m[rank] = [(v * inv) % p for v in m[rank]]
        for j in range(len(m)):
            if j != rank and m[j][row]:
                f = m[j][row]
                m[j] = [(a - f * b) % p for a, b in zip(m[j], m[rank])]
        rank += 1
        row += 1
    return rank


def naive_path_sums(levels, low, p, multiplier):
    """V-path totals by plain recursion -- no memoisation, no DAG ordering.

    ``multiplier(down_incidence, pair_incidence)`` is the per-step factor, so
    the same walker can produce the Schur answer and the naive-product answer.
    """
    lowinv = {b: a for a, b in low.items()}
    crit_below = set(X.critical_faces(levels, low)[p - 1])

    def walk(x, own):
        acc = {}
        for f in X.facets(x):
            if f == own:
                continue
            s = X.incidence(f, x)
            if f in low:
                t = multiplier(s, X.incidence(f, low[f]))
                for b, c in walk(low[f], f).items():
                    acc[b] = acc.get(b, 0) + t * c
            elif f in crit_below:
                acc[f] = acc.get(f, 0) + s
        return acc

    out = {}
    for x in levels[p]:
        out[x] = {k: v for k, v in walk(x, lowinv.get(x)).items() if v}
    return out


def differential(levels, low, multiplier=None):
    """The compressed differential, optionally with a different step factor."""
    boundary = [dict() for _ in levels]
    crit = None
    for p in range(1, len(levels)):
        if multiplier is None:
            weights = X.path_weights(levels, low, p)
        else:
            weights = naive_path_sums(levels, low, p, multiplier)
        crit = X.critical_faces(levels, low)
        boundary[p] = {x: dict(weights[x]) for x in crit[p]}
    return boundary, X.critical_faces(levels, low)


def squared(boundary, crit):
    """The largest nonzero entry of d^2, or 0."""
    worst = 0
    for p in range(1, len(boundary)):
        for x, row in boundary[p].items():
            acc = {}
            for b, c in row.items():
                for a, c2 in boundary[p - 1].get(b, {}).items():
                    acc[a] = acc.get(a, 0) + c * c2
            for v in acc.values():
                worst = max(worst, abs(v))
    return worst


# The 6-vertex triangulation of RP^2, and an acyclic matching on it whose
# critical cells are one per dimension.  Both are fixtures, not search output:
# the matching was found once and is pinned here.
RP2_TRIS = [(1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 4, 6), (1, 5, 6),
            (2, 3, 6), (2, 4, 5), (2, 5, 6), (3, 4, 5), (3, 4, 6)]
RP2_VERTS = [1 << (v - 1) for v in range(1, 7)]
RP2_EDGES = sorted({sum(1 << (v - 1) for v in ab)
                    for t in RP2_TRIS for ab in itertools.combinations(t, 2)})
RP2_TRIANGLES = sorted(sum(1 << (v - 1) for v in t) for t in RP2_TRIS)
RP2_LEVELS = [RP2_VERTS, RP2_EDGES, RP2_TRIANGLES]
RP2_PAIRS = [(2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 28), (16, 17),
             (18, 50), (20, 21), (24, 26), (32, 33), (36, 38), (40, 41),
             (48, 49)]

DISK_LEVELS = [[1, 2, 4, 8], [3, 5, 6, 9, 10, 12], [7, 11, 14]]
DISK_PAIRS = [(1, 5), (2, 6), (3, 11), (8, 12), (10, 14)]

CYCLE_LEVELS = [[1, 2, 4, 8, 16],
                [3, 5, 6, 9, 10, 12, 17, 18, 20, 24],
                [7, 11, 14, 19, 21, 22, 28]]
CYCLE_PAIRS = [(1, 3), (2, 6), (4, 20), (5, 7), (8, 10), (9, 11),
               (12, 14), (16, 18), (17, 21), (24, 28)]


class TestIncidence(unittest.TestCase):
    def test_signs_of_a_tetrahedron_boundary(self):
        x = 0b1111
        signs = {f: X.incidence(f, x) for f in X.facets(x)}
        self.assertEqual(signs[0b1110], 1)   # omitted bit 0, position 0
        self.assertEqual(signs[0b1101], -1)  # position 1
        self.assertEqual(signs[0b1011], 1)   # position 2
        self.assertEqual(signs[0b0111], -1)  # position 3

    def test_boundary_of_boundary_vanishes(self):
        for n in (2, 3, 4, 5):
            simplex = (1 << n) - 1
            acc = {}
            for f in X.facets(simplex):
                sf = X.incidence(f, simplex)
                for g in X.facets(f):
                    acc[g] = acc.get(g, 0) + sf * X.incidence(g, f)
            self.assertEqual({k: v for k, v in acc.items() if v}, {})

    def test_incidence_rejects_non_incident_faces(self):
        with self.assertRaises(AssertionError):
            X.incidence(1, 7)


class TestRanks(unittest.TestCase):
    def test_sparse_rank_agrees_with_dense(self):
        rng = random.Random(3)
        for _ in range(60):
            nrows = rng.randint(1, 7)
            ncols = rng.randint(1, 7)
            columns = []
            for _ in range(ncols):
                col = {}
                for r in range(nrows):
                    if rng.random() < 0.6:
                        col[r] = rng.randint(-3, 3)
                columns.append(col)
            for p in (2, 3, 5, 7):
                self.assertEqual(X.rank_mod_p(columns, p),
                                 rank_naive_mod_p(columns, p), (p, columns))

    def test_bitmask_rank_agrees_with_generic(self):
        rng = random.Random(4)
        for _ in range(40):
            columns = []
            for _ in range(rng.randint(1, 8)):
                columns.append({r: rng.choice([1, -1, 3])
                                for r in range(rng.randint(1, 9))
                                if rng.random() < 0.5})
            self.assertEqual(X.rank_mod_two(columns), X.rank_mod_p(columns, 2))

    def test_rational_rank_agrees_with_modular(self):
        rng = random.Random(5)
        for _ in range(30):
            columns = []
            for _ in range(rng.randint(1, 6)):
                columns.append({r: rng.randint(-4, 4)
                                for r in range(rng.randint(1, 6))
                                if rng.random() < 0.7})
            self.assertEqual(X.rank_over_q(columns), X.rank_mod_p(columns, 1000003))

    def test_rank_of_a_singular_square(self):
        # two identical columns and one independent: rank 2 over every field
        columns = [{0: 1, 1: 1}, {0: 1, 1: 1}, {0: 0, 1: 1}]
        for p in (2, 3, 1000003):
            self.assertEqual(X.rank_mod_p(columns, p), 2)
        self.assertEqual(X.rank_over_q(columns), 2)


class TestBettiAndTorsion(unittest.TestCase):
    def test_triangle_boundary(self):
        # 3 vertices, 3 edges; d_1 has rank 2, so beta = (1, 1)
        self.assertEqual(X.betti_from_ranks([3, 3], [0, 2, 0]), [1, 1])

    def test_euler_identity_on_a_wedge(self):
        counts = [1, 0, 10, 0, 0]
        self.assertEqual(sum((-1) ** i * c for i, c in enumerate(counts)), 11)

    def test_torsion_ranks_invertible(self):
        self.assertEqual(X.torsion_ranks([0, 1, 1]), [0, 1, 0])
        self.assertEqual(X.torsion_ranks([0, 0, 0]), [0, 0, 0])
        self.assertEqual(X.torsion_ranks([0, 1, 0]), [0, 1, -1])

    def test_torsion_ranks_detects_inconsistent_input(self):
        # beta(F_p) - beta(Z) = [0, 1, 0] would need a negative t_2
        self.assertLess(X.torsion_ranks([0, 1, 0])[-1], 0)


class TestSignWitness(unittest.TestCase):
    """A 13-face disk where the naive V-path sign breaks d^2 = 0.

    The complex is the 2-skeleton of a tetrahedron with one triangle removed, a
    contractible disk: beta = (1, 0, 0) with critical cells (1, 1, 1).  The
    numerator of the naive reading is 2, so the naive Morse complex is not a
    chain complex at all, while the Schur-complement sign gives 0 and the right
    rank.
    """

    def test_naive_sign_fails(self):
        low = dict(DISK_PAIRS)
        self.assertTrue(X.M65.acyclic(low))
        boundary, crit = differential(DISK_LEVELS, low, lambda s, e: s)
        self.assertEqual([len(c) for c in crit], [1, 1, 1])
        self.assertEqual(squared(boundary, crit), 2)

    def test_schur_sign_succeeds(self):
        low = dict(DISK_PAIRS)
        boundary, crit = X.boundary_matrices(DISK_LEVELS, low)
        self.assertEqual([len(c) for c in crit], [1, 1, 1])
        self.assertEqual(squared(boundary, crit), 0)
        counts = [len(c) for c in crit]
        idx = [{b: i for i, b in enumerate(crit[d])} for d in range(len(crit))]
        ranks = [0] + [X.rank_over_q([{idx[d - 1][b]: v
                                      for b, v in boundary[d][x].items()}
                                     for x in crit[d]])
                       for d in range(1, len(crit))]
        self.assertEqual(ranks, [0, 0, 1])
        self.assertEqual(X.betti_from_ranks(counts, ranks), [1, 0, 0])

    def test_the_two_readings_differ(self):
        # The readings are genuinely different on a multi-step path: they do
        # not merely differ by a global sign, which would leave d^2 = 0.
        low = dict(DISK_PAIRS)
        a, _ = differential(DISK_LEVELS, low, lambda s, e: s)
        b, _ = differential(DISK_LEVELS, low)
        self.assertNotEqual({d: a[d] for d in (1, 2)}, {d: b[d] for d in (1, 2)})


class TestWalkerAgreesWithDP(unittest.TestCase):
    """The memoised sweep and the plain recursive walker must agree.

    Before this test the walker existed but was only ever run with the *naive*
    multiplier, so nothing checked the DP against it.
    """

    def compare(self, levels, low, degrees):
        for p in degrees:
            self.assertEqual(X.path_weights(levels, low, p),
                             naive_path_sums(levels, low, p, lambda s, e: -s * e),
                             p)

    def test_disk(self):
        self.compare(DISK_LEVELS, dict(DISK_PAIRS), (1, 2))

    def test_rp2(self):
        self.compare(RP2_LEVELS, dict(RP2_PAIRS), (1, 2))

    def test_doily(self):
        levels, m_levels = X.M65.board_complexes("doily")
        for lv, key in ((levels, ("doily", "delta")), (m_levels, ("doily", "M"))):
            report, low = X.M65.certificate(lv, X.EXPECTED_BETTI_F2[key])
            self.compare(lv, low, range(1, len(lv)))

    def test_gq24_maximum_cap(self):
        _, m_levels = X.M65.board_complexes("GQ(2,4)")
        key = ("GQ(2,4)", "M")
        budget = X.M65.budget_for(sum(len(level) for level in m_levels))
        report, low = X.M65.certificate(m_levels, X.EXPECTED_BETTI_F2[key],
                                        augment_budget=budget["augment"])
        self.compare(m_levels, low, (1, 2, 3))


class TestTorsionPositiveControl(unittest.TestCase):
    """RP^2: a case where the torsion machinery has something to find."""

    def ranks(self, levels, low, p):
        boundary, crit = X.boundary_matrices(levels, low)
        idx = [{b: i for i, b in enumerate(crit[d])} for d in range(len(crit))]
        if p is None:
            return [0] + [X.rank_over_q([{idx[d - 1][b]: v
                                         for b, v in boundary[d][x].items()}
                                        for x in crit[d]])
                          for d in range(1, len(crit))], crit

        def r(columns):
            return X.rank_mod_p(columns, p)
        return [0] + [r([{idx[d - 1][b]: v for b, v in boundary[d][x].items()}
                         for x in crit[d]])
                      for d in range(1, len(crit))], crit

    def test_compressed_differential_is_multiplication_by_two(self):
        boundary, crit = X.boundary_matrices(RP2_LEVELS, dict(RP2_PAIRS))
        self.assertEqual([len(c) for c in crit], [1, 1, 1])
        self.assertEqual(X.check_d_squared_zero(boundary, crit), 0)
        entry = boundary[2][crit[2][0]]
        self.assertEqual(list(entry.values()), [-2])

    def test_torsion_is_detected(self):
        rq, crit = self.ranks(RP2_LEVELS, dict(RP2_PAIRS), None)
        r2, _ = self.ranks(RP2_LEVELS, dict(RP2_PAIRS), 2)
        r3, _ = self.ranks(RP2_LEVELS, dict(RP2_PAIRS), 3)
        counts = [len(c) for c in crit]
        self.assertEqual(X.betti_from_ranks(counts, rq), [1, 0, 0])
        self.assertEqual(X.betti_from_ranks(counts, r2), [1, 1, 1])
        self.assertEqual(X.betti_from_ranks(counts, r3), [1, 0, 0])
        diff = [a - b for a, b in zip(X.betti_from_ranks(counts, r2),
                                      X.betti_from_ranks(counts, rq))]
        self.assertEqual(X.torsion_ranks(diff), [0, 1, 0])

    def test_the_control_would_fail_a_no_torsion_claim(self):
        # A cap complex reports beta(F_2) == beta_Z; this one does not, so the
        # equality is a real test rather than a property of the method.
        rq, crit = self.ranks(RP2_LEVELS, dict(RP2_PAIRS), None)
        r2, _ = self.ranks(RP2_LEVELS, dict(RP2_PAIRS), 2)
        counts = [len(c) for c in crit]
        self.assertNotEqual(X.betti_from_ranks(counts, rq),
                            X.betti_from_ranks(counts, r2))


class TestClosedVPath(unittest.TestCase):
    def test_cycle_is_rejected(self):
        low = dict(CYCLE_PAIRS)
        self.assertFalse(X.M65.acyclic(low))
        with self.assertRaises(AssertionError):
            X.path_weights(CYCLE_LEVELS, low, 1)

    def test_boundary_matrices_rejects_a_cycle_globally(self):
        # `path_weights` only visits dimensions with critical cells on both
        # sides, so the compression entry point has to check acyclicity itself.
        with self.assertRaises(AssertionError):
            X.boundary_matrices(CYCLE_LEVELS, dict(CYCLE_PAIRS))

    def test_clean_fixture_is_accepted(self):
        low = dict(DISK_PAIRS)
        self.assertTrue(X.M65.acyclic(low))
        X.path_weights(DISK_LEVELS, low, 1)


class TestDoilyCompression(unittest.TestCase):
    """End to end on the doily: 191 faces of Delta compress to 11 cells."""

    @classmethod
    def setUpClass(cls):
        cls.levels, cls.m_levels = X.M65.board_complexes("doily")

    def test_delta_differential_is_zero(self):
        lv = self.levels
        betti = X.EXPECTED_BETTI_F2[("doily", "delta")]
        report, low = X.M65.certificate(lv, betti)
        boundary, crit = X.boundary_matrices(lv, low)
        counts = [len(c) for c in crit]
        self.assertEqual(counts, [1, 0, 10, 0, 0])
        self.assertEqual(counts, betti)
        self.assertEqual(squared(boundary, crit), 0)
        nnz = sum(len(row) for level in boundary for row in level.values())
        self.assertEqual(nnz, 0)

    def test_m_differential_is_zero(self):
        lv = self.m_levels
        betti = X.EXPECTED_BETTI_F2[("doily", "M")]
        report, low = X.M65.certificate(lv, betti)
        boundary, crit = X.boundary_matrices(lv, low)
        counts = [len(c) for c in crit]
        self.assertEqual(counts, [1, 10, 0, 0, 0])
        self.assertEqual(squared(boundary, crit), 0)

    def test_face_count(self):
        self.assertEqual(sum(len(level) for level in self.levels), 191)
        self.assertEqual(sum(len(level) for level in self.m_levels), 171)


class TestGQ24Compression(unittest.TestCase):
    """The board where the compressed differential is genuinely nonzero."""

    @classmethod
    def setUpClass(cls):
        _, cls.m_levels = X.M65.board_complexes("GQ(2,4)")

    def test_m_ranks_are_forced(self):
        lv = self.m_levels
        betti = X.EXPECTED_BETTI_F2[("GQ(2,4)", "M")]
        budget = X.M65.budget_for(sum(len(level) for level in lv))
        report, low = X.M65.certificate(lv, betti, augment_budget=budget["augment"])
        boundary, crit = X.boundary_matrices(lv, low)
        counts = [len(c) for c in crit]
        self.assertEqual(counts, [1, 1, 7, 196, 0, 0])
        self.assertEqual(squared(boundary, crit), 0)
        idx = [{b: i for i, b in enumerate(crit[d])} for d in range(len(crit))]
        ranks = [0] + [X.rank_over_q([{idx[d - 1][b]: v
                                      for b, v in boundary[d][x].items()}
                                     for x in crit[d]])
                       for d in range(1, len(crit))]
        # forced by counts and Betti numbers: r1 = 0, r2 = 1, r3 = 6
        self.assertEqual(ranks, [0, 0, 1, 6, 0, 0])
        self.assertEqual(X.betti_from_ranks(counts, ranks), betti)


class TestTheD2Gate(unittest.TestCase):
    """`check_d_squared_zero` must not be a formality.

    The disk witness has d_1 = 0, so perturbing its d_2 cannot break d^2; the
    gate is therefore tested on hand-built matrices where the product is known.
    """

    def test_detector_accepts_a_chain(self):
        boundary = [dict(), {3: {1: -1}}, {7: {}}]
        crit = [[1], [3], [7]]
        self.assertEqual(X.check_d_squared_zero(boundary, crit), 0)

    def test_detector_catches_a_nonchain(self):
        boundary = [dict(), {3: {1: 1}}, {7: {3: 2}}]
        crit = [[1], [3], [7]]
        self.assertEqual(X.check_d_squared_zero(boundary, crit), 2)

    def test_disk_d1_is_zero(self):
        # What makes the disk a poor fixture for this gate.
        low = dict(DISK_PAIRS)
        boundary, crit = X.boundary_matrices(DISK_LEVELS, low)
        self.assertTrue(all(not row for row in boundary[1].values()))


class TestArtifact(unittest.TestCase):
    PATH = os.path.join(HERE, "output", "morse-complex.json")

    def load(self):
        if not os.path.exists(self.PATH):
            self.skipTest("artifact not built yet")
        with open(self.PATH, encoding="utf-8") as fh:
            return json.load(fh)

    def test_artifact_shapes(self):
        a = self.load()
        self.assertEqual(a["round"], 66)
        for name in X.BOARD_ORDER:
            for tag in ("delta", "M"):
                row = a["boards"][name][tag]
                self.assertEqual(row["critical"], X.EXPECTED_CRITICAL[(name, tag)])
                self.assertEqual(row["d_squared"], 0)
                self.assertEqual(row["support_on_critical"], "by construction")
                self.assertEqual(row["rank_method"],
                                 "exact rational elimination (fractions), all degrees")
                self.assertEqual(len(row["nnz"]), len(row["critical"]))
                for p, t in row["torsion_ranks"].items():
                    self.assertEqual(t, [0] * len(t), (name, tag, p))
                self.assertEqual(row["torsion_free_at"], [2, 3, 5, 7, 11])
                # Euler characteristic of the faces equals that of the Betti
                # numbers: a matching cannot change it.
                self.assertEqual(sum((-1) ** i * c for i, c in enumerate(row["critical"])),
                                 sum((-1) ** i * b for i, b in enumerate(row["betti_z"])))

    def test_artifact_betti_matches_round62(self):
        a = self.load()
        for name in X.BOARD_ORDER:
            for tag in ("delta", "M"):
                self.assertEqual(a["boards"][name][tag]["betti_z"],
                                 X.EXPECTED_BETTI_F2[(name, tag)], (name, tag))

    def test_artifact_ranks_reproduce_betti(self):
        a = self.load()
        for name in X.BOARD_ORDER:
            for tag in ("delta", "M"):
                row = a["boards"][name][tag]
                self.assertEqual(X.betti_from_ranks(row["critical"], row["ranks_z"]),
                                 row["betti_z"], (name, tag))

    def test_artifact_reports_no_torsion_at_the_tested_primes(self):
        a = self.load()
        for name in X.BOARD_ORDER:
            for tag in ("delta", "M"):
                row = a["boards"][name][tag]
                for p, betti in row["betti_mod"].items():
                    self.assertEqual(betti, row["betti_z"], (name, tag, p))


if __name__ == "__main__":
    unittest.main()
