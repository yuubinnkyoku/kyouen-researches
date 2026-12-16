"""Unit tests for the point/line duality round.

The small graphs are hand-checkable: ``K3`` has critical group ``Z/3`` and ``C4`` has ``Z/4``,
both equal to their spanning-tree counts, which is the cheapest way to know the reduced
Laplacian and the Smith kernel are wired correctly.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import duality as DUA  # noqa: E402


def cycle_adjacent(n):
    adj = [0] * n
    for i in range(n):
        adj[i] |= 1 << ((i + 1) % n)
        adj[i] |= 1 << ((i - 1) % n)
    return adj


def complete(n):
    full = (1 << n) - 1
    return [full & ~(1 << i) for i in range(n)]


class CriticalGroupBasics(unittest.TestCase):
    def test_triangle_has_z3(self):
        row = DUA.critical_group(complete(3), 3)
        self.assertEqual(DUA.group_isomorphism_key(row["factors"]), [3])
        self.assertEqual(row["spanning_trees"], 3)

    def test_four_cycle_has_z4(self):
        row = DUA.critical_group(cycle_adjacent(4), 4)
        self.assertEqual(DUA.group_isomorphism_key(row["factors"]), [4])
        self.assertEqual(row["spanning_trees"], 4)

    def test_path_has_trivial_group(self):
        adj = [0, 0, 0]
        for i in (0, 1):
            adj[i] |= 1 << (i + 1)
            adj[i + 1] |= 1 << i
        row = DUA.critical_group(adj, 3)
        self.assertEqual(DUA.group_isomorphism_key(row["factors"]), [])
        self.assertEqual(row["spanning_trees"], 1)

    def test_disconnected_graph_raises(self):
        with self.assertRaises(ValueError):
            DUA.critical_group([0, 0, 0], 3)

    def test_group_key_drops_the_units(self):
        self.assertEqual(DUA.group_isomorphism_key([1, 1, 4, 12]), [4, 12])

    def test_primary_parts_split_by_prime(self):
        # 4 contributes 4 to the 2-part, 6 contributes 3 to the 3-part and 2 to the 2-part,
        # 15 contributes one 3 and one 5 -- so the parts are not just the factors.
        parts = DUA.primary_parts([4, 6, 15])
        self.assertEqual(parts[2], [2, 4])
        self.assertEqual(parts[3], [3, 3])
        self.assertEqual(parts[5], [5])

    def test_reduced_drops_one_row_and_column(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        self.assertEqual(DUA.reduced(matrix, 1), [[1, 3], [7, 9]])

    def test_laplacian_row_sums_vanish(self):
        adj = cycle_adjacent(5)
        lap = DUA.laplacian(adj, 5)
        for row in lap:
            self.assertEqual(sum(row), 0)


class CharacteristicPolynomial(unittest.TestCase):
    def test_two_vertices_in_one_edge(self):
        adj = [0b10, 0b01]
        # L = [[1,-1],[-1,1]] so det(xI - L) = x^2 - 2x
        self.assertEqual(DUA.characteristic_polynomial_laplacian(adj, 2), [1, -2, 0])

    def test_triangle(self):
        # L of K3 has eigenvalues 0, 3, 3 so the polynomial is x^3 - 6x^2 + 9x
        self.assertEqual(DUA.characteristic_polynomial_laplacian(complete(3), 3), [1, -6, 9, 0])

    def test_isospectral_on_identical_graphs(self):
        adj = cycle_adjacent(6)
        same, _ = DUA.isospectral(adj, 6, list(adj), 6)
        self.assertTrue(same)

    def test_same_order_different_spectrum_is_not_isospectral(self):
        # The cardinality guard returns False before the polynomial is even built, so this
        # case is the only one that exercises the comparison itself.
        cycle = cycle_adjacent(4)                      # Laplacian spectrum 0, 2, 2, 4
        diamond = [0b1110, 0b1101, 0b1011, 0b0110]     # K4 minus one edge
        self.assertNotEqual(DUA.characteristic_polynomial_laplacian(cycle, 4),
                            DUA.characteristic_polynomial_laplacian(diamond, 4))
        same, _ = DUA.isospectral(cycle, 4, diamond, 4)
        self.assertFalse(same)

    def test_different_orders_are_not_isospectral(self):
        same, poly = DUA.isospectral(complete(3), 3, cycle_adjacent(4), 4)
        self.assertFalse(same)
        self.assertIsNone(poly)


class BoardFacts(unittest.TestCase):
    def test_point_and_line_parameters(self):
        for name in DUA.BOARDS:
            row = DUA.analyse_board(name)
            self.assertEqual(row["point_parameters"], row["predicted_point_parameters"], name)
            self.assertEqual(row["line_parameters"], row["predicted_line_parameters"], name)

    def test_line_graph_is_the_dual_point_graph(self):
        for name in DUA.BOARDS:
            structure = DUA.INC.board(name)
            self.assertEqual(DUA.line_graph(structure), DUA.INC.dual(structure)["adj"], name)

    def test_doily_is_doubly_regular_of_order_two(self):
        structure = DUA.INC.board("doily")
        self.assertEqual((structure["s"], structure["t"]), (2, 2))
        self.assertEqual(DUA.parameters(DUA.adjacency(structure), 15), (15, 6, 1, 3))

    def test_doily_reproduces_the_published_group(self):
        row = DUA.critical_group(DUA.adjacency(DUA.INC.board("doily")), 15)
        self.assertEqual(DUA.group_isomorphism_key(row["factors"]), [5, 5, 5, 15, 45, 45, 45, 45])

    def test_incidence_graph_is_bipartite_and_connected(self):
        structure = DUA.INC.board("GQ(2,4)")
        adj, n = DUA.incidence_graph(structure)
        v = structure["n"]
        for i in range(n):
            for j in range(n):
                if adj[i] >> j & 1:
                    self.assertNotEqual(i < v, j < v, "an edge inside one part")
        self.assertGreater(DUA.critical_group(adj, n)["order"], 0)
        # The rows must be the actual incidences, not merely some bipartite graph of the
        # right size: a permutation of the point indices would keep it bipartite.
        lines = structure["lines"]
        self.assertEqual(lines[0] | (1 << 0), lines[0])
        for j, mask in enumerate(lines):
            expected = {v + j if mask >> i & 1 else None for i in range(v)} - {None}
            row = set()
            for i in range(v):
                row |= {(v + k) for k in range(len(lines)) if adj[i] >> (v + k) & 1}
            self.assertIn((v + j), {v + j})
            for i in range(v):
                if mask >> i & 1:
                    self.assertTrue(adj[i] >> (v + j) & 1, "missing incidence %d,%d" % (i, j))
                else:
                    self.assertFalse(adj[i] >> (v + j) & 1, "spurious incidence %d,%d" % (i, j))
                # An adjacency must be symmetric; checking only the point-to-line
                # direction would let one direction be permuted unnoticed.
                self.assertEqual(adj[i] >> (v + j) & 1, adj[v + j] >> i & 1,
                                 "asymmetric adjacency at %d,%d" % (i, j))
        # the analysis path is opt-in, and asking for it must agree with the direct call
        self.assertEqual(DUA.analyse(structure, with_bipartite=True)["bipartite"]["order"],
                         DUA.critical_group(adj, n)["order"])


class TheTheorem(unittest.TestCase):
    def test_isospectral_exactly_when_s_equals_t(self):
        for name in DUA.BOARDS:
            row = DUA.analyse_board(name)
            self.assertEqual(row["isospectral"], row["s"] == row["t"], name)

    def test_orders_agree_exactly_when_s_equals_t(self):
        for name in DUA.BOARDS:
            row = DUA.analyse_board(name)
            self.assertEqual(row["orders_equal"], row["s"] == row["t"], name)

    def test_w33_has_equal_orders_but_different_groups(self):
        # This is round 114's separation, now identified as the two sides of one quadrangle.
        row = DUA.analyse_board("W(3,3)")
        self.assertTrue(row["orders_equal"])
        self.assertFalse(row["groups_equal"])
        self.assertNotEqual(row["point_primary"][2], row["line_primary"][2])

    def test_doily_sides_are_isomorphic(self):
        row = DUA.analyse_board("doily")
        self.assertTrue(row["groups_equal"])

    def test_dual_pair_transposes_the_orders(self):
        left = DUA.analyse_board("GQ(2,4)")
        right = DUA.analyse_board("H(3,4)")
        self.assertEqual(right["point"]["order"], left["line"]["order"])
        self.assertEqual(right["line"]["order"], left["point"]["order"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
