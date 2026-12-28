#!/usr/bin/env python3
"""audit2.py - full machine verification of the PAR theorem and its consequences.
Claims:
 T-PARD: anchor-u type D (delta<=0): L + s odd.
 T-PARZ: anchor-u type Z (delta>=1): L + s + delta odd.
 T-EFFUNIF: all children effs (incl. anchor-2 =0, empty=-1 conventions) have parity (L+1) mod 2.
 T-AUXDA: type D parent, A-child with anchor-2 on slot diag => s even.
 T-AUXDB: type D parent, B-child with anchor-2 on slot diag => s even.
 T-AUXZA: type Z parent, A-child anchor-2 => s+delta even.
 T-AUXZB: type Z parent, B-child anchor-2 => s+delta odd.
 T-NOANCHP: anchor-u X: no child has anchor-p on slot diagonal (mex argument).
 T-BE3: no child with eff == L (child-T at band-end).
 T2: H(R,X,z)=2 => R odd, over all cells in sweep range (in+out of domain).
 T2E: H(R,X,z) in {0,1} for R even.
 T-BND: H <= 2 everywhere in sweep.
"""
from engine import H, partitions
from ell import children, cell, anchor_val, ell
from collections import Counter

S_MAX = 11
DMAX = 7
HMAX_CELLS = 14   # cell heights for T2 sweep
bad = Counter(); cnt = Counter(); ex = {}

def effs_and_kinds(X, delta):
    s = sum(X); u = 1 - s % 2
    out = []
    for V, kd, tok in children(X):
        if s - 1 == 0:
            out.append((V, kd, 'empty', -1 if u == 0 else 10**9))
            continue
        dV = delta if kd == 'A' else delta - 1
        e, k = ell(V, dV)
        if kd == 'B' and delta >= 1: e -= 1
        out.append((V, kd, k, e))
    return out

for s in range(1, S_MAX + 1):
    for X in partitions(s):
        for delta in range(-DMAX, DMAX + 1):
            L, kind = ell(X, delta)
            if kind == 'u' and L is not None:
                typ = 'D' if delta <= 0 else 'Z'
                # T-PARD / T-PARZ
                cnt['PARD' if typ=='D' else 'PARZ'] += 1
                val = (L + s) % 2 if typ == 'D' else (L + s + delta) % 2
                if val != 1:
                    bad['PARD' if typ=='D' else 'PARZ'] += 1
                    ex.setdefault('PARD' if typ=='D' else 'PARZ', (X, delta, L))
                # children
                for V, kd, kch, e in effs_and_kinds(X, delta):
                    if e > 10**8: continue
                    cnt['EFFUNIF'] += 1
                    if e % 2 != (L + 1) % 2:
                        bad['EFFUNIF'] += 1; ex.setdefault('EFFUNIF', (X, delta, L, V, kd, e))
                    cnt['BE3'] += 1
                    if e == L:
                        bad['BE3'] += 1; ex.setdefault('BE3', (X, delta, L, V, kd, e))
                    if kch == '2':
                        if kd == 'A':
                            key = 'AUXDA' if typ=='D' else 'AUXZA'
                            need = (s % 2 == 0) if typ=='D' else ((s + delta) % 2 == 0)
                        else:
                            key = 'AUXDB' if typ=='D' else 'AUXZB'
                            need = (s % 2 == 0) if typ=='D' else ((s + delta) % 2 == 1)
                        cnt[key] += 1
                        if not need:
                            bad[key] += 1; ex.setdefault(key, (X, delta, L, V, kd))
                    if kch == 'p':
                        cnt['NOANCHP'] += 1
                        bad['NOANCHP'] += 1; ex.setdefault('NOANCHP', (X, delta, L, V, kd))
        # T2 / T2E / BND sweep over cells (d, z) with R = s+d in [1, s+HMAX], z in [0, zmax]
        for d in range(0, HMAX_CELLS + 1):
            R = s + d
            for z in range(0, HMAX_CELLS + 1):
                v = H(R, X, z)
                cnt['BND'] += 1
                if v > 2: bad['BND'] += 1; ex.setdefault('BND', (X, R, z, v))
                if v == 2:
                    cnt['T2'] += 1
                    if R % 2 != 1: bad['T2'] += 1; ex.setdefault('T2', (X, R, z))
                if R % 2 == 0:
                    cnt['T2E'] += 1
                    if v not in (0, 1): bad['T2E'] += 1; ex.setdefault('T2E', (X, R, z, v))
print(f"audit2 S<={S_MAX} D in [-{DMAX},{DMAX}] cells d,z <= {HMAX_CELLS}")
for k in sorted(set(list(cnt)+list(bad))):
    print(f"  {k}: checked {cnt[k]}, BAD {bad[k]}  ex={ex.get(k)}")