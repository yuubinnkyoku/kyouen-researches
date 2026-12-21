"""Round 106 controls: the gauge identity, its non-vacuity, and the exponent bound.

Every test names the statement it would fail.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gauge as G  # noqa: E402
import blocks as B  # noqa: E402
import inv as V  # noqa: E402
import transfer as T  # noqa: E402


_CACHE = {}


def board(name, side, label):
    if (name, side, label) in _CACHE:
        return _CACHE[(name, side, label)]
    group = G.C82.board_group(name)
    elements, n = group["elements"], group["n"]
    levels, m_levels = G.M65.board_complexes(name)
    found = next(row for row in G.roster(len(elements), elements, n)
                 if row[0] == label)
    _label, gens, sub, sub_order = found
    lv = m_levels if side == "M" else levels
    record = B.blocks(lv, gens)
    _CACHE[(name, side, label)] = (record, sub, sub_order)
    return _CACHE[(name, side, label)]


def gauge_pairs(record, per, deg):
    """``(i, j, a_value, d_value, size_W, size_O)`` for every live pair."""
    above, below = per[deg], per[deg - 1]
    a_cols = record["A"][deg]
    d_cols = G.sparse_invariant(per, deg)
    out = []
    for j, orbit in enumerate(above["live"]):
        for i, target in enumerate(below["live"]):
            out.append((i, j, a_cols[j].get(i, 0), d_cols[j].get(i, 0),
                        below["sizes"][target], above["sizes"][orbit]))
    return out


class GaugeIdentity(unittest.TestCase):
    def test_entrywise_on_two_boards(self):
        """Fails if ``|O| A[W][O] != |W| dH[W][O]`` anywhere on these rows.

        Drives the shipped predicate ``gauge_scan``, not a copy of it.
        """
        for name, side, label in (("H(3,4)", "M", "G"), ("doily", "delta", "Sylow2")):
            record, _sub, _order = board(name, side, label)
            per = record["per"]
            checked = 0
            for deg in range(1, len(per)):
                above, below = per[deg], per[deg - 1]
                if not above["live"] or not below["live"]:
                    continue
                violations, seen, _unequal = G.gauge_scan(
                    record["A"][deg], G.sparse_invariant(per, deg), above["sizes"],
                    below["sizes"], above["live"], below["live"])
                self.assertEqual(violations, [], "%s/%s/%s deg %d"
                                 % (name, side, label, deg))
                checked += seen
            self.assertGreater(checked, 0)

    def test_gate_rejects_a_perturbation(self):
        """Fails if ``gauge_scan`` accepted a wrong column.

        The column is perturbed by one at an entry that is already nonzero, so the
        comparison is exercised on a position the sweep also visits.
        """
        record, _sub, _order = board("H(3,4)", "M", "G")
        per = record["per"]
        a_cols = [dict(column) for column in record["A"][5]]
        d_cols = G.sparse_invariant(per, 5)
        self.assertTrue(all(any(column.values()) for column in a_cols))
        base, seen, _unequal = G.gauge_scan(a_cols, d_cols, per[5]["sizes"],
                                            per[4]["sizes"], per[5]["live"],
                                            per[4]["live"])
        self.assertEqual((base, seen), ([], 3))
        a_cols[0][0] = -4
        broken, _seen, _unequal = G.gauge_scan(a_cols, d_cols, per[5]["sizes"],
                                               per[4]["sizes"], per[5]["live"],
                                               per[4]["live"])
        self.assertEqual(len(broken), 1)
        self.assertEqual(broken[0][:4], [0, 0, -4, -3])

    def test_some_pairs_have_unequal_orbit_sizes(self):
        """Fails if the gauge is only checked where ``|O| == |W|`` (a tautology)."""
        record, _sub, _order = board("H(3,4)", "M", "G")
        per = record["per"]
        unequal = [pair for pair in gauge_pairs(record, per, 5)
                   if pair[4] != pair[5]]
        self.assertTrue(unequal)

    def test_sparse_matches_the_dense_reader(self):
        """An implementation cross-check, not evidence: ``invariant_matrix`` reads the
        same expression.  It does catch a shape or reference-cell slip."""
        record, _sub, _order = board("doily", "delta", "Sylow3")
        per = record["per"]
        for deg in range(1, len(per)):
            height = len(per[deg - 1]["live"])
            dense = G.dense(G.sparse_invariant(per, deg), height)
            self.assertEqual(dense, V.invariant_matrix(per, deg),
                             "degree %d" % deg)

    def test_dead_to_live_block_is_zero(self):
        """Fails if a dead source orbit reaches a live one (round 88's claim)."""
        for name, side, label in (("doily", "M", "Sylow2"),
                                  ("GQ(2,4)", "delta", "Sylow3")):
            record, _sub, _order = board(name, side, label)
            for deg in range(1, len(record["per"])):
                self.assertFalse(any(record["C"][deg]),
                                 "%s/%s/%s degree %d" % (name, side, label, deg))

    def test_trivial_subgroup_makes_the_gauge_trivial(self):
        """Fails if the orbit sizes are not all one for the trivial subgroup."""
        record, _sub, order = board("doily", "M", "G")
        per = record["per"]
        self.assertEqual(order, 720)
        sizes = {size for deg in range(1, len(per))
                 for size in [per[deg]["sizes"][o] for o in per[deg]["live"]]}
        self.assertNotEqual(sizes, {1})  # the full group is not the trivial one
        trivial = B.blocks(G.M65.board_complexes("doily")[1], [])
        for deg in range(1, len(trivial["per"])):
            self.assertEqual({trivial["per"][deg]["sizes"][o]
                              for o in trivial["per"][deg]["live"]}, {1})
            pairs = gauge_pairs(trivial, trivial["per"], deg)
            for i, j, a_value, d_value, size_w, size_o in pairs:
                self.assertEqual(a_value, d_value)
                self.assertEqual((size_w, size_o), (1, 1))


class TransferDiagonal(unittest.TestCase):
    def test_transfer_column_is_the_stabiliser_order(self):
        """Fails if ``t([r_O])`` is not ``|Stab_O| x_O`` with ``|Stab_O| = |H|/|O|``."""
        for name, side, label in (("doily", "M", "Sylow3"),
                                  ("GQ(2,4)", "M", "Sylow2")):
            record, sub, order = board(name, side, label)
            per = record["per"]
            for deg in range(1, len(per)):
                for orbit in per[deg]["live"]:
                    count, total = G.stabiliser_scan(sub, per[deg]["reps"][orbit])
                    self.assertEqual(total, order // per[deg]["sizes"][orbit])
                    self.assertEqual(count * per[deg]["sizes"][orbit], order)

    def test_dead_columns_vanish(self):
        """Fails if a dead orbit had a nonzero norm (``sum of stabiliser signs``)."""
        for name, side, label in (("doily", "M", "Sylow2"),
                                  ("W(3,3)", "delta", "G")):
            record, sub, _order = board(name, side, label)
            per = record["per"]
            for deg in range(1, len(per)):
                for orbit, dead in enumerate(per[deg]["dead"]):
                    if not dead:
                        continue
                    _count, total = G.stabiliser_scan(sub, per[deg]["reps"][orbit])
                    self.assertEqual(total, 0, "%s deg %d orbit %d"
                                     % (name, deg, orbit))

    def test_triangle_fixed_edge_is_dead_with_zero_norm(self):
        """Fails if an orientation-reversed fixed edge were live."""
        out = G.triangle_dead_orbit()
        self.assertEqual(out["stabiliser_sign"], -1)
        self.assertEqual(out["stabiliser_sum"], 0)
        self.assertEqual(out["dead_orbits_degree_1"], [0])
        # the swapped edge pair is live, the fixed-and-reversed edge is not
        self.assertEqual(out["live_counts"][1], 1)


class Bareiss(unittest.TestCase):
    def test_determinants(self):
        self.assertEqual(G.bareiss([[3]]), 3)
        self.assertEqual(G.bareiss([[-3, -3], [0, 2]]), -6)
        self.assertEqual(G.bareiss([[-3, -1], [0, 3]]), -9)
        self.assertEqual(G.bareiss([[0, 1], [1, 0]]), -1)
        self.assertEqual(G.bareiss([[1, 2], [2, 4]]), 0)
        self.assertIsNone(G.bareiss([[1, 2, 3], [4, 5, 6]]))


class ExponentBound(unittest.TestCase):
    def test_naive_rule_fails_for_a_lattice_complex(self):
        """Fails if ``exp(tor H_n(C_H)) | |H|`` held for every lattice complex."""
        out = G.trivial_action_unitary(2, 4)
        self.assertEqual(out["homology_order_0"], 4)
        self.assertEqual(out["transfer_image_order"], 2)
        self.assertFalse(out["exponent_divides_group_order"])
        self.assertTrue(out["ratio_equals_group_order"])

    def test_free_module_counterexample(self):
        """Fails if ``Z[C_2] --(2+t)--> Z[C_2]`` did not give ``Z/3`` with ``|H| = 2``."""
        out = G.free_module_unitary()
        matrix = out["differential"]
        # column 0 is d(1); in coinvariants [1] = [t], so its class is the row sum
        self.assertEqual([[matrix[0][0] + matrix[1][0]]], out["coinvariant_matrix"])
        # fixed chains are Z.(1+t) and d(1+t) = (3, 3) = 3(1+t)
        image = [matrix[0][0] + matrix[0][1], matrix[1][0] + matrix[1][1]]
        self.assertEqual(image, [3, 3])
        self.assertEqual([[3]], out["invariant_matrix"])
        self.assertEqual(G.bareiss(matrix), 3)
        self.assertFalse(out["exponent_divides_group_order"])
        self.assertEqual((out["homology_order_0"], out["transfer_image_order"]), (3, 3))
        self.assertTrue(out["transfer_bound_holds"])

    def test_transfer_bound_is_sharp(self):
        """Fails if ``m = |H| m'`` is not attained by ``(Z --8--> Z)``."""
        out = G.trivial_action_unitary(2, 8)
        self.assertEqual(out["homology_order_0"], 8)
        self.assertEqual(out["transfer_image_order"], 4)
        self.assertEqual(out["ratio"], 2)
        self.assertTrue(out["ratio_equals_group_order"])
        # 8 does not divide |H| = 2: this complex refutes the naive rule and attains
        # the transfer ratio |H| at the same time.
        self.assertFalse(out["exponent_divides_group_order"])

    def test_trivial_action_transfer_is_multiplication_by_the_group_order(self):
        """Fails if ``t_*`` were not ``x n`` with image of order ``k / gcd(k, n)``.

        The image order is computed here by enumerating the multiples of ``x`` in
        ``Z/k`` rather than by the formula the driver uses.
        """
        from math import gcd
        for n in (2, 3, 4, 5, 6):
            for k in (2, 4, 9, 12, 25, 36):
                out = G.trivial_action_unitary(n, k)
                multiples = {0}
                current = 0
                while True:
                    current = (current + n) % k
                    if current in multiples:
                        break
                    multiples.add(current)
                self.assertEqual(len(multiples), out["transfer_image_order"],
                                 "n=%d k=%d" % (n, k))
                self.assertEqual(out["ratio"], gcd(k, n))

    def test_h34_degree_four_determinants(self):
        """Fails if ``det dH * |W| != det A * |O|`` on ``H(3,4)/M/G``."""
        record, _sub, _order = board("H(3,4)", "M", "G")
        per = record["per"]
        a = G.dense(record["A"][5], len(per[4]["live"]))
        d = G.dense(G.sparse_invariant(per, 5), len(per[4]["live"]))
        self.assertEqual(a, [[-3, -1], [0, 3]])
        self.assertEqual(d, [[-3, -3], [0, 2]])
        product_o = 1
        for orbit in per[5]["live"]:
            product_o *= per[5]["sizes"][orbit]
        product_w = 1
        for orbit in per[4]["live"]:
            product_w *= per[4]["sizes"][orbit]
        self.assertEqual((product_o, product_w), (2880 * 8640, 2880 * 12960))
        self.assertEqual(G.bareiss(a), -9)
        self.assertEqual(G.bareiss(d), -6)
        self.assertEqual(G.bareiss(d) * product_w, G.bareiss(a) * product_o)

    def test_h34_delta_degree_four_homology_types(self):
        """Fails if the gauge did not move ``Z/18`` to ``Z/30`` on the delta side."""
        record, _sub, _order = board("H(3,4)", "delta", "G")
        per = record["per"]
        counts = record["live_counts"]
        inv = {5: G.dense(G.sparse_invariant(per, 5), len(per[4]["live"]))}
        coinv = {5: G.dense(record["A"][5], len(per[4]["live"]))}
        self.assertEqual([parts for _d, _r, parts in V.homology(inv, counts)][4], [30])
        self.assertEqual([parts for _d, _r, parts in V.homology(coinv, counts)][4],
                         [18])

    def test_h34_degree_four_homology_types(self):
        """Fails if the gauge did not move ``Z/9`` to ``Z/6`` by the factor ``3``."""
        record, _sub, _order = board("H(3,4)", "M", "G")
        per = record["per"]
        counts = record["live_counts"]
        inv = {5: G.dense(G.sparse_invariant(per, 5), len(per[4]["live"]))}
        coinv = {5: G.dense(record["A"][5], len(per[4]["live"]))}
        self.assertEqual([parts for _d, _r, parts in V.homology(inv, counts)][4], [6])
        self.assertEqual([parts for _d, _r, parts in V.homology(coinv, counts)][4],
                         [9])


if __name__ == "__main__":
    unittest.main(verbosity=2)
