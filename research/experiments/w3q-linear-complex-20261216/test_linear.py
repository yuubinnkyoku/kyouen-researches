"""Tests for the linearity criterion and its consequences.

Each test names the claim it protects.  Several of them exist because a plausible statement
turned out to be false: the injection of ``d_d``, the collapse onto the 1-skeleton, and the
clique-complex reading of the incidence-graph identity.
"""

import itertools
import json
import os
import unittest

import linear as A
import run as R

HERE = os.path.dirname(os.path.abspath(__file__))


def triples_to_masks(triples):
    return [(1 << a) | (1 << b) | (1 << c) for a, b, c in triples]


RP2 = triples_to_masks([(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
                        (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)])


class FacetHelpers(unittest.TestCase):
    def test_single_simplex_has_one_facet(self):
        for size in (1, 2, 3, 4):
            levels = A.generated([(1 << size) - 1])
            self.assertEqual(A.facets(levels), [(1 << size) - 1], size)

    def test_facet_reaching_a_higher_vertex_is_not_maximal(self):
        """Regression: the top vertex was read off the top-dimensional faces only."""
        # a triangle on {0,1,2} and an edge {0,3} whose 3 extends past everything else
        levels = A.generated([0b111])
        self.assertEqual(A.facets(levels), [0b111])
        # {0,1} sits inside the triangle, and {0,3} is a facet; vertex 3 must be seen
        levels = A.generated([0b111, 0b1001])
        self.assertEqual(sorted(A.facets(levels)), sorted([0b111, 0b1001]))

    def test_facet_profile_counts_shares(self):
        levels = A.generated([0b111, 0b1100])      # share one vertex
        self.assertTrue(A.facet_profile(A.facets(levels))["linear"])
        levels = A.generated([0b1111])             # one facet, trivially linear
        self.assertTrue(A.facet_profile(A.facets(levels))["linear"])


class TheTheorem(unittest.TestCase):
    def test_linear_complexes_have_nothing_above_degree_one(self):
        cases = {"point": A.generated([1]),
                 "edge": A.generated([0b11]),
                 "triangle": A.generated([0b111]),
                 "solid3": A.generated([0b1111]),
                 "bowtie": A.generated([0b111, 0b11000]),
                 "necklace": A.generated([0b000111, 0b011001, 0b101010])}
        for name, levels in cases.items():
            facets = A.facets(levels)
            self.assertTrue(A.facet_profile(facets)["linear"], name)
            rows = A.homology(levels)
            self.assertTrue(all(row[1] == 0 and row[2] == [] for row in rows[2:]),
                            (name, rows))

    def test_h1_free_on_a_linear_complex_with_cycles(self):
        necklace = A.generated([0b000111, 0b011001, 0b101010])
        self.assertEqual(A.homology(necklace)[1], [1, 1, []])

    def test_graphs_are_linear_with_unbounded_h1(self):
        complete5 = A.generated([(1 << i) | (1 << j)
                                 for i in range(5) for j in range(i + 1, 5)])
        facets = A.facets(complete5)
        self.assertTrue(A.facet_profile(facets)["linear"])
        self.assertEqual(A.homology(complete5)[1], [1, 6, []])

    def test_hypothesis_is_needed_for_vanishing(self):
        hollow = A.generated([0b111, 0b1101, 0b1011, 0b1110])
        self.assertFalse(A.facet_profile(A.facets(hollow))["linear"])
        self.assertEqual(A.homology(hollow)[2], [2, 1, []])

    def test_hypothesis_is_needed_for_freeness(self):
        rp2 = A.generated(RP2)
        self.assertEqual(A.homology(rp2)[1], [1, 0, [2]])

    def test_gluing_rank_matches_smith(self):
        for facet_list in ([[0b000111, 0b011001, 0b101010]],
                           [[0b1111, 0b110001]],
                           [A.sample(1, 6, 6)[0]]):
            levels = A.generated(facet_list[0])
            facets = A.facets(levels)
            self.assertEqual(A.gluing_profile(facets)["b1"], A.homology(levels)[1][1],
                             facet_list[0])

    def test_gluing_rank_handles_disjoint_facets(self):
        """Two disjoint triangles: the empty step must not be counted as -1."""
        bowtie = A.generated([0b111, 0b11000])
        profile = A.gluing_profile(A.facets(bowtie))
        self.assertEqual(profile["b1"], 0)
        self.assertEqual(profile["components"], 2)
        self.assertEqual(A.homology(bowtie)[1], [1, 0, []])

    def test_gluing_rank_is_order_free(self):
        facets = A.collinearity_board("doily")["lines"]
        first = A.gluing_profile(facets)["b1"]
        second = A.gluing_profile(list(reversed(facets)))["b1"]
        self.assertEqual(first, second)

    def test_gluing_steps_are_discrete(self):
        board = A.collinearity_board("GQ(2,4)")
        self.assertTrue(A.gluing_profile(board["lines"])["all_discrete"])


class WhatIsFalse(unittest.TestCase):
    def test_injectivity_of_the_boundary_fails(self):
        """A single 3-simplex has ker d_2 = Z; the support shortcut cannot be the proof."""
        self.assertEqual(A.ker_rank(A.generated([0b1111]), 2), 1)

    def test_naive_support_fails_inside_a_facet(self):
        flags = A.naive_support(A.generated([0b1111]))
        self.assertFalse(flags[2]["disjoint"])

    def test_naive_support_holds_for_short_lines(self):
        for name in ("doily", "GQ(2,4)"):
            board = A.collinearity_board(name)
            self.assertTrue(board["s"] <= 2, name)
            self.assertTrue(all(value["disjoint"] for value in
                                A.naive_support(board["levels"]).values()), name)

    def test_naive_support_fails_for_long_lines(self):
        board = A.collinearity_board("W(3,3)")
        self.assertGreaterEqual(board["s"], 3)
        self.assertFalse(all(value["disjoint"] for value in
                             A.naive_support(board["levels"]).values()))

    def test_not_a_collapse_onto_the_skeleton(self):
        necklace = A.generated([0b000111, 0b011001, 0b101010])
        self.assertEqual(A.skeleton_b1(necklace), 4)
        self.assertEqual(A.homology(necklace)[1][1], 1)

    def test_clique_reading_of_the_levi_identity_differs(self):
        facets = [0b011, 0b101, 0b110]
        union = A.generated(facets)
        clique = A.generated([0b111])
        self.assertEqual(A.homology(union)[1][1], A.levi(facets)["b1"])
        self.assertNotEqual(A.homology(clique)[1][1], A.levi(facets)["b1"])


class TheBoards(unittest.TestCase):
    def test_facets_of_the_collinearity_complex_are_the_lines(self):
        for name in ("doily", "GQ(2,4)"):
            board = A.collinearity_board(name)
            self.assertEqual(A.facets(board["levels"]), board["lines"], name)

    def test_doily_matches_round_116(self):
        board = A.collinearity_board("doily")
        rows = A.homology(board["levels"])
        self.assertEqual(rows[0], [0, 1, []])
        self.assertEqual(rows[1], [1, 16, []])
        self.assertEqual(A.euler(board["levels"]), -15)
        self.assertEqual(A.gluing_profile(board["lines"])["b1"], 16)
        self.assertEqual(A.levi(board["lines"])["b1"], 16)

    def test_unique_facet_membership_on_the_doily(self):
        board = A.collinearity_board("doily")
        membership = A.unique_membership(board["levels"], board["lines"])
        self.assertTrue(all(value["max_containing"] == 1
                            for value in membership.values()), membership)

    def test_cap_side_is_never_linear(self):
        for name in ("doily", "GQ(2,4)"):
            profile = A.facet_profile(A.facets(A.cap_board(name)["levels"]))
            self.assertFalse(profile["linear"], name)
            self.assertGreaterEqual(profile["max_intersection"], 2, name)


class Artifact(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "linear.json")
        with open(path, encoding="utf-8") as handle:
            cls.record = json.load(handle)

    def test_no_gate_failed(self):
        self.assertEqual(self.record["failed"], 0)
        self.assertGreater(self.record["gate_count"], 400)

    def test_every_board_agrees_with_the_formula(self):
        for name, entry in self.record["boards"].items():
            self.assertEqual(entry["gluing_b1"], entry["s"] ** 2 * entry["t"] ** 2, name)
            self.assertEqual(entry["gluing_b1"], entry["levi_b1"], name)
            self.assertTrue(entry["linear"], name)

    def test_the_searched_board_is_settled(self):
        entry = self.record["searched_board"]
        self.assertEqual(entry["name"], "H(3,4)")
        self.assertTrue(all(row[1] == 0 and row[2] == [] for row in entry["homology"][2:]),
                        entry["homology"])
        self.assertEqual(entry["homology"][1], [1, 64, []])

    def test_family_closes_the_extrapolation(self):
        """Round 116 could only extrapolate W(3,7) from chi; the criterion settles it."""
        entry = self.record["family"]["W(3,7)"]
        self.assertEqual(entry["gluing_b1"], 2401)
        self.assertEqual(entry["levi_b1"], 2401)
        self.assertEqual(entry["chi"], -2400)
        self.assertTrue(entry["linear"])

    def test_samples_are_recorded_without_torsion(self):
        self.assertGreaterEqual(len(self.record["samples"]), 60)
        for sample in self.record["samples"]:
            self.assertTrue(all(row[1] == 0 and row[2] == []
                                for row in sample["homology"][2:]), sample["index"])
            self.assertEqual(sample["gluing_b1"], sample["levi_b1"], sample["index"])

    def test_artifact_agrees_with_a_fresh_computation(self):
        """Without this, every other artifact test would be blind to an engine mutation."""
        for name in ("doily", "GQ(2,4)"):
            board = A.collinearity_board(name)
            entry = self.record["boards"][name]
            self.assertEqual(entry["f"], [len(level) for level in board["levels"]], name)
            self.assertEqual(entry["gluing_b1"],
                             A.gluing_profile(board["lines"])["b1"], name)
            self.assertEqual(entry["levi_b1"], A.levi(board["lines"])["b1"], name)
            self.assertEqual(entry["euler"], A.euler(board["levels"]), name)
            self.assertEqual(self.record["exact_homology"][name],
                             A.homology(board["levels"]), name)
            profile = A.facet_profile(A.facets(A.cap_board(name)["levels"]))
            self.assertEqual(self.record["cap_side"][name]["max_intersection"],
                             profile["max_intersection"], name)


if __name__ == "__main__":
    unittest.main()
