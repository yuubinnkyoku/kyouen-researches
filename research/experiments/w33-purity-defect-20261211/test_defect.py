"""Tests for round 80: the defect profile, the exact sequence, and its controls.

`self.assert*` is used throughout rather than `assert`, which disappears under
`python -O`.  The controls are the point of the file: four of them check the
formula where the answer is known by hand, one of them is a counterexample to
the formula's hypothesis, and one of them keeps the ranks happy while the
integral group is Z/2.

Run with:  python -m unittest discover -s research/experiments/w33-purity-defect-20261211
"""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import defect as D  # noqa: E402


def _load_run():
    """Load this round's driver by path.

    `import run` is not safe here: roughly two hundred experiment directories in
    this repo contain a module of that name, and whichever one the discovery
    process has already imported would win.
    """
    spec = importlib.util.spec_from_file_location("purity_defect_run", os.path.join(HERE, "run.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R = _load_run()


def levels_of(facets):
    return D.CP3.masks_from_facets(facets)


class TestSmallComplexes(unittest.TestCase):
    """Controls whose homology is known independently of any code here."""

    def test_disk_on_a_circle(self):
        delta = levels_of([[0, 1, 2]])
        m = levels_of([[0, 1], [1, 2], [0, 2]])
        profile = D.face_difference(delta, m)
        k, n = D.singular_degree(profile)
        self.assertEqual((k, n), (2, 1))
        beta_delta = D.pad(D.betti(D.exact_homology_of_masks([[0, 1, 2]])), 3)
        beta_m = D.pad(D.betti(D.exact_homology_of_masks([[0, 1], [1, 2], [0, 2]])), 3)
        self.assertEqual(beta_m, [1, 1, 0])
        self.assertEqual(beta_delta, [1, 0, 0])
        self.assertEqual(D.predicted_rank(n, k, beta_m, beta_delta), 0)

    def test_two_circles_with_one_filled_uses_the_delta_term(self):
        delta = levels_of([[0, 1, 2], [3, 4], [4, 5], [3, 5]])
        m = levels_of([[0, 1], [1, 2], [0, 2], [3, 4], [4, 5], [3, 5]])
        k, n = D.singular_degree(D.face_difference(delta, m))
        beta_delta = D.pad(D.betti(D.exact_homology_of_masks([[0, 1, 2], [3, 4], [4, 5], [3, 5]])), 3)
        beta_m = D.pad(D.betti(D.exact_homology_of_masks(
            [[0, 1], [1, 2], [0, 2], [3, 4], [4, 5], [3, 5]])), 3)
        self.assertEqual((k, n), (2, 1))
        self.assertEqual(beta_delta, [2, 1, 0])
        self.assertEqual(beta_m, [2, 2, 0])
        # 1 - 2 + 1 = 0: dropping the b_{k-1}(Delta) term would give -1.
        self.assertEqual(D.predicted_rank(n, k, beta_m, beta_delta), 0)

    def test_ball_on_a_sphere(self):
        delta = levels_of([[0, 1, 2, 3]])
        m = levels_of([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])
        k, n = D.singular_degree(D.face_difference(delta, m))
        beta_delta = D.pad(D.betti(D.exact_homology_of_masks([[0, 1, 2, 3]])), 4)
        beta_m = D.pad(D.betti(D.exact_homology_of_masks(
            [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])), 4)
        self.assertEqual((k, n), (3, 1))
        self.assertEqual(beta_m, [1, 0, 1, 0])
        self.assertEqual(D.predicted_rank(n, k, beta_m, beta_delta), 0)

    def test_rp2_ranks_agree_while_the_group_is_z2(self):
        """The sharp control: no rank can see the Z/2, the cokernel can."""
        delta = levels_of(R.RP2_FACETS)
        m = levels_of([[i, j] for i in range(6) for j in range(i + 1, 6)])
        k, n = D.singular_degree(D.face_difference(delta, m))
        self.assertEqual((k, n), (2, 10))
        hom_delta = D.exact_homology_of_masks(R.RP2_FACETS)
        hom_m = D.exact_homology_of_masks([[i, j] for i in range(6) for j in range(i + 1, 6)])
        beta_delta = D.pad(D.betti(hom_delta), 3)
        beta_m = D.pad(D.betti(hom_m), 3)
        self.assertEqual(beta_m, [1, 10, 0])
        self.assertEqual(beta_delta, [1, 0, 0])
        self.assertEqual(D.torsion(hom_delta), [[1, [2]]])
        self.assertEqual(D.predicted_rank(n, k, beta_m, beta_delta), 0)

    def test_two_degree_defect_breaks_the_naive_formula(self):
        """The hypothesis is load-bearing: here the single-cell reading is wrong."""
        delta = levels_of([[0, 1, 2, 3]])
        m = levels_of([[0, 1, 2], [0, 1, 3], [0, 2, 3]])
        profile = D.face_difference(delta, m)
        self.assertIsNone(D.singular_degree(profile))
        added = {row["dim"]: row["added"] for row in profile if row["added"]}
        self.assertEqual(added, {2: 1, 3: 1})
        beta_delta = D.pad(D.betti(D.exact_homology_of_masks([[0, 1, 2, 3]])), 4)
        beta_m = D.pad(D.betti(D.exact_homology_of_masks(
            [[0, 1, 2], [0, 1, 3], [0, 2, 3]])), 4)
        naive = 1 - beta_m[2] + beta_delta[2]
        self.assertEqual(naive, 1)
        self.assertEqual(beta_delta[3], 0)


class TestGates(unittest.TestCase):
    """The gates must fire on bad input; a gate that never fires is not one."""

    def test_must_be_a_subcomplex(self):
        delta = levels_of([[0, 1, 2]])
        m = levels_of([[0, 1], [1, 3]])  # edge 13 is not a face of the triangle
        with self.assertRaises(RuntimeError):
            D.face_difference(delta, m)

    def test_specialized_formula_refuses_nonzero_hk_of_m(self):
        with self.assertRaises(RuntimeError):
            D.predicted_rank(1, 2, [1, 0, 2], [1, 0, 0])

    def test_relative_differential_gate_detects_a_shared_defect(self):
        delta = levels_of([[0, 1, 2, 3]])
        m = levels_of([[0, 1, 2], [0, 1, 3], [0, 2, 3]])
        cells = D.defect_cells(delta, m)
        with self.assertRaises(RuntimeError):
            D.relative_differential_is_zero(delta, m, 3, cells)

    def test_maximal_census_counts_facets_not_top_faces(self):
        # A triangle with a pendant edge: facets of size 3 and size 2.
        levels = levels_of([[0, 1, 2], [2, 3]])
        self.assertEqual(D.maximal_faces(levels), {2: 1, 3: 1})


class TestBoards(unittest.TestCase):
    """The two cheap boards end to end; W(3,3) is covered by the artifact."""

    def test_doily(self):
        r = D.analyse_board("doily")
        self.assertTrue(r["applied"])
        self.assertEqual((r["k"], r["n"]), (2, 20))
        self.assertEqual(r["betti_m"], [1, 10, 0, 0, 0])
        self.assertEqual(r["predicted_rank"], 10)
        self.assertEqual(r["observed_rank"], 10)
        self.assertEqual(r["maximal_delta"], {"3": 20, "5": 6})
        self.assertEqual(r["generation"]["image_rank"], 10)

    def test_gq24(self):
        r = D.analyse_board("GQ(2,4)")
        self.assertEqual((r["k"], r["n"]), (4, 216))
        self.assertEqual(r["predicted_rank"], 26)
        self.assertEqual(r["observed_rank"], 26)
        self.assertEqual(r["maximal_delta"], {"5": 216, "6": 72})
        self.assertEqual(r["torsion_delta"], [])


class TestArtifact(unittest.TestCase):
    """The artifact must say what the round says, and must reproduce."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "defect.json")
        with open(path, "rb") as fh:
            cls.raw = fh.read()
        cls.payload = json.loads(cls.raw.decode("utf-8"))

    def test_row_is_the_theorem_applied(self):
        row = self.payload["summary"]["row"]
        self.assertEqual(row["doily"]["rank_delta_k"], row["doily"]["n"] - row["doily"]["b_m"]
                         + row["doily"]["b_delta"])
        self.assertEqual(row["GQ(2,4)"]["rank_delta_k"], 26)
        self.assertEqual(row["W(3,3)"]["rank_delta_k"], 89)
        self.assertEqual(row["W(3,3)"]["n"], 90)

    def test_h34_is_recorded_as_not_applied(self):
        self.assertIn("H(3,4)", self.payload["summary"]["not_applied"])
        profile = {row["dim"]: row["added"] for row in self.payload["boards"]["H(3,4)"]["profile"]}
        self.assertEqual({d: c for d, c in profile.items() if c}, {3: 1080, 4: 11880, 5: 12960, 6: 4320})

    def test_every_control_agrees_or_is_the_designed_counterexample(self):
        controls = self.payload["controls"]
        for name, row in controls.items():
            if name == "two_degree_defect":
                self.assertFalse(row["naive_agrees"])
            else:
                self.assertTrue(row["agrees"], name)

    def test_no_torsion_anywhere_on_the_boards(self):
        for name, row in self.payload["boards"].items():
            if not row.get("applied"):
                continue
            self.assertEqual(row["torsion_delta"], [], name)

    def test_rerun_is_byte_identical(self):
        """The pin is only meaningful if a second run produces the same bytes."""
        script = os.path.join(HERE, "run.py")
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["PYTHONHASHSEED"] = "0"
            # Write the rerun somewhere else: an earlier version of this test ran
            # run.py with no argument, which replaced the artifact it was checking
            # and made the comparison tautological.
            fresh = os.path.join(tmp, "defect.json")
            out = subprocess.run([sys.executable, script, fresh], capture_output=True,
                                 env=env, cwd=tmp)
            self.assertEqual(out.returncode, 0, out.stderr.decode("utf-8", "replace")[-2000:])
            with open(fresh, "rb") as fh:
                rerun = fh.read()
        with open(os.path.join(HERE, "output", "defect.json"), "rb") as fh:
            self.assertEqual(fh.read(), rerun)
            self.assertEqual(hashlib.sha256(rerun).hexdigest(),
                             hashlib.sha256(self.raw).hexdigest())


if __name__ == "__main__":
    unittest.main()
