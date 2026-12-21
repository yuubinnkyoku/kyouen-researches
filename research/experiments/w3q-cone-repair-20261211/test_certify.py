"""Controls for ``certify.py``.

The important one is :meth:`TestResiduesAreNotIntegers.test_fixture_rank_is_twelve`, which
asserts the *opposite* of round 92's ``expectedFailure``.  Round 92 saved a ``17 x 22``
``0/1`` matrix and asserted its Smith form should report rank 10; the true integer rank is
12, an independent elimination over ``Q`` says 12, and the mod-2 rank is 10 because the
block is a residue block and not an integer matrix.  The fixture is kept as the standing
proof that those two numbers are allowed to differ.
"""

import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R92 = os.path.join(EXP, "w3q-connecting-map-20261211")
sys.path.insert(0, HERE)

import certify as C  # noqa: E402


def leibniz(matrix):
    """Determinant by the definition, for small matrices only."""
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    total = 0
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in matrix[1:]]
        total += (-1) ** j * matrix[0][j] * leibniz(minor)
    return total


class TestDeterminant(unittest.TestCase):
    def test_against_leibniz(self):
        generator = random.Random(11)
        for _ in range(20):
            n = generator.randint(1, 4)
            matrix = [[generator.randint(-5, 5) for _ in range(n)] for _ in range(n)]
            self.assertEqual(C.det_bareiss(matrix), leibniz(matrix), matrix)

    def test_singular_and_identity(self):
        self.assertEqual(C.det_bareiss([[1, 2], [2, 4]]), 0)
        self.assertEqual(C.det_bareiss([[1, 0, 0], [0, 7, 0], [0, 0, -3]]), -21)
        self.assertEqual(C.det_bareiss([[3]]), 3)


class TestSmith(unittest.TestCase):
    def test_against_minors(self):
        generator = random.Random(5)
        for _ in range(25):
            m, n = generator.randint(1, 4), generator.randint(1, 4)
            matrix = [[generator.randint(-3, 3) for _ in range(n)] for _ in range(m)]
            self.assertEqual(C.smith_checked(matrix)["diag"],
                             C.invariant_factors_by_minors(matrix), matrix)

    def test_moore_spaces(self):
        # M(Z/n, 1) as a two-cell complex: one 1-cell, one 2-cell attached with degree n.
        for n in (2, 3, 4, 8, 12):
            self.assertEqual(C.smith_checked([[n]])["diag"], [n])
        self.assertEqual(C.smith_checked([[4, 0], [0, 2]])["diag"], [2, 4])
        self.assertEqual(C.smith_checked([[0, 0], [0, 0]])["diag"], [0, 0])

    def test_wide_matrix_with_zero_row_block(self):
        # a zero row must not be mistaken for a zero column count
        matrix = [[0, 0, 0], [1, 2, 3]]
        self.assertEqual(C.smith_checked(matrix)["rank"], 1)
        self.assertEqual(C.smith_checked(matrix, n_cols=3)["diag"], [1, 0])

    def test_certificate_fires(self):
        """A corrupted transform must raise, not return a number."""
        original = C.smith

        def corrupted(rows, n_cols=None):
            diag, u, uinv, v, vinv = original(rows, n_cols)
            v = [list(row) for row in v]
            v[0][0] += 1
            return diag, u, uinv, v, vinv

        C.smith = corrupted
        try:
            with self.assertRaises(ArithmeticError):
                C.smith_checked([[2, 1], [1, 2]])
        finally:
            C.smith = original


class TestKernelAndCokernel(unittest.TestCase):
    def test_kernel_kills_and_counts(self):
        generator = random.Random(21)
        for _ in range(15):
            m, n = generator.randint(1, 4), generator.randint(1, 5)
            matrix = [[generator.randint(-3, 3) for _ in range(n)] for _ in range(m)]
            basis = C.kernel(matrix, n)
            rank = C.smith_checked(matrix, n)["rank"]
            self.assertEqual(len(basis), n - rank, matrix)
            for vector in basis:
                self.assertEqual([sum(row[i] * vector[i] for i in range(n)) for row in matrix],
                                 [0] * m, matrix)

    def test_cokernel_generator_is_killed(self):
        generator = random.Random(31)
        for _ in range(15):
            n = generator.randint(1, 4)
            matrix = [[generator.randint(-4, 4) for _ in range(n)] for _ in range(n)]
            if C.det_bareiss(matrix) == 0:
                continue
            for value, vector in C.cokernel_generators(matrix):
                image = [value * entry for entry in vector]
                # value * class must be in the image of the matrix
                solutions = C.solve_many(matrix, [image], n)
                self.assertIsNotNone(solutions[0], (matrix, value, vector))

    def test_solve_many_matches_multiplication(self):
        matrix = [[2, 1], [1, 3], [0, 1]]
        targets = [[5, 7, 1], [1, 1, 0], [4, 7, 2]]
        for target, solution in zip(targets, C.solve_many(matrix, targets)):
            if solution is None:
                continue
            self.assertEqual([sum(row[i] * solution[i] for i in range(2)) for row in matrix],
                             target)


class TestResiduesAreNotIntegers(unittest.TestCase):
    """The distinction round 92 conflated, kept as a permanent fixture."""

    def fixture(self):
        with open(os.path.join(R92, "output", "snf_rank_fixture.json")) as handle:
            return json.load(handle)

    def test_fixture_rank_is_twelve(self):
        block = self.fixture()["E3"]
        self.assertEqual(C.smith_checked(block)["rank"], 12)
        self.assertEqual(C.rank_over_q(block), 12)
        self.assertEqual(C.rank_mod(block, 2), 10)
        self.assertEqual(C.rank_mod(block, 3), 12)

    def test_round_92_transforms_satisfy_the_identity(self):
        """Reproduce the claim the README opens with: ``U A V = S`` for round 92's own ``U``, ``V``.

        Round 92 stored its fixture but not its transforms, so the identity has to be re-run
        through its own module.  Without this test the README's table row is an unverifiable
        assertion about code that lives in another directory.
        """
        import importlib.util
        path = os.path.join(R92, "bridge.py")
        spec = importlib.util.spec_from_file_location("round92_bridge_for_test", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        block = self.fixture()["E3"]
        diagonal, u, _uinv, v = module.smith_full(block, len(block[0]))
        rows, cols = len(block), len(block[0])
        product = [[sum(u[i][k] * block[k][j] for k in range(rows)) for j in range(cols)]
                   for i in range(rows)]
        product = [[sum(product[i][k] * v[k][j] for k in range(cols)) for j in range(cols)]
                   for i in range(rows)]
        expected = [[diagonal[i] if i == j and i < len(diagonal) else 0 for j in range(cols)]
                    for i in range(rows)]
        self.assertEqual(product, expected)
        self.assertEqual(sum(1 for value in diagonal if value), 12)

    def test_the_two_kernels_differ(self):
        block = self.fixture()["E3"]
        integer = C.kernel(block, len(block[0]))
        columns = C.masks([{r: block[r][j] for r in range(len(block)) if block[r][j]}
                           for j in range(len(block[0]))], len(block))
        over_f2 = C.kernel_masks(columns)
        self.assertEqual(len(integer), 22 - 12)
        self.assertEqual(len(over_f2), 22 - 10)
        self.assertNotEqual(len(integer), len(over_f2))

    def test_the_product_vanishes_only_mod_two(self):
        fixture = self.fixture()
        left, right = fixture["E3"], fixture["E4"]
        product = [[sum(left[i][k] * right[k][j] for k in range(len(right)))
                    for j in range(len(right[0]))] for i in range(len(left))]
        self.assertEqual(sum(1 for row in product for value in row if value % 2), 0)
        self.assertGreater(sum(1 for row in product for value in row if value), 0)


class TestF2(unittest.TestCase):
    def test_kernel_masks_are_coordinates(self):
        # two identical columns: the kernel is the diagonal, as a *coordinate* vector
        self.assertEqual(C.kernel_masks([1, 1]), [3])
        # a zero column is a free kernel vector: the map forgets that coordinate
        self.assertEqual(C.kernel_masks([1, 0]), [2])
        self.assertEqual(C.kernel_masks([0, 0]), [1, 2])
        self.assertEqual(C.kernel_masks([1, 2, 3]), [7])   # 1 xor 2 xor 3 = 0
        self.assertEqual(C.kernel_masks([1, 2, 4]), [])

    def test_quotient_and_rank(self):
        self.assertEqual(C.span_rank([1, 2, 3]), 2)
        self.assertEqual(len(C.quotient_vectors([3], [])), 1)
        self.assertEqual(len(C.quotient_vectors([3], [3])), 0)
        self.assertEqual(len(C.quotient_vectors([1, 2, 3], [1])), 1)
        self.assertEqual(len(C.quotient_vectors([1, 2, 4], [1, 2])), 1)

    def test_coordinates_solve(self):
        generators = [0b011, 0b110]
        self.assertEqual(C.coefficients_of(C.coordinates(generators, 0b101), 2), [1, 1])
        self.assertIsNone(C.coordinates(generators, 0b100))


if __name__ == "__main__":
    unittest.main()
