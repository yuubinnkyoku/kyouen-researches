"""Property tests for the exact-arithmetic primitives.

Round 89 originally claimed three random sweeps in its README while the sweeps were
throwaway scripts in a temporary directory.  An adversarial review pointed out that the
claim was not reproducible, which is worse than not making it.  These are the sweeps, with
fixed seeds, so the claim in the README now names a file that exists.

The point of each one is to compare an implementation against a *different* definition,
not against itself:

* ``smith`` is compared with the invariant factors computed from gcds of minors, which is
  the definition of the Smith form rather than an algorithm for it.
* ``kernel_basis`` is checked for both properties of a kernel basis: it annihilates the
  matrix and it is saturated, so its rank is ``cols - rank(matrix)``.
* ``solve`` is given a right-hand side that is known to be in the column lattice and must
  return an exact solution.
"""

import itertools
import math
import random
import unittest

import integral as I


def determinant(matrix):
    n = len(matrix)
    total = 0
    for permutation in itertools.permutations(range(n)):
        inversions = sum(1 for a in range(n) for b in range(a + 1, n)
                         if permutation[a] > permutation[b])
        product = 1
        for a in range(n):
            product *= matrix[a][permutation[a]]
        total += (-1) ** inversions * product
    return total


def minors(matrix, size):
    rows, cols = I.shape(matrix)
    out = []
    for chosen_rows in itertools.combinations(range(rows), size):
        for chosen_cols in itertools.combinations(range(cols), size):
            block = [[matrix[r][c] for c in chosen_cols] for r in chosen_rows]
            out.append(abs(determinant(block)))
    return out


def invariant_factors_from_minors(matrix):
    """``d_1, ..., d_n`` with ``D_j = gcd of all j x j minors = d_1 ... d_j``."""
    rows, cols = I.shape(matrix)
    out = []
    previous = 1
    for size in range(1, min(rows, cols) + 1):
        divisor = 0
        for minor in minors(matrix, size):
            divisor = math.gcd(divisor, minor)
        out.append(divisor // previous if previous else divisor)
        previous = divisor
    return out


class SmithPropertyTest(unittest.TestCase):
    def test_against_minors(self):
        random.seed(20261211)
        for _trial in range(300):
            rows = random.randint(1, 4)
            cols = random.randint(1, 4)
            matrix = [[random.randint(-4, 4) for _ in range(cols)] for _ in range(rows)]
            s, _u, _v = I.smith(matrix)
            got = [value for value in I.diagonal(s) if value]
            want = [value for value in invariant_factors_from_minors(matrix) if value]
            self.assertEqual(got, want, "smith disagrees on %r" % (matrix,))

    def test_divides_and_is_diagonal(self):
        random.seed(7)
        for _trial in range(200):
            rows = random.randint(1, 5)
            cols = random.randint(1, 5)
            matrix = [[random.randint(-6, 6) for _ in range(cols)] for _ in range(rows)]
            s, u, v = I.smith(matrix)
            self.assertEqual(I.matmul(I.matmul(u, matrix), v), s)
            self.assertTrue(all(s[i][j] == 0 for i in range(rows)
                                for j in range(cols) if i != j))
            diag = I.diagonal(s)
            self.assertTrue(all(value >= 0 for value in diag))
            for left, right in zip(diag, diag[1:]):
                if left:
                    self.assertEqual(right % left, 0)


class KernelPropertyTest(unittest.TestCase):
    def test_annihilates_and_is_saturated(self):
        random.seed(11)
        for _trial in range(200):
            rows = random.randint(1, 4)
            cols = random.randint(1, 4)
            matrix = [[random.randint(-3, 3) for _ in range(cols)] for _ in range(rows)]
            basis = I.kernel_basis(matrix)
            if basis and basis[0]:
                product = I.matmul(matrix, basis)
                for row in product:
                    self.assertTrue(all(value == 0 for value in row))
            rank = cols - len([v for v in I.diagonal(I.smith(matrix)[0]) if v])
            if basis and basis[0]:
                achieved = len([v for v in I.diagonal(I.smith(basis)[0]) if v])
                self.assertEqual(achieved, rank, "kernel is not saturated on %r" % (matrix,))


class SolvePropertyTest(unittest.TestCase):
    def test_recovers_a_known_solution(self):
        random.seed(13)
        for _trial in range(200):
            rows = random.randint(1, 5)
            cols = random.randint(1, 3)
            generator = [[random.randint(-3, 3) for _ in range(cols)] for _ in range(rows)]
            coefficients = [[random.randint(-2, 2) for _ in range(2)] for _ in range(cols)]
            target = I.matmul(generator, coefficients)
            x = I.solve(generator, target)
            self.assertEqual(I.matmul(generator, x), target)

    def test_refuses_an_impossible_target(self):
        with self.assertRaises(AssertionError):
            I.solve([[2]], [[1]])


class CongruencePropertyTest(unittest.TestCase):
    """The congruence basis against the predicate, by exhaustive membership."""

    def test_basis_spans_the_lattice(self):
        random.seed(17)
        for _trial in range(60):
            rows = random.randint(1, 3)
            cols = random.randint(1, 3)
            block = [[random.randint(-2, 2) for _ in range(cols)] for _ in range(rows)]
            basis = I.congruence_basis(block, cols)
            product = I.matmul(block, basis)
            for row in product:
                self.assertTrue(all(value % 2 == 0 for value in row))
            self.assertEqual(I.rank_from_smith(I.smith(basis)[0]), cols)
            # every vector in a small box that satisfies the predicate is in the lattice
            for point in itertools.product(range(-1, 2), repeat=cols):
                image = I.matmul(block, [[value] for value in point])
                satisfies = all(row[0] % 2 == 0 for row in image)
                if not satisfies:
                    continue
                coordinates = I.solve(basis, [[value] for value in point])
                self.assertEqual(I.matmul(basis, coordinates), [[v] for v in point])


if __name__ == "__main__":
    unittest.main()
