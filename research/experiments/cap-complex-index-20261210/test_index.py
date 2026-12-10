"""Tests for round 74: the sparse solver, the calibration fixtures, and the index.

The fixtures are the ones that can lie.  A torus generator has index 1, three
times it has 3, four times it 4 -- so the lifting must report 0, 1 and 2
respectively at p = 2 or 3, and a solver that "always finds a solution" would
say 1 for all three.  On ``partial Delta^4`` the second cohomology vanishes, so
every 2-cocycle is exact and the lifting must never terminate: the module has to
report ``witness is None`` rather than a number.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import lattice as L  # noqa: E402
import run as R  # noqa: E402


def dense_solve(rows, rhs, p, ncols):
    """Independent dense elimination over F_p; returns a solution or None."""
    mat = [[0] * ncols for _ in rows]
    for i, row in enumerate(rows):
        for c, v in row.items():
            mat[i][c] = v % p
    b = [r % p for r in rhs]
    m, r = len(mat), 0
    where = [-1] * ncols
    for c in range(ncols):
        piv = None
        for i in range(r, m):
            if mat[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        b[r], b[piv] = b[piv], b[r]
        inv = pow(mat[r][c], p - 2, p)
        mat[r] = [(v * inv) % p for v in mat[r]]
        b[r] = (b[r] * inv) % p
        for i in range(m):
            if i != r and mat[i][c]:
                f = mat[i][c]
                mat[i] = [(a - f * x) % p for a, x in zip(mat[i], mat[r])]
                b[i] = (b[i] - f * b[r]) % p
        where[c] = r
        r += 1
        if r == m:
            break
    for i in range(r, m):
        if all(v % p == 0 for v in mat[i]) and b[i] % p:
            return None
    return {c: b[where[c]] for c in range(ncols) if where[c] >= 0}


class TestSolver(unittest.TestCase):
    def test_random_systems_match_dense_elimination(self):
        rng = random.Random(20261210)
        for p in (2, 3, 5, 7):
            for _ in range(40):
                nrows = rng.randint(1, 24)
                ncols = rng.randint(1, 12)
                rows = []
                for _ in range(nrows):
                    row = {}
                    for c in rng.sample(range(ncols), rng.randint(1, min(3, ncols))):
                        row[c] = rng.randint(1, p - 1)
                    rows.append(row)
                rhs = [rng.randint(0, p - 1) if rng.random() < 0.5 else 0
                       for _ in range(nrows)]
                expected = dense_solve(rows, rhs, p, ncols)
                try:
                    got = L.solve(rows, rhs, p, ncols)
                except L.Inconsistent:
                    self.assertIsNone(expected, ("false inconsistency", p, rows, rhs))
                    continue
                self.assertIsNotNone(expected, ("missed inconsistency", p, rows, rhs))
                for i, row in enumerate(rows):
                    total = sum(v * got.get(c, 0) for c, v in row.items()) % p
                    self.assertEqual(total, rhs[i] % p)

    def test_witness_satisfies_both_conditions(self):
        rng = random.Random(4)
        checked = 0
        for p in (2, 3, 5):
            for _ in range(20):
                ncols = rng.randint(2, 8)
                rows = [{c: 1 for c in rng.sample(range(ncols), 2)}
                        for _ in range(rng.randint(2, 10))]
                rhs = [rng.randint(0, p - 1) for _ in rows]
                try:
                    L.solve(rows, rhs, p, ncols)
                except L.Inconsistent as exc:
                    self.assertTrue(L.verify_witness(rows, rhs, exc.witness, p))
                    checked += 1
        self.assertGreater(checked, 10, "no inconsistent system was exercised")

    def test_back_substitution_solves_the_reduced_system(self):
        rng = random.Random(11)
        for p in (2, 3, 5):
            for _ in range(20):
                ncols = rng.randint(1, 10)
                rows = [{c: rng.randint(1, p - 1)
                         for c in rng.sample(range(ncols), rng.randint(1, min(3, ncols)))}
                        for _ in range(rng.randint(1, 12))]
                rhs = [rng.randint(0, p - 1) for _ in rows]
                try:
                    sol = L.solve(rows, rhs, p, ncols)
                except L.Inconsistent:
                    continue
                for i, row in enumerate(rows):
                    total = sum(v * sol.get(c, 0) for c, v in row.items()) % p
                    self.assertEqual(total, rhs[i] % p)


class TestTorusFixture(unittest.TestCase):
    """A 1-cocycle on the 3x3 torus, whose index is known by hand."""

    @classmethod
    def setUpClass(cls):
        cls.edges = R.PREV.torus9_edges()
        cls.verts = [(v,) for v in sorted({v for e in cls.edges for v in e})]
        cls.rows = L.delta_rows(cls.edges, cls.verts, 0)

    def vec(self, which, scale):
        co = R.PREV.primitive_torus_cocycle(which)
        out = [scale * co[e] for e in self.edges]
        assert all(v.denominator == 1 for v in out), "the fixture must be integral"
        return [int(v) for v in out]

    def valuations(self, vec):
        out = {}
        for p in (2, 3, 5, 7):
            out[p] = L.index_valuation(vec, self.rows, p, 60480, 8)
        return out

    def test_primitive_cocycle_has_index_one(self):
        vals = self.valuations(self.vec(0, 1))
        self.assertEqual([vals[p]["e"] for p in (2, 3, 5, 7)], [0, 0, 0, 0])
        for p in (2, 3, 5, 7):
            self.assertIsNotNone(vals[p]["witness"],
                                 "the primitive class must fail at e = 0")

    def test_three_times_has_index_three(self):
        vals = self.valuations(self.vec(0, 3))
        self.assertEqual(vals[3]["e"], 1)
        self.assertEqual(vals[2]["e"], 0)
        self.assertIsNotNone(vals[3]["witness"])

    def test_four_times_has_index_four(self):
        vals = self.valuations(self.vec(0, 4))
        self.assertEqual(vals[2]["e"], 2)
        self.assertIsNotNone(vals[2]["witness"])

    def test_six_times_has_index_six(self):
        vals = self.valuations(self.vec(0, 6))
        self.assertEqual(vals[2]["e"], 1)
        self.assertEqual(vals[3]["e"], 1)

    def test_lift_identity_holds_on_the_torus(self):
        for scale in (1, 3, 4):
            vec = self.vec(0, scale)
            for p in (2, 3):
                res = L.index_valuation(vec, self.rows, p, 60480, 8)
                self.assertTrue(L.exact_check(vec, self.rows, res, p))


class TestExactCocycle(unittest.TestCase):
    """On ``partial Delta^4`` the second cohomology is zero: no index exists."""

    def test_an_exact_cocycle_is_reported_exact_not_ranked(self):
        verts = [0, 1, 2, 3, 4]
        tris = [tuple(sorted(s)) for s in
                __import__("itertools").combinations(verts, 3)]
        edges = [tuple(sorted(s)) for s in
                 __import__("itertools").combinations(verts, 2)]
        rows = L.delta_rows(tris, edges, 1)
        # an arbitrary integral 1-cochain and its coboundary
        b = {e: (i * i + 3 * i + 1) % 7 - 3 for i, e in enumerate(edges)}
        delta_b = L.apply_rows(rows, b)
        for p in (2, 3, 5):
            res = L.index_valuation(list(delta_b), rows, p, 60480, 3)
            self.assertIsNone(res["witness"],
                              "an exact cocycle must never meet a witness")

    def test_a_nonzero_class_on_the_boundary_does_meet_a_witness(self):
        verts = [0, 1, 2, 3, 4]
        tris = [tuple(sorted(s)) for s in
                __import__("itertools").combinations(verts, 3)]
        edges = [tuple(sorted(s)) for s in
                 __import__("itertools").combinations(verts, 2)]
        rows = L.delta_rows(tris, edges, 1)
        z = [1 if i % 3 == 0 else 0 for i in range(len(tris))]
        met = 0
        for p in (2, 3, 5):
            res = L.index_valuation(list(z), rows, p, 60480, 3)
            if res["witness"] is not None:
                met += 1
                self.assertTrue(L.exact_check(list(z), rows, res, p))
        self.assertGreater(met, 0, "no witness on a non-exact cochain")


class TestNode(unittest.TestCase):
    """The numbers of the round, recomputed live and then compared to the artifact."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "index.json"), encoding="utf-8") as fh:
            cls.rep = json.load(fh)
        built = R.build_cocycle()
        faces = built["faces"]
        rows = L.delta_rows(faces[2], faces[1], 1)
        zvec = [built["z"][f] for f in faces[2]]
        lads = R.ladder(zvec, rows)
        k_low = R.lower_bound(lads)
        k_high = round(abs(built["D"]) ** (1.0 / 3.0))
        cls.live = {
            "D": built["D"],
            "valuation_2": lads[2]["e"],
            "valuation_3": lads[3]["e"],
            "valuation_5": lads[5]["e"],
            "valuation_7": lads[7]["e"],
            "index_lower_bound": k_low,
            "index_upper_bound_from_cube": k_high,
            "index": k_low,
        }
        cls.live["iota"], remainder = divmod(built["D"], k_low ** 3)
        cls.live["iota_remainder"] = remainder

    def test_top_self_intersection(self):
        self.assertEqual(self.live["D"], -1728)

    def test_the_two_bounds_meet(self):
        self.assertEqual(self.live["index_lower_bound"], 12)
        self.assertEqual(self.live["index_upper_bound_from_cube"], 12)
        self.assertEqual(self.live["index_lower_bound"],
                         self.live["index_upper_bound_from_cube"])

    def test_valuations(self):
        self.assertEqual(self.live["valuation_2"], 2)
        self.assertEqual(self.live["valuation_3"], 1)
        self.assertEqual(self.live["valuation_5"], 0)
        self.assertEqual(self.live["valuation_7"], 0)

    def test_iota(self):
        self.assertEqual(self.live["iota_remainder"], 0)
        self.assertEqual(self.live["iota"], -1)

    def test_the_artifact_matches_the_live_numbers(self):
        """A stale artifact must fail here, not pass silently."""
        for key in ("D", "valuation_2", "valuation_3", "valuation_5",
                    "valuation_7", "index_lower_bound",
                    "index_upper_bound_from_cube", "index"):
            self.assertEqual(self.rep[key], self.live[key], key)
        self.assertEqual(self.rep["iota"], self.live["iota"])
        self.assertEqual(self.rep["k_cubed"], self.live["index"] ** 3)

    def test_the_cube_check_is_a_consistency_check_only(self):
        """<w^3,[M]> = D/k^3 holds for every admissible k, including 6."""
        d_w_for_six = -1728 // 6 ** 3
        self.assertEqual(d_w_for_six, -8)
        self.assertEqual(self.rep["D_of_w"], self.rep["iota"])

    def test_the_generator_is_primitive(self):
        self.assertEqual(self.rep["w_content"], 1)
        self.assertGreater(self.rep["w_support"], 0)

    def test_invariance_and_scaling(self):
        self.assertEqual(self.rep["index_after_coboundary_shift"], 12)
        self.assertEqual(self.rep["index_of_2z"], 24)
        self.assertEqual(self.rep["index_of_3z"], 36)

    def test_the_witnesses_for_five_and_seven_are_at_level_zero(self):
        # 12 is not divisible by 5 or 7, so the failure is at e = 0.
        self.assertEqual(self.live["valuation_5"], 0)
        self.assertEqual(self.live["valuation_7"], 0)

    def test_artifact_hash_reproduces(self):
        rep = dict(self.rep)
        claimed = rep.pop("artifact_sha256")
        text = json.dumps(rep, sort_keys=True, indent=2)
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), claimed)


class TestRefusals(unittest.TestCase):
    def test_the_bound_must_be_wide_enough(self):
        """A bound narrower than the index would silently report a smaller one."""
        built = R.build_cocycle()
        tris, edges = built["faces"][2], built["faces"][1]
        rows = L.delta_rows(tris, edges, 1)
        zvec = [built["z"][f] for f in tris]
        narrow = L.index_valuation(zvec, rows, 2, 6, 8)   # 6 = 2 * 3
        wide = L.index_valuation(zvec, rows, 2, 60480, 8)
        self.assertEqual(narrow["e"], 1)
        self.assertEqual(wide["e"], 2)

    def test_the_delta_matrix_is_a_coboundary(self):
        """delta . delta = 0 must hold for the matrix the solver sees."""
        built = R.build_cocycle()
        faces = built["faces"]
        r1 = L.delta_rows(faces[2], faces[1], 1)
        # a random 1-cochain, its coboundary, then delta again: must vanish
        verts = faces[0]
        d0 = L.delta_rows(faces[1], verts, 0)
        b = {i: (i * 7 + 1) % 5 - 2 for i in range(len(verts))}
        cb = L.apply_rows(d0, b)
        cb2 = L.apply_rows(r1, {i: v for i, v in enumerate(cb)})
        self.assertTrue(all(v == 0 for v in cb2), "delta^2 != 0")


if __name__ == "__main__":
    unittest.main()
