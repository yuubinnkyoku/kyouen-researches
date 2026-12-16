"""Tests for round 116: the line complex.

The suite is built so that every gate the round claims is exercised *twice*: once
against the closed form the axioms predict, and once against a construction that
shares no code with the thing being measured (a hand-built ``GQ(1,1)``, the same
board rebuilt from the symplectic form, an explicit collapse, or a control where
the gate must fail).
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import collinearity as LC  # noqa: E402

LK = LC.LK

_CACHE = {}


def board_row(name, **kwargs):
    """One analysis per board, cached: the cap side of W(3,4) is 2.5M faces."""
    if "borders" not in kwargs:
        kwargs["borders"] = name != "W(3,4)"
    if name not in _CACHE:
        _CACHE[name] = LC.analyse(name, **kwargs)
    return _CACHE[name]


def four_cycle_board():
    """``GQ(1,1)`` by hand: four points, four lines of two points, a 4-cycle.

    The smallest generalized quadrangle, and the only one for which the round's
    manifold criterion fires.  Nothing here comes from the corpus board module.
    """
    n = 4
    adj = [0] * n
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return {"name": "GQ(1,1)", "n": n, "adj": adj, "s": 1, "t": 1}


class LineStructure(unittest.TestCase):
    def test_cliques_of_a_gq_are_the_line_subconjuntos(self):
        # On every board the clique sizes stop exactly at s+1, which is why the
        # facets of Lambda are the lines and nothing else.
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            sizes = [int(k) for k in row["clique_sizes"]]
            self.assertEqual(max(sizes), row["order"][0] + 1, name)
            self.assertTrue(row["no_clique_above_a_line"], name)

    def test_point_and_line_formulas(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)"):
            row = board_row(name)
            s, t = row["order"]
            self.assertEqual(row["points"], (s + 1) * (s * t + 1), name)
            self.assertEqual(row["line_count"], (t + 1) * (s * t + 1), name)
            self.assertEqual(row["line_size"], [s + 1], name)

    def test_gq11_by_hand(self):
        b = four_cycle_board()
        lines = LC.lines_of(b["adj"], b["n"], 1)
        self.assertEqual(len(lines), 4)
        lam = LK.generated_complex(lines)
        self.assertEqual(LC.f_vector(lam), [4, 4])
        self.assertEqual(LC.chi(lam), (1 * 1 + 1) * (1 - 1 * 1))
        stats = [LC.link_stats(b["adj"], b["n"], p) for p in range(4)]
        # lk is two isolated points, i.e. S^0, so a (s-1) = 0-sphere: this is the
        # degenerate board where the manifold criterion fires.
        self.assertEqual({st["components"] for st in stats}, {2})
        self.assertEqual({st["vertices"] for st in stats}, {2})


class EulerAndBetti(unittest.TestCase):
    def test_chi_formula(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)"):
            row = board_row(name)
            s, t = row["order"]
            self.assertEqual(row["chi"], (s * t + 1) * (1 - s * t), name)
            self.assertEqual(LC.chi(LK.generated_complex(
                LC.lines_of(LC.board(name)["adj"], row["points"], s))), row["chi"], name)

    def test_f_vector_is_uniform(self):
        # Every face of size k >= 2 lies on a unique line, so f_{k-1} = L*C(s+1,k).
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            s = row["order"][0]
            predict = [row["line_count"] * LC._choose(s + 1, k + 1)
                       for k in range(1, len(row["lambda_f"]))]
            self.assertEqual(row["lambda_f"][1:], predict, name)

    def test_b1_is_s_squared_t_squared(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            s, t = row["order"]
            self.assertEqual(row["b1_from_chi"], (s * t) ** 2, name)
            self.assertEqual(row["b1_exact"], (s * t) ** 2, name)

    def test_exact_homology_has_no_torsion_above_degree_one(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            rows = row["lambda_homology"]
            self.assertEqual(rows[0][1], 1, name)
            for _degree, free, factors in rows[1:]:
                self.assertEqual(factors, [], name)
            self.assertTrue(all(free == 0 for _d, free, _f in rows[2:]), name)
            self.assertTrue(row["torsion_absent"], name)


class LinksAndCohenMacaulay(unittest.TestCase):
    def test_link_is_t_plus_one_simplices(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            s, t = row["order"]
            stats = [LC.link_stats(LC.board(name)["adj"], row["points"], p)
                     for p in range(row["points"])]
            for st in stats:
                self.assertEqual(st["components"], t + 1, name)
                self.assertEqual(st["vertices"], s * (t + 1), name)
                self.assertEqual(st["edges"], (t + 1) * LC._choose(s, 2), name)
                self.assertEqual(st["f"], [(t + 1) * LC._choose(s, k)
                                           for k in range(1, s + 1)], name)

    def test_link_components_and_edges_pin_each_component_to_a_simplex(self):
        # A clique complex with s(t+1) vertices, (t+1)C(s,2) edges and t+1 components
        # has one component per simplex: C(s,2) edges on s vertices forces K_s.
        row = board_row("GQ(2,4)")
        st = LC.link_stats(LC.board("GQ(2,4)")["adj"], row["points"], 0)
        self.assertEqual(st["components"], 5)
        self.assertEqual(st["edges"] * st["components"], 25)

    def test_cm_obstruction_is_present(self):
        # The theorem: for s >= 2 the link is disconnected with dim >= 1, so it is
        # not CM, and neither is Lambda.  Check the hypothesis, not only the claim.
        for name in ("GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            s, t = row["order"]
            self.assertGreaterEqual(s, 2, name)
            self.assertGreaterEqual(t + 1, 2, name)
            self.assertFalse(row["cm_possible"], name)

    def test_pure_but_not_a_manifold(self):
        # Purity holds by construction; the link criterion fails, so Lambda is not a
        # homology manifold on any of the four boards, and the (1,1) exception is real.
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            s, t = row["order"]
            self.assertTrue(row["pure"], name)
            self.assertNotEqual((s, t), (1, 1), name)
        b = four_cycle_board()
        lines = LC.lines_of(b["adj"], b["n"], 1)
        self.assertEqual(LC.link_stats(b["adj"], b["n"], 0)["components"], 2)


class Duality(unittest.TestCase):
    def test_nerve_equals_the_dual_line_complex_face_for_face(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            row = board_row(name)
            self.assertTrue(row["nerve_equals_dual_line_complex"], name)
            self.assertEqual(row["nerve_f"], row["dual_f"], name)

    def test_dual_board_has_the_transposed_order(self):
        for name in ("GQ(2,4)", "H(3,4)"):
            row = board_row(name)
            self.assertEqual(row["dual_points"], row["line_count"], name)
            self.assertEqual(row["dual_lines"], row["points"], name)
            self.assertEqual(row["dual_srg"]["bad_lambda"], 0, name)
            self.assertEqual(row["dual_srg"]["bad_mu"], 0, name)
            s, t = row["order"]
            # The dual board has order (t,s), so its degree is t*(s+1).
            self.assertEqual(row["dual_srg"]["degree"], t * (s + 1), name)

    def test_duality_pairs_equal_homology_across_dimensions(self):
        small = board_row("GQ(2,4)")
        large = board_row("H(3,4)")
        self.assertEqual(small["lambda_dim"], 2)
        self.assertEqual(large["lambda_dim"], 4)
        self.assertEqual(small["dual_points"], large["points"])
        self.assertEqual(small["lambda_homology"], large["dual_homology"])
        self.assertEqual(large["lambda_homology"], small["dual_homology"])
        self.assertTrue(small["homology_agrees"])

    def test_duality_survives_odd_q_where_the_two_geometries_differ(self):
        # W(3,3) and its dual Q(4,3) are different generalized quadrangles with the
        # same parameters; their line complexes are nevertheless homotopy equivalent.
        row = board_row("W(3,3)")
        self.assertEqual(row["dual_points"], 40)
        self.assertEqual(row["dual_lines"], 40)
        self.assertTrue(row["homology_agrees"])
        self.assertEqual(row["lambda_homology"], row["dual_homology"])

    def test_dowker_hypothesis_linearity_holds_on_every_board(self):
        # Dowker duality is unconditional; identifying the second complex with the
        # *collinearity complex of the dual board* needs the facets to meet in at most
        # one point.  Check the hypothesis rather than assume it.
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
            b = LC.board(name)
            lines = LC.lines_of(b["adj"], b["n"], b["s"])
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    self.assertLessEqual(bin(lines[i] & lines[j]).count("1"), 1, name)

    def test_identification_needs_the_dual_to_be_linear_too(self):
        # Three blocks pairwise meeting in a point but with no common point: the nerve
        # is a triangle, while the dual's clique complex fills it.  A generalized
        # quadrangle cannot produce this, because then three lines would be pairwise
        # concurrent without being concurrent.
        facets = [0b011, 0b110, 0b101]
        nerve = LK.generated_complex(sorted(set(LC.pencils(facets, 3))))
        self.assertEqual(LC.chi(nerve), 0)
        dual = LC.dual_adjacency(facets)
        filled = LK.generated_complex([c for c in LC.cliques(dual, 3) if c.bit_count() == 3])
        self.assertEqual(LC.chi(filled), 1)
        self.assertNotEqual(filled, nerve)

    def test_symplectic_rebuild_agrees_with_the_corpus_boards(self):
        for q, name in ((2, "doily"), (3, "W(3,3)")):
            rebuilt = LC.analyse_symplectic(q)
            corpus = board_row(name)
            self.assertEqual(rebuilt["points"], corpus["points"], q)
            self.assertEqual(rebuilt["line_count"], corpus["line_count"], q)
            self.assertEqual(rebuilt["lambda_f"], corpus["lambda_f"], q)
            self.assertEqual(rebuilt["chi"], corpus["chi"], q)
            self.assertEqual(rebuilt["lambda_f2"], corpus["lambda_f2"], q)
            self.assertEqual(rebuilt["lambda_homology"], corpus["lambda_homology"], q)


class Collapse(unittest.TestCase):
    def test_lambda_collapses_to_a_graph(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)"):
            row = board_row(name)
            col = row["collapse"]
            self.assertLessEqual(col["dim"], 1, (name, col["f"]))
            self.assertEqual(col["chi"], row["chi"], name)
            self.assertEqual(col["components"], 1, name)
            self.assertEqual(col["edges"] - col["vertices"] + 1, row["b1_formula"], name)
            # The certificate, not just the final counts: the collapsed complex is a
            # subcomplex of the input with the same Euler characteristic, and the
            # collapse removed faces rather than inventing a smaller complex.
            self.assertTrue(col["subcomplex_of_input"], name)
            self.assertTrue(col["chi_preserved"], name)
            self.assertTrue(col["certified"], name)
            self.assertGreater(col["removed_total"], 0, name)
            self.assertLessEqual(col["dim"], 1, name)

    def test_collapse_of_a_simplex_is_a_point(self):
        lam = LK.generated_complex([0b1111])
        out = LC.collapse_to_graph(lam)
        self.assertEqual(out["dim"], 0)
        self.assertEqual(out["vertices"], 1)
        self.assertEqual(out["chi"], 1)


class Calibration(unittest.TestCase):
    def test_cap_complex_counts_reproduce_the_published_values(self):
        # The same graph, the other flag complex: eight numbers from rounds 111/112.
        for name, faces, chi_value in (("doily", 191, 11), ("GQ(2,4)", 2763, 27),
                                       ("W(3,3)", 40054, -86), ("H(3,4)", 102125, 365)):
            row = board_row(name)
            self.assertEqual(row["delta_faces"], faces, name)
            self.assertEqual(row["delta_chi"], chi_value, name)

    def test_collinearity_complex_is_smaller_than_the_cap_complex(self):
        # On the four small boards Lambda has fewer faces than Delta, by 2.5x on the
        # doily and by 137x on H(3,4); on W(3,4) the gap is what makes Lambda
        # computable at all (2,295 faces against 2,493,484).
        for name, ratio in (("doily", 2), ("GQ(2,4)", 10), ("W(3,3)", 10),
                            ("H(3,4)", 100)):
            row = board_row(name)
            self.assertLess(row["lambda_faces"] * ratio, row["delta_faces"], name)
        self.assertEqual(board_row("W(3,4)")["lambda_faces"], 2295)


class RecordedGates(unittest.TestCase):
    """Every boolean the artifact records must be true, and agree with the numbers."""

    def test_recorded_booleans_are_true(self):
        for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)"):
            row = board_row(name)
            for flag in ("points_ok", "lines_ok", "no_clique_above_a_line", "pure",
                         "f_formula_ok", "links_match_prediction",
                         "nerve_equals_dual_line_complex", "connected"):
                self.assertTrue(row[flag], (name, flag))
            self.assertEqual(row["chi"], row["chi_formula"], name)
            self.assertEqual(row["dual_chi"], row["dual_chi_formula"], name)
            self.assertEqual(row["b1_from_chi"], row["b1_formula"], name)
            self.assertEqual(row["link_predicted"]["components"], row["order"][1] + 1, name)

    def test_family_formulas_hold(self):
        for q in (2, 3):
            row = LC.analyse_symplectic(q)
            self.assertTrue(row["points_ok"], q)
            self.assertTrue(row["lines_ok"], q)
            self.assertTrue(row["f_formula_ok"], q)
            self.assertEqual(row["chi"], row["chi_formula"], q)
            self.assertEqual(row["b1_from_chi"], row["b1_formula"])


class Control(unittest.TestCase):
    def test_dropping_one_line_breaks_the_link_formula(self):
        control = LC.control_drop_one_line("doily")
        self.assertEqual(control["predicted_components"], 3)
        self.assertTrue(control["all_fail"])
        for entry in control["links"]:
            self.assertEqual(entry["components"], 2)

    def test_non_gq_control_fails_the_duality_gate_too(self):
        # Deleting one facet also destroys the cover: two facets still meet in a
        # point, but the pencils no longer reconstruct the complex.
        b = LC.board("doily")
        lines = LC.lines_of(b["adj"], b["n"], 2)
        reduced = lines[1:]
        pencils = LC.pencils(reduced, b["n"])
        nerve = LK.generated_complex(sorted(set(pencils)))
        dual = LC.dual_adjacency(reduced)
        dual_lines = LC.lines_of(dual, len(reduced), 2)
        self.assertNotEqual(nerve, LK.generated_complex(dual_lines))


if __name__ == "__main__":
    unittest.main(verbosity=2)
