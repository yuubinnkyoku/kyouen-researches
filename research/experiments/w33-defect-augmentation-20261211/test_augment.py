"""Round 81 tests: the orbit census, the class structure, and the character identity.

The gates in augment.py raise (not `assert`), so they survive `python -O`.  What
is tested here is what can fail: the hypothesis check, the two regimes, the
prediction on all 20 classes, the negative control, and the artifact pin.
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import augment as G  # noqa: E402

ARTIFACT = os.path.join(HERE, "output", "augment.json")
PINNED = "48af6dc92608e5c6fd496cae0a564101c65289013cf57a600e3ff15a6a864b45"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


class TestOrbitCensus(unittest.TestCase):
    def test_expected_orbits(self):
        expected = {
            "doily": {"2": [20]},
            "GQ(2,4)": {"4": [216]},
            "W(3,3)": {"3": [90]},
            "H(3,4)": {"3": [1080], "4": [216, 5184, 6480], "5": [12960], "6": [4320]},
        }
        for name, want in expected.items():
            got = G.orbit_census(name)
            self.assertEqual(got["by_dim"], want, name)
            self.assertEqual(sum(sum(v) for v in got["by_dim"].values()),
                             sum(sum(v) for v in want.values()), name)

    def test_orbit_gate_fires_on_a_family_that_is_not_closed(self):
        """A defect family that is not G-stable must be rejected, not silently counted."""
        real = G.defect_by_dim

        def bogus(name):
            delta, m, by = real(name)
            d0 = next(iter(by))
            by = {d: list(v) for d, v in by.items()}
            by[d0] = sorted(set(by[d0]) | {1, 2})  # two vertices are not defect cells
            return delta, m, by

        G.defect_by_dim = bogus
        try:
            with self.assertRaises(RuntimeError):
                G.orbit_census("doily")
        finally:
            G.defect_by_dim = real

    def test_h34_defect_count_matches_round_80(self):
        """30,240 defect cells, the number round 80 recorded for H(3,4)."""
        _, _, by = G.defect_by_dim("H(3,4)")
        self.assertEqual(sum(len(v) for v in by.values()), 30240)


class TestClassStructure(unittest.TestCase):
    """Two regimes: coincident classes (trivial action) and all-distinct (not)."""

    def test_doily_classes_are_all_distinct(self):
        cs = G.defect_class_structure("doily", 2)
        self.assertEqual(cs["n_defect"], 20)
        self.assertEqual(cs["n_classes"], 20)
        self.assertFalse(cs["constant"])
        self.assertEqual(cs["span_rank"], 10)
        self.assertEqual(cs["rank_H_delta_predicted"], 10)

    def test_gq_classes_are_all_distinct(self):
        cs = G.defect_class_structure("GQ(2,4)", 4)
        self.assertEqual(cs["n_defect"], 216)
        self.assertEqual(cs["n_classes"], 216)
        self.assertFalse(cs["constant"])
        self.assertEqual(cs["span_rank"], 190)
        self.assertEqual(cs["rank_H_delta_predicted"], 26)

    def test_w33_classes_coincide(self):
        cs = G.defect_class_structure("W(3,3)", 3)
        self.assertEqual(cs["n_defect"], 90)
        self.assertEqual(cs["n_classes"], 1)
        self.assertTrue(cs["constant"])
        self.assertFalse(cs["class_norm_zero"])
        self.assertEqual(cs["span_rank"], 1)
        self.assertEqual(cs["rank_H_delta_predicted"], 89)


class TestCharacter(unittest.TestCase):
    def test_every_class_is_predicted(self):
        """tr(g|H_3(Delta)) = #fix(g) - 1, checked on all 20 classes of PSp(4,3)."""
        char = G.augmentation_check("W(3,3)")
        self.assertEqual(char["n_classes"], 20)
        self.assertEqual(char["mismatches"], 0, [r for r in char["rows"] if not r["agrees"]])
        self.assertEqual(char["sign"], -1)
        self.assertEqual(char["inherited_degrees"], [4, 6])
        self.assertEqual(char["alternating_betti"], -87)
        fix = [row["fix"] for row in char["rows"]]
        self.assertEqual(max(fix), 90)
        # every fixed defect cap is positively oriented, so the chain-level trace
        # is the plain fixed count
        for row in char["rows"]:
            self.assertEqual(row["signed_fix"], row["fix"])

    def test_burnside_gives_one_orbit(self):
        char = G.augmentation_check("W(3,3)")
        gate = G.burnside_gate(char)
        self.assertEqual(gate["orbits"], 1)
        self.assertEqual(gate["sum_size_fix"], 25920)

    def test_control_two_cells_are_not_constant_but_the_rank_formula_holds(self):
        ctl = G.two_cell_control()
        self.assertFalse(ctl["constant"])
        self.assertEqual(ctl["classes"], [1, 0])
        self.assertTrue(ctl["rank_formula_holds"])


class TestArtifact(unittest.TestCase):
    def test_pinned_digest(self):
        self.assertEqual(sha256(ARTIFACT), PINNED)

    def test_rerun_is_byte_identical_and_does_not_touch_the_artifact(self):
        """The rerun writes elsewhere: importing `run` by name is unsafe here.

        An upstream module appends another experiment's directory to sys.path, so
        `import run` picks up h34-saturation-20261208/run.py.  Running the driver
        as a subprocess with an explicit output path avoids the shadowing and also
        exercises the invocation the artifact is actually produced by.
        """
        before = sha256(ARTIFACT)
        with tempfile.TemporaryDirectory() as tmp:
            fresh_path = os.path.join(tmp, "augment.json")
            env = dict(os.environ)
            env["PYTHONHASHSEED"] = "0"
            out = subprocess.run([sys.executable, "run.py", fresh_path], cwd=HERE,
                                 capture_output=True, env=env)
            self.assertEqual(out.returncode, 0,
                             out.stderr.decode("utf-8", "replace")[-2000:])
            with open(fresh_path, "rb") as fh:
                fresh = fh.read()
        self.assertEqual(sha256(ARTIFACT), before, "the verifier overwrote the artifact")
        with open(ARTIFACT, "rb") as fh:
            self.assertEqual(fh.read(), fresh, "the rerun is not byte-identical")

    def test_artifact_records_the_two_regimes(self):
        with open(ARTIFACT, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertTrue(data["classes"]["W(3,3)"]["constant"])
        self.assertFalse(data["classes"]["doily"]["constant"])
        self.assertFalse(data["classes"]["GQ(2,4)"]["constant"])
        self.assertEqual(data["classes"]["GQ(2,4)"]["span_rank"], 190)
        self.assertEqual(data["gates"]["burnside_w33"]["orbits"], 1)
        self.assertTrue(data["gates"]["all_classes_predicted"])


if __name__ == "__main__":
    unittest.main()
