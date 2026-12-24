"""Stabilizer structure of the two W(E6)-orbits on GQ(4,2) ovoids (K3149).

There are 200 ovoids in two W(E6)-orbits: size 40 and 160 (K3148).
For a representative of each orbit we compute the stabilizer S and:

  * |S| = 51840/40 = 1296  (40-orbit),  51840/160 = 324 (160-orbit);
  * element-order distribution of S;
  * S-orbits on the 45 tritangent planes: 40-orbit rep -> 9+36;
    160-orbit rep -> 9+9+27;
  * S is transitive on the 9 ovoid points and on the 27 lines in both orbits.

Writes output/ovoid_stabilizers.json.
"""
import json
import math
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


def order_perm(g):
    n = len(g)
    seen = [False] * n
    o = 1
    for i in range(n):
        if seen[i]:
            continue
        j = i
        l = 0
        while not seen[j]:
            seen[j] = True
            l += 1
            j = g[j]
        o = o * l // math.gcd(o, l)
    return o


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
    reps = []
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
        reps.append((len(orb), o))

    out_reps = {}
    for osize, o in sorted(reps):
        stg = [(G[gi], acts[gi]) for gi in range(len(G))
               if frozenset(acts[gi][i] for i in o) == o]
        gstab = [x[0] for x in stg]
        astab = [x[1] for x in stg]
        ords = Counter(order_perm(g) for g in gstab)

        def orb_sizes(domain, action_list):
            seen2 = set()
            sizes = []
            for p in range(domain):
                if p in seen2:
                    continue
                orb = {a[p] for a in action_list}
                sizes.append(len(orb))
                seen2 |= orb
            return sorted(sizes)

        plane_orb = []
        seen3 = set()
        for p in range(n):
            if p in seen3:
                continue
            orb = {a[p] for a in astab}
            plane_orb.append(sorted(orb))
            seen3 |= orb
        line_orb = orb_sizes(27, gstab)
        ovoid_orb = orb_sizes(n, astab)
        # size of S-orbits on points of this ovoid
        oo = sorted(o)
        pseen = set()
        point_orbs = []
        for p in oo:
            if p in pseen:
                continue
            orb = {a[p] for a in astab}
            point_orbs.append(sorted(orb))
            pseen |= orb
        out_reps[str(osize)] = {
            "representative": sorted(o),
            "stabilizer_order": len(gstab),
            "order_distribution": dict(sorted(ords.items())),
            "orbits_on_45_planes_sizes": sorted(len(x) for x in plane_orb),
            "orbits_on_45_planes": plane_orb,
            "orbits_on_27_lines_sizes": line_orb,
            "orbits_on_9_ovoid_points_sizes": sorted(len(x)
                                                    for x in point_orbs),
            "orbits_on_9_ovoid_points": point_orbs,
        }
    exp_ord = {
        "40": {"1": 1, "2": 117, "3": 98, "4": 54, "6": 450, "8": 324,
               "9": 144, "12": 108},
        "160": {"1": 1, "2": 63, "3": 44, "6": 180, "9": 36},
    }
    checks = {
        "stabilizer_orders_1296_324": (
            out_reps["40"]["stabilizer_order"] == 1296
            and out_reps["160"]["stabilizer_order"] == 324),
        "order_distributions_match": (
            {k: v for k, v in out_reps["40"]["order_distribution"].items()}
            == {int(k): v for k, v in exp_ord["40"].items()}
            and {k: v for k, v in
                 out_reps["160"]["order_distribution"].items()}
            == {int(k): v for k, v in exp_ord["160"].items()}),
        "45_plane_orbits_40rep_9_36": (
            out_reps["40"]["orbits_on_45_planes_sizes"] == [9, 36]),
        "45_plane_orbits_160rep_9_9_27": (
            out_reps["160"]["orbits_on_45_planes_sizes"] == [9, 9, 27]),
        "both_transitive_on_9_ovoid_points": (
            out_reps["40"]["orbits_on_9_ovoid_points_sizes"] == [9]
            and out_reps["160"]["orbits_on_9_ovoid_points_sizes"] == [9]),
        "both_transitive_on_27_lines": (
            out_reps["40"]["orbits_on_27_lines_sizes"] == [27]
            and out_reps["160"]["orbits_on_27_lines_sizes"] == [27]),
    }
    # normalize keys to int keys for checks (json uses str keys)
    out = {
        "title": "Stabilizer structure of the two W(E6)-orbits on GQ(4,2) ovoids",
        "reps": out_reps,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_stabilizers.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for k in sorted(out_reps):
        r = out_reps[k]
        print(k, "stab", r["stabilizer_order"], "orders", r["order_distribution"],
              "plane orbits", r["orbits_on_45_planes_sizes"],
              "clouds", r["orbits_on_9_ovoid_points_sizes"],
              "lines", r["orbits_on_27_lines_sizes"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
