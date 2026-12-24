"""Intersection numbers of the 200 GQ(4,2) ovoids (K3152).

The 200 ovoids split into W(E6)-orbits of sizes 40 and 160 (K3148).  We compute
the intersection-size distribution of a representative of each orbit with all
ovoids, split by the W-orbit of the other ovoid:

  O in 40-orbit:
    same 40-orbit (39):    size 1 x27, size 3 x12;
    other 160-orbit:       size 0 x40, size 2 x108, size 6 x12.
  O in 160-orbit:
    same 160-orbit (159):  size 0 x21, size 1 x81, size 3 x30, size 4 x27;
    other 40-orbit:        size 0 x10, size 2 x27, size 6 x3.

Global pair intersections over all C(200,2)=19900 pairs:
  0:3280, 1:7020, 2:4320, 3:2640, 4:2160, 6:480 (no 5,7,8).

Writes output/ovoid_intersections.json.
"""
import json
import os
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


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    n = 45
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and P[i] & P[j]:
                adj[i] |= 1 << j
    ALL = (1 << n) - 1
    ovoids = []

    def rec(R, S, need):
        if need == 0:
            ovoids.append(frozenset(R))
            return
        if S.bit_count() < need:
            return
        v = (S & -S).bit_length() - 1
        rec(R + [v], S & ~adj[v] & ~(1 << v), need - 1)
        rec(R, S & ~(1 << v), need)

    rec([], ALL, 9)
    idx = {p: i for i, p in enumerate(P)}
    G = list(e6.enumerate_group(e6.generators()))
    acts = [[idx[frozenset(g[x] for x in P[i])] for i in range(n)] for g in G]
    seen = set()
    reps = {}
    orb_of = {}
    for o in ovoids:
        if o in seen:
            continue
        stack = [o]
        seen.add(o)
        orb = []
        while stack:
            x = stack.pop()
            orb.append(x)
            for a in acts:
                y = frozenset(a[i] for i in x)
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        for x in orb:
            orb_of[x] = len(orb)
        if len(orb) not in reps:
            reps[len(orb)] = o

    splits = {}
    totals = {}
    for osize in (40, 160):
        rep = reps[osize]
        c = Counter()
        for o in ovoids:
            if o == rep:
                continue
            c[(orb_of[o], len(rep & o))] += 1
        splits[str(osize)] = {str(k): v for k, v in sorted(c.items())}
        totals[str(osize)] = {
            "same": {str(s): v for (l, s), v in c.items() if l == osize},
            "other": {str(s): v for (l, s), v in c.items()
                      if l != osize},
        }
    global_c = Counter(len(a & b) for i, a in enumerate(ovoids)
                       for b in ovoids[i + 1:])
    exp_same = {"40": {"1": 27, "3": 12},
                "160": {"0": 21, "1": 81, "3": 30, "4": 27}}
    exp_other = {"40": {"0": 40, "2": 108, "6": 12},
                 "160": {"0": 10, "2": 27, "6": 3}}
    checks = {
        "split_40_same_1x27_3x12": totals["40"]["same"] == exp_same["40"],
        "split_40_other_0x40_2x108_6x12": (
            totals["40"]["other"] == exp_other["40"]),
        "split_160_same_0x21_1x81_3x30_4x27": (
            totals["160"]["same"] == exp_same["160"]),
        "split_160_other_0x10_2x27_6x3": (
            totals["160"]["other"] == exp_other["160"]),
        "each_row_sums_199": (
            sum(totals["40"]["same"].values())
            + sum(totals["40"]["other"].values()) == 199
            and sum(totals["160"]["same"].values())
            + sum(totals["160"]["other"].values()) == 199),
        "global_pair_distribution": dict(sorted(global_c.items())) == {
            0: 3280, 1: 7020, 2: 4320, 3: 2640, 4: 2160, 6: 480},
        "global_pairs_19900": sum(global_c.values()) == 19900,
        "no_intersection_5_7_8": set(global_c) == {0, 1, 2, 3, 4, 6},
    }
    out = {
        "title": "Intersection numbers of the 200 GQ(4,2) ovoids",
        "splits_by_orbit": splits,
        "same_other": totals,
        "global_pair_intersections": {str(k): v for k, v in
                                      sorted(global_c.items())},
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_intersections.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("40", totals["40"])
    print("160", totals["160"])
    print("global", dict(sorted(global_c.items())))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
