"""Tests for the defect spectrum of the cap complex (round 112).

The driver module is named by ``DEFECT_MODULE`` (default ``defect``) so that
``mutate.py`` can re-run the same tests against a gutted copy and check that every
gate is actually driven.
"""
import importlib
import itertools
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RUN = importlib.import_module(os.environ.get("DEFECT_MODULE", "defect"))
LK = RUN.LK

_BOARDS = {}
_CENSUS = {}


def board(name):
    if name not in _BOARDS:
        _BOARDS[name] = LK.board_faces(name)
    return _BOARDS[name]


def census(name):
    if name not in _CENSUS:
        _CENSUS[name] = RUN.analyse(name)
    return _CENSUS[name]


class TestBitHelpers(unittest.TestCase):
    def test_apply_mask_moves_each_bit(self):
        perm = (2, 0, 1, 3)
        self.assertEqual(RUN.apply_mask(perm, 0b0001), 0b0100)
        self.assertEqual(RUN.apply_mask(perm, 0b0110), 0b0011)
        self.assertEqual(RUN.apply_mask(perm, 0), 0)

    def test_apply_mask_is_a_bijection(self):
        perm = (3, 1, 0, 2)
        images = {RUN.apply_mask(perm, 1 << v) for v in range(4)}
        self.assertEqual(len(images), 4)

    def test_generated_closes_under_subsets(self):
        faces = RUN.face_set(RUN.generated([0b111]))
        self.assertEqual(faces, {1, 2, 4, 3, 5, 6, 7})


class TestFacets(unittest.TestCase):
    def test_levels_index_is_size_minus_one(self):
        """A pure complex's last level is its facet list; the index must line up."""
        levels = [[1, 2, 4], [3, 5, 6], [7]]
        self.assertEqual(RUN.proper_facets(levels, 3), [7])

    def test_impure_complex_lists_both_facet_sizes(self):
        levels = [[1, 2, 4], [3, 5, 6]]
        self.assertEqual(RUN.proper_facets(levels, 3), [3, 5, 6])

    def test_facets_are_not_the_top_level_on_an_impure_board(self):
        """The top level alone would miss the defect caps, so check against them."""
        data = board("W(3,3)")
        facets = RUN.proper_facets(data["delta"], data["n"])
        self.assertGreater(len(facets), len(data["delta"][-1]))

    def test_every_facet_extends_to_nothing(self):
        data = board("doily")
        n, faces = data["n"], RUN.face_set(data["delta"])
        for facet in RUN.proper_facets(data["delta"], n):
            for vertex in range(n):
                if not facet >> vertex & 1:
                    self.assertNotIn(facet | (1 << vertex), faces)


class TestImpurityGate(unittest.TestCase):
    def test_defect_facet_contradicts_the_definition(self):
        data = board("W(3,3)")
        faces = RUN.face_set(data["delta"])
        facet = min(RUN.proper_facets(data["delta"], data["n"]),
                    key=lambda mask: (mask.bit_count(), mask))
        witness = RUN.manifold_failure(faces, facet)
        self.assertTrue(witness["contradiction"])
        self.assertEqual(witness["link_size"], 0)
        self.assertGreaterEqual(witness["required_degree"], 0)

    def test_top_facet_is_not_a_contradiction(self):
        """Control: at a top facet the required degree is -1, where an empty link is right."""
        data = board("W(3,3)")
        faces = RUN.face_set(data["delta"])
        facet = max(RUN.proper_facets(data["delta"], data["n"]),
                    key=lambda mask: (mask.bit_count(), -mask))
        witness = RUN.manifold_failure(faces, facet)
        self.assertFalse(witness["contradiction"])
        self.assertEqual(witness["required_degree"], -1)

    def test_every_board_is_impure(self):
        for name in RUN.BOARDS:
            entry = census(name)
            self.assertGreaterEqual(len(entry["facet_sizes"]), 2, name)
            self.assertFalse(entry["pure"], name)
            self.assertTrue(entry["impurity_at_defect"]["contradiction"], name)

    def test_pure_complex_has_no_witness(self):
        witness = RUN.manifold_failure({1, 2, 4, 3, 5, 6, 7}, 7)
        self.assertFalse(witness["contradiction"])
        self.assertEqual(witness["required_degree"], -1)
        self.assertEqual(witness["dim"], 2)


class TestAlphaGate(unittest.TestCase):
    def test_independent_alpha_matches_the_loader(self):
        for name in RUN.BOARDS:
            entry = census(name)
            self.assertEqual(entry["alpha_gate"], entry["alpha"], name)

    def test_max_independent_on_a_path(self):
        """P4 has independence number 2; edges 0-1, 1-2, 2-3."""
        adj = [0b0010, 0b0101, 0b1010, 0b0100]
        self.assertEqual(RUN.max_independent(adj, 4), 2)

    def test_max_independent_on_a_complete_graph(self):
        adj = [0b1110, 0b1101, 0b1011, 0b0111]
        self.assertEqual(RUN.max_independent(adj, 4), 1)

    def test_max_independent_on_an_empty_graph(self):
        self.assertEqual(RUN.max_independent([0, 0, 0, 0], 4), 4)


class TestDefectSpectrum(unittest.TestCase):
    def test_defect_caps_are_maximal_caps(self):
        for name in RUN.BOARDS:
            data, n = board(name), board(name)["n"]
            faces = RUN.face_set(data["delta"])
            for facet in RUN.proper_facets(data["delta"], n):
                if facet.bit_count() == data["alpha"]:
                    continue
                self.assertTrue(all(facet | (1 << v) not in faces
                                    for v in range(n) if not facet >> v & 1))

    def test_one_orbit_per_defect_size(self):
        for name in RUN.BOARDS:
            self.assertTrue(census(name)["one_orbit_per_size"], name)

    def test_orbit_stabiliser_product(self):
        for name in RUN.BOARDS:
            for orbit in census(name)["defect_orbits"]:
                self.assertTrue(orbit["orbit_times_stabiliser"], name)

    def test_profile_is_constant_on_each_orbit(self):
        for name in RUN.BOARDS:
            for orbit in census(name)["defect_orbits"]:
                self.assertTrue(orbit["profile_constant_on_orbit"], name)

    def test_defect_profiles_are_the_extremal_ones(self):
        """The defect profile is the unique one with ``N_0 = 0`` at that size."""
        for name in RUN.BOARDS:
            entry = census(name)
            for orbit in entry["defect_orbits"]:
                size = orbit["size"]
                table = entry["profile_classes"][str(size)]["table"]
                zero_t0 = {key for key in table if key.split()[0] == "0"}
                self.assertEqual(len(zero_t0), 1, name)
                self.assertEqual(int(table[" ".join(str(x) for x in orbit["profile"])]),
                                 orbit["length"], name)

    def test_perp_is_the_top_profile_entry(self):
        for name in RUN.BOARDS:
            for orbit in census(name)["defect_orbits"]:
                self.assertEqual(orbit["perp"], orbit["profile"][-1], name)

    def test_minimal_maximal_cap_is_max_s_t_plus_one(self):
        for name in RUN.BOARDS:
            entry = census(name)
            self.assertEqual(entry["minimal_maximal_cap"],
                             entry["max_s_t_plus_one"], name)


class TestDecomposition(unittest.TestCase):
    def test_delta_is_M_union_Y(self):
        for name in RUN.BOARDS:
            self.assertTrue(census(name)["M_union_Y_equals_delta"], name)

    def test_M_intersection_Y_is_computed_exactly(self):
        for name in RUN.BOARDS:
            self.assertTrue(census(name)["M_cap_Y_equals_meet"], name)

    def test_faces_outside_M_are_the_defect_faces(self):
        data = board("W(3,3)")
        m_faces = RUN.face_set(data["M"])
        d_faces = RUN.face_set(data["delta"])
        defect = [facet for facet in RUN.proper_facets(data["delta"], data["n"])
                  if facet.bit_count() < data["alpha"]]
        self.assertEqual(d_faces - m_faces, RUN.face_set(RUN.generated(defect)) - m_faces)
        self.assertEqual(len(d_faces - m_faces), 90)


class TestMayerVietoris(unittest.TestCase):
    def test_identity_holds_wherever_it_applies(self):
        for name in [b for b in RUN.EXACT if b in RUN.BOARDS]:
            entry = census(name)
            bm, bd = RUN.PUBLISHED[name]
            table = RUN.mayer_vietoris(entry["betti_f2_meet"], entry["betti_f2_Y"], bm, bd)
            for row in table:
                if row[1] is None:
                    continue
                self.assertTrue(row[3], (name, row))

    def test_the_w33_excess_is_explained(self):
        entry = census("W(3,3)")
        self.assertEqual(entry["betti_f2_meet"][2], 90)
        self.assertEqual(entry["betti_f2_Y"][2], 0)
        self.assertEqual(RUN.PUBLISHED["W(3,3)"][0][2], 1)
        self.assertEqual(90 - 1 - 0, RUN.PUBLISHED["W(3,3)"][1][3])

    def test_small_complexes_are_torsion_free(self):
        """Integral homology equals the mod 2 dimensions, so no torsion hides there."""
        for name in [b for b in RUN.EXACT if b in RUN.BOARDS]:
            entry = census(name)
            for rows, f2 in ((entry["homology_Y"], entry["betti_f2_Y"]),
                             (entry["homology_meet"], entry["betti_f2_meet"])):
                for degree, free, factors in rows:
                    self.assertEqual(factors, [], (name, degree))
                    self.assertEqual(free, f2[degree], (name, degree))

    def test_mayer_vietoris_rejects_a_wrong_number(self):
        """The check must fail on a deliberately wrong Delta, or it proves nothing."""
        entry = census("W(3,3)")
        bm, _bd = RUN.PUBLISHED["W(3,3)"]
        table = RUN.mayer_vietoris(entry["betti_f2_meet"], entry["betti_f2_Y"],
                                   bm, [1, 0, 0, 88, 1, 0, 1])
        self.assertFalse(all(row[3] for row in table if row[1] is not None))


class TestGeometry(unittest.TestCase):
    def test_w33_defect_caps_are_the_nonisotropic_lines(self):
        self.assertTrue(census("W(3,3)")["defect_is_exactly_the_nonisotropic_lines"])

    def test_nonisotropic_line_count(self):
        """130 lines of PG(3,3) minus the 40 isotropic ones leaves the defect count."""
        self.assertEqual(len(RUN.nonisotropic_lines()), 90)

    def test_symplectic_model_has_forty_points(self):
        points, _form, _rank = RUN.symplectic_model()
        self.assertEqual(len(points), 40)
        self.assertEqual(len(set(points)), 40)

    def test_symplectic_form_is_alternating(self):
        points, form, _rank = RUN.symplectic_model()
        for point in points:
            self.assertEqual(form(point, point), 0)

    def test_rank_of_a_line_span_is_two(self):
        points, _form, rank = RUN.symplectic_model()
        self.assertEqual(rank([points[0], points[1], points[2]]), 2)

    def test_doily_defect_caps_are_the_triads(self):
        self.assertTrue(census("doily")["defect_caps_are_exactly_the_triads"])

    def test_doily_perp_is_the_complementary_triad(self):
        self.assertTrue(census("doily")["perp_is_the_complementary_triad"])

    def test_triad_model_has_twenty(self):
        self.assertEqual(len(RUN.doily_triads()), 20)


class TestReproducibility(unittest.TestCase):
    def test_artifact_is_written_without_timings(self):
        import json
        path = os.path.join(HERE, "output", "defect-spectrum.json")
        if not os.path.exists(path):
            self.skipTest("run defect.py first")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        for token in ("elapsed", "seconds", "timestamp", "duration"):
            self.assertNotIn(token, text)
        json.loads(text)


if __name__ == "__main__":
    unittest.main()
