"""The tritangent-plane graph is distance-transitive of rank 3 (K3133).

We enumerate W(E6) explicitly from e6.generators() (51840 elements as
permutations of the 27 lines), take the stabilizer of the Coxeter-fixed plane
41 (order |W|/45 = 1152), and compute its orbits on all 45 planes:

  1 orbit  : {plane41}
  12 orbits: the 12 neighbours (planes sharing a line with plane41)
  32 orbits: the 32 distance-2 nonneighbours

The stabilizer is transitive on each distance layer, so the SRG(45,12,3,3)
graph is DISTANCE-TRANSITIVE with rank 3 and intersection array
{12,8;1,3} (b0=12,c1=1,a1=3,b1=8,c2=3,a2=9).

Writes output/tritangent_distance_transitive.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    idx = {p: i for i, p in enumerate(P)}
    n = len(P)
    adj = [set(j for j in range(n) if j != i and P[i] & P[j])
           for i in range(n)]
    i0 = 41
    N = adj[i0]
    M = set(range(n)) - N - {i0}
    G = e6.enumerate_group(e6.generators())
    stab = []
    for g in G:
        img = frozenset(g[x] for x in P[i0])
        if img == P[i0]:
            stab.append(g)

    def orbits(vertices):
        seen = set()
        out = []
        for v in sorted(vertices):
            if v in seen:
                continue
            orb = set()
            for g in stab:
                img = frozenset(g[x] for x in P[v])
                orb.add(idx[img])
            out.append(sorted(orb))
            seen |= orb
        return out

    all_orb = orbits(range(n))
    N_orb = orbits(N)
    M_orb = orbits(M)
    # intersection array from adjacency
    b0 = len(N)
    c1 = 1
    a1 = sorted(len(adj[i0] & adj[j]) for j in N)[0]
    b1 = b0 - a1 - c1
    c2 = sorted(len(adj[i0] & adj[j]) for j in M)[0]
    a2 = b0 - c2
    checks = {
        "group_order_51840_stab_1152": len(G) == 51840 and len(stab) == 1152,
        "orbits_on_45_sizes_1_12_32": sorted(len(o) for o in all_orb)
            == [1, 12, 32],
        "stabilizer_transitive_on_12_neighbours": len(N_orb) == 1
            and len(N_orb[0]) == 12,
        "stabilizer_transitive_on_32_distance2": len(M_orb) == 1
            and len(M_orb[0]) == 32,
        "rank_3_distance_transitive": (len(N_orb) == 1 and len(M_orb) == 1
                                      and len(all_orb) == 3),
        "intersection_array_12_8_1_3": (
            b0 == 12 and c1 == 1 and a1 == 3 and b1 == 8
            and c2 == 3 and a2 == 9),
    }
    out = {
        "title": "Tritangent-plane graph is distance-transitive (rank 3)",
        "group_order": len(G),
        "stabilizer_order": len(stab),
        "plane": i0,
        "orbit_sizes_on_45": sorted(len(o) for o in all_orb),
        "orbit_sizes_on_neighbours_12": [len(o) for o in N_orb],
        "orbit_sizes_on_distance2_32": [len(o) for o in M_orb],
        "intersection_array": {"b0": b0, "b1": b1, "c1": c1, "c2": c2,
                               "a1": a1, "a2": a2},
        "rank": len(all_orb),
        "checks": checks,
    }
    with open(os.path.join(OUT, "tritangent_distance_transitive.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("G", len(G), "stab", len(stab))
    print("orbits all", [len(o) for o in all_orb],
          "N", [len(o) for o in N_orb], "M", [len(o) for o in M_orb])
    print("intersection array", [b0, b1, c1, c2, a1, a2])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
