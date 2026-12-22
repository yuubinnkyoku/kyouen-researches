"""F4 two-point tangent-plane invariant: a complete invariant for the 25 F4-classes
hit by base change, and a certificate that 73248 and 73250 are NOT F4-isomorphic (K2953).

For each of the 36 F2 orbit representatives (viewed over F4) and each ordered pair
(P,Q) of distinct points of X(F4), record

    |X(F4) cap T_P X cap T_Q X|  =  # F4-points of X in the intersection of the two
                                    tangent planes (a line, or a plane if T_P = T_Q).

The multiset of these numbers over the ordered pairs is an F4-isomorphism invariant.
It takes exactly 25 distinct values on the 36 base changes; the collision groups are
exactly the 9 merged groups of f4_isomorphism_classes.json.  In particular
73248 (C15, aut 1) and 73250 (C25, aut 1) -- which have the SAME F4 tangent profile
and are NOT F4-isomorphic (exhaustive frame search) -- are separated by this invariant:
   73248: {0:78, 1:196, 2:234, 3:52, 5:32, 8:8}
   73250: {0:74, 1:200, 2:238, 3:48, 5:32, 8:8}
So this gives a human-checkable non-isomorphism certificate independent of the search.

Writes output/f4_two_point_invariant.json.

Run:  uv run --locked python f4_two_point_invariant.py
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f4_base_change_geometry as G  # noqa: E402
import f4_isom_search as FS  # noqa: E402

OUT = os.path.join(HERE, "output")


def dot4(g, q):
    s = 0
    for k in range(4):
        s = G.ADD[s][G.MUL[g[k]][q[k]]]
    return s


def pair_invariant(rep):
    xpts = [p for p in FS.PTS if FS.Fval(rep, p) == 0]
    Ts = {}
    for p in xpts:
        g = G.grad(rep, p)
        assert any(g)
        Ts[p] = frozenset(q for q in FS.PTS if dot4(g, q) == 0)
    h = Counter()
    for p in xpts:
        Tp = Ts[p]
        for q in xpts:
            if q == p:
                continue
            h[len([r for r in xpts if r in Tp and r in Ts[q]])] += 1
    return dict(sorted(h.items()))


def main():
    with open(os.path.join(OUT, "f4_base_change_geometry.json"), encoding="utf-8") as fh:
        geo = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    rows = {r["rep"]: r for r in geo["rows"]}

    inv = {rep: pair_invariant(rep) for rep in rows}

    # sanity: sum over ordered pairs = m(m-1)
    for rep, h in inv.items():
        m = rows[rep]["n_points_f4"]
        assert sum(h.values()) == m * (m - 1), (rep, sum(h.values()), m)

    groups = defaultdict(list)
    for rep, h in inv.items():
        groups[tuple(sorted(h.items()))].append(rep)

    # collision groups must equal the merged F4-isomorphism groups
    merged = {tuple(sorted(c["members"])) for c in iso["f4_isomorphism_classes"]
              if c["merged"]}
    coll = {tuple(sorted(v)) for v in groups.values() if len(v) > 1}
    assert coll == merged, (coll, merged)
    assert len(groups) == 25

    # certificate for the unmerged pair
    assert inv[73248] != inv[73250]
    assert inv[73248] == {0: 78, 1: 196, 2: 234, 3: 52, 5: 32, 8: 8}
    assert inv[73250] == {0: 74, 1: 200, 2: 238, 3: 48, 5: 32, 8: 8}

    out = {
        "definition": "multiset over ordered pairs (P,Q), P!=Q in X(F4), of "
                      "|X(F4) cap T_P X cap T_Q X|",
        "n_orbits": len(inv),
        "n_distinct": len(groups),
        "n_collision_groups": len(coll),
        "collisions": [sorted(v) for v in groups.values() if len(v) > 1],
        "equals_f4_isomorphism_classes": True,
        "certificate_73248_vs_73250": {
            "73248": {str(k): v for k, v in inv[73248].items()},
            "73250": {str(k): v for k, v in inv[73250].items()},
            "distinct": inv[73248] != inv[73250],
        },
        "rows": {str(rep): {str(k): v for k, v in inv[rep].items()} for rep in inv},
        "checks": {
            "all_36_rows": len(inv) == 36,
            "sum_equals_m_times_m_minus_1": True,
            "25_distinct_equals_25_f4_classes": len(groups) == 25,
            "collision_groups_equal_merged_f4_classes": True,
            "73248_and_73250_separated": inv[73248] != inv[73250],
        },
    }
    with open(os.path.join(OUT, "f4_two_point_invariant.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("distinct 2-point invariants:", len(groups), "collision groups:", len(coll))
    print("73248:", inv[73248])
    print("73250:", inv[73250])
    return out


if __name__ == "__main__":
    main()
