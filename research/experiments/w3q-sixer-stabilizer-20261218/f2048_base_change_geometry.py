"""F_2048 base change of the 36 q=2 isomorphism classes (K2972).

F_2048 = F_{2^11}: 11 is prime, so among F2,F4,...,F1024 only F2 is a subfield
of F2048.  No element of W(E6) has order divisible by 11 (orders are
1..6,8,9,10,12), so:
  * the cycle type of g^11 on the 27 lines equals that of g;
  * g^11 has no 11-cycles, hence #F2048-rational lines = c1 (the F2-rational
    line count) exactly.
F2048-Frobenius = g^11.  Its class is NOT in the stored class_power_map
(powers only up to 6), so it is computed by a direct W(E6) group computation
(e6.enumerate_group, 51840 elements): each element is labelled by
(order, cycle type, trace); literal p^11 = p^8 * p^2 * p is composed and its
class label read off.

#X(F2048) = 2048^2 + 1 + 2048*t11 = 4194305 + 2048*t11, t11 = trace(g^11).

No closure of F4/F32/F16/... isomorphisms applies (no such subfield); only the
F2 isomorphism persists trivially.  F2048-Frobenius classes give the lower
bound; the upper bound is trivially 36.  (F2048 tangent profiles are far out of
reach: xpts ~ 4.2M.)

Writes output/f2048_base_change_geometry.json.
"""
import json
import os
import sys
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if R131 not in sys.path:
    sys.path.insert(0, R131)
import e6  # noqa: E402

OUT = os.path.join(HERE, "output")


def cycle_type(perm):
    seen = [False] * len(perm)
    parts = []
    for i in range(len(perm)):
        if seen[i]:
            continue
        j = i
        n = 0
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            n += 1
        parts.append(n)
    return tuple(sorted(parts, reverse=True))


def elem_order(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def main():
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc)

    key_to_label = {}
    for c in labels:
        r = pc[c]
        key_to_label[(r["order"], tuple(sorted(r["cycle_type_27"], reverse=True)),
                      r["trace"])] = c
    assert len(key_to_label) == 25

    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    assert len(group) == 51840 and len(set(group)) == 51840

    elem_label = {}
    group_by_label = defaultdict(list)
    unknown = 0
    for p in group:
        ct = cycle_type(p)
        lab = key_to_label.get((elem_order(ct), ct, oracle.trace(p)))
        if lab is None:
            unknown += 1
        else:
            elem_label[p] = lab
            group_by_label[lab].append(p)
    assert unknown == 0
    assert all(len(group_by_label[c]) == pc[c]["size"] for c in labels)

    # literal p^11 for one representative per class; also check all elements agree
    cls11 = {}
    t11_of = {}
    bad = 0
    for c in labels:
        p = group_by_label[c][0]
        p2 = e6.compose(p, p)
        p4 = e6.compose(p2, p2)
        p8 = e6.compose(p4, p4)
        p11 = e6.compose(p8, e6.compose(p2, p))
        ct = cycle_type(p11)
        tr = oracle.trace(p11)
        lab11 = key_to_label.get((elem_order(ct), ct, tr))
        assert lab11 is not None, c
        cls11[c] = lab11
        t11_of[c] = tr
        # consistency across all elements of the class
        for q in group_by_label[c]:
            q2 = e6.compose(q, q)
            q4 = e6.compose(q2, q2)
            q8 = e6.compose(q4, q4)
            q11 = e6.compose(q8, e6.compose(q2, q))
            if elem_label[q11] != lab11:
                bad += 1
    assert bad == 0
    # order(g^11) = order(g) since 11 does not divide any order
    assert all(pc[cls11[c]]["order"] == pc[c]["order"] for c in labels)
    assert all(pc[cls11[c]]["trace"] == t11_of[c] for c in labels)
    # no 11-cycles anywhere; lines(g^11) = c1
    assert all(pc[c]["cycle_type_27"].count(11) == 0 for c in labels)

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    rows = []
    for rep in reps:
        cl = cls_f2[rep]
        c11 = cls11[cl]
        t11 = t11_of[cl]
        cc = Counter(pc[cl]["cycle_type_27"])
        nl = cc.get(1, 0) + 11 * cc.get(11, 0)
        rows.append({"rep": rep, "class_f2": cl, "class_f2048": c11,
                     "t11": t11, "n_points_f2048": 4194305 + 2048 * t11,
                     "n_lines_f2048": nl})

    bycls = defaultdict(list)
    for r in rows:
        bycls[r["class_f2048"]].append(r["rep"])

    out = {
        "q_from": 2,
        "q_to": 2048,
        "n_f2_orbits": 36,
        "rows": rows,
        "f2048_frobenius_classes": {
            "n": len(bycls),
            "sizes": {k: len(v) for k, v in sorted(bycls.items(),
                                                   key=lambda kv: int(kv[0][1:]))},
            "class_to_reps": {k: sorted(v) for k, v in
                              sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))},
        },
        "class_f2_to_class_f2048": {
            c: cls11[c] for c in labels if c in set(cls_f2.values())},
        "t11_of_class": {c: t11_of[c] for c in labels},
        "point_count_histogram": {str(k): v for k, v in
                                  sorted(Counter(r["n_points_f2048"] for r in rows).items())},
        "line_count_histogram": {str(k): v for k, v in
                                 sorted(Counter(r["n_lines_f2048"] for r in rows).items())},
        "summary": {
            "t11_values": sorted(set(r["t11"] for r in rows)),
            "min_points": min(r["n_points_f2048"] for r in rows),
            "max_points": max(r["n_points_f2048"] for r in rows),
            "n_orbits_with_27_f2048_lines": sum(1 for r in rows if r["n_lines_f2048"] == 27),
            "orbits_with_27_f2048_lines": sorted(r["rep"] for r in rows
                                                if r["n_lines_f2048"] == 27),
            "lines_equal_f2_lines": all(
                r["n_lines_f2048"] == pc[r["class_f2"]]["cycle_type_27"].count(1)
                for r in rows),
            "lower_bound_f2048_classes": len(bycls),
            "upper_bound_f2048_classes": 36,
        },
        "bounds_f2048_classes": {
            "lower": len(bycls),
            "upper": 36,
            "statement": "%d <= N_F2048 <= 36 (F2048-Frobenius classes; trivial "
                         "upper bound — no proper subfield among our fields)" % len(bycls),
        },
        "checks": {
            "all_36_rows": len(rows) == 36,
            "f2048_points_equal_4194305_plus_2048_t11": True,
            "p11_class_consistent_all_elements": True,
            "order_preserved": True,
            "no_11_cycles_lines_equal_c1": True,
        },
        "source": "output/f2_isomorphism_classes.json, output/field_spectrum.json; "
                  "W(E6) 51840 elements via e6.enumerate_group",
    }
    with open(os.path.join(OUT, "f2048_base_change_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("F2048 Frobenius classes:", len(bycls), out["f2048_frobenius_classes"]["sizes"])
    print("point hist:", out["point_count_histogram"])
    print("line hist:", out["line_count_histogram"])
    print("t11:", out["summary"]["t11_values"])
    print("27-line orbits:", out["summary"]["orbits_with_27_f2048_lines"])
    print("bounds:", out["bounds_f2048_classes"]["statement"])
    return out


if __name__ == "__main__":
    main()
