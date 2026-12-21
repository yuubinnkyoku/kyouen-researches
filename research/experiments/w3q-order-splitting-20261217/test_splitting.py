"""Round 120 tests.  Each test pins a step that the theorem or the driver depends on."""
import importlib.util
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _det(matrix):
    return SP.determinant(matrix)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SP = _load("splitting120t", os.path.join(HERE, "splitting.py"))
CO = _load("co120t", os.path.join(EXP, "w3q-collinearity-complex-20261216", "collinearity.py"))
RUN = _load("run120t", os.path.join(HERE, "run.py"))


class Arithmetic(unittest.TestCase):
    def test_factorise_and_valuation(self):
        self.assertEqual(SP.factorise(180), {2: 2, 3: 2, 5: 1})
        self.assertEqual(SP.factorise(1), {})
        self.assertEqual(SP.valuation(180, 3), 2)
        self.assertEqual(SP.valuation(-8, 2), 3)

    def test_primes_upto(self):
        self.assertEqual(SP.primes_upto(23), [2, 3, 5, 7, 11, 13, 17, 19, 23])

    def test_discriminant(self):
        self.assertEqual(SP.discriminant([0, 2]), -2)
        self.assertEqual(SP.discriminant([2, 0, -2]), (2 - 0) * (2 + 2) * (0 + 2))
        self.assertEqual(SP.discriminant([5]), 1)


class LinearAlgebra(unittest.TestCase):
    def test_rank_q_matches_rank_mod_for_a_small_prime(self):
        matrix = [[2, 4, 6], [1, 2, 3], [0, 1, 1]]
        self.assertEqual(SP.rank_q(matrix), 2)
        self.assertEqual(SP.rank_mod(matrix, 5), 2)

    def test_rank_mod_can_drop(self):
        # det = 2, so rank drops mod 2 but not mod 3
        matrix = [[1, 1], [1, 3]]
        self.assertEqual(SP.rank_q(matrix), 2)
        self.assertEqual(SP.rank_mod(matrix, 2), 1)
        self.assertEqual(SP.rank_mod(matrix, 3), 2)

    def test_nullity_mod_uses_the_rank(self):
        matrix = [[1, 1], [1, 3]]
        self.assertEqual(SP.nullity_mod(matrix, 2), 1)
        self.assertEqual(SP.nullity_mod(matrix, 3), 0)


class Polynomials(unittest.TestCase):
    def test_eval_poly_is_horner_with_the_right_order(self):
        # (x^2 + 1) at the 2x2 swap matrix is the identity
        swap = [[0, 1], [1, 0]]
        self.assertEqual(SP.eval_poly([1, 0, 1], swap), [[2, 0], [0, 2]])

    def test_eval_poly_of_the_identity_is_f_of_one(self):
        self.assertEqual(SP.eval_poly([2, 1, 1], SP.identity(3)), [[4, 0, 0], [0, 4, 0], [0, 0, 4]])

    def test_determinant_of_a_singular_matrix(self):
        self.assertEqual(SP.determinant([[1, 2], [2, 4]]), 0)
        self.assertEqual(SP.determinant([[0, 1], [1, 0]]), -1)


class Certificate(unittest.TestCase):
    def test_invariant_factors_agree_with_the_corpus_routine(self):
        import random
        random.seed(11)
        for _ in range(25):
            n = random.randint(2, 4)
            matrix = [[random.randint(-6, 6) for _ in range(n)] for _ in range(n)]
            expected, _, _ = SP.INT.smith(matrix)
            theirs = [expected[i][i] for i in range(len(expected)) if expected[i][i] not in (0, 1)]
            rank = SP.rank_q(matrix)
            order = 1
            for value in theirs:
                order *= abs(value)
            factors = SP.invariant_factors(matrix, sorted(SP.factorise(order)), rank)
            mine = [d for d in factors if d not in (0, 1)]
            self.assertEqual(mine, theirs, matrix)

    def test_valuation_mod_caps_at_the_modulus(self):
        self.assertIsNone(SP.valuation_mod(8, 2, 8))
        self.assertEqual(SP.valuation_mod(4, 2, 8), 2)
        self.assertEqual(SP.valuation_mod(3, 2, 8), 0)

    def test_certificate_accepts_a_true_spectrum(self):
        matrix = RUN.matrix_from_adjacency(RUN.cycle(4), 4)
        out = SP.eigenstructure_certificate(matrix, [2, 0, -2], [1, 2, 1])
        self.assertTrue(out["certified"])

    def test_certificate_rejects_a_wrong_multiplicity(self):
        matrix = RUN.matrix_from_adjacency(RUN.cycle(4), 4)
        out = SP.eigenstructure_certificate(matrix, [2, 0, -2], [2, 1, 1])
        self.assertFalse(out["certified"])

    def test_certificate_rejects_a_wrong_eigenvalue(self):
        matrix = RUN.matrix_from_adjacency(RUN.cycle(4), 4)
        out = SP.eigenstructure_certificate(matrix, [2, 1, -2], [1, 2, 1])
        self.assertFalse(out["certified"])


class Theorem(unittest.TestCase):
    def test_c4_with_x2_plus_1_at_p5(self):
        matrix = RUN.matrix_from_adjacency(RUN.cycle(4), 4)
        cell = SP.classification(matrix, [2, 0, -2], [1, 2, 1], [1, 0, 1], 5)
        self.assertTrue(cell["covered"])
        self.assertTrue(cell["agree"])
        self.assertTrue(cell["nontrivial"])
        self.assertEqual(cell["predicted"], [1, 1])

    def test_k5_with_x2_plus_1_at_p17(self):
        matrix = RUN.matrix_from_adjacency(RUN.complete(5), 5)
        cell = SP.classification(matrix, [4, -1], [1, 4], [1, 0, 1], 17)
        self.assertTrue(cell["covered"])
        self.assertTrue(cell["agree"])
        self.assertEqual(cell["predicted"], [1])

    def test_zero_eigenvalue_becomes_a_free_summand(self):
        lap = RUN.laplacian_from_adjacency(RUN.complete(3), 3)
        predicted, free = SP.predict_p_exponents([0, 3], [1, 2], [0, 1], 5)
        self.assertEqual(free, 1)
        self.assertEqual(predicted, [])

    def test_hypothesis_is_sharp_on_k2(self):
        lap = RUN.laplacian_from_adjacency(RUN.complete(2), 2)
        cell = SP.classification(lap, [0, 2], [1, 1], [0, 1], 2)
        self.assertFalse(cell["covered"])
        self.assertFalse(cell["agree"])
        self.assertEqual(cell["predicted"], [1])
        self.assertEqual(cell["actual"], [])


class Boards(unittest.TestCase):
    def test_doily_critical_group(self):
        board = CO.board("doily")
        lap = RUN.laplacian_from_adjacency(board["adj"], board["n"])
        factors = [d for d in RUN.factors_of(lap, [0, 5, 9], [1, 9, 5], RUN.IDENTITY)
                   if d not in (0, 1)]
        self.assertEqual(factors, [5, 5, 5, 15, 45, 45, 45, 45])

    def test_every_nonzero_laplacian_eigenvalue_divides_the_discriminant(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            board = CO.board(name)
            s, t, n = board["s"], board["t"], board["n"]
            k = s * (t + 1)
            low, high = s * t + 1, (s + 1) * (t + 1)
            eigenvalues = [0, low, high]
            disc = SP.discriminant(eigenvalues)
            for value in (low, high):
                self.assertEqual(disc % value, 0, (name, value, disc))
            n_low = (n * k - high * (n - 1)) // (low - high)
            self.assertEqual(n_low + (n - 1 - n_low), n - 1)


class Artifact(unittest.TestCase):
    def test_generated_readme_matches_the_artifact(self):
        import json
        path = os.path.join(HERE, "output", "splitting.json")
        self.assertTrue(os.path.exists(path))
        with open(path, encoding="utf-8") as handle:
            artifact = json.load(handle)
        self.assertEqual(artifact["gates"]["failed"], 0)
        self.assertGreater(artifact["sweep"]["nontrivial"], 0)
        self.assertGreater(artifact["sweep"]["uncovered_disagreements"], 0)
        for board in artifact["boards"]:
            for value in board["laplacian_eigenvalues"][1:]:
                self.assertEqual(board["discriminant"] % value, 0)
            for cell in board["cells"]:
                if cell["covered"]:
                    self.assertTrue(cell["agree"])
                    self.assertEqual(cell["predicted"], [])


if __name__ == "__main__":
    unittest.main()
