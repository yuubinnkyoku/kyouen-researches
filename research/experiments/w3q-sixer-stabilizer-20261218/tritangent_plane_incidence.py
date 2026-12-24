"""Tritangent-plane fixed-point incidence and double counting (K3130).

Let f_C = number of tritangent planes fixed by a class C element (census
fixed count on tri45).  W(E6) is transitive on the 45 tritangent planes (checked
by BFS on planes with e6.generators()).  Therefore:

  * total pairs (x in C, plane fixed by x) = |C| f_C is divisible by 45;
  * each plane is fixed by exactly |C| f_C / 45 elements of C;
  * Burnside: sum_C |C| f_C = |W| * #orbits = 51840.

In particular:
  C1:  f=45, |C|=1    -> each plane fixed by 1 identity
  C11: f=9,  |C|=80   -> each plane fixed by 16 elements
  C12: f=1,  |C|=720  -> each plane fixed by 16 elements
  C13: f=1,  |C|=4320 -> each plane fixed by 96 Coxeter elements
  C14: f=0,  |C|=5760 -> each plane fixed by 0 elements
(4320/45 = 96; 720/45 = 16; 80*9/45 = 16.)

Writes output/tritangent_plane_incidence.json.
"""
import json
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"),
                        encoding="utf-8"))
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    cen = json.load(open(os.path.join(OUT, "we6_set_census.json"),
                         encoding="utf-8"))
    ct = cen["cycle_types"]

    # transitivity on 45 planes via e6 generators
    gens = e6.generators()
    planes = [frozenset(P) for P in tritangent_planes()]
    plane_index = {P: i for i, P in enumerate(planes)}
    assert len(planes) == 45
    seen = {0}
    qd = deque([0])
    while qd:
        i = qd.popleft()
        P = planes[i]
        for g in gens:
            Q = frozenset(g[x] for x in P)
            j = plane_index[Q]
            if j not in seen:
                seen.add(j)
                qd.append(j)
    transitive = len(seen) == 45

    rows = {}
    total_pairs = 0
    for C in labels:
        f = ct["tri45"][C].count(1)
        if f == 0:
            continue
        size = pc[C]["size"]
        pairs = size * f
        total_pairs += pairs
        rows[C] = {
            "fixed_planes": f,
            "class_size": size,
            "pairs": pairs,
            "per_plane": pairs // 45,
            "divisible": pairs % 45 == 0,
        }
    burnside_ok = (total_pairs == W)
    checks = {
        "W_transitive_on_45_planes": transitive,
        "burnside_sum_51840": burnside_ok,
        "all_pairs_divisible_by_45": all(r["divisible"] for r in rows.values()),
        "C13_4320_pairs_per_plane_96": rows["C13"]["per_plane"] == 96,
        "C12_720_pairs_per_plane_16": rows["C12"]["per_plane"] == 16,
        "C11_80x9_pairs_per_plane_16": rows["C11"]["per_plane"] == 16,
        "C14_absent": "C14" not in rows,
    }
    out = {
        "title": "Tritangent-plane fixed-point incidence and double counting",
        "transitive": transitive,
        "total_pairs": total_pairs,
        "rows_classes_fixing_planes": rows,
        "checks": checks,
    }
    with open(os.path.join(OUT, "tritangent_plane_incidence.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("transitive", transitive, "total pairs", total_pairs)
    for C in ("C1", "C11", "C12", "C13", "C14"):
        print(C, rows.get(C))
    print("classes fixing planes:", len(rows), list(rows))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
