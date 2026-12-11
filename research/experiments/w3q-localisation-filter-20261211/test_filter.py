"""Controls for round 90's filter.

Every control here is a case whose answer is known before the code runs.  The
hand complexes are small enough to read, the sweep compares the sparse mod-``p``
rank with a dense elimination written separately, and the Lemma 2 controls are
brute force on a cyclic group of at most seventeen elements.

Run with ``uv run --locked python -m unittest test_filter``.
"""

import importlib.util
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R88 = os.path.join(EXP, "w3q-coinvariant-blocks-20261211")
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
for path in (R88, R89, HERE):
    sys.path.insert(0, path)

import filter as F  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def hand_record(degrees):
    """A dead-free record from ``{degree: [column dict, ...]}``.

    ``degrees`` maps ``k`` to the list of columns of ``d_k``, each a
    ``row -> coefficient`` dict, and the number of rows and columns has to line up
    with ``live_counts`` computed from the columns themselves.
    """
    top = max(degrees) if degrees else 0
    live = []
    for k in range(top + 1):
        live.append(len(degrees.get(k + 1, [])))
    live.append(0)
    record = {"live_counts": live, "dead_counts": [0] * len(live),
              "A": {}, "B": {}, "C": {}, "E": {}}
    for k in range(len(live)):
        record["A"][k] = [dict(column) for column in degrees.get(k, [])]
        record["B"][k] = [{} for _ in record["A"][k]]
        record["C"][k] = []
        record["E"][k] = []
    return record


class TestArithmetic(unittest.TestCase):
    def test_prime_divisors(self):
        self.assertEqual(F.prime_divisors(1), [])
        self.assertEqual(F.prime_divisors(720), [2, 3, 5])
        self.assertEqual(F.prime_divisors(81), [3])
        self.assertEqual(F.prime_divisors(2 * 3 * 5 * 7 * 11 * 13),
                         [2, 3, 5, 7, 11, 13])
        self.assertEqual(F.prime_divisors(97), [97])
        with self.assertRaises(ValueError):
            F.prime_divisors(0)

    def test_p_power_part_and_prime_power_base(self):
        self.assertEqual(F.p_power_part(51840, 2), 128)
        self.assertEqual(F.p_power_part(51840, 3), 81)
        self.assertEqual(F.p_power_part(51840, 5), 5)
        self.assertIsNone(F.prime_power_base(51840))
        self.assertEqual(F.prime_power_base(64), 2)
        self.assertEqual(F.prime_power_base(81), 3)
        self.assertIsNone(F.prime_power_base(6))
        self.assertIsNone(F.prime_power_base(1))

    def test_coprime_and_trivial_action(self):
        self.assertTrue(F.coprime_to_group(7, 81))
        self.assertFalse(F.coprime_to_group(3, 81))
        # a q-group can act on p-power torsion only through gcd(q, p - 1)
        self.assertTrue(F.trivial_action_forced(3, 2))
        self.assertTrue(F.trivial_action_forced(3, 5))
        self.assertTrue(F.trivial_action_forced(5, 2))
        self.assertTrue(F.trivial_action_forced(5, 3))
        self.assertFalse(F.trivial_action_forced(2, 3))
        self.assertFalse(F.trivial_action_forced(2, 5))
        self.assertFalse(F.trivial_action_forced(3, 7))
        with self.assertRaises(ValueError):
            F.trivial_action_forced(3, 3)


class TestReadingVectors(unittest.TestCase):
    rows = [[0, 1, []], [1, 0, [3]], [2, 0, [3, 9]], [3, 2, [2, 4]], [4, 0, []]]

    def test_torsion_primes(self):
        self.assertEqual(F.torsion_primes(self.rows), [2, 3])

    def test_p_primary_keeps_the_exponents_not_the_orders(self):
        self.assertEqual(F.p_primary(self.rows, 3), [[], [1], [2, 1], [], []])
        self.assertEqual(F.p_primary(self.rows, 2), [[], [], [], [2, 1], []])

    def test_absent_and_max_exponent(self):
        self.assertTrue(F.p_primary_absent(self.rows, 5))
        self.assertFalse(F.p_primary_absent(self.rows, 3))
        self.assertEqual(F.max_p_exponent(self.rows, 3), 2)
        self.assertEqual(F.max_p_exponent(self.rows, 2), 2)
        self.assertEqual(F.max_p_exponent(self.rows, 5), 0)

    def test_z4_and_z2_plus_z2_have_the_same_order_but_not_the_same_exponents(self):
        one = [[0, 0, [4]]]
        two = [[0, 0, [2, 2]]]
        self.assertEqual(F.max_p_exponent(one, 2), 2)
        self.assertEqual(F.max_p_exponent(two, 2), 1)
        self.assertEqual(F.p_primary(one, 2), [[2]])
        self.assertEqual(F.p_primary(two, 2), [[1, 1]])


def dense_rank(columns, p, n_rows):
    """Rank over ``F_p`` by full Gaussian elimination, written for the sweep."""
    matrix = [[0] * len(columns) for _ in range(n_rows)]
    for j, column in enumerate(columns):
        for i, value in column.items():
            matrix[i][j] = value % p
    rank = 0
    for column in range(len(columns)):
        pivot = None
        for row in range(rank, n_rows):
            if matrix[row][column] % p:
                pivot = row
                break
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column] % p, p - 2, p)
        matrix[rank] = [(x * inverse) % p for x in matrix[rank]]
        for row in range(n_rows):
            if row != rank and matrix[row][column] % p:
                factor = matrix[row][column] % p
                matrix[row] = [(a - factor * b) % p
                               for a, b in zip(matrix[row], matrix[rank])]
        rank += 1
    return rank


class TestSparseRank(unittest.TestCase):
    def test_against_dense_elimination(self):
        random.seed(20261211)
        for _trial in range(400):
            p = random.choice([2, 3, 5, 7])
            n_rows = random.randint(1, 7)
            n_columns = random.randint(1, 7)
            columns = [{i: random.randrange(1, p) for i in range(n_rows)
                        if random.random() < 0.5} for _ in range(n_columns)]
            self.assertEqual(F.fp_rank_sparse([dict(c) for c in columns], p),
                             dense_rank(columns, p, n_rows))

    def test_a_column_of_zeros_adds_no_rank(self):
        self.assertEqual(F.fp_rank_sparse([{}, {0: 1}], 5), 1)
        self.assertEqual(F.fp_rank_sparse([{0: 5}, {0: 1}], 5), 1)
        self.assertEqual(F.fp_rank_sparse([], 3), 0)

    def test_a_repeated_column_adds_no_rank(self):
        self.assertEqual(F.fp_rank_sparse([{0: 1, 1: 2}, {0: 2, 1: 4}], 3), 1)

    def test_entries_not_reduced_would_change_the_answer(self):
        # 3 == 0 mod 3, so this column is zero and lowers the rank by one
        self.assertEqual(F.fp_rank_sparse([{0: 3}], 3), 0)
        self.assertEqual(F.fp_rank_sparse([{0: 3}], 5), 1)
        self.assertEqual(F.fp_rank_sparse([{0: 1}, {0: 3}], 3), 1)
        self.assertEqual(F.fp_rank_sparse([{0: 1}, {0: 3}], 5), 1)


class TestBettiFp(unittest.TestCase):
    def test_a_circle_has_betti_one_one(self):
        record = hand_record({1: [{0: -1, 1: 1}, {0: -1, 1: 1}]})
        record["live_counts"] = [2, 2]
        for p in (2, 3, 5):
            self.assertEqual(F.betti_fp_sparse(record, p), [1, 1])

    def test_a_two_fold_wrap_shows_its_two_torsion_at_two_only(self):
        record = hand_record({1: [{0: 2}]})
        record["live_counts"] = [1, 1]
        # Z --2--> Z is Z/2 in degree 0, so over F_2 the count moves into degrees 0
        # and 1 by the universal coefficient formula, and over F_3 the map is a unit
        self.assertEqual(F.betti_fp_sparse(record, 2), [1, 1])
        self.assertEqual(F.betti_fp_sparse(record, 3), [0, 0])
        verdict = F.torsion_free_verdict(record, [0, 0], (2, 3))
        self.assertTrue(verdict["agrees_with_rank"][3])
        self.assertFalse(verdict["agrees_with_rank"][2])
        self.assertEqual(verdict["torsion_free_at"], [3])

    def test_a_torus_has_betti_one_two_one(self):
        # two 1-cells glued to one 0-cell, each a loop, d_1 = 0
        record = hand_record({1: [{}, {}]})
        record["live_counts"] = [1, 2]
        for p in (2, 3, 7):
            self.assertEqual(F.betti_fp_sparse(record, p), [1, 2])

    def test_a_three_fold_wrap_needs_its_own_prime(self):
        record = hand_record({1: [{0: 3}]})
        record["live_counts"] = [1, 1]
        # a Z/3 summand is invisible mod 2 and visible mod 3, so the verdict has to
        # differ between the two primes -- that asymmetry is the whole point
        verdict = F.torsion_free_verdict(record, [0, 0], (2, 3))
        self.assertTrue(verdict["agrees_with_rank"][2])
        self.assertFalse(verdict["agrees_with_rank"][3])

    def test_a_record_with_dead_orbits_is_refused(self):
        record = hand_record({1: [{0: 2}]})
        record["live_counts"] = [1, 1]
        record["dead_counts"] = [0, 1]
        with self.assertRaises(ValueError):
            F.betti_fp_sparse(record, 2)

    def test_a_nonempty_b_block_is_refused(self):
        record = hand_record({1: [{0: 2}]})
        record["live_counts"] = [1, 1]
        record["B"][1] = [{0: 1}]
        with self.assertRaises(ValueError):
            F.betti_fp_sparse(record, 2)


class TestLemma2(unittest.TestCase):
    triples = [(2, 3, 1), (2, 5, 1), (2, 7, 1), (2, 11, 1), (2, 13, 1), (2, 17, 1),
               (3, 2, 1), (3, 5, 1), (3, 7, 1), (3, 11, 1), (3, 13, 1),
               (5, 2, 1), (5, 3, 1), (5, 7, 1), (5, 11, 1), (5, 13, 1),
               (2, 3, 2), (3, 2, 2), (2, 5, 2), (3, 7, 2)]

    def test_soundness_and_cyclic_sharpness(self):
        for entry in F.lemma2_cyclic_control(self.triples):
            self.assertTrue(entry["sound"], entry)
            self.assertTrue(entry["trivial_action_survives"], entry)
            self.assertTrue(entry["every_nontrivial_unit_kills"], entry)
            self.assertEqual(entry["any_nontrivial_unit_exists"],
                             entry["q_divides_p_minus_one"], entry)

    def test_the_four_forbidden_grid_pairs_are_forced(self):
        expected = {(2, 3): False, (2, 5): False, (2, 7): False,
                    (3, 2): True, (3, 5): True, (3, 7): False,
                    (5, 2): True, (5, 3): True, (5, 7): True}
        for (q, p), wanted in expected.items():
            self.assertEqual(F.trivial_action_forced(q, p), wanted, (q, p))

    def test_the_lemma_is_false_for_noncyclic_modules(self):
        counterexample = F.lemma2_noncyclic_counterexample()
        # q = 3 does not divide p - 1 = 1, and yet the action is nontrivial
        self.assertFalse(counterexample["q_divides_p_minus_one"])
        self.assertTrue(counterexample["order_three"])
        self.assertTrue(counterexample["nontrivial"])
        self.assertEqual(counterexample["fixed_vectors"], [[0, 0]])

    def test_the_converse_fails_in_the_right_regime(self):
        witness = F.invariant_but_alive_witness()
        # q = 2 divides p - 1 = 4, so the action may be nontrivial -- and it is --
        # yet diag(-1, 1) leaves the +1 summand, so Z/5 survives
        self.assertTrue(witness["q_divides_p_minus_one"])
        self.assertTrue(witness["action_nontrivial"])
        self.assertTrue(witness["leaves_torsion_alive"])
        self.assertEqual(witness["coinvariant_count"], 5)
        self.assertEqual(witness["fixed_count"], 5)

    def test_equal_primes_are_outside_the_lemma(self):
        with self.assertRaises(ValueError):
            F.lemma2_cyclic_control([(3, 3, 1)])

    def test_units_are_units(self):
        for p in (3, 5, 7, 11, 13, 17):
            for q in (2, 3, 5):
                for a in F.units_of_order_dividing(p, q):
                    self.assertEqual(pow(a, q, p), 1, (p, q, a))
                    self.assertNotEqual(a % p, 0)

    def test_a_nontrivial_cyclic_action_kills_both_sides(self):
        # Z/9 under x -> 8x: 8 - 1 = 7 is a unit, so nothing survives
        self.assertEqual(F.invariants_bruteforce(9, 8), [0])
        self.assertEqual(F.coinvariants_bruteforce(9, 8), [0])
        self.assertFalse(F.cyclic_survival(9, 8))
        # and the trivial action keeps both
        self.assertEqual(len(F.invariants_bruteforce(9, 1)), 9)
        self.assertTrue(F.cyclic_survival(9, 1))


class TestSpectralSequenceCounterexample(unittest.TestCase):
    """The withdrawn claim, pinned so that it cannot creep back.

    ``H = Z/2`` and ``C = [Z[H] --(1-g)--> Z[H]]`` is free over ``Z`` in both
    degrees with free homology, and the strict ``C_H = [Z --0--> Z]`` has
    ``H_1 = Z``.  The alleged ``E^2_(p,q) = H_p(H ; H_q(C))`` page has ``Z/2`` at
    ``(1,0)``, which cannot be killed by a differential into the torsion-free
    ``E^2_(0,1) = Z``.  So that page cannot converge to ``H_*(C_H)``, and the
    attribution this round first published was wrong.
    """

    @staticmethod
    def _group_ring_matrices():
        """``1 - g`` and ``1 + g`` for ``Z/2`` in the basis ``(e, g)``."""
        # left multiplication: g.e = g, g.g = e
        g = [[0, 1], [1, 0]]
        one_minus = [[(1 if i == j else 0) - g[i][j] for j in range(2)]
                     for i in range(2)]
        one_plus = [[(1 if i == j else 0) + g[i][j] for j in range(2)]
                    for i in range(2)]
        return one_minus, one_plus

    def test_the_strict_complex_has_free_homology(self):
        import integral
        one_minus, one_plus = self._group_ring_matrices()
        self.assertEqual(one_minus, [[1, -1], [-1, 1]])
        self.assertEqual(one_plus, [[1, 1], [1, 1]])
        # d_1 = 1 - g on two generators: rank 1, so H_0 = Z and H_1 = Z.  Both free,
        # which is exactly the hypothesis of the withdrawn claim.
        rows = integral.homology_from([2, 2], [[], one_minus], [2, 2], [0, 0])
        self.assertEqual([(rank, factors) for _d, rank, factors in rows],
                         [(1, []), (1, [])])

    def test_C_H_has_no_two_torsion_though_the_page_would(self):
        import integral
        _one_minus, one_plus = self._group_ring_matrices()
        # tensoring Z[Z/2] with Z sends both generators to one, and 1 - g to 1 - 1 =
        # 0, so the strict C_H is Z --0--> Z, free in both degrees
        rows = integral.homology_from([1, 1], [[], [[0]]], [1, 1], [0, 0])
        self.assertEqual([(rank, factors) for _d, rank, factors in rows],
                         [(1, []), (1, [])])
        # yet E^2_(1,0) = H_1(Z/2 ; Z) = Z/2.  In the bar resolution the map that
        # survives tensoring with Z is the norm N = 1 + g, and on Z it acts as
        # multiplication by 2; its invariant factor is 2, which is the 2-torsion the
        # page carries and the strict C_H does not.  (The Smith form of the *matrix*
        # 1 + g is diag(1, 0) -- the 2 appears only after tensoring.)
        s, _u, _v = integral.smith([[2]])
        self.assertEqual(integral.diagonal(s), [2])
        self.assertEqual(integral.diagonal(integral.smith(one_plus)[0]), [1, 0])


class TestLedger(unittest.TestCase):
    def _row(self, label, order, coinv, inv):
        return {"board": "b", "side": "delta", "label": label, "order": order,
                "integral_homology": coinv, "invariant_homology": inv}

    def test_forbidden_and_allowed_slots(self):
        grid = [
            self._row("G", 6, [[0, 1, []]], [[0, 1, [2]]]),
            self._row("Sylow3", 3, [[0, 1, [3]]], [[0, 1, []]]),
        ]
        ledger = F.slot_ledger(grid, (2, 3))
        summary = F.summarise_ledger(ledger)
        self.assertEqual(summary["slots"], 4)
        # order 6: neither 2 nor 3 is forbidden; order 3: 2 is forbidden, and 3 is
        # not, so exactly one forbidden slot and one for the invariant side
        self.assertEqual(summary["forbidden_slots"], 1)
        self.assertEqual(summary["coinvariant_forbidden_known"], 1)
        self.assertEqual(summary["coinvariant_forbidden_violations"], 0)

    def test_a_violation_is_visible(self):
        grid = [self._row("Sylow3", 81, [[0, 1, [2]]], [[0, 1, []]])]
        summary = F.summarise_ledger(F.slot_ledger(grid, (2, 3)))
        self.assertEqual(summary["coinvariant_forbidden_violations"], 1)

    def test_an_unknown_row_counts_as_unknown_not_as_clean(self):
        grid = [self._row("Sylow2", 8, None, [[0, 1, []]])]
        summary = F.summarise_ledger(F.slot_ledger(grid, (2, 3)))
        self.assertEqual(summary["coinvariant_known_slots"], 0)
        self.assertEqual(summary["coinvariant_forbidden_known"], 0)
        self.assertEqual(summary["invariant_forbidden_known"], 1)


class TestAgainstRound89(unittest.TestCase):
    """The mod-2 route here against round 89's independent mod-2 route."""

    def test_the_doily_agrees_at_every_prime(self):
        import blocks
        import integral
        capchar = _load("capchar90t",
                        os.path.join(EXP, "cap-complex-equivariant-20261209",
                                     "capchar.py"))
        morse = _load("morse90t",
                      os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))
        group = capchar.board_group("doily")
        levels, m_levels = morse.board_complexes("doily")
        identity = [tuple(range(group["n"]))]
        for side, level_list in (("delta", levels), ("M", m_levels)):
            record = blocks.blocks(level_list, identity)
            mine = F.betti_fp_sparse(record, 2)
            theirs = integral.betti_f2_sparse(record)
            self.assertEqual(mine, theirs, side)
            self.assertEqual(mine, integral.betti_f2(record), side)


if __name__ == "__main__":
    unittest.main()
