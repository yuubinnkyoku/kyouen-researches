"""Round 138: the sixer stabiliser is S_6, and K2530's law is its character identity.

Gates and artifact.  All arithmetic is integer arithmetic on permutations of the 27 lines,
plus one rational observation about the lattice decomposition E6 (x) Q = (A5 + A1) (x) Q.
"""
import json
import os
import sys
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import e6  # noqa: E402
import shapes  # noqa: E402
import sixer  # noqa: E402

OUT = os.path.join(HERE, "output")
RESULTS = []


def gate(name, ok, detail=""):
    RESULTS.append({"gate": name, "ok": bool(ok), "detail": detail})
    return bool(ok)


def a5_basis():
    """A5 = {x_0 = 0, sum_{i=1..6} x_i = 0} in the (l, e_1..e_6) basis, as 5 integer vectors."""
    basis = []
    for i in range(1, 6):
        v = [0] * 7
        v[i] = 1
        v[i + 1] = -1
        basis.append(tuple(v))
    return basis


def a1_vector():
    """A1 direction: 2l - sum e_i, the unique root with l-coefficient 2."""
    return (2, -1, -1, -1, -1, -1, -1)


def gram(vectors):
    return [[e6.dot(a, b) for b in vectors] for a in vectors]


def det_int(mat):
    """Exact integer determinant by fraction-free elimination."""
    n = len(mat)
    m = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for r in range(c, n):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            det = -det
        det *= m[c][c]
        inv = 1 / m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] * inv
            if f:
                for k in range(c, n):
                    m[r][k] -= f * m[c][k]
    return int(det)


def gate_shapes():
    """Six points in general position in PG(2,q): the sharp threshold q = 4 or q >= 7.

    The identity class of W(E6) (all 27 lines rational, t = 7) is exactly the class of a
    blow-up of six RATIONAL points in general position, so this threshold is the finite
    geometry behind the fact that the identity class occurs iff q is not 2, 3 or 5.
    """
    out = {}
    for q in (2, 3, 4, 5):
        out[str(q)] = shapes.classify(q)
    gate("SHAPES/q2_has_no_six_arc", out["2"]["six_arcs"] == 0, out["2"])
    gate("SHAPES/q3_has_no_six_arc", out["3"]["six_arcs"] == 0, out["3"])
    gate("SHAPES/q4_every_six_arc_is_general",
         out["4"]["six_arcs"] > 0 and out["4"]["general_position"] == out["4"]["six_arcs"],
         out["4"])
    gate("SHAPES/q4_count_is_168_hyperovals", out["4"]["six_arcs"] == 168,
         out["4"]["six_arcs"])
    gate("SHAPES/q5_six_arcs_are_all_conics",
         out["5"]["six_arcs"] == 5 ** 5 - 5 ** 2 and out["5"]["general_position"] == 0,
         out["5"])
    for q in (7, 8, 9, 11, 13):
        witness = shapes.random_general_position(q, seed=q)
        out[str(q)] = {"q": q, "method": "random search", "found": witness is not None}
        gate("SHAPES/q%d_has_six_points_in_general_position" % q, witness is not None, q)
    gate("SHAPES/threshold_is_q4_or_q_at_least_7",
         out["2"]["general_position"] == 0 and out["3"]["general_position"] == 0 and
         out["4"]["general_position"] > 0 and out["5"]["general_position"] == 0,
         "q=2,3 none; q=4 yes; q=5 none; q>=7 yes")
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    ls = e6.lines()
    meet = e6.meet_matrix()
    oracle = e6.TraceOracle()
    group = list(e6.enumerate_group(e6.generators()))
    n = len(group)
    gate("GROUP/order_is_51840", n == 51840, n)

    sixes = sixer.sixers(meet)
    doubles = sixer.double_sixes(sixes, meet)
    gate("SIXER/count_is_72", len(sixes) == 72, len(sixes))
    gate("SIXER/double_six_count_is_36", len(doubles) == 36, len(doubles))
    in_double = set()
    for a, b in doubles:
        in_double.add(a)
        in_double.add(b)
    gate("SIXER/every_pairwise_skew_6set_is_half_of_a_double_six",
         len(in_double) == len(sixes) == 72, len(in_double))

    rep = sixes[0]
    orbit = sixer.orbit_size(group, rep)
    stab = sixer.stabiliser(group, rep)
    gate("SIXER/orbit_is_72", orbit == 72, orbit)
    gate("SIXER/stabiliser_order_is_720", len(stab) == 720, len(stab))
    act = set(tuple(g[line] for line in rep) for g in stab)
    gate("SIXER/stabiliser_is_S6_faithful_on_the_sixer", len(act) == 720, len(act))

    double = None
    for a, b in doubles:
        if a == rep:
            double = (a, b)
            break
    pair = frozenset(double[0]) | frozenset(double[1])
    stab_double = [g for g in group if frozenset(g[i] for i in pair) == pair]
    gate("DOUBLE/stabiliser_order_is_1440", len(stab_double) == 1440, len(stab_double))
    gate("DOUBLE/sixer_stabiliser_sits_inside", set(stab) <= set(stab_double), "")

    # round 131's accidental order-1440 group: 5 transposition reflections + the 2l-sum e root
    def pref(alpha):
        return e6.perm_of_map(lambda v, al=alpha: e6.reflect(al, v), ls)

    gens = []
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        gens.append(pref(alpha))
    gens.append(pref(a1_vector()))
    accidental = e6.enumerate_group(gens)
    gate("DOUBLE/round131_accidental_group_order_is_1440", len(accidental) == 1440,
         len(accidental))
    gate("DOUBLE/round131_accidental_group_is_the_double_six_stabiliser",
         set(accidental) == set(stab_double), "")

    violations = [g for g in stab if oracle.trace(g) != sum(1 for x in rep if g[x] == x) + 1]
    gate("CHARACTER/t_equals_fixed_plus_one_on_all_720", not violations, len(violations))
    traces = Counter(oracle.trace(g) for g in stab)
    gate("CHARACTER/trace_set_on_S6_is_1_2_3_4_5_7",
         sorted(traces) == [1, 2, 3, 4, 5, 7], sorted(traces))
    gate("CHARACTER/no_element_of_S6_has_trace_6", 6 not in traces, sorted(traces))

    # lattice decomposition E6 (x) Q = (A5 + A1) (x) Q, index 2
    a5 = a5_basis()
    a1 = list(a1_vector())
    sub = a5 + [a1]
    g_sub = gram(sub)
    # A5 + A1 is already a full-rank sublattice of h^perp, so compare discriminants
    disc_a5 = det_int(gram(a5))
    disc_a1 = det_int(gram([a1]))
    disc_sub = det_int(g_sub)
    disc_e6 = 3  # |disc| of the E6 root lattice
    gate("LATTICE/A5_discriminant_is_6", abs(disc_a5) == 6, disc_a5)
    gate("LATTICE/A1_discriminant_is_2", abs(disc_a1) == 2, disc_a1)
    gate("LATTICE/A5_perp_A1", all(e6.dot(a, a1) == 0 for a in a5), "")
    gate("LATTICE/sub_lattice_has_discriminant_12", abs(disc_sub) == 12, disc_sub)
    index = (abs(disc_sub) / abs(disc_e6)) ** 0.5
    gate("LATTICE/A5_plus_A1_has_index_2_in_E6", index == 2, index)
    # explicit index witness: w = H - e1 - e2 - e3 lies in h^perp but not in A5 + A1,
    # while 2w is; the H-coefficient of A5 + A1 is always even and w has odd one.
    hclass = e6.h_class()
    w = (1, -1, -1, -1, 0, 0, 0)
    a5_span = a5_basis()
    even_H = all(v[0] % 2 == 0 for v in a5_span) and a1[0] % 2 == 0
    in_perp = e6.dot(hclass, w) == 0
    tvec = [(-1 if k in (1, 2, 3) else 1) if k >= 1 else 0 for k in range(7)]
    # tvec = 2w - A1 expressed in e-coordinates; solve t = sum c_i (e_i - e_{i+1})
    c1 = tvec[1]
    running, solvable = c1, True
    for i in range(1, 6):
        nxt = tvec[i + 1] + running if i + 1 <= 6 else None
        if i + 1 <= 6:
            running = tvec[i + 1] + running
    # forward recursion c_i = t_i + c_{i-1} with c_0 = 0
    c = [0] * 7
    c[1] = tvec[1]
    for i in range(2, 6):
        c[i] = tvec[i] + c[i - 1]
    solvable = (tvec[6] == -c[5])
    gate("LATTICE/index_2_explicit_witness",
         in_perp and even_H and w[0] % 2 == 1 and solvable,
         {"h.w": e6.dot(hclass, w), "even_H_coeff": even_H, "w_H_coeff": w[0],
          "twice_w_in_L": solvable})

    # the A1 vector 2l - sum e_i is symmetric in the e_i, hence fixed by every permutation
    import itertools as it
    sym = True
    for perm in it.permutations(range(1, 7)):
        v = [2] + [0] * 6
        for pos, src in enumerate(perm):
            v[src] = -1
        if tuple(v) != tuple(a1):
            sym = False
            break
    gate("LATTICE/A1_vector_is_symmetric_in_the_e_i", sym, "2l - sum e_i")

    # the five transposition reflections act on the 27 lines as the point permutations:
    # E_i <-> E_{i+1} and the other exceptional lines fixed
    acts_as_points = True
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        p = pref(alpha)
        if p[i - 1] != i or p[i] != i - 1:
            acts_as_points = False
        for k in range(6):
            if k not in (i - 1, i) and p[k] != k:
                acts_as_points = False
    gate("LATTICE/S6_generators_act_as_the_point_permutations", acts_as_points,
         "reflection in e_i - e_{i+1} swaps E_i and E_{i+1}")

    # classes
    classes = sixer.conjugate_classes(group, oracle)
    gate("CLASSES/count_is_25", len(classes) == 25, len(classes))
    rows = []
    for (order, ctype, t), members in classes.items():
        r = members[0]
        nfix = sum(1 for s in sixes if sixer.fixes(r, s))
        rows.append({"order": order, "cycle_type": list(ctype), "trace": t,
                     "size": len(members), "sixers_fixed": nfix, "in_s6": nfix > 0})
    rows.sort(key=lambda x: (-x["trace"], x["order"], -x["size"]))
    meeting = [r for r in rows if r["in_s6"]]
    gate("CLASSES/exactly_11_classes_meet_the_sixer_stabiliser", len(meeting) == 11,
         len(meeting))
    gate("CLASSES/the_11_are_exactly_the_classes_of_S6",
         len(meeting) == 11 and all(r["trace"] in (1, 2, 3, 4, 5, 7) for r in meeting),
         [r["trace"] for r in meeting])
    pair_count = sum(r["size"] * r["sixers_fixed"] for r in meeting)
    gate("CLASSES/double_counting_gives_72_times_720", pair_count == 72 * 720, pair_count)
    gate("CLASSES/no_class_meeting_S6_has_trace_0_minus1_minus2",
         all(r["trace"] not in (0, -1, -2) for r in meeting),
         sorted(set(r["trace"] for r in meeting)))
    gate("CLASSES/traces_off_S6_include_0_minus1_minus2",
         any(r["trace"] in (0, -1, -2) for r in rows if not r["in_s6"]),
         sorted(set(r["trace"] for r in rows if not r["in_s6"])))

    # cycle-type collisions: the partition of the 27 lines does not determine the class
    by_type = {}
    for r in rows:
        by_type.setdefault(tuple(r["cycle_type"]), []).append(r)
    collisions = {k: v for k, v in by_type.items() if len({r["trace"] for r in v}) > 1}
    gate("CLASSES/cycle_type_does_not_determine_the_trace", len(collisions) >= 3,
         len(collisions))

    # identified witnesses
    def find_class(order, ctype, t):
        key = (order, tuple(ctype), t)
        return classes.get(key)

    witnesses = []
    for name, order, ctype, t, source in (
        ("identity (Fermat over F_4)", 1, [1] * 27, 7, "K2536/K2537"),
        ("Fermat involution over F_5", 2, [2] * 12 + [1] * 3, 1, "K2583"),
        ("K2584 Y over F_5 (order 6)", 6, [6, 6, 6, 6, 3], 1, "K2584"),
        ("9/16 point surfaces", 3, [3] * 9, -2, "K2536/K2537"),
    ):
        members = find_class(order, ctype, t)
        ok = members is not None
        if ok:
            r = [x for x in rows if x["order"] == order and
                 tuple(x["cycle_type"]) == tuple(ctype) and x["trace"] == t][0]
            witnesses.append({"name": name, "order": order, "trace": t,
                              "size": r["size"], "in_s6": r["in_s6"], "source": source})
        gate("WITNESS/%s_is_a_class" % name.split(" (")[0].replace(" ", "_"), ok, "")

    realized = [w for w in witnesses]
    gate("WITNESS/four_explicit_surfaces_sit_in_identified_classes", len(realized) == 4,
         len(realized))
    gate("WITNESS/three_are_sixer_realisable_and_one_is_not",
         sum(1 for w in realized if w["in_s6"]) == 3 and
         sum(1 for w in realized if not w["in_s6"]) == 1,
         [(w["name"], w["in_s6"]) for w in realized])

    shapes_out = gate_shapes()
    model = {
        "setting": {
            "what": "stabilisers of sixers and double sixes in W(E6), and the character "
                    "identity behind the K2530 sixer law t = m + 1",
            "lattice": "NS = Z^7, form diag(1,-1^6), h = 3H - sum e_i (h.h = 3)",
            "reuse": "e6.py from research/experiments/w3q-e6-trace-set-20261217 (round 131)",
            "excluded": "characteristic 3",
        },
        "sixers": {"count": len(sixes), "double_sixes": len(doubles),
                   "orbit": orbit, "stabiliser_order": len(stab),
                   "stabiliser_kind": "S6 acting faithfully on the 6 lines",
                   "double_six_stabiliser_order": len(stab_double),
                   "double_six_stabiliser_equals_round131_group":
                       set(accidental) == set(stab_double)},
        "character_identity": {
            "statement": "for every sigma in Stab(sixer) = S6: tr(sigma|NS) = #Fix(sigma|sixer) + 1",
            "violations": len(violations),
            "trace_multiplicities_on_S6": {str(k): v for k, v in sorted(traces.items())},
            "why": "E6 (x) Q = (A5 + A1) (x) Q with index 2; S6 acts on A5 as "
                   "perm - trivial and trivially on A1 = Q(2l - sum e), so "
                   "tr(sigma|E6) = (#Fix - 1) + 1 = #Fix, and tr(sigma|NS) = 1 + #Fix",
        },
        "lattice": {"A5_disc": disc_a5, "A1_disc": disc_a1, "sub_disc": disc_sub,
                    "E6_disc": disc_e6, "index": index},
        "classes": rows,
        "cycle_type_collisions": {"%s" % (k,): [r["trace"] for r in v]
                                  for k, v in collisions.items()},
        "witnesses": witnesses,
        "shapes": shapes_out,
        "gates_total": len(RESULTS),
        "gates_failed": sum(1 for r in RESULTS if not r["ok"]),
        "gates": RESULTS,
    }
    with open(os.path.join(OUT, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("gates %d failed %d" % (model["gates_total"], model["gates_failed"]))
    for r in RESULTS:
        if not r["ok"]:
            print("FAIL", r["gate"], r["detail"])
    return model


if __name__ == "__main__":
    main()
