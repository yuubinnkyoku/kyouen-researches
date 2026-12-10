"""Round 82 tests.  `assert` vanishes under python -O, so every gate in
`characters.py` raises; the checks here use `assertTrue` etc. and are meant to be
run, not to guard the driver."""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import characters as C  # noqa: E402

ARTIFACT = os.path.join(HERE, "output", "characters.json")
DIGEST = "511c7e03606d29c16d2d6ffc0055f32356f0ddd663ab5e5ed11b21e4b65db3b8"


def load_run():
    """Load run.py by path; `import run` resolves to another experiment's file."""
    spec = importlib.util.spec_from_file_location("r82_run", os.path.join(HERE, "run.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["r82_run"] = mod
    spec.loader.exec_module(mod)
    return mod


class TestControls(unittest.TestCase):
    def setUp(self):
        self.controls = load_run().controls()

    def test_sphere_reflection_is_minus_one_on_both_routes(self):
        row = self.controls["sphere_reflection"]
        self.assertEqual(row["fixed_point_route"], -1)
        self.assertEqual(row["exact_route"], -1)
        self.assertEqual(row["beta"], [1, 0, 1])

    def test_rp2_is_refused_and_has_no_rational_h1(self):
        row = self.controls["rp2_no_two_degrees"]
        self.assertEqual(row["rational_h1_rank"], 0)
        self.assertIn("not of two-degree type", row["refused_with"])
        self.assertEqual(row["beta"], [1, 0, 0])


class TestDegrees(unittest.TestCase):
    def test_two_degree_reads_the_surviving_degree(self):
        self.assertEqual(C.two_degree([1, 10, 0, 0, 0]), 1)
        self.assertEqual(C.two_degree([1, 0, 10, 0, 0]), 2)
        self.assertEqual(C.two_degree([1, 0, 0, 190, 0, 0]), 3)

    def test_two_degree_refuses_other_shapes(self):
        for beta in ([1, 0, 1, 0, 1], [2, 0, 0], [0, 5], [1, 0, 0]):
            with self.assertRaises(RuntimeError):
                C.two_degree(beta)

    def test_character_at_the_identity_is_the_rank(self):
        # The Euler characteristic alone cannot see a two-degree split; the
        # character at the identity must be the rank, and that is the gate.
        levels = [[1, 2], [3], []]  # a single edge: H_0 only, so this refuses
        with self.assertRaises(RuntimeError):
            C.character_value(levels, [1, 0], tuple(range(3)))


class TestBoards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(ARTIFACT, encoding="utf-8") as handle:
            cls.data = json.load(handle)

    def test_doily_characters(self):
        board = self.data["boards"]["doily"]
        self.assertEqual(board["degree_m"], 1)
        self.assertEqual(board["degree_delta"], 2)
        self.assertEqual(board["decomposition_m"], {"4+1+1": 1})
        self.assertEqual(board["decomposition_delta"], {"3+1+1+1": 1})
        self.assertEqual(board["inner_m"], 1)
        self.assertEqual(board["inner_delta"], 1)
        self.assertEqual(board["norm_m"], 1)
        self.assertEqual(board["classes"][0]["char_m"], 10)
        self.assertEqual(board["classes"][0]["char_delta"], 10)

    def test_gq24_characters_and_norm(self):
        board = self.data["boards"]["GQ(2,4)"]
        self.assertEqual(board["beta_m"], [1, 0, 0, 190, 0, 0])
        self.assertEqual(board["beta_delta"], [1, 0, 0, 0, 26, 0])
        self.assertEqual(board["classes"][0]["char_m"], 190)
        self.assertEqual(board["classes"][0]["char_delta"], 26)
        self.assertEqual(board["norm_m"], 4)
        self.assertEqual(board["norm_delta"], 2)
        self.assertEqual(len(board["classes"]), 25)

    def test_w33_trivial_action_is_forced_not_assumed(self):
        board = self.data["boards"]["W(3,3)"]
        self.assertTrue(board["trivial_action"]["applies"])
        self.assertEqual(board["trivial_action"]["predicted"], 4)
        self.assertEqual(board["trivial_action"]["observed"], [4])
        self.assertIsNone(board["degree_m"])

    def test_w33_augmentation_identification(self):
        board = self.data["boards"]["W(3,3)"]
        self.assertTrue(board["perfect"])
        self.assertEqual(board["augmentation"]["rank_h_k_minus_1_m"], 1)
        self.assertEqual(board["augmentation"]["h_k_m_rank"], 0)
        self.assertEqual(board["augmentation"]["defect_orbits"], 1)
        self.assertTrue(board["augmentation"]["kernel_is_augmentation"])
        self.assertEqual(board["augmentation"]["character"][0], 89)

    def test_gq24_is_not_perfect_and_the_doily_is_not_either(self):
        # S_6 and PGammaU(4,2) both have a sign quotient; only PSp(4,3) is perfect,
        # which is why the augmentation argument is claimed on W(3,3) alone.
        self.assertFalse(self.data["boards"]["GQ(2,4)"]["perfect"])
        self.assertFalse(self.data["boards"]["doily"]["perfect"])

    def test_defect_census(self):
        cells = {name: self.data["boards"][name]["defect"]["cells"]
                 for name in ("doily", "GQ(2,4)", "W(3,3)")}
        self.assertEqual(cells, {"doily": 20, "GQ(2,4)": 216, "W(3,3)": 90})
        for name in cells:
            self.assertEqual(self.data["boards"][name]["defect"]["orbits_by_burnside"], 1)

    def test_signed_defect_identity_holds_and_the_naive_reading_fails(self):
        for name in ("doily", "GQ(2,4)"):
            board = self.data["boards"][name]
            for row, signed in zip(board["classes"], board["defect"]["signed"]):
                self.assertEqual(row["char_m"] + row["char_delta"], signed)
            self.assertTrue(board["defect"]["naive_reading_fails_on"])
        self.assertEqual(self.data["boards"]["doily"]["defect"]["naive_reading_fails_on"],
                         [15, 45, 120])

    def test_exact_route_ran_on_the_doily_only(self):
        doily = self.data["boards"]["doily"]
        self.assertTrue(doily["exact"]["applied"])
        self.assertEqual(len(doily["exact"]["rows"]), 11)
        for name in ("GQ(2,4)", "W(3,3)"):
            self.assertFalse(self.data["boards"][name]["exact"]["applied"])

    def test_class_function_and_congruence_checks_ran(self):
        self.assertEqual(self.data["boards"]["doily"]["class_function_samples"]["elements"], 6)
        self.assertGreaterEqual(self.data["boards"]["doily"]["congruences"]["checks"], 11)
        self.assertGreaterEqual(self.data["boards"]["GQ(2,4)"]["congruences"]["checks"], 25)


class TestArtifact(unittest.TestCase):
    def test_pin(self):
        with open(ARTIFACT, "rb") as handle:
            self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), DIGEST)

    def test_rerun_is_byte_identical_and_does_not_touch_the_artifact(self):
        with open(ARTIFACT, "rb") as handle:
            before = hashlib.sha256(handle.read()).hexdigest()
        target = os.path.join(HERE, "output", "rerun_test_tmp.json")
        try:
            subprocess.run([sys.executable, os.path.join(HERE, "run.py"), target],
                           check=True, capture_output=True, timeout=1200)
            with open(target, "rb") as handle:
                self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), DIGEST)
        finally:
            if os.path.exists(target):
                os.remove(target)
        with open(ARTIFACT, "rb") as handle:
            self.assertEqual(hashlib.sha256(handle.read()).hexdigest(), before)


class TestHygiene(unittest.TestCase):
    def test_no_assert_in_the_round_directory(self):
        offenders = []
        for name in sorted(os.listdir(HERE)):
            if name.endswith(".py"):
                with open(os.path.join(HERE, name), encoding="utf-8") as handle:
                    for number, line in enumerate(handle, 1):
                        if line.strip().startswith("assert "):
                            offenders.append((name, number))
        self.assertEqual(offenders, [])

    def test_exact_route_refuses_a_board_above_its_budget(self):
        # The budget is a real gate, not decoration: lower it and the refusal fires.
        data = C.group_data("doily")
        total = sum(len(x) for x in data["m"]) + sum(len(x) for x in data["delta"])
        self.assertLessEqual(total, C.EXACT_BUDGET)
        saved = C.EXACT_BUDGET
        try:
            C.EXACT_BUDGET = total - 1
            with self.assertRaises(RuntimeError):
                C.exact_rows("doily", data, [], 1, 2, [1, 10, 0, 0, 0], [1, 0, 10, 0, 0])
        finally:
            C.EXACT_BUDGET = saved


if __name__ == "__main__":
    unittest.main()
