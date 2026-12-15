"""Controls for the round-103 exponent bound.

The point of the suite is that every gate in ``bound.py`` has a case where it must
fire, and that the two arithmetic conventions (which differential carries the torsion,
and rank from the Smith form rather than from the matrix diagonal) are pinned by hand
computed values.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import bound as B  # noqa: E402
import groups as G  # noqa: E402
import integral as I  # noqa: E402


def unit_block(group, position):
    """The block of the group-ring element ``1 * e_position``."""
    return G.free_block(group, [1 if index == position else 0
                              for index in range(group.order)])


def integral_type(group, ranks, entries):
    chain_ranks, diffs = G.free_complex(group, ranks, entries)
    return B.type_of(chain_ranks, diffs)


def coinvariant_type(group, ranks, entries):
    coin_ranks, coin_diffs = G.coinvariant_complex(group, ranks, entries)
    return B.type_of(coin_ranks, coin_diffs)


class TestTypeOf(unittest.TestCase):
    def test_norm_complex_over_c3(self):
        """H_0 = Z[t]/(1+t+t^2) = Z^2, H_1 = ker N = Z^2, both free."""
        group = G.cyclic(3)
        found = integral_type(group, [1, 1], [group.norm()])
        self.assertEqual(found, [[0, 2, []], [1, 2, []]])

    def test_augmentation_complex_over_c3(self):
        """1 - t: coker = Z (augmentation), ker = Z (fixed lattice Z*N)."""
        group = G.cyclic(3)
        minus = [1, -1, 0]
        self.assertEqual(integral_type(group, [1, 1], [minus]),
                         [[0, 1, []], [1, 1, []]])

    def test_coinvariant_norm_is_z_mod_p(self):
        group = G.cyclic(3)
        self.assertEqual(coinvariant_type(group, [1, 1], [group.norm()]),
                         [[0, 0, [3]], [1, 0, []]])

    def test_rank_comes_from_smith_not_from_the_diagonal(self):
        """The all-ones 3x3 has diagonal (1,1,1) and rank 1.

        Reading the diagonal instead of the Smith form reports rank 3 and changes
        H_0 from Z^2 to 0; this is the bug the first run of ``bound.py`` had.
        """
        block = G.free_block(G.cyclic(3), G.cyclic(3).norm())
        self.assertEqual([block[i][i] for i in range(3)], [1, 1, 1])
        self.assertEqual(sum(1 for value in I.diagonal(I.smith(block)[0]) if value), 1)
        self.assertEqual(B.type_of([3], [])[0][1], 3)
        ones = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
        self.assertEqual(B.type_of([3, 3], [ones]), [[0, 2, []], [1, 2, []]])

    def test_shift_control_moves_the_type(self):
        group = G.cyclic(3)
        coin_ranks, coin_diffs = G.coinvariant_complex(group, [1, 1], [group.norm()])
        zero = [[[0] * len(coin_ranks)]]
        self.assertEqual(B.type_of(coin_ranks, zero), [[0, 1, []], [1, 1, []]])
        self.assertNotEqual(B.type_of(coin_ranks, coin_diffs), B.type_of(coin_ranks, zero))
        with self.assertRaises(ValueError):
            B.type_of(coin_ranks, [])


class TestGroups(unittest.TestCase):
    def test_orders(self):
        expected = {"C2": 2, "C3": 3, "C4": 4, "C5": 5, "V4": 4, "C6": 6,
                    "S3": 6, "D4": 8, "Q8": 8, "C9": 9}
        found = {group.name: group.order for group in G.catalogue()}
        self.assertEqual(found, expected)

    def test_q8_is_a_group_of_exponent_four(self):
        """Q8 has order 8 and exponent 4, so the |G| bound is not the group exponent."""
        group = G.quaternion()
        order = group.order
        identity = group.index[tuple(range(order))]
        exponents = []
        for element in range(order):
            power, count = element, 1
            while power != identity and count <= order:
                power = group.table[element][power]
                count += 1
            exponents.append(count)
        self.assertEqual(max(exponents), 4)
        self.assertEqual(order, 8)

    def test_lagrange(self):
        for group in G.catalogue():
            identity = group.index[tuple(range(len(group.elements[0])))]
            for element in range(group.order):
                power, count = element, 1
                while power != identity and count <= group.order + 1:
                    power = group.table[element][power]
                    count += 1
                self.assertEqual(group.order % count, 0, (group.name, element, count))

    def test_norm_matrix_is_all_ones(self):
        group = G.cyclic(3)
        block = G.free_block(group, group.norm())
        self.assertEqual(block, [[1, 1, 1], [1, 1, 1], [1, 1, 1]])

    def test_regular_representation_is_a_homomorphism(self):
        for group in G.catalogue():
            for left in range(group.order):
                for right in range(group.order):
                    product = I.matmul(unit_block(group, left), unit_block(group, right))
                    self.assertEqual(product, unit_block(group, group.table[left][right]),
                                     (group.name, left, right))


class TestEnumeration(unittest.TestCase):
    def test_exhaustive_entries_are_distinct(self):
        """Sharing one code across blocks was a real bug; distinct codes must differ."""
        group = G.cyclic(3)
        seen = {tuple(tuple(vector) for vector in B.exhaustive_entries(group, 2, code))
                for code in range(27)}
        self.assertEqual(len(seen), 27)
        self.assertEqual(B.exhaustive_entries(group, 1, 0), [[-1, -1, -1]])
        self.assertEqual(B.exhaustive_entries(group, 1, 1), [[0, -1, -1]])

    def test_complex_check_rejects_a_non_complex(self):
        group = G.cyclic(3)
        ranks = [1, 1, 1]
        good = [group.norm(), [1, -1, 0]]
        bad = [[1, -1, 0], [1, -1, 0]]
        self.assertTrue(G.check_complex(*G.free_complex(group, ranks, good)))
        self.assertFalse(G.check_complex(*G.free_complex(group, ranks, bad)))


class TestSharpness(unittest.TestCase):
    def test_norm_complex_attains_the_bound(self):
        """H_*(C) free, coinvariant exponent exactly |G|, for every catalogue group."""
        for group in G.catalogue():
            integral = integral_type(group, [1, 1], [group.norm()])
            coin = coinvariant_type(group, [1, 1], [group.norm()])
            self.assertTrue(B.torsion_free(integral), group.name)
            self.assertEqual(max(B.all_torsion_exponents(coin)), group.order, group.name)
            self.assertEqual(B.degree_factors(coin, 0), [group.order], group.name)

    def test_control_exceeds_the_bound_and_has_torsion(self):
        """Round 102's [[N,0],[1,N]]: Z/9 against |G| = 3, with Z/3 in H_*(C).

        The driver and this suite must exercise the *same* witness, so the test reads
        ``B.control()`` rather than rebuilding it; a divergence between the two is how
        the missing fourth block went unnoticed once.
        """
        witness = B.control()
        self.assertFalse(witness["integral_free"])
        self.assertEqual(B.degree_factors(witness["integral_type"], 0), [3])
        self.assertEqual(B.degree_factors(witness["coinvariant_type"], 0), [9])
        self.assertEqual(witness["coinvariant_exponent"], 9)
        self.assertTrue(witness["exceeds_order"])


class TestGates(unittest.TestCase):
    def test_gate_a_flags_a_violation(self):
        """A hand-made row that breaks the |G| bound must be reported."""
        rows = [{"group": "C3", "order": 3, "ranks": [1, 1],
                 "integral_type": [[0, 0, []], [1, 1, []]],
                 "coinvariant_type": [[0, 0, [9]], [1, 0, []]]}]
        gate = B.gate_a_b(rows, 3)
        self.assertEqual(len(gate["free_violations"]), 1)
        self.assertEqual(len(gate["factors_beyond_plain_bound"]), 1)

    def test_gate_a_accepts_the_norm_row(self):
        group = G.cyclic(3)
        rows = [{"group": "C3", "order": 3, "ranks": [1, 1],
                 "integral_type": integral_type(group, [1, 1], [group.norm()]),
                 "coinvariant_type": coinvariant_type(group, [1, 1], [group.norm()])}]
        gate = B.gate_a_b(rows, 3)
        self.assertEqual(gate["free_violations"], [])
        self.assertEqual(gate["bound_violations"], [])
        self.assertEqual(gate["free_degrees_with_torsion"], 1)

    def test_retro_gate_on_the_published_tables(self):
        """Both published tables, 32 rows each, every factor divides its subgroup order."""
        report = B.retro_gate()
        for side in ("invariant", "coinvariant"):
            self.assertEqual(report[side]["rows"], 32, side)
            self.assertGreater(report[side]["factors"], 100, side)
            self.assertEqual(report[side]["violations"], [], side)
        self.assertEqual(len(report["invariant"]["attains_order"]), 6)
        self.assertEqual(len(report["coinvariant"]["attains_order"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
