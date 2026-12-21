#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""V-family (window-extension family) consolidated check V1..V6.

Family V(i,j;b,c), A-relative coords (A=0, H=m, B=4m):
  state X = [0, 4m] \\ {a, m-b, 4m-c} u {-i, 4m+j},  a = b + c + j - i
  inc    = (8j + 2b + 8c) m + (i^2 + j^2 - a^2 - b^2 - c^2)
Subsumes (exact state identity): L(p)=V(p,p;1,0), M(p)=V(p,1;1,p-2),
K(p,c)=V(p,p+c;-c,0), L'(p)=V(p,1;1,p-1), R(p)=V(p,p;-2,2),
H(1;x1)=V(1,1;x1,0) (value identity).

V1: inc formula + sum preservation, box i,j in [1,4], b in [-2,8], c in [0,8],
    m in {13,25,33,50,58,64,100,125}, all valid states with 0 < inc <= 20m.
V2: subsumption value identities vs verbatim family modules (L/M/K/H)
    and K2285 L'/R formulas, m in {13,25,33,50,58,64,100,125}, params <= 8.
V3: V-state BFS reachability (exact state in seen), m in {58, 100}.
V4: cap 20m census coverage with stack incl. V, m in {58, 100}: unexplained [].
V5: block-sporadic model at mu_49..mu_53 (K2283 conv positions 47..51):
    B = [14m-8, 14m-4, 14m, 14m+4, 14m+8], s(m) = 16(m-7);
    vals[47:52] == sorted(B + [s])[:5] and s in census,
    m in {50,51,52,53,55,57,58,59,61,64,100}.
V6: m=100 witness identity: census witnesses of {1796,1988,1992,1996}
    are exactly V(1,1;1,1), V(1,1;2,1), V(1,2;2,0), V(2,1;2,1).
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import blocks_of
from d2m_deep_model import model_values
from family_coverage import family_values, h_val
from jk_family_check import jk_values, k_val
from lmn_family_check import lmn_values, l_val, m_val

MS = [13, 25, 33, 50, 58, 64, 100, 125]
BOX = (-2, 8, 0, 8, 1, 4, 1, 4)  # bmin, bmax, cmin, cmax, imin, imax, jmin, jmax


def v_params_valid(m, i, j, b, c):
    a = b + c + j - i
    if a < 0 or a > 4 * m:
        return None
    if m - b < 0 or m - b > 4 * m or 4 * m - c < 0 or 4 * m - c > 4 * m:
        return None
    if len({a, m - b, 4 * m - c}) != 3:
        return None
    return a


def v_inc(m, i, j, b, c):
    a = b + c + j - i
    return (8 * j + 2 * b + 8 * c) * m + (i * i + j * j - a * a - b * b - c * c)


def v_state(m, i, j, b, c):
    a = v_params_valid(m, i, j, b, c)
    if a is None or i < 1 or j < 1:
        return None
    A = -2 * m
    holes = {a, m - b, 4 * m - c}
    pts = set(t for t in range(A, A + 4 * m + 1) if (t - A) not in holes)
    pts.add(A - i)
    pts.add(A + 4 * m + j)
    if len(pts) != 4 * m:
        return None
    return tuple(sorted(pts))


def bfs(m, cap, targets):
    """Combined BFS: returns (valstates, target_hits, nstates)."""
    d = 2 * m
    s0 = (d - m) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    seen = {W}
    frontier = [W]
    tset = set(targets)
    hits = set()
    valstates = {}
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(x for x, _ in bs))
            tops = sorted(set(y for _, y in bs))
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen.add(X)
                    if inc > 0 and inc not in valstates:
                        valstates[inc] = X
                    if X in tset:
                        hits.add(X)
                    nxt.append(X)
        frontier = nxt
    return valstates, hits, len(seen)


def lpr_values(m, cap, pmax=60):
    vals = {}
    for p in range(1, pmax + 1):
        v = (8 * p + 2) * m + 2 * p - 2
        if v <= cap:
            vals.setdefault(v, []).append(f"L'({p})")
        v = (8 * p + 12) * m + 2 * p * p - 8
        if v <= cap:
            vals.setdefault(v, []).append(f"R({p})")
    return vals


def v_values(m, cap):
    vals = {}
    bmin, bmax, cmin, cmax, imin, imax, jmin, jmax = BOX
    for b in range(bmin, bmax + 1):
        for c in range(cmin, cmax + 1):
            for i in range(imin, imax + 1):
                for j in range(jmin, jmax + 1):
                    if v_params_valid(m, i, j, b, c) is None:
                        continue
                    v = v_inc(m, i, j, b, c)
                    if v <= cap:
                        vals.setdefault(v, []).append(f"V({i},{j};{b},{c})")
    return vals


def main():
    failures = []

    # ---- V1: formula + sum preservation ----
    n1 = 0
    for m in MS:
        d = 2 * m
        s0 = (d - m) % (2 * d)
        W = tuple(candidate(d, s0))
        mu1 = norm_of(W)
        bmin, bmax, cmin, cmax, imin, imax, jmin, jmax = BOX
        for b in range(bmin, bmax + 1):
            for c in range(cmin, cmax + 1):
                for i in range(imin, imax + 1):
                    for j in range(jmin, jmax + 1):
                        X = v_state(m, i, j, b, c)
                        if X is None:
                            continue
                        inc = v_inc(m, i, j, b, c)
                        if inc <= 0 or inc > 20 * m:
                            continue
                        n1 += 1
                        if norm_of(X) - mu1 != inc:
                            failures.append(f"V1 m={m} ({i},{j};{b},{c}) inc {inc} != {norm_of(X)-mu1}")
                        if sum(X) != s0:
                            failures.append(f"V1 m={m} ({i},{j};{b},{c}) sum {sum(X)} != {s0}")
    print(f"V1 formula+sum: {n1} states checked, violations={len([f for f in failures if f.startswith('V1')])}")

    # ---- V2: subsumption identities ----
    n2 = 0
    for m in MS:
        for p in range(1, 9):
            n2 += 1
            if l_val(m, p) != v_inc(m, p, p, 1, 0):
                failures.append(f"V2 L({p}) m={m}")
            if (8 * p + 2) * m + 2 * p - 2 != v_inc(m, p, 1, 1, p - 1):
                failures.append(f"V2 L'({p}) m={m}")
            if (8 * p + 12) * m + 2 * p * p - 8 != v_inc(m, p, p, -2, 2):
                failures.append(f"V2 R({p}) m={m}")
            if h_val(m, 1, p) != v_inc(m, 1, 1, p, 0):
                failures.append(f"V2 H(1;{p}) m={m}")
        for p in range(2, 9):
            n2 += 1
            if m_val(m, p) != v_inc(m, p, 1, 1, p - 2):
                failures.append(f"V2 M({p}) m={m}")
        for p in range(1, 9):
            for c in range(1, 9):
                n2 += 1
                if k_val(m, p, c) != v_inc(m, p, p + c, -c, 0):
                    failures.append(f"V2 K({p},{c}) m={m}")
    print(f"V2 subsumption identities: {n2} x {len(MS)} m-values, violations={len([f for f in failures if f.startswith('V2')])}")

    # ---- V3 + V4 + V6 at m in {58, 100}; V5 censuses ----
    v5_ms = [50, 51, 52, 53, 55, 57, 58, 59, 61, 64, 100]
    valcache = {}
    for m in sorted(set(v5_ms) | {58, 100}):
        valstates, _, _ = bfs(m, 20 * m, [])
        valcache[m] = valstates

    # V3: reachability
    n3 = 0
    for m in [58, 100]:
        cap = 20 * m
        bmin, bmax, cmin, cmax, imin, imax, jmin, jmax = BOX
        states = []
        for b in range(max(bmin, 0), bmax + 1):  # reachability box: b >= 0
            for c in range(cmin, cmax + 1):
                for i in range(imin, imax + 1):
                    for j in range(jmin, jmax + 1):
                        X = v_state(m, i, j, b, c)
                        if X is None:
                            continue
                        if 0 < v_inc(m, i, j, b, c) <= cap:
                            states.append(((i, j, b, c), X))
        _, hits, nstates = bfs(m, cap, [X for _, X in states])
        unreach = [p for p, X in states if X not in hits]
        n3 += len(states)
        if unreach:
            failures.append(f"V3 m={m} unreachable: {unreach[:4]} ({len(unreach)})")
        print(f"V3 m={m}: {len(states)} V-states, bfs_states={nstates}, unreachable={len(unreach)}")

    # V4: coverage
    for m in [58, 100]:
        cap = 20 * m
        valstates = valcache[m]
        vals, M, E = model_values(m, pmax=100, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap, pmax=60)
        LMN = lmn_values(m, cap, pmax=60)
        LR = lpr_values(m, cap)
        V = v_values(m, cap)
        unexplained = sorted(
            v for v in valstates
            if v not in E and v not in M and v not in F
            and v not in JK and v not in LMN and v not in LR and v not in V)
        if unexplained:
            failures.append(f"V4 m={m} unexplained={unexplained}")
        print(f"V4 m={m}: nvalues={len(valstates)} unexplained={unexplained}")

    # V5: block-sporadic model
    for m in v5_ms:
        valstates = valcache[m]
        vals = sorted(v for v in valstates if v > 0)
        B = [14 * m - 8, 14 * m - 4, 14 * m, 14 * m + 4, 14 * m + 8]
        s = 16 * m - 112
        seg = vals[47:52]
        expect = sorted(set(B + [s]))[:5]
        if seg != expect:
            failures.append(f"V5 m={m} pos47..51 {seg} != {expect}")
        if s not in valstates:
            failures.append(f"V5 m={m} s={s} not in census")
        print(f"V5 m={m}: pos47..51={seg} s={s} s_in_census={s in valstates}")

    # V6: witness identity at m=100
    m = 100
    valstates = valcache[m]
    for v, (i, j, b, c) in [(1796, (1, 1, 1, 1)), (1988, (1, 1, 2, 1)),
                            (1992, (1, 2, 2, 0)), (1996, (2, 1, 2, 1))]:
        X = v_state(m, i, j, b, c)
        wit = valstates.get(v)
        if wit != X:
            failures.append(f"V6 {v}: census witness != V({i},{j};{b},{c})")
        print(f"V6 {v}: witness==V({i},{j};{b},{c}) {wit == X}")

    print()
    if failures:
        print(f"FAILURES ({len(failures)}):")
        for f in failures[:20]:
            print(f"  {f}")
        print("V FAMILY CHECK: FAIL")
    else:
        print("V FAMILY CHECK: ALL PASS")


if __name__ == "__main__":
    main()
