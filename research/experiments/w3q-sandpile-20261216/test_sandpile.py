"""Round 114 tests: the critical group, the nullity dictionary, and the calibration.

Known answers come first (cycles, complete graphs), then the identity on random regular
graphs, then the artifact.  A test that cannot fail is not a test: every structural claim
also has a negative control.
"""

import importlib.util
import itertools
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(EXP, "w3q-link-locality-20261216"))
import sandpile as SP  # noqa: E402
import links as LK  # noqa: E402


def load_driver():
    """``run.py`` by path: a bare ``import run`` can pick up another round's driver."""
    spec = importlib.util.spec_from_file_location("sandpile_run", os.path.join(HERE, "run.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


RUN = load_driver()
ARTIFACT = json.load(open(os.path.join(HERE, "output", "sandpile.json"), encoding="utf-8"))


# ----------------------------------------------------------------------------- tiny graphs
def cycle(n):
    return [{w for w in ((v - 1) % n, (v + 1) % n)} for v in range(n)]


def complete(n):
    return [{w for w in range(n) if w != v} for v in range(n)]


def path(n):
    return [{w for w in (v - 1, v + 1) if 0 <= w < n} for v in range(n)]


def circulant(n, steps):
    return [{w for w in range(n) if w != v and ((w - v) % n in steps or (v - w) % n in steps)}
            for v in range(n)]


def group_of(nbr):
    n = len(nbr)
    return SP.critical_group(SP.laplacian_from(nbr, n), n)


# ---------------------------------------------------------------------------------- Smith
class SmithTests(unittest.TestCase):
    def test_diagonal_already_in_order(self):
        self.assertEqual(SP.snf([[2, 0], [0, 4]]), [2, 4])

    def test_diagonal_needs_a_combination(self):
        self.assertEqual(SP.snf([[2, 0], [0, 3]]), [1, 6])

    def test_zero_matrix(self):
        self.assertEqual(SP.snf([[0, 0], [0, 0]]), [])

    def test_matches_the_corpus_smith_on_random_matrices(self):
        random.seed(11)
        for _ in range(120):
            rows = random.randint(1, 6)
            cols = random.randint(1, 6)
            matrix = [[random.randint(-4, 4) for _ in range(cols)] for _ in range(rows)]
            mine = SP.snf(matrix)
            total = LK.INT.smith(matrix)[0]
            theirs = [total[i][i] for i in range(min(len(total), len(total[0]))) if total[i][i]]
            self.assertEqual(mine, theirs, matrix)

    def test_determinant_matches_brute_force(self):
        def brute(m):
            n = len(m)
            total = 0
            for perm in itertools.permutations(range(n)):
                inversions = sum(1 for i in range(n) for j in range(i + 1, n)
                                 if perm[i] > perm[j])
                product = 1
                for i in range(n):
                    product *= m[i][perm[i]]
                total += (-1) ** inversions * product
            return total

        random.seed(5)
        for _ in range(60):
            n = random.randint(1, 5)
            matrix = [[random.randint(-5, 5) for _ in range(n)] for _ in range(n)]
            self.assertEqual(SP.det_bareiss(matrix), brute(matrix), matrix)

    def test_robust_agrees_with_the_determinant(self):
        random.seed(9)
        for _ in range(40):
            n = random.randint(2, 5)
            matrix = [[random.randint(-3, 3) for _ in range(n)] for _ in range(n)]
            factors = SP.snf_robust(matrix)
            product = 1
            for value in factors:
                product *= value
            self.assertEqual(product, abs(SP.det_bareiss(matrix)))


# ------------------------------------------------------------------------ known critical groups
class KnownGroupTests(unittest.TestCase):
    def test_cycle_is_cyclic_of_order_n(self):
        for n in (4, 5, 6, 7):
            group = group_of(cycle(n))
            self.assertEqual(group["order"], n)
            self.assertEqual(group["nontrivial"], [n])

    def test_complete_graph_is_z_n_to_the_n_minus_2(self):
        for n in (4, 5, 6):
            group = group_of(complete(n))
            self.assertEqual(group["order"], n ** (n - 2))
            self.assertEqual(group["nontrivial"], [n] * (n - 2))

    def test_tree_is_trivial(self):
        group = group_of(path(5))
        self.assertEqual(group["order"], 1)

    def test_two_triangles_sharing_a_vertex(self):
        # tau = 9, and the group is Z/3 x Z/3
        nbr = [{1, 2, 3, 4}, {0, 2}, {0, 1}, {0, 4}, {0, 3}]
        group = group_of(nbr)
        self.assertEqual(group["order"], 9)
        self.assertEqual(group["nontrivial"], [3, 3])

    def test_disconnected_graph_is_rejected(self):
        # two disjoint triangles: the reduced Laplacian is singular, so no critical group
        nbr = [{1, 2}, {0, 2}, {0, 1}, {4, 5}, {3, 5}, {3, 4}]
        self.assertFalse(SP.is_connected(nbr, 6))
        with self.assertRaises(RuntimeError):
            group_of(nbr)


class SeparationTests(unittest.TestCase):
    """The critical group is not a homotopy invariant."""

    def test_cycles_of_different_length_are_both_circles(self):
        four = RUN.homology(RUN.LK.generated_complex(
            [0b0011, 0b0110, 0b1100, 0b1001]))
        five = RUN.homology(RUN.LK.generated_complex(
            [0b00011, 0b00110, 0b01100, 0b11000, 0b10001]))
        self.assertEqual(four, [[0, 1, []], [1, 1, []]])
        self.assertEqual(five, [[0, 1, []], [1, 1, []]])
        self.assertEqual(group_of(cycle(5))["order"], 5)
        self.assertEqual(group_of(cycle(6))["order"], 6)

    def test_the_doily_cap_complex_has_no_torsion(self):
        measured = ARTIFACT["doily_delta_homology"]["measured"]
        self.assertTrue(ARTIFACT["doily_delta_homology"]["agrees"])
        for degree in measured:
            self.assertEqual(degree[2], [], degree)

    def test_the_witness_pair_is_c5_and_c6(self):
        """C_5 and C_6 are connected and each is its own clique complex, so they are the
        convention-correct pair.  C_4 would not be: its complement is two disjoint edges."""
        witness = ARTIFACT["witnesses"]["cycle_witness"]
        self.assertEqual(witness["C5_order"], 5)
        self.assertEqual(witness["C6_order"], 6)
        self.assertEqual(witness["free_ranks"], [[0, 1, []], [1, 1, []]])

    def test_but_the_doily_graph_has_a_large_critical_group(self):
        group = ARTIFACT["boards"]["doily"]["graphs"]["collinearity"]["critical_group"]
        self.assertEqual(group["order"], 7688671875)
        self.assertEqual(group["factorisation"], {"3": 9, "5": 8})


# ------------------------------------------------------------------------------ the dictionary
class DictionaryTests(unittest.TestCase):
    def test_identity_on_random_regular_graphs(self):
        primes = SP.primes_upto(31)
        checked = 0
        for n in (8, 9, 10):
            for steps in ({1}, {1, 2}, {1, 3}, {1, 2, 3}):
                nbr = circulant(n, steps)
                if not SP.is_connected(nbr, n):
                    continue
                k = len(nbr[0])
                matrix = SP.laplacian_from(nbr, n)
                adjacency = SP.adjacency_matrix(nbr, n)
                rows, _group = SP.dictionary_scan(matrix, n, k, adjacency, primes)
                for row in rows:
                    self.assertTrue(row["agree"], (n, steps, row))
                checked += 1
        self.assertGreaterEqual(checked, 8)

    def test_identity_fails_without_regularity(self):
        primes = SP.primes_upto(31)
        nbr = path(5)
        matrix = SP.laplacian_from(nbr, 5)
        adjacency = SP.adjacency_matrix(nbr, 5)
        rows, _group = SP.dictionary_scan(matrix, 5, 2, adjacency, primes)
        self.assertFalse(all(row["agree"] for row in rows))

    def test_general_form_holds_without_regularity(self):
        """The theorem's general form uses nullity_p(L), so it needs no regularity.  This is
        the statement the first draft got wrong by splitting Z^n = Z.1 + Lambda."""
        primes = SP.primes_upto(31)
        for nbr, n in ((path(5), 5), (cycle(6), 6), (circulant(8, {1, 3}), 8)):
            matrix = SP.laplacian_from(nbr, n)
            group = SP.critical_group(matrix, n)
            for p in primes:
                counted = sum(1 for value in group["invariant_factors"] if value % p == 0)
                self.assertEqual(counted, SP.nullity_mod_p(matrix, p) - 1, (n, p))

    def test_identity_on_the_boards(self):
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                for row in block["dictionary"]:
                    self.assertTrue(row["agree"], (name, graph, row))


# ---------------------------------------------------------------------------------- artifact
class ArtifactTests(unittest.TestCase):
    def test_all_gates_hold(self):
        gates = ARTIFACT["gates"]
        self.assertTrue(gates["all"])
        self.assertEqual(sorted(k for k, v in gates.items() if not v), [])

    def test_orders_are_pinned(self):
        expected = {
            ("doily", "collinearity"): 7688671875,
            ("doily", "non_collinearity"): 518400000000,
            ("GQ(2,4)", "collinearity"): 5129015115539641837921875,
            ("GQ(2,4)", "non_collinearity"): 1409852939643675077467378286592,
        }
        for (name, graph), order in expected.items():
            block = ARTIFACT["boards"][name]["graphs"][graph]
            self.assertEqual(block["critical_group"]["order"], order, (name, graph))

    def test_factorisations_are_pinned(self):
        expected = {
            ("W(3,3)", "collinearity"): {"2": 81, "5": 23},
            ("H(3,4)", "collinearity"): {"3": 62, "5": 23},
            ("GQ(2,4)", "collinearity"): {"3": 43, "5": 6},
            ("W(3,3)", "non_collinearity"): {"2": 66, "3": 39, "5": 23},
        }
        for (name, graph), factorisation in expected.items():
            block = ARTIFACT["boards"][name]["graphs"][graph]
            self.assertEqual(block["critical_group"]["factorisation"], factorisation)

    def test_invariant_factors_are_a_chain(self):
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                factors = block["critical_group"]["invariant_factors"]
                self.assertEqual(len(factors), block["n"] - 1, (name, graph))
                for i in range(len(factors) - 1):
                    self.assertEqual(factors[i + 1] % factors[i], 0, (name, graph, i))

    def test_order_equals_the_tree_count_both_ways(self):
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                self.assertEqual(block["critical_group"]["order"],
                                 block["trees_by_determinant"], (name, graph))
                self.assertEqual(block["critical_group"]["order"],
                                 block["trees_by_spectrum"], (name, graph))

    def test_support_primes_lie_in_the_parameters(self):
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                self.assertTrue(block["support_primes_within_parameters"], (name, graph))

    def test_every_board_has_rank_three_not_two_transitive(self):
        for name, board in ARTIFACT["boards"].items():
            self.assertEqual(board["ordered_pair_orbits"], 2, name)
            self.assertEqual(len(board["unordered_orbit_sizes"]), 2, name)
            self.assertEqual(sum(board["unordered_orbit_sizes"]),
                             board["n"] * (board["n"] - 1) // 2, name)
            self.assertFalse(board["two_transitive"], name)
            self.assertFalse(board["two_homogeneous"], name)
            total = sum(board["ordered_orbit_sizes"])
            self.assertEqual(total, board["n"] * (board["n"] - 1), name)

    def test_isospectral_pair_w33_versus_q43(self):
        iso = ARTIFACT["isospectral"]
        comparison = iso["comparison"]
        self.assertTrue(comparison["same_srg_parameters"])
        self.assertTrue(comparison["same_order"])
        self.assertTrue(comparison["same_eigenvalues"])
        self.assertFalse(comparison["same_group"])
        self.assertTrue(comparison["two_parts_differ"])
        self.assertFalse(comparison["five_parts_differ"])
        self.assertEqual(comparison["two_part"]["W(3,3)"],
                         [2] * 8 + [8] + [32] * 14)
        self.assertEqual(comparison["two_part"]["Q(4,3)"],
                         [2] * 14 + [8] + [16] * 6 + [32] * 8)
        self.assertEqual(comparison["five_part"]["W(3,3)"], [5] * 23)

    def test_gq24_complement_reproduces_the_published_2_part(self):
        """Ducey--Duncan--Engelbrecht (2021), Example 3.6: the Schlafli graph
        srg(27,16,10,8) has 2-part (Z/2)^14 + (Z/8)^6."""
        block = ARTIFACT["boards"]["GQ(2,4)"]["graphs"]["non_collinearity"]
        two = [2 ** RUN._valuation(value, 2) for value in block["critical_group"]["invariant_factors"]
               if value % 2 == 0]
        self.assertEqual(sorted(two), [2] * 14 + [8] * 6)

    def test_doily_reproduces_the_published_kneser_value(self):
        """Ducey--Hill--Sin (2018): KG(6,2) has (Z/5)^3 + Z/15 + (Z/45)^4; KG(6,2) is the
        doily collinearity graph."""
        block = ARTIFACT["boards"]["doily"]["graphs"]["collinearity"]
        self.assertEqual(block["critical_group"]["nontrivial"],
                         [5, 5, 5, 15, 45, 45, 45, 45])

    def test_exponent_is_the_eigenvalue_product(self):
        """Hung--Yuen (2022): for a graph with exactly two non-zero Laplacian eigenvalues the
        exponent of the critical group is theta_1 theta_2."""
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                eigenvalues = block["eigenvalues"]
                expected = (block["srg"]["k"] - eigenvalues["r"]) * (block["srg"]["k"] - eigenvalues["s"])
                self.assertEqual(block["critical_group"]["nontrivial"][-1], expected,
                                 (name, graph))

    def test_spectrum_annihilator(self):
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                self.assertTrue(block["spectrum_annihilator"], (name, graph))

    def test_cofactors_are_all_equal(self):
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                self.assertTrue(block["all_cofactors_equal"], (name, graph))

    def test_deleted_vertex_smith_agreement_on_the_small_boards(self):
        seen = 0
        for name, board in ARTIFACT["boards"].items():
            for graph, block in board["graphs"].items():
                if "deleted_vertex_snf_agreement" in block:
                    self.assertTrue(block["deleted_vertex_snf_agreement"], (name, graph))
                    seen += 1
        self.assertGreaterEqual(seen, 4)


class PipelineTests(unittest.TestCase):
    """Exercise the whole driver on the smallest board, so engine mutations cannot hide
    behind a pre-built artifact."""

    def test_pipeline_reproduces_the_doily(self):
        measured = RUN.analyse("doily")
        block = measured["graphs"]["collinearity"]
        self.assertEqual(block["critical_group"]["order"], 7688671875)
        self.assertEqual(block["critical_group"]["factorisation"], {"3": 9, "5": 8})
        self.assertTrue(block["order_matches_spectrum"])
        self.assertTrue(block["order_matches_determinant"])
        self.assertTrue(block["spectrum_annihilator"])
        self.assertTrue(block["all_cofactors_equal"])
        self.assertTrue(block["dictionary_agrees"])
        self.assertTrue(block["deleted_vertex_snf_agreement"])
        self.assertEqual(measured["ordered_pair_orbits"], 2)
        self.assertFalse(measured["two_transitive"])

    def test_pipeline_reproduces_the_doily_complement(self):
        measured = RUN.analyse("doily")
        block = measured["graphs"]["non_collinearity"]
        self.assertEqual(block["critical_group"]["order"], 518400000000)
        self.assertEqual(block["critical_group"]["factorisation"], {"2": 14, "3": 4, "5": 8})


if __name__ == "__main__":
    unittest.main(verbosity=2)
