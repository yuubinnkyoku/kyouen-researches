"""The explicit spread<->double-six bijection is implemented by a reflection g0 (K3171).

K3170 found g0 in W(E6) with g0 H_D g0^{-1}=H_S and phi(xS0)=x g0 D0.
Here we identify g0: it has order 2, line cycle type 2^6 1^15 and plane cycle
type 2^15 1^15 -> class C16 (the reflection class of W(E6)); its
characteristic polynomial on the reflection representation V=chi6(row3) is
(t-1)^5 (t+1), so rank(g0-I)=1: g0 is a reflection.

Writes output/g0_reflection.json.
"""
import json
import math
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def cyc(g):
    seen = set()
    out = []
    for i in range(len(g)):
        if i in seen:
            continue
        j = i
        c = 0
        while j not in seen:
            seen.add(j)
            c += 1
            j = g[j]
        out.append(c)
    return sorted(out, reverse=True)


def main():
    d = json.load(open(os.path.join(OUT, "gq33_spreads_double_sixes_bijection.json"),
                       encoding="utf-8"))
    g0 = tuple(d["g0_permutation"])
    lines_ct = cyc(g0)
    P = [frozenset(p) for p in tritangent_planes()]
    idx = {p: i for i, p in enumerate(P)}
    pact = [idx[frozenset(g0[l] for l in P[i])] for i in range(45)]
    tri_ct = cyc(pact)
    order = 1
    for c in lines_ct:
        order = order * c // math.gcd(order, c)
    cen = json.load(open(os.path.join(OUT, "we6_set_census.json"),
                         encoding="utf-8"))
    ct = cen["cycle_types"]
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"),
                        encoding="utf-8"))
    pc = {e["short_label"]: e for e in fs["per_class"]}
    matches = [C for C in ct["lines27"]
               if sorted(ct["lines27"][C]) == sorted(lines_ct)
               and sorted(ct["tri45"][C]) == sorted(tri_ct)]
    # characteristic polynomial on V = row3 from power sums p_d=chi6(g0^d)
    ctab = json.load(open(os.path.join(OUT, "w_e6_character_table.json"),
                          encoding="utf-8"))
    labels = ctab["labels"]
    cv = ctab["character_values"]
    g_id = list(range(27))
    g2 = tuple(g0[g0[i]] for i in range(27))
    def class_of(g):
        cl = cyc(g)
        for C in ct["lines27"]:
            if sorted(ct["lines27"][C]) == sorted(cl):
                return C
        raise KeyError(cl)
    c1 = class_of(g0)
    c2 = class_of(g2)
    p = [cv[3][labels.index(c1)], cv[3][labels.index(c2)]]
    # p_d for d=1..6: g0^even=id, odd=g0
    ps = [p[0] if d % 2 else p[1] for d in range(1, 7)]
    e = [Fraction(1)]
    for k in range(1, 7):
        s = Fraction(0)
        for i in range(1, k + 1):
            s += (-1) ** (i - 1) * e[k - i] * ps[i - 1]
        e.append(s / k)
    poly = [1] + [int(((-1) ** k) * e[k]) for k in range(1, 7)]
    exp_poly = [1, -4, 5, 0, -5, 4, -1]  # (t-1)^5 (t+1)
    checks = {
        "g0_order2": order == 2,
        "lines_ct_2x6_1x15": sorted(lines_ct) == sorted([2] * 6 + [1] * 15),
        "tri_ct_2x15_1x15": sorted(tri_ct) == sorted([2] * 15 + [1] * 15),
        "class_C16_reflection": matches == ["C16"],
        "V_charpoly_t_minus1_pow5_t_plus1": poly == exp_poly,
        "p1_p2_4_6": ps[:2] == [4, 6],
    }
    out = {
        "title": "The explicit spread<->double-six bijection is implemented by a reflection g0 (class C16)",
        "g0_order": order,
        "g0_lines_cycle_type": lines_ct,
        "g0_tri_cycle_type": tri_ct,
        "class_matches": matches,
        "V_charpoly_coeffs": poly,
        "p1_p2": ps[:2],
        "checks": checks,
    }
    with open(os.path.join(OUT, "g0_reflection.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("order", order, "lines", lines_ct, "tri", tri_ct,
          "matches", matches, "poly", poly)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
