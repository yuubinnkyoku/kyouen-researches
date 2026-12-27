#!/usr/bin/env python3
# xcheck.py - independent Python re-implementation of the kappa=1 residual engine
# and re-verification of the EDGE-BLOCK/E-FORM law (kit edge-block-eform-1021z).
# Cross-checks (A) exact row values against a JS-engine dump (output/js-rows.json),
# (B) the full law on all 1-free families s<=12, (C) large-s spots, (D) classification
# counts vs the K3513 census (367 1-free families s<=18).
import json, sys, functools, os
sys.setrecursionlimit(100000)

def norm(X):
    return tuple(sorted(X, reverse=True))

@functools.lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0: return 0
    if len(X) == 0: return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = norm(X[:i] + (x - 1,) + X[i+1:])
            opts.add(H(R - 1, Y, z))
        else:
            Y = norm(X[:i] + X[i+1:])
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    return g

def q(k): return k if k % 2 == 1 else k - 1

def fams(suma):
    out = []
    def rec(rem, mx, cur):
        if rem == 0 and len(cur) >= 2:
            out.append(tuple(cur)); return
        if len(cur) >= 10: return
        for t in range(min(mx, rem), 1, -1):
            rec(rem - t, t, cur + [t])
    rec(suma, suma, [])
    return out

def classify(X):
    n = len(X)
    if n == 2: return 'two'
    if all(t == X[0] for t in X): return 'alleq'
    if n == 3:
        a, b, c = X
        if (a == b + 1 and b == c) or (a == b and b == c + 1): return 'z0'
    return 'mixed'

def m2of(X):
    return sorted(X)[1]

def is_exc_line(X):
    n = len(X)
    if n < 4: return False
    w = X[-1]
    if X[0] != w + 1: return False
    if any(t != w for t in X[1:]): return False
    return (w % 2 == 1) and (n % 2 == 1)  # k = n-1 even

def lawE(s, m, m2, X):
    return q(s + 2) if is_exc_line(X) else q(s - m + m2)

def check_family(X, cls):
    """returns list of violation strings (empty = law holds)"""
    bad = []
    n = len(X); s = sum(X); m = X[-1]; m2 = m2of(X)
    z = s - 2 * m - 1
    if z < 0: return bad
    Y = norm([s - m, m])
    end = 2 * s - 2 * m - 1; qs = q(s)
    Rmax = s + z + n - 2
    if cls == 'mixed':
        E = lawE(s, m, m2, X); dev = s % 2
        for R in range(qs, Rmax + 1):
            v = H(R, X, z)
            if (v == 2) != (R % 2 == 1 and R <= E):
                bad.append('block %s z%d R%d v%d E%d' % (X, z, R, v, E))
        if not (E <= end - 2): bad.append('d<1 %s' % (X,))
        if not (E >= qs): bad.append('empty %s' % (X,))
        for R in range(0, Rmax + 1):
            vx = H(R, X, z); vy = H(R, Y, z)
            if R > E and R <= end and R % 2 == 1:
                if vx != dev or vy != 2: bad.append('tail %s R%d %d/%d' % (X, R, vx, vy))
            elif vx != vy:
                bad.append('eq %s R%d %d/%d' % (X, R, vx, vy))
    else:  # z0, two
        for R in range(0, Rmax + 1):
            if H(R, X, z) != H(R, Y, z):
                bad.append('%s-eq %s R%d' % (cls, X, R))
    return bad

def main():
    res = {}
    # (A) engine cross vs JS dump
    dpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'js-rows.json')
    dump = json.load(open(dpath))
    engbad = 0; engpts = 0
    for d in dump:
        X = norm([int(t) for t in d['X'].split(',')])
        for R, v in enumerate(d['row']):
            engpts += 1
            if H(R, X, d['z']) != v: engbad += 1
    res['A_engine_cross'] = {'rows': len(dump), 'points': engpts, 'bad': engbad}
    # (B) full law s<=12 (alleq excluded, recorded)
    checked = 0; lawbad = []; alleq_rec = []
    for s in range(4, 13):
        for X in fams(s):
            cls = classify(norm(X))
            if cls == 'alleq':
                alleq_rec.append(str(X)); continue
            checked += 1
            lawbad += check_family(norm(X), cls)
    res['B_law_s12'] = {'checked': checked, 'bad': len(lawbad), 'first': lawbad[:5]}
    # (C) spots (independent, larger s)
    spots = [[13,13,2],[10,9,9,2],[8,8,7,7],[14,9,6,3],[6,6,6,6,5],[17,4,4,4],
             [9,7,7,7],[16,10,8,3],[12,12,11,2],[4,3,3,3,3],[4,3,3,3,3,3,3],
             [6,5,5,5,5],[8,7,7,7,7],[20,5,5],[9,9,3],[11,10,2,2],[5,5,4,4,2],[7,6,2]]
    sbad = []
    for f in spots:
        X = norm(f)
        cls = classify(X)
        if cls != 'mixed': sbad.append('spot-not-mixed %s' % (X,)); continue
        sbad += check_family(X, cls)
    res['C_spots'] = {'checked': len(spots), 'bad': len(sbad), 'first': sbad[:5]}
    # (D) classification counts s<=18 (vs K3513: mixed 280, z0 8, two 64, alleq 15, total 367)
    cnt = {'mixed': 0, 'z0': 0, 'two': 0, 'alleq': 0}
    for s in range(4, 19):
        for X in fams(s):
            cnt[classify(norm(X))] += 1
    res['D_class_counts_s18'] = cnt
    ok = (engbad == 0 and len(lawbad) == 0 and len(sbad) == 0
          and cnt == {'mixed': 280, 'z0': 8, 'two': 64, 'alleq': 15})
    res['ALL_PASS'] = ok
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'xcheck.json')
    json.dump(res, open(out, 'w'), indent=1, sort_keys=False)
    print(json.dumps(res, indent=1))
    sys.exit(0 if ok else 1)

main()
