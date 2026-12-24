"""The 3 group-preserving isos form a torsor under an order-3 W(E6) element (K3159).

From K3158 there are exactly 3 group-preserving isomorphisms
iso_i : B -> S (the distance-2 graph to Schlafli minus the 9 line-triangles of O).
For each pair i,j the permutation s = iso_j o iso_i^{-1} on the 27 lines is:

  * order 3;
  * nine 3-cycles, exactly the nine line-triangles (planes) of O;
  * fixes all 9 planes of O individually (so s lies in the ovoid stabilizer
    S_40 of order 1296, K3149/K3150);
  * lies in W(E6); its 27-line cycle type is 3^9 and its 45-plane action fixes
    9 planes and has 12 3-cycles -> class C11 (order 3, tri45 fixed count 9).

The same element s (or s^{-1}) is obtained from every pair of the three isos;
the three isos are a torsor under this order-3 element.

Writes output/ovoid40_canonical_iso_torsor.json.
"""
import json
import os
import math
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def comp(p, q):
    return {k: p[q[k]] for k in q}


def inv(p):
    return {v: k for k, v in p.items()}


def cycles_of(p, n_range):
    seen = set()
    out = []
    for x in n_range:
        if x in seen:
            continue
        y = x
        c = []
        while y not in seen:
            seen.add(y)
            c.append(y)
            y = p[y]
        out.append(c)
    return out


def main():
    d = json.load(open(os.path.join(OUT, "ovoid40_canonical_isomorphism.json"),
                       encoding="utf-8"))
    isos = [{int(k): v for k, v in iso.items()} for iso in d["isomorphisms"]]
    P = [frozenset(p) for p in tritangent_planes()]
    plane_of = {}
    for pl, lines in enumerate(P):
        for l in lines:
            plane_of[l] = pl
    pair_orders = []
    pair_comps = []
    for i in range(3):
        for j in range(i + 1, 3):
            s = comp(isos[j], inv(isos[i]))
            # order
            seen = set()
            o = 1
            cyc = []
            for x in range(27):
                if x in seen:
                    continue
                y = x
                c = []
                while y not in seen:
                    seen.add(y)
                    c.append(y)
                    y = s[y]
                cyc.append(sorted(c))
                o = o * len(c) // math.gcd(o, len(c))
            pair_orders.append(o)
            pair_comps.append(s)
    distinct = {tuple(sorted(c.items())) for c in pair_comps}
    s = pair_comps[0]
    s2 = comp(s, s)
    pair_comps_span_s_s2 = all(
        c == s or c == s2 for c in pair_comps)
    line_cycles = cycles_of(s, range(27))
    # cycles correspond to planes of O?
    rep = None
    for iso in isos:
        # recover O? use canonical JSON groups_by_plane (keys plane labels)
        pass
    O_planes = sorted(int(x) for x in d["groups_by_plane"].keys())
    line_cycle_sets = set(frozenset(c) for c in line_cycles)
    O_plane_sets = set(P[pl] for pl in O_planes)
    line_cycles_are_O_planes = line_cycle_sets == O_plane_sets
    # plane action
    pidx = {p: i for i, p in enumerate(P)}
    pact = [pidx[frozenset(s[l] for l in P[pl])] for pl in range(45)]
    plane_cycles = cycles_of(pact, range(45))
    fixed_planes = [pl for pl in range(45) if pact[pl] == pl]
    t45_ct = sorted(len(c) for c in plane_cycles)
    # membership in W(E6)
    G = e6.enumerate_group(e6.generators())
    inW = tuple(s[i] for i in range(27)) in G
    # W class from line/tri cycle types: compare to census
    cen = json.load(open(os.path.join(OUT, "we6_set_census.json"),
                         encoding="utf-8"))
    ct = cen["cycle_types"]
    cls_matches = []
    for C in ct["lines27"]:
        if sorted(ct["lines27"][C]) == [3] * 9 and sorted(ct["tri45"][C]) == t45_ct:
            cls_matches.append(C)
    checks = {
        "all_pairwise_compositions_same_order3": (
            pair_orders == [3, 3, 3] and len(distinct) == 2
            and pair_comps_span_s_s2 and comp(s, s) != s),
        "pair_compositions_are_s_and_s2": (len(distinct) == 2
                                            and pair_comps_span_s_s2),
        "line_cycles_9_3cycles": sorted(len(c) for c in line_cycles)
            == [3] * 9,
        "line_cycles_equal_9_plane_triangles_of_O": line_cycles_are_O_planes,
        "s_fixes_all_9_planes_of_O": all(pact[pl] == pl for pl in O_planes),
        "s_in_W_E6": inW,
        "plane_cycle_type_meaning_12_threes_9_ones": (
            t45_ct == [1] * 9 + [3] * 12),
        "class_C11": cls_matches == ["C11"],
    }
    out = {
        "title": "The 3 group-preserving isos are a torsor under an order-3 W(E6) element (class C11)",
        "s_permutation": {str(k): v for k, v in sorted(s.items())},
        "line_cycle_type": sorted(len(c) for c in line_cycles),
        "plane_cycle_type": t45_ct,
        "fixed_plane_count": len(fixed_planes),
        "fixed_planes_equal_O_planes": sorted(fixed_planes) == O_planes,
        "pair_orders": pair_orders,
        "class_matches": cls_matches,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid40_canonical_iso_torsor.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("pair orders", pair_orders, "line cycles", sorted(len(c)
                                                            for c in line_cycles),
          "plane ct", t45_ct, "fixed", len(fixed_planes),
          "inW", inW, "classes", cls_matches)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
