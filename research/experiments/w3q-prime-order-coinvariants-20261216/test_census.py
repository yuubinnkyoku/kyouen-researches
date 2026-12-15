"""Round 102 controls.

The load-bearing one is ``test_les_fixture``: a complex whose integral homology is free
abelian and whose coinvariant homology is not.  It is the counterexample to the
inference round 101's theorem nearly invited -- "``H_*(C)`` torsion-free forces
``H_*(C_P)`` torsion-free" -- and the reason the failure is invisible to any argument
that treats a subquotient of a free abelian group as free.
"""

import importlib.util
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import census as S  # noqa: E402


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


I = load("integral102", os.path.join(EXPERIMENTS, "w3q-coinvariant-integral-20261211",
                                     "integral.py"))


def cyclic_permutation(order):
    """The regular action of a generator of Z/order on (ZP)^1, in the basis e, te, ..."""
    return [[1 if column == (row + 1) % order else 0 for column in range(order)]
            for row in range(order)]


def augmentation(order):
    """N = sum t^i, as a matrix on the regular module."""
    return [[1] * order for _ in range(order)]


def homology_type(count, diffs):
    """(free rank, invariant factors) per degree, for a complex of free abelian groups.

    ``diffs[k]`` maps degree ``k`` to degree ``k-1``; ``count`` is the rank per degree.
    """
    out = []
    for degree in range(len(count)):
        up = diffs[degree] if degree < len(diffs) else []
        down = diffs[degree + 1] if degree + 1 < len(diffs) else []
        s_up, _u, _v = I.smith(up) if up else ([], [], [])
        s_down = I.smith(down)[0] if down else []
        up_diag = I.diagonal(s_up) if up else []
        down_diag = I.diagonal(s_down) if down else []
        up_rank = sum(1 for value in up_diag if value)
        down_rank = sum(1 for value in down_diag if value)
        divisors = [value for value in down_diag[:down_rank] if value > 1]
        out.append((count[degree] - up_rank - down_rank, divisors))
    return out


class RecursionTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(S.counts_from_betti([2, 3, 1], [1, 1, 0]), [1, 1, 0])

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            S.counts_from_betti([1, 2], [1])

    def test_round_trip_through_universal_coefficients(self):
        degrees = [[0, 1, []], [1, 0, [4]], [2, 2, [9, 9]], [3, 0, [2, 12]]]
        for prime in (2, 3):
            betti = S.betti_from_type(degrees, prime)
            ranks = [rank for _degree, rank, _f in degrees]
            self.assertEqual(S.counts_from_betti(betti, ranks),
                             S.type_counts(degrees, prime))

    def test_exponent_is_invisible_to_the_census(self):
        coarse = [[0, 0, [5]]]
        fine = [[0, 0, [25]]]
        self.assertEqual(S.type_counts(coarse, 5), S.type_counts(fine, 5))
        self.assertEqual(S.betti_from_type(coarse, 5), S.betti_from_type(fine, 5))

    def test_negative_count_is_reported(self):
        # A rank above the mod-q dimension is impossible, and shows up one degree later.
        counts = S.counts_from_betti([2, 1], [1, 1])
        self.assertEqual(S.negative_degrees(counts), [1])

    def test_shifted_rank_breaks_the_census(self):
        degrees = [[0, 1, []], [1, 0, [5]], [2, 2, []]]
        betti = S.betti_from_type(degrees, 5)
        ranks = [rank for _degree, rank, _f in degrees]
        self.assertEqual(S.counts_from_betti(betti, ranks), S.type_counts(degrees, 5))
        shifted = S.counts_from_betti(betti, [rank + 1 for rank in ranks])
        self.assertNotEqual(shifted, S.type_counts(degrees, 5))

    def test_prime_divisors(self):
        self.assertEqual(S.prime_divisors(720), [2, 3, 5])
        self.assertEqual(S.prime_divisors(81), [3])
        self.assertEqual(S.prime_divisors(5), [5])
        self.assertEqual(S.prime_divisors(1), [])


class FixtureTest(unittest.TestCase):
    """C = (ZP --N--> ZP): free integral homology, non-free coinvariants."""

    order = 3

    def test_integral_homology_is_free(self):
        generator = cyclic_permutation(self.order)
        # The generator has order p, so N generates the invariants and N N = p N.
        self.assertEqual(I.matmul(generator, I.matmul(generator, generator)),
                         I.identity(self.order))
        diffs = [I.zero(self.order, self.order), augmentation(self.order)]
        count = [self.order, self.order]
        homology = homology_type(count, diffs)
        self.assertEqual(homology[0][0], self.order - 1)  # Z^2
        self.assertEqual(homology[0][1], [])
        # ker N has rank p - 1: N is the all-ones matrix, of rank one.
        self.assertEqual(homology[1][0], self.order - 1)
        self.assertEqual(homology[1][1], [])

    def test_the_coinvariant_complex_is_Z_mod_p(self):
        # On the coinvariants N acts as multiplication by |P|: the augmentation of N is
        # 3, and (ZP)_P = Z.
        coinvariant = [I.zero(1, 1), [[self.order]]]
        homology = homology_type([1, 1], coinvariant)
        self.assertEqual(homology[0], (0, [self.order]))
        self.assertEqual(homology[1], (0, []))

    def test_the_census_alone_would_not_have_seen_it(self):
        # The free ranks of C say nothing about torsion: only the mod-p dimension of the
        # coinvariant complex does, and that needs the coinvariant complex.
        coinvariant = [I.zero(1, 1), [[self.order]]]
        homology = homology_type([1, 1], coinvariant)
        degrees = [[degree, rank, factors]
                   for degree, (rank, factors) in enumerate(homology)]
        self.assertEqual(S.type_counts(degrees, self.order), [1, 0])

    def test_a_quotient_of_free_need_not_be_free(self):
        # coker(Z --3--> Z) = Z/3 while both groups are free.
        s, _u, _v = I.smith([[self.order]])
        self.assertEqual(I.diagonal(s), [self.order])

    def test_two_term_decomposition_fails(self):
        """The two pieces are both Z/p while H_1(C_P) = 0: the formula predicts p*p.

        This is the regression left by the review that caught the round's first mistake.
        The basis below is the augmentation ideal of Z/3, i.e. ker N.
        """
        order = self.order
        self.assertEqual(order, 3)
        generator = cyclic_permutation(order)
        step = [[generator[r][c] - (1 if r == c else 0) for c in range(order)]
                for r in range(order)]
        basis = ([1, -1, 0], [0, 1, -1])
        for vector in basis:
            self.assertEqual(
                [sum(augmentation(order)[r][c] * vector[c] for c in range(order))
                 for r in range(order)], [0, 0, 0])
        columns = []
        for vector in basis:
            columns.append([sum(step[r][c] * vector[c] for c in range(order))
                            for r in range(order)])
        # in the basis above the first row is the first coordinate and the
        # second row is the second minus the first
        coefficients = [[column[0], column[1] + column[0]] for column in columns]
        matrix = [[coefficients[column][row] for column in range(2)] for row in range(2)]
        coker_beta = [value for value in I.diagonal(I.smith(matrix)[0]) if value > 1]
        self.assertEqual(coker_beta, [order])
        # ker alpha_0 = H_0(C^P), which equals Z/p here
        fixed = homology_type([1, 1], [I.zero(1, 1), [[order]]])
        self.assertEqual(fixed[0], (0, [order]))
        # and H_1(C_P) vanishes, so the product of the two pieces is not |tor H_1|
        coinvariant = homology_type([1, 1], [I.zero(1, 1), [[order]]])
        self.assertEqual(coinvariant[1], (0, []))
        # the formula would give |tor H_1(C_P)| = p*p = 9, and the truth is 1
        self.assertEqual(order * order, 9)


class StoredRowTest(unittest.TestCase):
    """The doily's Sylow5 row, as round 101 recorded it."""

    betti = [1, 1, 3, 1, 1]
    ranks = [1, 0, 2, 0, 0]
    factors = [[], [5], [], [5], []]

    def test_counts_match_the_stored_type(self):
        degrees = [[degree, self.ranks[degree], self.factors[degree]]
                   for degree in range(len(self.ranks))]
        self.assertEqual(S.counts_from_betti(self.betti, self.ranks),
                         S.type_counts(degrees, 5))

    def test_mod_two_would_have_missed_the_torsion(self):
        degrees = [[degree, self.ranks[degree], self.factors[degree]]
                   for degree in range(len(self.ranks))]
        self.assertEqual(S.type_counts(degrees, 2), [0] * len(self.ranks))
        self.assertEqual(S.betti_from_type(degrees, 2), self.ranks)


if __name__ == "__main__":
    unittest.main()
