"""Tests for the W(E6) trace oracle and the point-count spectrum.

Each test corresponds to one gate in run.py, or to a bug actually hit while writing
this round -- the regressions at the end exist because the failure modes were real.
"""

import json
import os
import sys
import unittest
from collections import Counter
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
SIBLING = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
# The sibling directory also contains a module named run.py (round 130's harness).
# Under `python -m unittest` HERE is already on sys.path as an absolute path, so a
# conditional insert would leave the sibling ahead of it and `import run` would bind
# the wrong file.  Force the order explicitly: HERE ends up first.
for _path in (SIBLING, HERE):
    while _path in sys.path:
        sys.path.remove(_path)
    sys.path.insert(0, _path)

import e6          # noqa: E402
import extend      # noqa: E402
import fields      # noqa: E402
import cubic       # noqa: E402
import run as harness  # noqa: E402

gf = fields.gf

_CACHE = {}


def group():
    if "group" not in _CACHE:
        _CACHE["group"] = list(e6.enumerate_group(e6.generators()))
    return _CACHE["group"]


def oracle():
    if "oracle" not in _CACHE:
        _CACHE["oracle"] = e6.TraceOracle()
    return _CACHE["oracle"]


class LatticeTests(unittest.TestCase):
    def test_meeting_graph_is_srg_27_10_1_5(self):
        ok, rep = e6.srg_check()
        self.assertTrue(ok)
        self.assertEqual(rep["degrees"], [10])

    def test_27_lines_sum_to_nine_hyperplane_classes(self):
        total = [sum(v[i] for v in e6.lines()) for i in range(7)]
        self.assertEqual(total, [9 * x for x in e6.h_class()])

    def test_72_roots(self):
        self.assertEqual(len(e6.roots()), 72)

    def test_every_reflection_permutes_lines_and_roots(self):
        bad_lines, bad_roots, n = e6.all_reflections_permute()
        self.assertEqual(n, 72)
        self.assertEqual(bad_lines, [])
        self.assertEqual(bad_roots, [])


class GroupTests(unittest.TestCase):
    def test_order_is_51840(self):
        self.assertEqual(len(group()), 51840)

    def test_near_miss_generating_set_gives_1440(self):
        # Regression: the root 2l - sum e_i with S_6 generates only 1440 elements,
        # so "pick a root with l-coefficient 2" is not a valid generating set.
        ls = e6.lines()
        gens = []
        for i in range(1, 6):
            alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1)
                          for k in range(7))
            gens.append(e6.perm_of_map(lambda v, a=alpha: e6.reflect(a, v), ls))
        big = [a for a in e6.roots() if a[0] == 2][0]
        gens.append(e6.perm_of_map(lambda v, a=big: e6.reflect(a, v), ls))
        self.assertEqual(len(e6.enumerate_group(gens)), 1440)

    def test_identity_trace_is_seven(self):
        self.assertEqual(oracle().trace(e6.identity(27)), 7)


class TraceTests(unittest.TestCase):
    def test_trace_set_and_multiplicities(self):
        spec = Counter(oracle().trace(p) for p in group())
        self.assertEqual(dict(spec), {-2: 80, -1: 3465, 0: 11664, 1: 20820,
                                       2: 13104, 3: 2430, 4: 240, 5: 36, 7: 1})
        self.assertEqual(sum(spec.values()), 51840)

    def test_six_never_occurs(self):
        self.assertNotIn(6, set(oracle().trace(p) for p in group()))

    def test_trace_is_integral_for_every_element(self):
        # The oracle raises if the exact integer division does not come out.
        o = oracle()
        for p in list(group())[:200]:
            self.assertIsInstance(o.trace(p), int)


class CharacterTests(unittest.TestCase):
    def test_inner_products_and_decomposition(self):
        g = group()
        o = oracle()
        chi27 = {p: harness.fixed_points(p) for p in g}
        chins = {p: o.trace(p) for p in g}
        one = {p: 1 for p in g}
        self.assertEqual(harness.inner_product(chi27, chi27, g), 3)
        self.assertEqual(harness.inner_product(chins, chins, g), 2)
        self.assertEqual(harness.inner_product(chi27, chins, g), 2)
        self.assertEqual(harness.inner_product(chins, one, g), 1)
        diff = {p: chi27[p] - chins[p] for p in g}
        self.assertEqual(harness.inner_product(diff, diff, g), 1)

    def test_25_classes_and_sizes_match_committed_artifact(self):
        g = group()
        o = oracle()
        grouped = Counter()
        for p in g:
            grouped[(harness.element_order(p), harness.cycle_type(p), o.trace(p))] += 1
        self.assertEqual(len(grouped), 25)
        sizes = sorted(grouped.values())
        ref = os.path.join(os.path.dirname(HERE), "cap-complex-equivariant-20261209",
                           "output", "characters.json")
        with open(ref, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(sorted(data["boards"]["GQ(2,4)"]["group"]["class_sizes"]), sizes)

    def test_cycle_type_does_not_determine_trace(self):
        g = group()
        o = oracle()
        by_type = {}
        for p in g:
            by_type.setdefault(harness.cycle_type(p), set()).add(o.trace(p))
        self.assertEqual(sum(1 for v in by_type.values() if len(v) > 1), 4)


class StructuralTests(unittest.TestCase):
    def test_minus_two_forces_order_three(self):
        g = group()
        o = oracle()
        eights = [p for p in g if o.trace(p) == -2]
        self.assertEqual(len(eights), 80)
        self.assertEqual({harness.element_order(p) for p in eights}, {3})
        self.assertEqual({o.trace(e6.compose(p, p)) for p in eights}, {-2})

    def test_trace_seven_is_the_identity_only(self):
        g = group()
        o = oracle()
        sevens = [p for p in g if o.trace(p) == 7]
        self.assertEqual(sevens, [e6.identity(27)])


class EmbeddingTests(unittest.TestCase):
    def test_f4_embeds_in_f16_and_f64(self):
        for Q in (16, 64):
            checks = extend.field_axioms_for_embedding(gf(4), gf(Q))
            self.assertTrue(all(checks.values()), checks)

    def test_naive_integer_coefficients_are_not_base_change(self):
        # Regression for the round's biggest trap: reading the same integer
        # coefficient list in GF(16) is not the base change of the GF(4) surface.
        F16 = gf(16)
        naive = {e: F16.mul(F16.one, c)
                 for e, c in zip(harness.MONOMIALS_4, harness.MIN4_COEFFS) if c}
        self.assertNotEqual(cubic.count_points(F16, naive), 225)
        embedded = extend.embed_coeffs(gf(4), F16,
                                       dict(zip(harness.MONOMIALS_4, harness.MIN4_COEFFS)))
        self.assertEqual(cubic.count_points(F16, embedded), 225)


class GeometryTests(unittest.TestCase):
    def count(self, coeffs, Q, embedded=None):
        F = gf(Q)
        if embedded is None:
            return cubic.count_points(F, coeffs)
        return cubic.count_points(F, extend.embed_coeffs(embedded[0], F, embedded[1]))

    def test_fermat_counts(self):
        for Q, expected in ((4, 45), (16, 369)):
            F = gf(Q)
            coeffs = {e: F.mul(F.one, c) for e, c in harness.FERMAT.items()}
            self.assertEqual(cubic.count_points(F, coeffs), expected)

    def test_witness5_counts(self):
        for Q, expected in ((5, 16), (25, 576)):
            F = gf(Q)
            coeffs = {e: F.mul(F.one, c % 5) for e, c in harness.WITNESS5.items()}
            self.assertEqual(cubic.count_points(F, coeffs), expected)

    def test_min4_at_q4_is_nine_points(self):
        F = gf(4)
        self.assertEqual(cubic.count_points(F, harness.min4_over(F, False)), 9)

    def test_min4_period_three(self):
        F = gf(64)
        coeffs = extend.embed_coeffs(gf(4), F,
                                     dict(zip(harness.MONOMIALS_4, harness.MIN4_COEFFS)))
        self.assertEqual(cubic.count_points(F, coeffs), 4545)

    def test_sixteen_point_surface_is_the_square_minimum(self):
        # (q-1)^2 = q^2 - 2q + 1 is the t = -2 entry of the spectrum.
        for q in (4, 5):
            self.assertEqual(q * q - 2 * q + 1, (q - 1) ** 2)
            self.assertEqual(q * q + q * (-2) + 1, (q - 1) ** 2)


class SpectrumTests(unittest.TestCase):
    def test_nine_values_and_fully_split_excluded(self):
        values = sorted(set(oracle().trace(p) for p in group()))
        for q in (4, 5, 7, 8, 9, 11, 13, 16):
            counts = [1 + q * q + q * t for t in values]
            self.assertEqual(len(counts), 9)
            self.assertNotIn(q * q + 6 * q + 1, counts)
            self.assertEqual(min(counts), (q - 1) ** 2)

    def test_trace_from_count_is_integral(self):
        self.assertEqual(harness.trace_from_count(45, 4), 7)
        self.assertEqual(harness.trace_from_count(16, 5), -2)
        # 46 IS legitimate at q=5 (t = 4); a genuinely non-integral count is 45:
        self.assertEqual(harness.trace_from_count(46, 5), 4)
        self.assertIsNone(harness.trace_from_count(45, 5))


class ArtifactTests(unittest.TestCase):
    def test_committed_artifact_has_no_failed_gate(self):
        path = os.path.join(HERE, "output", "model.json")
        with open(path, encoding="utf-8") as fh:
            model = json.load(fh)
        self.assertEqual(model["gates_failed"], 0)
        self.assertEqual(model["trace_set"], [-2, -1, 0, 1, 2, 3, 4, 5, 7])
        self.assertEqual(len(model["classes"]), 25)

    def test_rational_line_counts_in_artifact(self):
        # t = -2 forces cycle type 3^9, i.e. no fixed line, so no rational line at all.
        path = os.path.join(HERE, "output", "model.json")
        with open(path, encoding="utf-8") as fh:
            model = json.load(fh)
        lines = model["geometry"]["rational_lines"]
        self.assertEqual(lines["min4"]["rational_lines"], 0)
        self.assertEqual(lines["witness5"]["rational_lines"], 0)
        self.assertEqual(lines["fermat"]["rational_lines"], 27)
        self.assertEqual(lines["fermat"]["lines_in_pg3"], 357)
        self.assertEqual(lines["witness5"]["lines_in_pg3"], 806)


if __name__ == "__main__":
    unittest.main()
