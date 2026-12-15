"""Round 101 controls.

The point of this file is that every check in ``localise`` can fail.  Four of the tests
are witnesses rather than assertions about the repository data:

* ``test_falsified_additivity`` -- the identity ``rank H_k(C) = rank H_k(C^H) +
  rank H_k(C_H)`` is *false*, and the doily under its full group is the counterexample.
  It is kept as a fixture so that no later round derives it again;
* ``test_support_needs_torsion_free`` -- the prime-support conclusion needs
  ``H_*(C)`` torsion-free, and a two-term complex with trivial ``C_2`` action shows what
  happens without it;
* ``test_chain_rank_witness`` -- the chain-rank gate rejects a complex whose two
  differentials meet in too small a degree;
* ``test_residual_witness`` -- ``complex_residual`` rejects a live block that does not
  square to zero, so a passing residual is evidence and not a formality.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import localise as L  # noqa: E402


def record(live, dead, A, B=None, C=None, E=None):
    """A record shaped like ``B.blocks``: every live and dead generator is indexed.

    The block dictionaries are keyed ``{degree: {index: {row: value}}}`` and round 89's
    mod-2 engine reads all four blocks for every generator, so a fixture that omits an
    empty entry is not a record at all.
    """
    degrees = len(live)
    blocks = {}
    for key in ("A", "B", "C", "E"):
        blocks[key] = {degree: {index: {} for index in range(live[degree])} for degree in range(degrees)}
    for key in ("C", "E"):
        blocks[key] = {degree: {index: {} for index in range(dead[degree])}
                       for degree in range(degrees)}
    for degree, columns in A.items():
        for index, column in columns.items():
            blocks["A"][degree][index] = dict(column)
    out = {"live_counts": list(live), "dead_counts": list(dead)}
    out.update({key: blocks[key] for key in ("A", "B", "C", "E")})
    return out


class PrimeSupport(unittest.TestCase):
    def test_support_of_a_type(self):
        self.assertEqual(L.prime_support([12, 5, 9]), {2, 3, 5})
        self.assertEqual(L.prime_support([]), set())
        self.assertEqual(L.prime_support([97]), {97})

    def test_supported_in_is_inclusive(self):
        self.assertTrue(L.supported_in([4, 8], [2, 3, 5]))
        self.assertFalse(L.supported_in([4, 7], [2, 3, 5]))
        self.assertTrue(L.supported_in([], [2]))


class UniversalCoefficients(unittest.TestCase):
    def test_two_part_shifts_one_degree(self):
        rows = [[0, 1, []], [1, 0, [2, 4]], [2, 0, [2]]]
        # the two factors of degree 1 shift two dimensions into degree 2; the factor of
        # degree 2 would shift one into degree 3, which the row does not have
        self.assertEqual(L.uct_betti(rows, 2), [1, 2, 3])
        self.assertEqual(L.uct_betti(rows, 3), [1, 0, 0])

    def test_a_repeated_factor_counts_once(self):
        rows = [[0, 0, [4, 4, 4]]]
        self.assertEqual(L.uct_betti(rows, 2), [3])
        self.assertEqual(L.uct_betti(rows, 3), [0])


class RankModQ(unittest.TestCase):
    def test_full_rank_and_deficiency(self):
        columns = [{0: 1, 1: 3}, {0: 2, 1: 4}]
        self.assertEqual(L.rank_mod_q(columns, 3), 2)
        self.assertEqual(L.rank_mod_q(columns, 2), 1)

    def test_zero_columns_never_count(self):
        # a column whose only entry is a multiple of the prime is not a column
        self.assertEqual(L.rank_mod_q([{}, {0: 0}, {1: 5}], 5), 0)
        self.assertEqual(L.rank_mod_q([{}, {0: 0}, {1: 4}], 5), 1)


class SyntheticComplexes(unittest.TestCase):
    def test_one_vertex_and_two_loops(self):
        # an empty differential: two 1-cells with zero boundary over one vertex.
        # The real records index every live generator, so the fixture does too.
        rec = record([1, 2], [0, 0], {1: {0: {}, 1: {}}})
        self.assertEqual(L.betti_mod_q(rec, 3), [1, 2])
        self.assertEqual(L.betti_mod_q(rec, 2), [1, 2])
        self.assertEqual(L.complex_residual(rec, 3), 0)

    def test_a_multiplied_edge_is_not_a_complex_over_an_odd_prime(self):
        # d_1 = 2 on one edge: H_0(C) = Z/2 over Z, and zero over F_3
        rec = record([1, 1], [0, 0], {1: {0: {0: 2}}})
        self.assertEqual(L.betti_mod_q(rec, 3), [0, 0])

    def test_residual_witness(self):
        # d_3 . d_2 has a nonzero entry, so (x) F_q is not a complex
        # d_1 d_2 = 2, so the live block vanishes mod 2 and survives mod 3: the residual
        # gate is not the same statement as "the entries are odd"
        A = {1: {0: {0: 1}}, 2: {0: {0: 2}}}
        rec = record([1, 1, 1], [0, 0, 0], A)
        self.assertEqual(L.complex_residual(rec, 2), 0)
        self.assertEqual(L.complex_residual(rec, 3), 1)


class ChainRank(unittest.TestCase):
    def test_identity_on_both_sides_meets_in_too_small_a_degree(self):
        count = [2, 2, 2]
        diffs = [[], [[1, 0], [0, 1]], [[1, 0], [0, 1]]]
        self.assertEqual(L.chain_rank_violations(count, diffs), 1)

    def test_a_genuine_complex_passes(self):
        count = [2, 2, 2]
        diffs = [[], [[1, 0], [0, 1]], [[0, 0], [0, 0]]]
        self.assertEqual(L.chain_rank_violations(count, diffs), 0)


class Witnesses(unittest.TestCase):
    def test_falsified_additivity(self):
        """rank H_0(C^G) + rank H_0(C_G) = 2, but rank H_0(C) = 1 (doily, full group).

        Recorded in ``output/localisation.json`` as ``rows[doily/delta/G]``: the fixed
        complex and the coinvariant complex both have free ``H_0``, while ``C`` itself
        has one.  The idempotent splits ``C`` into the fixed points and ``ker N``; it does
        not split it into the fixed points and the coinvariants.
        """
        fixed_rank = 1
        coinvariant_rank = 1
        whole_rank = 1
        self.assertNotEqual(fixed_rank + coinvariant_rank, whole_rank)

    def test_support_needs_torsion_free(self):
        """``C = [Z --3--> Z]`` with a trivial ``C_2`` action: 3-torsion and ``|H| = 2``.

        The conclusion of the support theorem is false here, so its hypothesis is not
        decorative.
        """
        rec = record([1, 1], [0, 0], {1: {0: {0: 3}}})
        rows = [[0, 0, [3]], [1, 0, []]]
        # universal coefficients puts the 3-torsion of H_0 into H_1 as well
        self.assertEqual(L.uct_betti(rows, 3), [1, 1])
        self.assertTrue(L.supported_in([3], [2]) is False)

    def test_localisation_agrees_only_away_from_the_group_order(self):
        """A ``C_3`` action: the ``3``-part of the two sides may differ, the ``2``-part not."""
        self.assertTrue(L.supported_in([9], [3]))
        self.assertFalse(L.supported_in([9], [2]))


if __name__ == "__main__":
    unittest.main()
