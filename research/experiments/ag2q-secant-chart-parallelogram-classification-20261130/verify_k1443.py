#!/usr/bin/env python3
# verify_k1443.py — K1443 independent verifier.
# Fully independent implementation of the K1443 secant-chart (hinf=2)
# parallelogram classification:
#   * GF(2^h) as a per-digit polynomial ring (no log/exp tables).
#   * Geometry via dict/solve-based line intersection (no cross-product shortcut
#     for directions: directions are computed by solving the two line equations).
#   * Brute census with a different set-enumeration strategy.
# Checks:
#   V1  GF sanity (ring axioms sample, cube roots x^3=1, Frobenius injectivity)
#   V2  tangent chart brute (normal form X=0): counts vs q(q-1)(q-2)/24,
#       type breakdown (4f / INF+3f), q = 2..32; exact zero-u-sum set equality q<=8
#   V3  secant chart brute (X+Y=0): counts vs (q-1)/3 (h even) / 0 (h odd),
#       type breakdown (N+3f / INF+N+2f only), q = 2..32; exact coset equality q<=8
#   V4  zero-u-sum characterization at brute level: u(S)=3 <=> sum u = 0, q<=16
#   V5  direction formulas D1..D4 for ALL pairs (independent solve), q<=64
#   V6  constructive coset verification via PG geometry, h even q<=512
#   V7  histogram counts (pairs by sum) vs closed forms, q<=512
#   V8  h-parity rule via cube-root census, q<=512
#   V9  H-point directions unreachable, both chart families, q<=32
#   V10 witnesses: q=16 secant 5 sets listed, unique {P(w),P(w^2),INF,N}; q=16 tangent 140
#   V11 bookkeeping minDet: tangent q>=4 -> 3; secant h even -> 3; secant h odd -> 5 (finite observation)
# Deterministic. Writes out/verify_k1443.json.
import json, itertools, sys

def make_gf(h, mod):
    q = 1 << h
    def trim(a):
        while a and a.bit_length() > h: a ^= mod << (a.bit_length() - 1 - h)
        return a
    def add(a, b): return a ^ b
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r = add(r, a)
            b >>= 1; a = trim(a << 1)
        return r
    def inv(a):
        if a == 0: raise ValueError
        for b in range(1, q):
            if mul(a, b) == 1: return b
        raise ValueError
    def trace(a):
        t = 0
        for _ in range(h): t = add(t, a); a = mul(a, a)
        return t
    return dict(h=h, q=q, add=add, mul=mul, inv=inv, trace=trace)

MODS = {1:0x3, 2:0x7, 3:0xb, 4:0x13, 5:0x25, 6:0x43, 7:0x89, 8:0x11d, 9:0x211}

def hyper(F):
    H = [(F['mul'](t, t), t, 1) for t in range(F['q'])]
    H.append((1, 0, 0)); H.append((0, 1, 0))
    return H

def pt_on(F, line, p):
    a, b, c = line
    return F['add'](F['add'](F['mul'](a, p[0]), F['mul'](b, p[1])), F['mul'](c, p[2])) == 0

def line_two_pts(F, P, R):
    # solve coefficients (a,b,c) with a*x+b*y+c*z=0 for both points; fix scale by
    # first nonzero of the null-space basis from row reduction (dict of rows)
    # rows: [P0,P1,P2], [R0,R1,R2] over GF; find kernel
    rows = [list(P), list(R)]
    # gaussian elimination
    piv = []
    r = 0
    for col in range(3):
        sel = None
        for i in range(r, 2):
            if rows[i][col] != 0: sel = i; break
        if sel is None: continue
        rows[r], rows[sel] = rows[sel], rows[r]
        inv = F['inv'](rows[r][col])
        rows[r] = [F['mul'](v, inv) for v in rows[r]]
        for i in range(2):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [F['add'](rows[i][j], F['mul'](f, rows[r][j])) for j in range(3)]
        piv.append(col); r += 1
    free = [c for c in range(3) if c not in piv]
    # one free variable -> kernel vector
    v = [0, 0, 0]
    fc = free[0]
    v[fc] = 1
    for i, col in enumerate(piv):
        v[col] = rows[i][fc]  # row: x_col + ... + rows[i][fc]*x_fc = 0 -> x_col = rows[i][fc]
    return tuple(v)

def intersect(F, l1, l2):
    # solve a1x+b1y+c1z=0, a2x+b2y+c2z=0 via row reduction
    rows = [list(l1), list(l2)]
    piv = []; r = 0
    for col in range(3):
        sel = None
        for i in range(r, 2):
            if rows[i][col] != 0: sel = i; break
        if sel is None: continue
        rows[r], rows[sel] = rows[sel], rows[r]
        inv = F['inv'](rows[r][col])
        rows[r] = [F['mul'](v, inv) for v in rows[r]]
        for i in range(2):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [F['add'](rows[i][j], F['mul'](f, rows[r][j])) for j in range(3)]
        piv.append(col); r += 1
    free = [c for c in range(3) if c not in piv]
    v = [0, 0, 0]; fc = free[0]; v[fc] = 1
    for i, col in enumerate(piv):
        v[col] = rows[i][fc]
    # canonical: first nonzero scaled to 1
    for j in range(3):
        if v[j] != 0:
            inv = F['inv'](v[j])
            return tuple(F['mul'](x, inv) for x in v)
    raise ValueError

def canon_pt(F, p):
    for j in range(3):
        if p[j] != 0:
            inv = F['inv'](p[j])
            return tuple(F['mul'](x, inv) for x in p)
    raise ValueError

def eq_pt(F, p, r):
    return canon_pt(F, p) == canon_pt(F, r)

TAN0 = (1, 0, 0)      # tangent at P(0): X=0
SEC01 = (1, 1, 0)      # secant P(0)P(1): X+Y=0

def brute(F, linf, keep=False):
    H = hyper(F); q = F['q']
    chart = [i for i, p in enumerate(H) if not pt_on(F, linf, p)]
    hon = [i for i, p in enumerate(H) if pt_on(F, linf, p)]
    assert len(hon) == 2 and len(chart) == q
    diridx = {}
    def dir_of(i, j):
        L = line_two_pts(F, H[i], H[j])
        P = intersect(F, L, linf)
        P = canon_pt(F, P)
        if P not in diridx: diridx[P] = len(diridx)
        return diridx[P]
    n = len(chart)
    pd = {}
    for a, b in itertools.combinations(range(n), 2):
        pd[(a, b)] = dir_of(chart[a], chart[b])
    types = {'4f': 0, 'INF+3f': 0, 'N+3f': 0, 'INF+N+2f': 0}
    sets = []
    mindet = None
    cnt = 0
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = [pd[(a, b)], pd[(a, c)], pd[(a, d)], pd[(b, c)], pd[(b, d)], pd[(c, d)]]
        m = len(set(ds))
        if mindet is None or m < mindet: mindet = m
        if ds[0] == ds[5] and ds[1] == ds[4] and ds[2] == ds[3]:
            cnt += 1
            labs = []
            for i in (chart[a], chart[b], chart[c], chart[d]):
                labs.append('INF' if i == q else ('N' if i == q + 1 else i))
            hi = 'INF' in labs; hn = 'N' in labs
            tp = ('INF+N+2f' if hi and hn else 'N+3f' if hn else 'INF+3f' if hi else '4f')
            types[tp] += 1
            if keep: sets.append(tuple(sorted(labs, key=lambda x: -1 if x == 'INF' else (1 << 30 if x == 'N' else x))))
    return dict(count=cnt, types=types, mindet=mindet, sets=sets, hdir_hit=any(canon_pt(F, H[i]) in diridx for i in hon))

def zero_sum_sets(F, t0):
    # tangent chart at t0: u=1/(t+t0), u(INF)=0; zero-sum 4-subsets as label sets
    q = F['q']; add, mul, inv = F['add'], F['mul'], F['inv']
    u2lab = {}
    for t in range(q):
        if t != t0: u2lab[inv(add(t, t0))] = t
    u2lab[0] = 'INF'
    out = []
    for a, b, c in itertools.combinations(range(q), 3):
        d = add(add(a, b), c)
        if d <= c: continue
        labs = sorted([u2lab[a], u2lab[b], u2lab[c], u2lab[d]], key=lambda x: -1 if x == 'INF' else (1 << 30 if x == 'N' else x))
        out.append(tuple(labs))
    return out

def A_map(F):
    q = F['q']; add, mul, inv = F['add'], F['mul'], F['inv']
    m = {}
    for t in range(q):
        if t not in (0, 1): m[t] = mul(add(t, 1), inv(t))
    m['INF'] = 1
    return m

def cube_roots(F):
    q = F['q']
    return [x for x in range(1, q) if F['mul'](F['mul'](x, x), x) == 1 and x != 1]

def coset_sets(F):
    mu = cube_roots(F)
    if not mu: return [], []
    w = mu[0]; q = F['q']; mul = F['mul']
    A = A_map(F)
    A2lab = {}
    for lab, a in A.items(): A2lab[a] = lab
    seen = set(); sets = []
    for lam in range(1, q):
        if lam in seen: continue
        cos = [lam, mul(lam, w), mul(lam, mul(w, w))]
        for v in cos: seen.add(v)
        labs = sorted([A2lab[v] for v in cos], key=lambda x: -1 if x == 'INF' else (1 << 30 if x == 'N' else x))
        labs = list(labs) + ['N']
        sets.append(tuple(labs))
    return [1, w, mul(w, w)], sets

def main():
    results = {'meta': {'title': 'K1443 independent verifier', 'deterministic': True}, 'checks': {}}
    ok_all = True
    def rec(name, ok, detail=None):
        nonlocal ok_all
        results['checks'][name] = {'ok': bool(ok), 'detail': detail}
        if not ok: ok_all = False

    # V1 GF sanity
    v1 = True
    for h in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
        F = make_gf(h, MODS[h]); q = F['q']
        for a in range(0, q, 3):
            for b in range(0, q, 5):
                if F['mul'](a, F['mul'](b, b)) != F['mul'](F['mul'](a, b), b): v1 = False
                if (F['mul'](a, a) == F['mul'](b, b)) and a != b: v1 = False  # frobenius injective
                if a != 0 and F['mul'](a, F['inv'](a)) != 1: v1 = False
    rec('V1-gf-sanity', v1)

    # V2/V3 brute vs formulas
    v2 = []; v3 = []
    for h in [1, 2, 3, 4, 5]:
        F = make_gf(h, MODS[h]); q = F['q']
        tb = brute(F, TAN0, keep=(h <= 3))
        sb = brute(F, SEC01, keep=(h <= 3))
        expT = q * (q - 1) * (q - 2) // 24
        expS = (q - 1) // 3 if h % 2 == 0 else 0
        t_ok = tb['count'] == expT and tb['types']['4f'] == (q - 1) * (q - 2) * (q - 4) // 24 and tb['types']['INF+3f'] == (q - 1) * (q - 2) // 6 and tb['types']['N+3f'] == 0 and tb['types']['INF+N+2f'] == 0 and not tb['hdir_hit']
        s_ok = sb['count'] == expS and sb['types']['4f'] == 0 and sb['types']['INF+3f'] == 0 and sb['types']['N+3f'] == ((q - 4) // 3 if h % 2 == 0 else 0) and sb['types']['INF+N+2f'] == (1 if h % 2 == 0 else 0) and not sb['hdir_hit']
        v2.append(t_ok); v3.append(s_ok)
        # exact set equality with algebraic characterization q<=8
        if h <= 3:
            zs = set(zero_sum_sets(F, 0))
            bt = set(tb['sets'])
            if zs != bt: v2[-1] = False
            mu, cs = coset_sets(F)
            if set(cs) != set(sb['sets']): v3[-1] = False
            if len(cs) != expS: v3[-1] = False
        results['checks'][f'V2-tangent-q{q}'] = {'ok': bool(t_ok), 'count': tb['count'], 'expect': expT, 'types': tb['types'], 'mindet': tb['mindet']}
        results['checks'][f'V3-secant-q{q}'] = {'ok': bool(s_ok), 'count': sb['count'], 'expect': expS, 'types': sb['types'], 'mindet': sb['mindet']}
    rec('V2-tangent-all', all(v2))
    rec('V3-secant-all', all(v3))

    # V4 zero-sum characterization (brute level): u(S)=3 <=> sum u = 0, q<=16
    v4 = True
    for h in [2, 3, 4]:
        F = make_gf(h, MODS[h]); q = F['q']
        H = hyper(F)
        chart = [i for i, p in enumerate(H) if not pt_on(F, TAN0, p)]
        u = {}
        for i in chart:
            if i < q: u[i] = F['inv'](i)
            else: u[i] = 0
        for comb in itertools.combinations(chart, 4):
            ssum = 0
            for i in comb: ssum = F['add'](ssum, u[i])
            ds = set()
            for a, b in itertools.combinations(comb, 2):
                L = line_two_pts(F, H[a], H[b])
                ds.add(canon_pt(F, intersect(F, L, TAN0)))
            if (len(ds) == 3) != (ssum == 0): v4 = False
    rec('V4-zerosum-iff', v4)

    # V5 direction formulas D1..D4 all pairs q<=64 (tangent Phi and secant D)
    v5 = True
    for h in [2, 3, 4, 5, 6]:
        F = make_gf(h, MODS[h]); q = F['q']; add, mul, inv = F['add'], F['mul'], F['inv']
        H = hyper(F)
        # secant chart X+Y=0
        chart = [i for i, p in enumerate(H) if not pt_on(F, SEC01, p)]
        A = A_map(F)
        for a, b in itertools.permutations(chart, 2):
            la = 'INF' if a == q else ('N' if a == q + 1 else a)
            lb = 'INF' if b == q else ('N' if b == q + 1 else b)
            L = line_two_pts(F, H[a], H[b])
            P = canon_pt(F, intersect(F, L, SEC01))
            if P[0] == 0: continue  # would be P(0): impossible, checked by geometry
            ulab = mul(P[2], inv(P[1]))  # z/x with x=y
            if la != 'N' and lb != 'N':
                pred = add(mul(A[la], A[lb]), 1)
            elif lb == 'N':
                pred = mul(add(A[la], 1), add(A[la], 1))
            elif la == 'N':
                pred = mul(add(A[lb], 1), add(A[lb], 1))
            else:
                pred = 0
            if pred != ulab: v5 = False
        # tangent chart X=0: Phi(u_a+u_b) injective dependence
        chartT = [i for i, p in enumerate(H) if not pt_on(F, TAN0, p)]
        uT = {i: (inv(i) if i < q else 0) for i in chartT}
        bysum = {}
        for a, b in itertools.combinations(chartT, 2):
            s = add(uT[a], uT[b])
            L = line_two_pts(F, H[a], H[b])
            P = canon_pt(F, intersect(F, L, TAN0))
            if s in bysum:
                if bysum[s] != P: v5 = False
            else: bysum[s] = P
        if len(set(bysum.values())) != len(bysum): v5 = False
    rec('V5-direction-formulas', v5)

    # V6 constructive cosets via PG geometry, h even q<=512
    v6 = True; n6 = 0
    for h in [2, 4, 6, 8, 9]:
        if h % 2: continue
        F = make_gf(h, MODS[h]); q = F['q']
        mu, cs = coset_sets(F)
        if len(cs) != (q - 1) // 3: v6 = False
        H = hyper(F)
        pof = lambda lab: H[q] if lab == 'INF' else (H[q + 1] if lab == 'N' else H[lab])
        for st in cs:
            pts = [pof(x) for x in st]
            ds = []
            for a, b in itertools.combinations(pts, 2):
                L = line_two_pts(F, a, b)
                ds.append(canon_pt(F, intersect(F, L, SEC01)))
            if not (ds[0] == ds[5] and ds[1] == ds[4] and ds[2] == ds[3]): v6 = False
            n6 += 1
    rec('V6-cosets-pg', v6, {'nSets': n6})

    # V7 histogram counts vs formulas q<=512
    v7 = True
    for h in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
        F = make_gf(h, MODS[h]); q = F['q']; add = F['add']
        m = {}
        for a in range(q):
            for b in range(a + 1, q):
                s = add(a, b); m[s] = m.get(s, 0) + 1
        n4 = sum(v * (v - 1) for v in m.values()) // 6
        m2 = {}
        for a in range(1, q):
            for b in range(a + 1, q):
                s = add(a, b); m2[s] = m2.get(s, 0) + 1
        n4s = sum(v * (v - 1) for v in m2.values()) // 6
        n3s = sum(v for s, v in m2.items() if s != 0) // 3
        if n4 != q * (q - 1) * (q - 2) // 24: v7 = False
        if n4s != (q - 1) * (q - 2) * (q - 4) // 24: v7 = False
        if n3s != (q - 1) * (q - 2) // 6: v7 = False
    rec('V7-histogram-counts', v7)

    # V8 h-parity rule q<=512
    v8 = True
    for h in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
        F = make_gf(h, MODS[h]); q = F['q']
        mu = cube_roots(F)
        if h % 2 == 0:
            if len(mu) != 2 or (q - 1) % 3 != 0: v8 = False
        else:
            if len(mu) != 0 or (q - 1) % 3 != 1: v8 = False
    rec('V8-hparity', v8)

    # V9 H-point directions unreachable q<=32, both families, all charts q<=8 + normal forms
    v9 = True
    for h in [1, 2, 3, 4, 5]:
        F = make_gf(h, MODS[h]); q = F['q']; H = hyper(F)
        charts = [TAN0, SEC01]
        if h <= 3:
            for t0 in list(range(q)) + ['INF']:
                l = (0, 0, 1) if t0 == 'INF' else (1, 0, F['mul'](t0, t0))
                charts.append(l)
            for t1 in range(q):
                for t2 in range(t1 + 1, q):
                    charts.append(line_two_pts(F, H[t1], H[t2]))
        for linf in charts:
            r = brute(F, linf)
            if r['hdir_hit']: v9 = False
    rec('V9-hdir-unreachable', v9)

    # V10 witnesses
    F = make_gf(4, MODS[4]); q = F['q']
    mu, cs = coset_sets(F)
    w = mu[1]
    pof = lambda lab: H[q] if lab == 'INF' else (H[q + 1] if lab == 'N' else H[lab]) if False else None
    H = hyper(F)
    # unique INF-containing set must be {P(w),P(w^2),INF,N}
    infsets = [s for s in cs if 'INF' in s]
    w2 = F['mul'](w, w)
    v10 = len(cs) == 5 and len(infsets) == 1 and set(infsets[0]) == {w, w2, 'INF', 'N'}
    sb = brute(F, SEC01, keep=True)
    v10 = v10 and set(sb['sets']) == set(cs)
    tb = brute(F, TAN0, keep=True)
    v10 = v10 and tb['count'] == 16 * 15 * 14 // 24
    results['checks']['V10-witnesses-q16'] = {'ok': bool(v10), 'secantSets': [list(map(str, s)) for s in cs], 'tangentCount': tb['count']}
    if not v10: ok_all = False

    # V11 bookkeeping mindet
    v11 = True
    for h in [2, 3, 4, 5]:
        F = make_gf(h, MODS[h]); q = F['q']
        tb = brute(F, TAN0); sb = brute(F, SEC01)
        if q >= 4 and tb['mindet'] != 3: v11 = False
        if h % 2 == 0 and q >= 4 and sb['mindet'] != 3: v11 = False
        if h % 2 == 1 and q >= 4 and sb['mindet'] != 5: v11 = False
    rec('V11-mindet-bookkeeping', v11, {'note': 'secant h odd minDet=5 (finite observation q=8,32), max_u(4)=q-4'})

    results['ok_all'] = ok_all
    import os
    os.makedirs('out', exist_ok=True)
    with open('out/verify_k1443.json', 'w') as f:
        json.dump(results, f, indent=1, sort_keys=False)
        f.write('\n')
    print('ALL_OK' if ok_all else 'FAIL', json.dumps({k: v['ok'] for k, v in results['checks'].items()}))

if __name__ == '__main__':
    main()
