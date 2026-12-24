"""Group invariants of the two GQ(4,2) ovoid stabilizers (K3150).

The stabilizers S_40 (order 1296) and S_160 (order 324) of representatives of
the two W(E6)-orbits of ovoids (K3148/K3149) are studied as permutation groups
on the 27 lines:

  * both have trivial center;
  * derived subgroup orders: 648 for S_40 (abelianization C2),
    81 for S_160 (abelianization order 4; exponent 2, so C2xC2);
  * numbers of conjugacy classes: 18 (S_40), 17 (S_160);
  * exponents: 12 and 9; class-size multisets are recorded.

Writes output/ovoid_stabilizer_invariants.json.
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
# NOTE: placeholder directory above is wrong on purpose? no: use HERE


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def close(gens, n=27):
    I = tuple(range(n))
    S = {I}
    st = [I]
    while st:
        p = st.pop()
        for g in gens:
            q = comp(g, p)
            if q not in S:
                S.add(q)
                st.append(q)
    return S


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


def invariants(stg):
    # greedy generating set
    gs = []
    S = {tuple(range(27))}
    for h in stg:
        if h not in S:
            gs.append(h)
            S = close(gs)
            if len(S) == len(stg):
                break
    center = [h for h in stg if all(comp(h, g) == comp(g, h) for g in gs)]
    comm = []
    for i in range(len(gs)):
        for j in range(i + 1, len(gs)):
            c = comp(comp(gs[i], gs[j]),
                     comp(inv(gs[i]), inv(gs[j])))
            comm.append(c)
    D = close(comm)
    ab_exp = 2 if all(comp(g, g) in D for g in stg) else 4
    seen = set()
    sizes = []
    for h in stg:
        if h in seen:
            continue
        cls = {comp(comp(g, h), inv(g)) for g in stg}
        seen |= cls
        sizes.append(len(cls))
    return {
        "order": len(stg),
        "num_generators": len(gs),
        "center_order": len(center),
        "derived_order": len(D),
        "abelianization_order": len(stg) // len(D),
        "abelianization_exponent": ab_exp,
        "num_conjugacy_classes": len(sizes),
        "class_sizes": sorted(sizes),
        "exponent": max(order_perm(g) for g in stg),
    }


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
    out = {}
    for osize, o in sorted(reps):
        stg = [G[gi] for gi in range(len(G))
               if frozenset(acts[gi][i] for i in o) == o]
        out[str(osize)] = invariants(stg)
    checks = {
        "orders_1296_324": (out["40"]["order"] == 1296
                            and out["160"]["order"] == 324),
        "centers_trivial": (out["40"]["center_order"] == 1
                            and out["160"]["center_order"] == 1),
        "derived_648_81": (out["40"]["derived_order"] == 648
                           and out["160"]["derived_order"] == 81),
        "abelianizations_C2_C2xC2": (
            out["40"]["abelianization_order"] == 2
            and out["160"]["abelianization_order"] == 4
            and out["160"]["abelianization_exponent"] == 2),
        "classes_18_17": (out["40"]["num_conjugacy_classes"] == 18
                          and out["160"]["num_conjugacy_classes"] == 17),
        "exponents_12_9": (out["40"]["exponent"] == 12
                           and out["160"]["exponent"] == 9),
    }
    out_obj = {
        "title": "Group invariants of the two GQ(4,2) ovoid stabilizers",
        "stabilizers": out,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_stabilizer_invariants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out_obj, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for k in sorted(out):
        print(k, out[k])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out_obj


if __name__ == "__main__":
    main()
