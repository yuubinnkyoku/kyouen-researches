"""Controls for the integral homology of ``C_H``.

The point of the round is that ``C_H`` is *not* degreewise free, so every control here
either has a genuine ``Z/2`` summand or a ``3`` in a differential.  A control whose
buildings are all free would not exercise the part of the code that is new.
"""

import unittest

import integral as I


def record_from(live, dead, diffs):
    """Build a block record from full differentials.

    ``diffs[k]`` is ``n_(k-1) x n_k`` with rows and columns live-then-dead, and
    ``diffs[0]`` is unused.  Dead rows and dead columns are reduced mod 2 exactly as
    ``blocks.blocks`` does, so the fixture and the real data go through the same code.
    """
    degrees = len(live)
    a, b, c, e = {}, {}, {}, {}
    for k in range(1, degrees):
        rows, dead_rows = live[k - 1], dead[k - 1]
        matrix = diffs[k]
        a_cols, b_cols, c_cols, e_cols = [], [], [], []
        for i in range(live[k]):
            a_cols.append({r: matrix[r][i] for r in range(rows) if matrix[r][i]})
            b_cols.append({r: matrix[rows + r][i] % 2 for r in range(dead_rows)
                           if matrix[rows + r][i] % 2})
        for j in range(dead[k]):
            column = live[k] + j
            c_cols.append({r: matrix[r][column] for r in range(rows)
                           if matrix[r][column]})
            e_cols.append({r: matrix[rows + r][column] % 2 for r in range(dead_rows)
                           if matrix[rows + r][column] % 2})
        a[k], b[k], c[k], e[k] = a_cols, b_cols, c_cols, e_cols
    return {"A": a, "B": b, "C": c, "E": e,
            "live_counts": live, "dead_counts": dead,
            "all_counts": [live[k] + dead[k] for k in range(degrees)]}


class SmithTest(unittest.TestCase):
    def test_diagonal_and_divisibility(self):
        matrix = [[4, 6, 2], [2, 4, 8]]
        s, _u, _v = I.smith(matrix)
        diag = I.diagonal(s)
        self.assertTrue(all(s[i][j] == 0 for i in range(2) for j in range(3) if i != j))
        self.assertTrue(all(value >= 0 for value in diag))
        for left, right in zip(diag, diag[1:]):
            if left:
                self.assertEqual(right % left, 0)

    def test_known_invariant_factors(self):
        # diag(2, 3) has Smith form (1, 6) because 2 does not divide 3
        s, _u, _v = I.smith([[2, 0], [0, 3]])
        self.assertEqual(I.diagonal(s), [1, 6])

    def test_zero_matrix(self):
        s, u, v = I.smith([[0, 0], [0, 0]])
        self.assertEqual(I.diagonal(s), [0, 0])
        self.assertEqual(u, I.identity(2))
        self.assertEqual(v, I.identity(2))

    def test_wide_and_tall(self):
        for matrix in ([[2, 4, 6]], [[2], [4], [6]], [[1, 2], [3, 4], [5, 6]]):
            s, u, v = I.smith(matrix)
            self.assertEqual(I.matmul(I.matmul(u, matrix), v), s)

    def test_kernel_of_wide_matrix(self):
        # x + y + z = 0 over Z, kernel of rank 2
        basis = I.kernel_basis([[1, 1, 1]])
        self.assertEqual(I.shape(basis), (3, 2))
        self.assertEqual(I.matmul([[1, 1, 1]], basis), [[0, 0]])

    def test_solve_reports_impossible(self):
        with self.assertRaises(AssertionError):
            I.solve([[2]], [[1]])


class CongruenceTest(unittest.TestCase):
    def test_basis_is_square_and_spans_the_congruence_lattice(self):
        # {f : f_1 + f_2 is even} has index 2 in Z^2
        basis = I.congruence_basis([[1, 1]], 2)
        self.assertEqual(I.shape(basis), (2, 2))
        self.assertEqual(abs(I.diagonal(I.smith(basis)[0])[0] *
                             I.diagonal(I.smith(basis)[0])[1]), 2)

    def test_every_basis_vector_satisfies_the_congruence(self):
        for bbar in ([[1, 0, 0], [0, 1, 1]], [[1, 1, 1, 1]], [[0, 0]]):
            cols = I.shape(bbar)[1]
            basis = I.congruence_basis(bbar, cols)
            product = I.matmul(bbar, basis)
            for row in product:
                for value in row:
                    self.assertEqual(value % 2, 0)

    def test_full_rank(self):
        basis = I.congruence_basis([[1, 1, 0]], 3)
        self.assertEqual(I.rank_from_smith(I.smith(basis)[0]), 3)


class HomologyTest(unittest.TestCase):
    def check(self, live, dead, diffs, expected):
        record = record_from(live, dead, diffs)
        rows = I.homology_rows(record)
        self.assertEqual(rows, expected)

    def uct(self, live, dead, diffs):
        """Free fixtures only: the universal coefficient formula needs a free complex."""
        record = record_from(live, dead, diffs)
        rows = I.homology_rows(record)
        self.assertEqual(I.betti_f2(record), I.uct_prediction(rows))
        return rows

    def test_one_vertex(self):
        self.check([1], [0], [None], [[0, 1, []]])

    def test_dead_edge_over_a_vertex(self):
        # C_1 = Z/2, C_0 = Z, d = 0: a genuine Z/2 in homology
        self.check([1, 0], [0, 1], [None, [[0]]],
                   [[0, 1, []], [1, 0, [2]]])

    def test_three_in_a_live_differential(self):
        self.check([1, 1], [0, 0], [None, [[3]]],
                   [[0, 0, [3]], [1, 0, []]])

    def test_three_plus_a_dead_summand(self):
        # C_1 = Z (+) Z/2 with d = 0, C_0 = Z with d_1 = 3 on the free part
        self.check([1, 1], [0, 1], [None, [[3, 0]]],
                   [[0, 0, [3]], [1, 0, [2]]])

    def test_two_dead_degrees(self):
        self.check([1, 0, 0], [0, 1, 1], [None, [[0]], [[0]]],
                   [[0, 1, []], [1, 0, [2]], [2, 0, [2]]])

    def test_dead_cell_mapping_onto_a_dead_cell(self):
        # d_1 takes the Z/2 in degree 1 onto the Z/2 in degree 0, so H_1 = 0
        self.check([1, 0], [1, 1], [None, [[0], [1]]],
                   [[0, 1, []], [1, 0, []]])

    def test_odd_and_two_torsion_in_one_complex(self):
        # C_2 = Z, C_1 = Z (+) Z/2, C_0 = Z;  d_2 = (3, 0), d_1 = (0, 0)
        # Z/2 (+) Z/3 comes back as the invariant factor Z/6, which is the same group
        self.check([1, 1, 1], [0, 1, 0], [None, [[0, 0]], [[3], [0]]],
                   [[0, 1, []], [1, 0, [6]], [2, 0, []]])
        self.assertEqual(I.prime_parts([6]), [2, 3])

    def test_free_control_with_two_degrees(self):
        # a circle: one vertex, one edge with zero differential
        self.check([1, 1], [0, 0], [None, [[0]]],
                   [[0, 1, []], [1, 1, []]])

    def test_uct_holds_on_free_complexes(self):
        self.uct([1, 1], [0, 0], [None, [[0]]])
        self.uct([1, 1], [0, 0], [None, [[3]]])
        self.uct([1, 2], [0, 0], [None, [[1, 0], [0, 3]]])

    def test_uct_fails_on_a_non_free_complex(self):
        # C_2 = Z/2, C_1 = Z/2, C_0 = Z with zero differentials.  H_2 = Z/2 and
        # H_1 = Z/2, so the formula would predict dim H_2(;F_2) = 2, but C_H (x) F_2
        # is three copies of F_2 with zero differentials, so the answer is 1.
        record = record_from([1, 0, 0], [0, 1, 1], [None, [[0]], [[0]]])
        rows = I.homology_rows(record)
        self.assertEqual(rows[2], [2, 0, [2]])
        self.assertEqual(I.betti_f2(record)[2], 1)
        self.assertEqual(I.uct_prediction(rows)[2], 2)

    def test_a_dead_summand_does_not_change_the_free_rank(self):
        # C_1 = Z (+) Z/2 over one vertex: one free class from the Z, one Z/2
        rows = I.homology_rows(record_from([1, 1], [0, 1], [None, [[0, 0]]]))
        self.assertEqual(rows[1][1], 1)
        self.assertEqual(rows[1][2], [2])

    def test_chain_map_gate_fires(self):
        # ``A`` is the intersection of the live-block kernel with a congruence on the
        # dead block.  Keeping only the congruence (the first draft of this module)
        # gives H_2 = Z here instead of 0, so this fixture is the regression test.
        self.check([1, 1, 1], [0, 1, 0], [None, [[0, 0]], [[3], [0]]],
                   [[0, 1, []], [1, 0, [6]], [2, 0, []]])
        record = record_from([1, 1, 1], [0, 1, 0], [None, [[0, 0]], [[3], [0]]])
        _count, diffs = I.chain_matrices(record)
        only_congruence = I.congruence_basis(diffs[2][1:], 1)
        self.assertEqual(only_congruence, I.identity(1))
        self.assertEqual(I.shape(I.cycle_lattice(diffs[2], 1, 1)), (1, 0))




class SparseModTwoTest(unittest.TestCase):
    """The sparse mod-2 rank must agree with the dense one on every fixture."""

    def test_agrees_with_dense(self):
        cases = [
            ([1], [0], [None]),
            ([1, 0], [0, 1], [None, [[0]]]),
            ([1, 1], [0, 0], [None, [[3]]]),
            ([1, 1], [0, 1], [None, [[3, 0]]]),
            ([1, 0, 0], [0, 1, 1], [None, [[0]], [[0]]]),
            ([1, 0], [1, 1], [None, [[0], [1]]]),
            ([1, 1, 1], [0, 1, 0], [None, [[0, 0]], [[3], [0]]]),
            ([1, 2], [0, 0], [None, [[1, 0], [0, 3]]]),
        ]
        for live, dead, diffs in cases:
            record = record_from(live, dead, diffs)
            self.assertEqual(I.betti_f2_sparse(record), I.betti_f2(record),
                             "dense and sparse mod-2 differ on %r/%r" % (live, dead))

    def test_sparse_rank_of_a_zero_matrix(self):
        self.assertEqual(I.f2_rank_sparse([set(), set(), set()]), 0)

    def test_sparse_rank_counts_pivots(self):
        self.assertEqual(I.f2_rank_sparse([{0, 1}, {1, 2}, {0, 2}]), 2)


class EvenEntryTest(unittest.TestCase):
    """An even entry of a live block is zero over F_2, and the sparse rank must know."""

    def test_even_live_entry(self):
        record = record_from([1], [0], [None])
        self.assertEqual(I.betti_f2_sparse(record), I.betti_f2(record))
        for matrix in ([[2]], [[4]], [[-2]], [[1]]):
            live, dead = [1, 1], [0, 0]
            record = record_from(live, dead, [None, matrix])
            self.assertEqual(I.betti_f2_sparse(record), I.betti_f2(record),
                             "dense and sparse differ on %r" % (matrix,))
        record = record_from([1, 1], [0, 0], [None, [[0]]])
        self.assertEqual(I.betti_f2_sparse(record), [1, 1])
        record = record_from([1, 1], [0, 0], [None, [[1]]])
        self.assertEqual(I.betti_f2_sparse(record), [0, 0])




class EmptyDegreeTest(unittest.TestCase):
    """An empty chain group must not crash and must contribute nothing."""

    def test_zero_dimensional_degree(self):
        rows = I.homology_rows(record_from([1], [0], [None]))
        self.assertEqual(rows, [[0, 1, []]])

    def test_empty_record(self):
        self.assertEqual(I.homology_rows(record_from([], [], [])), [])


if __name__ == "__main__":
    unittest.main()
