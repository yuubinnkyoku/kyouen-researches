#!/usr/bin/env python3
# xcheck.py - independent Python re-implementation for the EDGE-BLOCK(m=2)
# CONDITIONAL kit (edge-m2-conditional-1053z-20261227).
# Re-verifies with an independent engine implementation:
#   (A) B1 control decomposition (raw engine children)  s=6..14, expect 0 bad
#   (B) B2 conditional ((i)-collapse + K3537 (ii) + engine (iii)) s=6..14, expect 0 bad
#   (C) B3 constraint profile patterns (only the 3 known patterns may occur)
#   (D) B4 positional containment at s=6..14 (type1 offsets in [-8..0] u {7}; type2 in {1,8})
#   (E) B5 row z0-2 structure (m=2 non-alleq s<=14): even diffs confined to
#       [p(s+1), 2s-6] with X=s%2 vs body (s+1)%2; odd diffs have X=2
import sys, functools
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
def p(k): return k if k % 2 == 0 else k - 1
def mex(S):
    g = 0
    while g in S: g += 1
    return g

def fams(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0 and len(cur) >= 2:
            out.append(tuple(cur)); return
        if len(cur) >= 10: return
        for t in range(min(mx, rem), 1, -1):
            rec(rem - t, t, cur + [t])
    rec(s, s, [])
    return out

def classify(X):
    n = len(X)
    if n == 2: return 'two'
    if all(t == X[0] for t in X): return 'alleq'
    if n == 3:
        a, b, c = X
        if (a == b + 1 and b == c) or (a == b and b == c + 1): return 'z0'
    return 'mixed'

def pass_family(X, collect=False):
    s = sum(X); kind = classify(X)
    m = 2; z = s - 5; Y = norm([s - m, m])
    n = len(X); Rm = s + z + n - 2
    srt = sorted(X)
    m2 = srt[1]
    EX = q(s - m + m2) if kind == 'mixed' else -1
    end = 2 * s - 2 * m - 1
    def v(R):
        b = H(R, Y, z)
        if kind == 'mixed' and R % 2 == 1 and EX < R <= end:
            return s % 2
        return b
    badC = badT = 0
    uniques = []
    for R in range(1, Rm + 1):
        optsC, known = set(), set()
        for t in set(X):
            if t == 2:
                i = X.index(2)
                child = norm(X[:i] + (1,) + X[i+1:])
            else:
                i = X.index(t)
                child = norm(X[:i] + (t - 1,) + X[i+1:])
            optsC.add(H(R - 1, child, z))
            if t == 2:
                tp = s - 1; zz = tp - 4
                sz = sorted(child)
                m2p = sz[1]
                S2, E2 = p(tp + m2p), tp + zz
                inblk = ((R - 1) % 2 == 0 and S2 <= R - 1 <= E2)
                val = tp % 2 if inblk else H(R - 1, norm([tp - 1, 1]), zz)
            else:
                val = H(R - 1, norm([s - 3, 2]), s - 5)
            known.add(val)
        if z - 1 >= 0:
            w = 1 ^ H(R - 1, X, z - 1)
            optsC.add(w)
        if mex(optsC) != v(R): badC += 1
        optsT = set(known)
        if z - 1 >= 0: optsT.add(1 ^ H(R - 1, X, z - 1))
        if mex(optsT) != v(R): badT += 1
        if collect and z - 1 >= 0:
            wok = [w for w in range(5) if mex(set(known) | {1 ^ w}) == v(R)]
            if len(wok) == 1:
                uniques.append((R - 1 - (z - 1), wok[0], tuple(sorted(known)), v(R)))
    return badC, badT, uniques

def main():
    lines = []; ok = True
    totC = totT = 0; famN = 0
    pats = {}; off1 = {}; off2 = {}; posBad = 0
    for s in range(6, 15):
        for X in fams(s):
            if min(X) != 2: continue
            kind = classify(X)
            if kind == 'alleq' or s - 5 < 1: continue
            famN += 1
            bc, bt, unq = pass_family(norm(X), collect=True)
            totC += bc; totT += bt
            for (d, w, kn, vv) in unq:
                key = (w, kn, vv)
                pats[key] = pats.get(key, 0) + 1
                if w == 0:
                    off1[d] = off1.get(d, 0) + 1
                    if not (-8 <= d <= 0 or d == 7): posBad += 1
                else:
                    off2[d] = off2.get(d, 0) + 1
                    if d not in (1, 8): posBad += 1
    lines.append('A/B fams=%d control-bad=%d conditional-bad=%d' % (famN, totC, totT))
    ok = ok and famN == 69 and totC == 0 and totT == 0
    # C: pattern keys must be among the three known patterns
    allowed = {(0, (0,), 2), (1, (2,), 1), (1, (1,), 2)}
    extra = [k for k in pats if k not in allowed]
    lines.append('C patterns=%s extra=%s' % (pats, extra))
    ok = ok and not extra
    lines.append('D posBad=%d off1=%s off2=%s' % (posBad, sorted(off1), sorted(off2)))
    ok = ok and posBad == 0
    # E: row z0-2 structure at s<=14, m=2 non-alleq
    evBad = odBad = 0; alleqV = 0
    for s in range(5, 15):
        for X in fams(s):
            if min(X) != 2: continue
            kind = classify(X)
            z2 = s - 6
            if z2 < 0: continue
            Y = norm([s - 2, 2])
            Rm = s + z2 + len(X) - 2
            S, E2 = p(s + 1), 2 * s - 6
            for R in range(Rm + 1):
                a = H(R, X, z2); b = H(R, Y, z2)
                if a == b: continue
                if kind == 'alleq': alleqV += 1; continue
                if R % 2 == 0:
                    if not (S <= R <= E2 and a == s % 2 and b == (s + 1) % 2): evBad += 1
                else:
                    if a != 2: odBad += 1
    lines.append('E z0-2 structure: evBad=%d odBad=%d alleqViol(data-only)=%d' % (evBad, odBad, alleqV))
    ok = ok and evBad == 0 and odBad == 0
    print('\n'.join(lines))
    print('XCHECK ' + ('PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)

main()
