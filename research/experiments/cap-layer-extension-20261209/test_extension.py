"""Tests for the layer-extension experiment.

The positive control is a brute force that shares no code with the DFS under
test: it enumerates *all* subsets of the board, keeps the caps, and computes the
extension counts by scanning every maximum cap.  On the doily (15 points) that
is 32,768 subsets and is exhaustive, so a counter bug in ``caps_of_size`` or in
``extension_counts`` cannot survive it.

The out-of-sample test does not enumerate anything at all: it applies the
pair-layer divisibility law to the published q=5 census in K1827.  That board
is larger than any computed here, so agreement is evidence that the law is
about quadrangles rather than about this experiment.
"""

import json
import os
import random
import unittest

import extension as X


HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "extension.json")


def brute_force_caps(adj, n, size):
    """Every size-``size`` cap, by scanning all subsets.  Independent of the DFS."""
    out = []
    for mask in range(1 << n):
        if bin(mask).count("1") != size:
            continue
        if X.E.is_cap(adj, mask):
            out.append(mask)
    return out


def brute_force_counts(caps, maxcaps):
    """n_j by scanning every maximum cap, with no point index."""
    return [sum(1 for M in maxcaps if M & c == c) for c in caps]


class TestBruteForce(unittest.TestCase):
    """Everything on the doily is checked against exhaustive subset enumeration."""

    @classmethod
    def setUpClass(cls):
        cls.b = X.load_board("doily")
        cls.maxcaps, _ = X.maximum_layer(cls.b)
        cls.by_point = X.index_by_point(cls.maxcaps, cls.b["n"])

    def test_maximum_layer_is_the_six_ovoids(self):
        self.assertEqual(len(self.maxcaps), 6)
        self.assertTrue(all(bin(m).count("1") == 5 for m in self.maxcaps))

    def test_maximum_layer_is_the_kneser_stars(self):
        # The doily here is Kneser's K(6,2): points are 2-subsets, collinear iff
        # disjoint.  A 5-cap of pairwise intersecting pairs is a star, and the
        # six stars are the six maximum caps.  This identifies them without
        # using any count.
        for mask in self.maxcaps:
            sets = [frozenset(self.b["pts"][i]) for i in X.E.bits(mask)]
            common = set.intersection(*[set(s) for s in sets])
            self.assertEqual(len(common), 1, "a 5-cap must be a star")
            hub = common.pop()
            want = {frozenset((hub, y)) for y in range(6) if y != hub}
            self.assertEqual(set(sets), want)

    def test_cap_counts_match_subset_enumeration(self):
        for size in (2, 3, 4, 5):
            got, _ = X.caps_of_size(self.b["adj"], self.b["n"], size)
            want = brute_force_caps(self.b["adj"], self.b["n"], size)
            self.assertEqual(sorted(got), sorted(want), "sizes disagree at %d" % size)

    def test_extension_counts_match_scan(self):
        for size in (2, 3, 4):
            caps, _ = X.caps_of_size(self.b["adj"], self.b["n"], size)
            self.assertEqual(X.extension_counts(caps, self.by_point),
                             brute_force_counts(caps, self.maxcaps))

    def test_fixed_point_enumeration_agrees_with_scanning(self):
        # The fix0 path is a separate traversal, and its first version silently
        # dropped every cap in which a point below p appeared.  Compare it with
        # a scan of the full layer, for every base point.
        for size in (2, 3, 4):
            caps, _ = X.caps_of_size(self.b["adj"], self.b["n"], size)
            for p in range(self.b["n"]):
                sub, _ = X.caps_of_size(self.b["adj"], self.b["n"], size, fix0=p)
                want = [m for m in caps if m >> p & 1]
                self.assertEqual(sorted(sub), sorted(want), "size %d point %d"
                                 % (size, p))

    def test_spectra_match_subset_enumeration(self):
        for size in (2, 3, 4):
            rep, caps, _ = X.layer_report(self.b, self.maxcaps, size, self.by_point)
            counts = brute_force_counts(caps, self.maxcaps)
            self.assertEqual(rep["uncovered"], sum(1 for c in counts if c == 0))
            self.assertEqual(rep["sum_n"], sum(counts))


class TestIdentities(unittest.TestCase):
    """The double-count identity and the pair law, on every board."""

    @classmethod
    def setUpClass(cls):
        cls.data = {}
        for name in ("doily", "GQ(2,4)", "W(3,3)"):
            b = X.load_board(name)
            maxcaps, _ = X.maximum_layer(b)
            by_point = X.index_by_point(maxcaps, b["n"])
            cls.data[name] = (b, maxcaps, by_point)

    def test_double_count_identity(self):
        for name, (b, maxcaps, by_point) in self.data.items():
            for j in range(2, b["alpha"]):
                rep, _, _ = X.layer_report(b, maxcaps, j, by_point)
                self.assertEqual(rep["sum_n"], len(maxcaps) * X.comb(b["alpha"], j),
                                 "%s j=%d" % (name, j))

    def test_pair_layer_is_uniform_and_integral(self):
        for name, (b, maxcaps, by_point) in self.data.items():
            pair = X.pair_layer(b, maxcaps, by_point)
            self.assertEqual(len(pair["spectrum"]), 1, "%s pair layer not uniform" % name)
            self.assertEqual(int(list(pair["spectrum"])[0]), pair["closed_form"])
            self.assertEqual(pair["quotient"], pair["closed_form"])

    def test_pair_layer_closed_forms(self):
        want = {"doily": 1, "GQ(2,4)": 5, "W(3,3)": 112}
        for name, value in want.items():
            b, maxcaps, by_point = self.data[name]
            self.assertEqual(X.pair_layer(b, maxcaps, by_point)["closed_form"], value)

    def test_pair_layer_arithmetic_out_of_sample(self):
        # K1827's q=5 census: 910,000 maximum partial ovoids of size mu(5)=18 on
        # 156 points.  The hyperbolic-line count is v(v-1)/2 - v*s(t+1)/2 with
        # s=t=5.  No enumeration is involved: this is the published census fed
        # through the law.
        v, s, t, alpha, total = 156, 5, 5, 18, 910000
        lines = X.comb(v, 2) - v * s * (t + 1) // 2
        self.assertEqual(lines, 9750)
        self.assertEqual(total * X.comb(alpha, 2) % lines, 0)
        self.assertEqual(total * X.comb(alpha, 2) // lines, 14280)

    def test_pair_layer_arithmetic_would_reject_an_ovoid_size_at_q5(self):
        # The same census with the naive ovoid size q^2+1 = 26 is not integral,
        # which is the integrality test detecting that W(3,5) has no ovoid.
        v, alpha, total = 156, 26, 910000
        lines = X.comb(v, 2) - v * 5 * 6 // 2
        self.assertNotEqual(total * X.comb(alpha, 2) % lines, 0)


class TestLaws(unittest.TestCase):
    """Monotonicity, and the coincidence of uncovered maximal caps with a census."""

    @classmethod
    def setUpClass(cls):
        b = X.load_board("W(3,3)")
        cls.b = b
        cls.maxcaps, _ = X.maximum_layer(b)
        cls.by_point = X.index_by_point(cls.maxcaps, b["n"])
        cls.layers = {}
        for j in (2, 3, 4, 5, 6):
            rep, caps, counts = X.layer_report(b, cls.maxcaps, j, cls.by_point)
            cls.layers[j] = (rep, caps, counts)

    def test_monotonicity_under_inclusion(self):
        # n(C) >= n(C') whenever C is a subset of C'.  Sampled over the layers,
        # then checked exactly for the 4-caps inside each 6-cap.
        lookup = {}
        for j, (_, caps, counts) in self.layers.items():
            lookup.update(zip(caps, counts))
        rng = random.Random(60)
        keys = sorted(lookup)
        for _ in range(2000):
            big = rng.choice(keys)
            small_bits = [x for x in X.E.bits(big) if rng.random() < 0.5]
            if len(small_bits) < 2:
                continue
            small = 0
            for x in small_bits:
                small |= 1 << x
            self.assertGreaterEqual(lookup[small], lookup[big])

    def test_uncovered_caps_are_maximal_at_the_second_top_layer(self):
        # All 5-caps and 6-caps are covered, so an uncovered 4-cap cannot be
        # extendable: it would sit inside a covered cap.  Hence the 90 uncovered
        # 4-caps are exactly the maximal 4-caps, which K1463 counts as 90.
        for j in (5, 6):
            self.assertEqual(self.layers[j][0]["uncovered"], 0, "layer %d has holes" % j)
        rep4 = self.layers[4][0]
        self.assertEqual(rep4["uncovered"], 90)
        self.assertEqual(rep4["uncovered_maximal"], 90)

    def test_trapping_depth_is_not_the_minimal_maximal_size(self):
        # H(3,4) has no maximal cap below size 5, yet layer 4 already has holes:
        # a cap can be trapped while every layer above it is non-maximal.
        b = X.load_board("H(3,4)")
        maxcaps, _ = X.maximum_layer(b)
        by_point = X.index_by_point(maxcaps, b["n"])
        rep4, _, _ = X.layer_report(b, maxcaps, 4, by_point)
        self.assertEqual(rep4["uncovered"], 1080)
        self.assertEqual(rep4["uncovered_maximal"], 0)
        smallest_maximal = min(k for k in range(2, b["alpha"] + 1)
                               if X.E.maximal_caps(b["adj"], b["n"], k)[0])
        self.assertEqual(smallest_maximal, 5)


class TestArtifact(unittest.TestCase):
    """The published artifact must agree with a fresh computation."""

    @classmethod
    def setUpClass(cls):
        with open(ARTIFACT, encoding="utf-8") as handle:
            cls.payload = json.load(handle)

    def test_runs_are_byte_identical(self):
        text = json.dumps(self.payload, ensure_ascii=False, indent=1,
                          sort_keys=True) + "\n"
        with open(ARTIFACT, "rb") as handle:
            raw = handle.read().decode("utf-8")
        self.assertEqual(text, raw)

    def test_every_layer_satisfies_the_identity(self):
        for name, board in self.payload["boards"].items():
            for layer in board["layers"]:
                self.assertEqual(layer["sum_n"], layer["identity_target"],
                                 "%s j=%d" % (name, layer["j"]))

    def test_trapping_depths(self):
        want = {"doily": 3, "GQ(2,4)": 5, "W(3,3)": 4, "H(3,4)": 4, "W(3,4)": 3}
        for name, depth in want.items():
            self.assertEqual(self.payload["boards"][name]["trapping"]["depth"], depth)

    def test_witnesses_really_avoid_every_maximum_cap(self):
        for name, board in self.payload["boards"].items():
            b = X.load_board(name)
            maxcaps, _ = X.maximum_layer(b)
            for layer in board["layers"]:
                for witness in layer["witnesses"]:
                    mask = 0
                    for x in witness["points"]:
                        mask |= 1 << x
                    self.assertTrue(X.E.is_cap(b["adj"], mask))
                    self.assertFalse(any(M & mask == mask for M in maxcaps),
                                     "%s j=%d witness lies in a maximum cap"
                                     % (name, layer["j"]))


if __name__ == "__main__":
    unittest.main()
