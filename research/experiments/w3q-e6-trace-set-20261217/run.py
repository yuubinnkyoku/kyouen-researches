"""Round 131: the point-count spectrum of smooth cubic surfaces over F_q.

The claim under test
--------------------
Let X be a smooth cubic surface over F_q, q = p^f, p != 3.  Frobenius permutes the 27
lines, and the induced map on NS (x) Q is an isometry U fixing the hyperplane class h
and permuting the 27 line classes; its trace t obeys

    #X(F_q) = 1 + q^2 + q t.

The isometry group of NS fixing h and preserving the 27 lines is W(E6) (order 51840),
so t = Tr(U | NS) is a character value of W(E6), and the value set is finite.  This
script computes that set by enumerating all 51840 elements, identifies the character
decomposition without a character table, and checks the arithmetic consequences
against explicit point counts over F_4, F_5, F_16, F_25 and F_64.

Everything printed into output/model.json is derived from the computation below; no
number is transcribed from a previous round or from the literature.
"""

import json
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd

import e6
import extend
import lines3

HERE = os.path.dirname(os.path.abspath(__file__))
SIBLING = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
if SIBLING not in sys.path:
    sys.path.insert(0, SIBLING)
import fields  # noqa: E402  (round-130 finite-field arithmetic)
import cubic   # noqa: E402  (round-130 point counter)

gf = fields.gf

RESULTS = []


def gate(name, ok, detail=""):
    RESULTS.append({"gate": name, "ok": bool(ok), "detail": detail})
    if not ok:
        print("FAIL %-44s %s" % (name, detail))
    return ok


# ---------------------------------------------------------------- group utilities

def cycle_type(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            length += 1
        out.append(length)
    return tuple(sorted(out, reverse=True))


def element_order(p):
    total = 1
    for x in cycle_type(p):
        total = total * x // gcd(total, x)
    return total


def fixed_points(p):
    return sum(1 for i, x in enumerate(p) if i == x)


def inner_product(f, g, group):
    return Fraction(sum(f[x] * g[x] for x in group), len(group))


# ---------------------------------------------------------------- geometry data

FERMAT = {(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1, (0, 0, 0, 3): 1}

# 16-term cubic over F_5 with (q-1)^2 = 16 points, from round 130.
WITNESS5 = {(0, 0, 0, 3): 4, (0, 0, 1, 2): 2, (0, 0, 2, 1): 2, (0, 0, 3, 0): 4,
            (0, 1, 0, 2): 3, (0, 1, 1, 1): 4, (0, 2, 0, 1): 2, (0, 3, 0, 0): 1,
            (1, 0, 0, 2): 3, (1, 0, 1, 1): 2, (1, 0, 2, 0): 4, (1, 1, 1, 0): 1,
            (1, 2, 0, 0): 1, (2, 0, 1, 0): 3, (2, 1, 0, 0): 2, (3, 0, 0, 0): 2}

# A 9-point smooth cubic over F_4 found by the random search in this round:
# 20 coefficients in the monomial order of MONOMIALS_4.
MONOMIALS_4 = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4)
               for d in range(4) if a + b + c + d == 3]
MIN4_COEFFS = [1, 3, 1, 2, 2, 2, 2, 0, 3, 1, 2, 1, 3, 2, 2, 0, 1, 2, 1, 1]


def min4_over(F, embedded):
    if embedded:
        return extend.embed_coeffs(gf(4), F, dict(zip(MONOMIALS_4, MIN4_COEFFS)))
    return {e: F.mul(F.one, c) for e, c in zip(MONOMIALS_4, MIN4_COEFFS) if c}


def trace_from_count(n, q):
    """t = (#X - 1 - q^2)/q, or None if not integral."""
    rest = n - 1 - q * q
    if rest % q:
        return None
    return rest // q


# ---------------------------------------------------------------- gates

def gate_lattice():
    ok, rep = e6.srg_check()
    gate("LATTICE/meeting_graph_is_srg_27_10_1_5", ok,
         "degrees=%s lambda=%s mu=%s" % (rep["degrees"], rep["lambda_set"], rep["mu_set"]))
    ls = e6.lines()
    h = e6.h_class()
    total = [sum(v[i] for v in ls) for i in range(7)]
    gate("LATTICE/sum_of_27_lines_is_9h", total == [9 * x for x in h],
         "sum=%s 9h=%s" % (total, [9 * x for x in h]))
    oracle = e6.TraceOracle()
    gate("LATTICE/classes_span_rank_7", oracle.denom != 0,
         "det(C^T C)=%d, scaling=%d" % (oracle.det_gram, oracle.denom))
    shapes = Counter()
    for a in e6.roots():
        if a[0] == 0:
            shapes["e_i - e_j"] += 1
        elif a[0] == 1:
            shapes["l - e_i - e_j - e_k"] += 1
        elif a[0] == -1:
            shapes["minus(l - e_i - e_j - e_k)"] += 1
        else:
            shapes["2l - sum e_i" if a[0] > 0 else "minus(2l - sum e_i)"] += 1
    gate("LATTICE/72_roots_with_expected_shapes",
         len(e6.roots()) == 72 and shapes["e_i - e_j"] == 30
         and shapes["l - e_i - e_j - e_k"] == 20
         and shapes["minus(l - e_i - e_j - e_k)"] == 20
         and shapes["2l - sum e_i"] == 1 and shapes["minus(2l - sum e_i)"] == 1,
         "%d roots %s" % (len(e6.roots()), dict(shapes)))
    return dict(shapes)


def gate_group():
    bad_lines, bad_roots, nroots = e6.all_reflections_permute()
    gate("GROUP/all_72_reflections_permute_lines_and_roots",
         not bad_lines and not bad_roots, "%d roots" % nroots)
    group = list(e6.enumerate_group(e6.generators()))
    gate("GROUP/order_is_51840", len(group) == 51840, "order=%d" % len(group))
    # documented near miss: S_6 plus the root 2l - sum e_i does not generate W(E6)
    ls = e6.lines()
    small = []
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        small.append(e6.perm_of_map(lambda v, a=alpha: e6.reflect(a, v), ls))
    big = [a for a in e6.roots() if a[0] == 2][0]
    small.append(e6.perm_of_map(lambda v, a=big: e6.reflect(a, v), ls))
    sub = e6.enumerate_group(small)
    gate("GROUP/near_miss_2l_root_gives_only_1440", len(sub) == 1440,
         "S_6 + s_{2l-sum e} has order %d, so it is not a generating set" % len(sub))
    return group


def gate_trace(group):
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    gate("TRACE/identity_is_7_and_permutation_trace_is_27",
         oracle.trace(ident) == 7 and fixed_points(ident) == 27,
         "t(id)=%d fixes=%d" % (oracle.trace(ident), fixed_points(ident)))
    spectrum = Counter()
    fixes = Counter()
    pairs = Counter()
    for p in group:
        t = oracle.trace(p)
        m = fixed_points(p)
        spectrum[t] += 1
        fixes[m] += 1
        pairs[(m, t)] += 1
    expected = {-2: 80, -1: 3465, 0: 11664, 1: 20820, 2: 13104, 3: 2430, 4: 240, 5: 36, 7: 1}
    gate("TRACE/set_and_multiplicities", dict(spectrum) == expected,
         "%s (sum %d)" % (sorted(spectrum.items()), sum(spectrum.values())))
    gate("TRACE/six_never_occurs", 6 not in spectrum, "t=6 multiplicity 0")
    gate("TRACE/fixed_point_counts", dict(fixes) == {0: 23744, 1: 16740, 2: 5184, 3: 4005,
                                                     5: 1620, 7: 270, 9: 240, 15: 36, 27: 1},
         str(sorted(fixes.items())))
    return spectrum, dict(pairs), oracle


def gate_characters(group, oracle):
    chi27 = {p: fixed_points(p) for p in group}
    chins = {p: oracle.trace(p) for p in group}
    one = {p: 1 for p in group}
    n27 = inner_product(chi27, chi27, group)
    nns = inner_product(chins, chins, group)
    mixed = inner_product(chi27, chins, group)
    gate("CHAR/permutation_character_norm_is_3", n27 == 3, "<chi27,chi27>=%s" % n27)
    gate("CHAR/nslattice_character_norm_is_2", nns == 2, "<chiNS,chiNS>=%s" % nns)
    gate("CHAR/pairing_is_2", mixed == 2, "<chi27,chiNS>=%s" % mixed)
    diff = {p: chi27[p] - chins[p] for p in group}
    rel = {p: chins[p] - 1 for p in group}
    gate("CHAR/27_permutation_is_1_plus_6_plus_20",
         inner_product(diff, diff, group) == 1
         and inner_product(rel, rel, group) == 1
         and inner_product(one, one, group) == 1,
         "<chi27-chiNS,chi27-chiNS>=%s <chiNS-1,chiNS-1>=%s"
         % (inner_product(diff, diff, group), inner_product(rel, rel, group)))
    gate("CHAR/trivial_parts_are_one", inner_product(chins, one, group) == 1,
         "<chiNS,1>=%s" % inner_product(chins, one, group))
    return {"norm_chi27": int(n27), "norm_chiNS": int(nns), "pairing": int(mixed),
            "norm_chi20": int(inner_product(diff, diff, group)),
            "norm_reflection": int(inner_product(rel, rel, group)),
            "trivial_parts_are_one": int(inner_product(chins, one, group))}


def gate_classes(group, oracle):
    grouped = Counter()
    for p in group:
        grouped[(element_order(p), cycle_type(p), oracle.trace(p))] += 1
    rows = []
    for (order, ctype, t), size in sorted(grouped.items(), key=lambda kv: (-kv[1], kv[0])):
        rows.append({"order": order, "cycle_type": list(ctype), "trace": t, "size": size})
    gate("CLASSES/twentyfive_classes", len(grouped) == 25, "%d groups" % len(grouped))
    ref_path = os.path.join(os.path.dirname(HERE),
                            "cap-complex-equivariant-20261209", "output", "characters.json")
    ref_sizes = None
    if os.path.exists(ref_path):
        with open(ref_path, encoding="utf-8") as fh:
            data = json.load(fh)
        ref_sizes = sorted(data["boards"]["GQ(2,4)"]["group"]["class_sizes"])
    mine = sorted(grouped.values())
    gate("CLASSES/sizes_match_committed_characters_json", ref_sizes == mine,
         "ref=%s mine=%s" % (ref_sizes, mine))
    by_type = defaultdict(set)
    for (order, ctype, t) in grouped:
        by_type[ctype].add(t)
    ambiguous = [list(k) for k, v in by_type.items() if len(v) > 1]
    gate("CLASSES/cycle_type_does_not_determine_trace", len(ambiguous) == 4,
         "%d of %d cycle types carry more than one trace" % (len(ambiguous), len(by_type)))
    return rows, {"distinct_cycle_types": len(by_type), "ambiguous_cycle_types": ambiguous}


def gate_order3(group, oracle):
    eights = [p for p in group if oracle.trace(p) == -2]
    orders = sorted({element_order(p) for p in eights})
    squares = sorted({oracle.trace(e6.compose(p, p)) for p in eights})
    gate("ORDER3/trace_minus_2_forces_order_3",
         len(eights) == 80 and orders == [3] and squares == [-2],
         "%d elements, orders %s, squared traces %s" % (len(eights), orders, squares))
    return {"count": len(eights), "orders": orders, "squared_traces": squares}


def gate_coverage(group, oracle):
    sevens = [p for p in group if oracle.trace(p) == 7]
    ident = e6.identity(27)
    gate("COVERAGE/trace_7_is_only_the_identity",
         len(sevens) == 1 and sevens[0] == ident,
         "%d element(s) with t=7" % len(sevens))
    only27 = [p for p in group if fixed_points(p) == 27]
    gate("COVERAGE/all_27_lines_rational_iff_identity",
         len(only27) == 1 and only27[0] == ident, "%d element(s) fix 27 lines" % len(only27))
    return {"t7_count": len(sevens), "fix27_count": len(only27)}


def gate_spectrum(spectrum):
    values = sorted(spectrum)
    table = {}
    for q in (4, 5, 7, 8, 9, 11, 13, 16):
        counts = sorted(1 + q * q + q * t for t in values)
        table[str(q)] = counts
    gate("SPECTRUM/nine_possible_point_counts", all(len(v) == 9 for v in table.values()),
         "q=5 -> %s" % (table["5"],))
    gate("SPECTRUM/q_squared_plus_6q_plus_1_impossible",
         all((q * q + 6 * q + 1) not in table[str(q)] for q in (4, 5, 7, 8, 9, 11, 13, 16)),
         "the fully split value is absent for every q")
    gate("SPECTRUM/square_minimum_is_q_minus_1_squared",
         all(min(v) == (q - 1) ** 2 for q, v in ((int(k), v) for k, v in table.items())),
         "min count = q^2-2q+1 for every q")
    return table


def gate_geometry(spectrum):
    values = set(spectrum)
    out = {}
    # Fermat: all 27 lines rational over F_{2^m}, so U = identity and t = 7 for every n.
    fermat = {}
    for Q in (4, 16, 64):
        F = gf(Q)
        coeffs = {e: F.mul(F.one, c) for e, c in FERMAT.items()}
        n = cubic.count_points(F, coeffs)
        t = trace_from_count(n, Q)
        fermat[str(Q)] = {"points": n, "trace": t, "predicted": 1 + Q * Q + 7 * Q}
        gate("GEOM/fermat_q%d_counts_1_plus_q2_plus_7q" % Q,
             n == 1 + Q * Q + 7 * Q and t == 7, "#X=%d t=%s" % (n, t))
    out["fermat"] = fermat
    # F_5 witness with t = -2: order 3 forces t_2 = -2.
    wit = {}
    for Q in (5, 25):
        F = gf(Q)
        coeffs = {e: F.mul(F.one, c % 5) for e, c in WITNESS5.items()}
        n = cubic.count_points(F, coeffs)
        t = trace_from_count(n, Q)
        wit[str(Q)] = {"points": n, "trace": t}
        gate("GEOM/witness5_q%d_trace_minus_2" % Q, t == -2 and t in values,
             "#X=%d t=%s" % (n, t))
    out["witness5"] = wit
    # 9-point surface over F_4: t = -2 at n = 1, 2 and t = 7 at n = 3 (period 3).
    m4 = {}
    for Q, embedded in ((4, False), (16, True), (64, True)):
        F = gf(Q)
        coeffs = min4_over(F, embedded)
        n = cubic.count_points(F, coeffs)
        t = trace_from_count(n, Q)
        m4[str(Q)] = {"points": n, "trace": t, "embedded": embedded}
    gate("GEOM/min4_has_nine_points_at_q4", m4["4"]["points"] == 9,
         "#X(F_4)=%d = (q-1)^2" % m4["4"]["points"])
    gate("GEOM/min4_period_three_predicts_225_and_4545",
         m4["16"]["points"] == 225 and m4["64"]["points"] == 4545,
         "#X(F_16)=%d #X(F_64)=%d" % (m4["16"]["points"], m4["64"]["points"]))
    gate("GEOM/min4_traces_are_minus_2_minus_2_7",
         [m4["4"]["trace"], m4["16"]["trace"], m4["64"]["trace"]] == [-2, -2, 7],
         "%s" % ([m4["4"]["trace"], m4["16"]["trace"], m4["64"]["trace"]],))
    out["min4"] = m4
    # the embedding trap, kept as a gate so it cannot come back
    F16 = gf(16)
    naive = {e: F16.mul(F16.one, c) for e, c in zip(MONOMIALS_4, MIN4_COEFFS) if c}
    n_naive = cubic.count_points(F16, naive)
    gate("GEOM/naive_integer_embedding_gives_a_different_surface",
         n_naive != 225,
         "same integer coefficients read in GF(16) give #X=%d, not the base change 225"
         % n_naive)
    out["embedding_trap"] = {"naive_points": n_naive, "correct_points": 225}
    return out


def gate_rational_lines():
    """The rational line count must equal the fixed points of the Frobenius permutation.

    For t = -2 the class table forces cycle type 3^9, so no fixed line: such a surface
    must have zero rational lines.  For the Fermat over F_4 all 27 lines are rational.
    """
    out = {}
    cases = (("min4", 4, lambda F: min4_over(F, False), 0),
             ("fermat", 4, lambda F: {e: F.mul(F.one, c) for e, c in FERMAT.items()}, 27))
    for name, Q, builder, expected in cases:
        F = gf(Q)
        hits, total = lines3.rational_lines_on_cubic(F, builder(F), cubic.cubic_eval)
        out[name] = {"q": Q, "lines_in_pg3": total, "rational_lines": hits}
        gate("LINES/pg3_line_count_%s" % name, total == lines3.expected_line_count(Q),
             "%d vs (q^2+1)(q^2+q+1)=%d" % (total, lines3.expected_line_count(Q)))
        gate("LINES/%s_has_%d_rational_lines" % (name, expected), hits == expected,
             "found %d" % hits)
    F5 = gf(5)
    hits, total = lines3.rational_lines_on_cubic(
        F5, {e: F5.mul(F5.one, c % 5) for e, c in WITNESS5.items()}, cubic.cubic_eval)
    out["witness5"] = {"q": 5, "lines_in_pg3": total, "rational_lines": hits}
    gate("LINES/witness5_has_0_rational_lines", hits == 0, "found %d" % hits)
    gate("LINES/trace_minus_2_means_no_rational_line",
         out["min4"]["rational_lines"] == 0 and out["witness5"]["rational_lines"] == 0,
         "both t=-2 surfaces carry no rational line, as cycle type 3^9 predicts")
    return out


def gate_dead_ends():
    """A plausible argument that does not work, recorded so nobody repeats it."""
    # t = 1 + t6 with t6 a sum of six roots of unity.  That alone does NOT exclude t = 6,
    # because 5 = 1+1+1+1+z+z' with z, z' the two primitive sixth roots of unity.
    import cmath
    z6 = cmath.exp(2j * cmath.pi / 6)
    total = 4 * 1 + z6 + z6.conjugate()
    gate("DEADEND/soft_roots_of_unity_argument_fails",
         abs(total - 5) < 1e-12,
         "4*1 + zeta6 + conj(zeta6) = %.12f, so 5 is a sum of six roots of unity" % total.real)
    return {"sum": 5.0}


def main():
    t0 = time.time()
    timings = {}
    mark = time.time()
    shapes = gate_lattice()
    timings["lattice"] = round(time.time() - mark, 2)
    mark = time.time()
    group = gate_group()
    timings["group"] = round(time.time() - mark, 2)
    mark = time.time()
    spectrum, pairs, oracle = gate_trace(group)
    timings["trace"] = round(time.time() - mark, 2)
    mark = time.time()
    characters = gate_characters(group, oracle)
    rows, classinfo = gate_classes(group, oracle)
    timings["characters"] = round(time.time() - mark, 2)
    order3 = gate_order3(group, oracle)
    coverage = gate_coverage(group, oracle)
    table = gate_spectrum(spectrum)
    mark = time.time()
    geometry = gate_geometry(spectrum)
    geometry["rational_lines"] = gate_rational_lines()
    timings["geometry"] = round(time.time() - mark, 2)

    model = {
        "setting": {
            "ambient": "NS = Z^7 = <H, e_1..e_6>, form diag(1,-1,-1,-1,-1,-1,-1)",
            "hyperplane_class": "h = 3H - sum e_i, h.h = 3",
            "lines": "e_i, H - e_i - e_j, 2H - sum_{j != i} e_j",
            "identity": "#X(F_q) = 1 + q^2 + q t,  t = Tr(U | NS)",
        },
        "lattice": {"root_shapes": shapes, "srg": [27, 10, 1, 5]},
        "group": {"order": len(group), "generators": 6},
        "trace_set": sorted(spectrum),
        "trace_multiplicities": {str(k): v for k, v in sorted(spectrum.items())},
        "characters": characters,
        "classes": rows,
        "class_info": classinfo,
        "order3": order3,
        "coverage": coverage,
        "spectrum_by_q": table,
        "geometry": geometry,
        "pairs_fixes_trace": [{"fixes": m, "trace": t, "count": c}
                              for (m, t), c in sorted(pairs.items())],
        "dead_ends": gate_dead_ends(),
        "gates": RESULTS,
        "gates_total": len(RESULTS),
        "gates_failed": sum(1 for r in RESULTS if not r["ok"]),
    }
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=1, sort_keys=True)
        fh.write("\n")
    timings["total"] = round(time.time() - t0, 2)
    with open(os.path.join(HERE, "output", "timing.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(timings, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("%d gates, %d failed" % (model["gates_total"], model["gates_failed"]))
    print("trace set %s" % (sorted(spectrum),))
    return 0 if model["gates_failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
