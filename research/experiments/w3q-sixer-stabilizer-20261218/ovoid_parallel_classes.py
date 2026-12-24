"""The 200 GQ(4,2) ovoids split into 40 parallel classes of 5 disjoint ovoids (K3162).

For a 40-orbit ovoid O, the S_40-orbit of size 4 among the ovoids disjoint from
O (K3161) consists of four pairwise disjoint ovoids that (with O) partition all
45 tritangent planes: an ovoidal parallel class {O, O1, O2, O3, O4}.

Applying W(E6) to this class gives 40 distinct parallel classes.  Each class
contains exactly one 40-orbit ovoid and four 160-orbit ovoids; every one of the
200 ovoids occurs in exactly one class (40*5=200, 40*1=40, 40*4=160).

Writes output/ovoid_parallel_classes.json.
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
    n = 45
    adjp = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and P[i] & P[j]:
                adjp[i] |= 1 << j
    ALL = (1 << n) - 1
    ovoids = []

    def rec(R, S, need):
        if need == 0:
            ovoids.append(frozenset(R))
            return
        if S.bit_count() < need:
            return
        v = (S & -S).bit_length() - 1
        rec(R + [v], S & ~adjp[v] & ~(1 << v), need - 1)
        rec(R, S & ~(1 << v), need)

    rec([], ALL, 9)
    idx = {p: i for i, p in enumerate(P)}
    G = list(e6.enumerate_group(e6.generators()))
    acts = [[idx[frozenset(g[x] for x in P[i])] for i in range(n)] for g in G]
    # W-orbit labels (40/160) for ovoids
    seen = set()
    orb40 = None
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
        if len(orb) == 40:
            orb40 = orb
    V = sorted(orb40, key=lambda s: sorted(s))
    O = V[0]
    stab = [acts[gi] for gi in range(len(G))
            if frozenset(acts[gi][i] for i in O) == O]
    # find 4-orbit of ovoids disjoint from O
    o4 = None
    for o in ovoids:
        if len(O & o) != 0:
            continue
        orb = {frozenset(a[i] for i in o) for a in stab}
        if len(orb) == 4:
            o4 = sorted(orb, key=lambda s: sorted(s))
            break
    assert o4 is not None
    base = [O] + o4
    union = set().union(*base)
    base_ok = (len(union) == 45
               and all(len(base[i] & base[j]) == 0
                       for i in range(5) for j in range(i + 1, 5)))
    # W-orbit of the base partition
    partitions = set()
    for a in acts:
        p = frozenset(frozenset(a[i] for i in o) for o in base)
        partitions.add(p)
    partitions = sorted(partitions, key=lambda p: sorted(sorted(x) for x in p))
    # verify each partition and membership counts
    good = True
    for p in partitions:
        ps = sorted(p, key=lambda x: sorted(x))
        if len(ps) != 5:
            good = False
        if len(set().union(*p)) != 45:
            good = False
        if any(ps[i] & ps[j] for i in range(5) for j in range(i + 1, 5)):
            good = False
        if sorted(orb_of[o] for o in ps) != [40] + [160] * 4:
            good = False
    counts = {o: 0 for o in ovoids}
    for p in partitions:
        for o in p:
            counts[o] += 1
    all_once = all(v == 1 for v in counts.values())
    checks = {
        "base_partition_O_plus_4_disjoint_ovoids_45": base_ok,
        "40_distinct_parallel_classes": len(partitions) == 40,
        "each_class_5_disjoint_ovoids_union45": good,
        "each_class_1_from40_and_4_from160": good,
        "each_of_200_ovoids_in_exactly_one_class": all_once,
        "total_incidences_200": sum(counts.values()) == 200,
    }
    out = {
        "title": "The 200 GQ(4,2) ovoids form 40 parallel classes of 5 disjoint ovoids",
        "num_classes": len(partitions),
        "base_class": [sorted(o) for o in base],
        "class_orbit_type": "1 x 40-orbit + 4 x 160-orbit",
        "occurs_once_each": all_once,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_parallel_classes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("base ok", base_ok, "classes", len(partitions), "good", good,
          "all_once", all_once)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
