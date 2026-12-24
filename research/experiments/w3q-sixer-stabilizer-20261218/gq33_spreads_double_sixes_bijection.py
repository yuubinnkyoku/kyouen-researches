"""Explicit W(E6)-equivariant bijection: 36 GQ(3,3) spreads <-> 36 double sixes (K3170).

K3169 showed the two 36-element W(E6)-sets are isomorphic via equal permutation
characters.  Here we construct an explicit W-equivariant bijection.

Let S0 be a base spread, D0 = ds_pairs[0] a base double six, H_S=Stab(S0),
H_D=Stab(D0) (both order 1440).  An element g0 with g0 H_D g0^{-1} = H_S gives
the equivariant bijection

    phi(x S0) = x g0 D0      (x in W(E6)).

We scan W(E6) for such g0, build phi on all 36 spreads, and verify bijectivity
and equivariance under the 6 generators of e6.generators().

Writes output/gq33_spreads_double_sixes_bijection.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402
from sixer_fixed_counts import sixers  # noqa: E402

OUT = os.path.join(HERE, "output")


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


def main():
    # ---- reconstruct planes, group, orbit40, classes, spreads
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
    o4 = None
    for o in ovoids:
        if O & o:
            continue
        orb = {frozenset(a[i] for i in o) for a in stab}
        if len(orb) == 4:
            o4 = sorted(orb, key=lambda s: sorted(s))
            break
    base = [O] + o4
    parts = set()
    for a in acts:
        parts.add(frozenset(frozenset(a[i] for i in o) for o in base))
    parts = sorted(parts, key=lambda p: sorted(sorted(x) for x in p))
    m = 40
    o40 = [next(iter([o for o in p if orb_of[o] == 40])) for p in parts]
    o40_index = {o: i for i, o in enumerate(o40)}
    ld = json.load(open(os.path.join(OUT, "ovoid_parallel_class_lines.json"),
                        encoding="utf-8"))
    k4 = [tuple(sorted(c)) for c in ld["K4s"]]
    lm = [sum(1 << i for i in c) for c in k4]
    ALLM = (1 << m) - 1
    spreads = []

    def dfs(cov, ch, av):
        if cov == ALLM:
            if len(ch) == 10:
                spreads.append(frozenset(k4[i] for i in ch))
            return
        if len(ch) >= 10:
            return
        bp = None
        bl = None
        for p in range(m):
            if cov >> p & 1:
                continue
            cand = [i for i in av if lm[i] >> p & 1]
            if bp is None or len(cand) < len(bl):
                bp, bl = p, cand
                if not cand:
                    return
        for li in bl:
            na = [i for i in av if i != li and not (lm[i] & lm[li])]
            dfs(cov | lm[li], ch + [li], na)

    dfs(0, [], list(range(40)))
    # canonical current S0
    spreads = sorted(spreads, key=lambda sp: sorted(sorted(x) for x in sp))
    S0 = spreads[0]
    sp_index = {sp: i for i, sp in enumerate(spreads)}
    act_cls = [[o40_index[frozenset(a[i] for i in o)] for o in o40]
               for a in acts]

    def act_spread(ac, sp):
        return frozenset(tuple(sorted(ac[i] for i in line)) for line in sp)

    # ---- double sixes
    six = [frozenset(s) for s in sixers()]
    six_idx = {s: i for i, s in enumerate(six)}
    meet = e6.meet_matrix()
    partners = {}
    for i, S in enumerate(six):
        for j, T in enumerate(six):
            if i != j and all(sum(1 for t in T if meet[e][t] == 1) == 5
                              for e in S):
                partners[i] = j
                break
    ds_pairs = sorted(set(tuple(sorted((i, partners[i])))
                          for i in partners))
    ds_index = {p: i for i, p in enumerate(ds_pairs)}
    a0, b0 = ds_pairs[0]

    def sixer_img(g, si):
        return six_idx[frozenset(g[l] for l in six[si])]

    def ds_img(g, di):
        a, b = ds_pairs[di]
        ia = sixer_img(g, a)
        ib = sixer_img(g, b)
        return ds_index[tuple(sorted((ia, ib)))]

    # ---- scan G for H_S, H_D and spread reps
    H_S = set()
    H_D = []
    spread_rep = {}
    for gi, g in enumerate(G):
        ac = act_cls[gi]
        img = act_spread(ac, S0)
        if img == S0:
            H_S.add(g)
        if img in sp_index and img not in spread_rep:
            spread_rep[img] = gi
        ia = sixer_img(g, a0)
        ib = sixer_img(g, b0)
        if tuple(sorted((ia, ib))) == ds_pairs[0]:
            H_D.append(g)
    # spread reps for all
    missing = [sp for sp in spreads if sp not in spread_rep]
    # g0 with g0 H_D g0^{-1} = H_S (check on generators of H_D)
    gens = []
    SS = {tuple(range(27))}
    for h in H_D:
        if h not in SS:
            gens.append(h)
            SS = close(gens)
            if len(SS) == len(H_D):
                break
    g0 = None
    for g in G:
        gi = inv(g)
        ok = True
        for h in gens:
            if comp(comp(g, h), gi) not in H_S:
                ok = False
                break
        if ok:
            g0 = g
            break
    phi = {}
    if g0 is not None:
        phi0 = ds_img(g0, 0)
        for sp in spreads:
            w = G[spread_rep[sp]]
            phi[sp] = ds_img(w, phi0)
    # equivariance under 6 generators (line perms from e6.generators())
    gens_e6 = e6.generators()
    equiv_ok = (g0 is not None)
    if equiv_ok:
        for g in gens_e6:
            ac = [idx[frozenset(g[x] for x in P[i])] for i in range(n)]
            ac40 = [o40_index[frozenset(ac[i] for i in o)] for o in o40]
            for sp in spreads:
                sp2 = act_spread(ac40, sp)
                if sp2 not in phi:
                    equiv_ok = False
                    break
                if ds_img(g, phi[sp]) != phi[sp2]:
                    equiv_ok = False
                    break
            if not equiv_ok:
                break
    checks = {
        "H_S_order1440": len(H_S) == 1440,
        "H_D_order1440": len(H_D) == 1440,
        "g0_exists_with_g0_HD_g0inv_eq_HS": g0 is not None,
        "all_36_spreads_have_rep": len(spread_rep) == 36 and not missing,
        "phi_is_bijection_36": (
            g0 is not None and len(phi) == 36
            and sorted(phi.values()) == list(range(36))),
        "phi_equivariant_under_6_generators": equiv_ok,
    }
    out = {
        "title": "Explicit W(E6)-equivariant bijection between 36 GQ(3,3) spreads and 36 double sixes",
        "g0_permutation": None if g0 is None else list(g0),
        "phi_spread_to_ds": {str(sp_index[sp]): phi[sp] for sp in phi},
        "checks": checks,
    }
    with open(os.path.join(OUT, "gq33_spreads_double_sixes_bijection.json"),
              "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("HS", len(H_S), "HD", len(H_D), "gens", len(gens), "g0", g0 is not None,
          "reps", len(spread_rep), "missing", len(missing), "phi", len(phi),
          "bijection", sorted(phi.values()) == list(range(36)) if phi else None,
          "equiv", equiv_ok)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
