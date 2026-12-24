"""H's 24-line orbit is the 24 short roots of F4; K is the long-root W(D4) (K3141).

K3140 identified H = plane41 stabilizer with W(F4) and K = plane-line kernel
with W(D4) by group invariants.  Here we compare permutation actions:

  * H on its 24-line orbit (the lines outside plane41) has exactly the same
    cycle-type distribution over all 1152 elements as W(F4) acting on the 24
    short roots (and, in this F4, also as W(F4) on the 24 long roots);
  * K (order 192) restricted to the 24 lines has the same cycle-type
    distribution and orbit split 8+8+8 as the normal long-root subgroup W(D4)
    of W(F4) acting on the 24 short roots.

So H's 24-point permutation representation is the F4 short-root action, and
the kernel K is the normal W(D4) (long-root reflections), matching K's
8+8+8 line orbits (K3138).

Writes output/wf4_short_root_identification.json.
"""
import itertools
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


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def cyc_type(g):
    n = len(g)
    seen = [False] * n
    c = []
    for i in range(n):
        if seen[i]:
            continue
        j = i
        l = 0
        while not seen[j]:
            seen[j] = True
            l += 1
            j = g[j]
        c.append(l)
    return tuple(sorted(c, reverse=True))


def reflection_group(roots):
    roots = [tuple(r) for r in roots]
    ridx = {r: i for i, r in enumerate(roots)}
    gens = []
    for a in roots:
        aa = sum(x * x for x in a)
        out = []
        for v in roots:
            c = 2 * sum(v[i] * a[i] for i in range(len(a))) // aa
            out.append(tuple(v[i] - c * a[i] for i in range(len(v))))
        gens.append(tuple(ridx[x] for x in out))
    I = tuple(range(len(roots)))
    seen = {I}
    stack = [I]
    while stack:
        p = stack.pop()
        for g in gens:
            q = comp(g, p)
            if q not in seen:
                seen.add(q)
                stack.append(q)
    return list(seen)


def f4_roots():
    roots = []
    for i in range(4):
        for s in (1, -1):
            r = [0] * 4
            r[i] = 2 * s
            roots.append(tuple(r))
    for sg in itertools.product((1, -1), repeat=4):
        roots.append(tuple(sg))
    for i, j in itertools.combinations(range(4), 2):
        for si, sj in itertools.product((1, -1), repeat=2):
            r = [0] * 4
            r[i] = si
            r[j] = sj
            roots.append(tuple(r))
    return sorted(set(roots))


def orbits_of_subset(perms, n):
    seen = set()
    out = []
    for x in range(n):
        if x in seen:
            continue
        orb = {p[x] for p in perms}
        out.append(sorted(orb))
        seen |= orb
    return out


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    G = e6.enumerate_group(e6.generators())
    i0 = 41
    H = [g for g in G if frozenset(g[x] for x in P[i0]) == P[i0]]
    lines = sorted(P[i0])
    pos = {l: i for i, l in enumerate(lines)}

    def perm3(g):
        return tuple(pos[g[l]] for l in lines)

    K = [g for g in H if perm3(g) == (0, 1, 2)]
    plane = set(P[i0])
    others = [x for x in range(27) if x not in plane]

    def restrict(g, subset):
        idx = {x: i for i, x in enumerate(subset)}
        return tuple(idx[g[x]] for x in subset)

    H24 = [restrict(g, others) for g in H]
    K24 = [restrict(g, others) for g in K]
    H24_ct = Counter(cyc_type(g) for g in H24)
    K24_ct = Counter(cyc_type(g) for g in K24)

    F4 = f4_roots()
    WF4 = reflection_group(F4)
    ridx = {r: i for i, r in enumerate(F4)}
    short = [r for r in F4 if sum(x * x for x in r) == 4]
    longr = [r for r in F4 if sum(x * x for x in r) == 2]
    sidx = {r: i for i, r in enumerate(short)}

    def restrict_root(g, subset, idx):
        return tuple(idx[F4[g[ridx[r]]]] for r in subset)

    shorts = [restrict_root(g, short, sidx) for g in WF4]
    WF4_short_ct = Counter(cyc_type(g) for g in shorts)
    # normal long-root subgroup W(D4): reflections in long roots
    long_gens = []
    for a in longr:
        aa = sum(x * x for x in a)
        out = []
        for v in F4:
            c = 2 * sum(v[i] * a[i] for i in range(4)) // aa
            out.append(tuple(v[i] - c * a[i] for i in range(4)))
        long_gens.append(tuple(ridx[x] for x in out))
    I = tuple(range(len(F4)))
    D4set = {I}
    stack = [I]
    while stack:
        p = stack.pop()
        for g in long_gens:
            q = comp(g, p)
            if q not in D4set:
                D4set.add(q)
                stack.append(q)
    WD4 = list(D4set)
    WD4_short = [restrict_root(g, short, sidx) for g in WD4]
    WD4_short_ct = Counter(cyc_type(g) for g in WD4_short)
    WD4_orbits = orbits_of_subset(WD4_short, 24)

    checks = {
        "H24_cycle_types_eq_WF4_short_roots": H24_ct == WF4_short_ct,
        "K24_cycle_types_eq_WD4_short_roots": K24_ct == WD4_short_ct,
        "H24_and_WF4_short_transitive_24": (
            len(orbits_of_subset(H24, 24)) == 1
            and len(orbits_of_subset(shorts, 24)) == 1),
        "K24_and_WD4_short_orbits_8_8_8": (
            sorted(len(o) for o in orbits_of_subset(K24, 24)) == [8, 8, 8]
            and sorted(len(o) for o in WD4_orbits) == [8, 8, 8]),
        "WD4_subgroup_order_192": len(WD4) == 192 and len(WF4) == 1152,
        "K24_orbits_8_8_8": sorted(len(o) for o in
                                    orbits_of_subset(K24, 24)) == [8, 8, 8],
    }
    out = {
        "title": "H 24-line orbit = 24 short roots of F4; K = long-root W(D4)",
        "H24_cycle_type_distribution": {str(k): v for k, v in
                                        sorted(H24_ct.items())},
        "WF4_short_cycle_type_distribution": {str(k): v for k, v in
                                              sorted(WF4_short_ct.items())},
        "K24_cycle_type_distribution": {str(k): v for k, v in
                                        sorted(K24_ct.items())},
        "WD4_short_cycle_type_distribution": {str(k): v for k, v in
                                              sorted(WD4_short_ct.items())},
        "num_H24_cycle_types": len(H24_ct),
        "checks": checks,
    }
    with open(os.path.join(OUT, "wf4_short_root_identification.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("H24 types", len(H24_ct), "WF4 short", len(WF4_short_ct),
          "equal", H24_ct == WF4_short_ct)
    print("K24 types", len(K24_ct), "WD4 short", len(WD4_short_ct),
          "equal", K24_ct == WD4_short_ct)
    print("WD4 order", len(WD4), "orbits", sorted(len(o) for o in WD4_orbits))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
