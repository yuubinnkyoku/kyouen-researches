#!/usr/bin/env python3
"""z0law.py - consolidated audit of the z=0 row laws and the new theorems' empirical base.

Checks (all out-of-domain z=0 row, d >= 1):
  Z1    : option set {f_d(A_k)} u {g_d(B)} never equals {0,1,2}  (BND-OD full <=> Z1)
  CENSUS: option-set shape census
  T2Z0  : every z=0 2-cell has R odd                       (BND-OD(z>=1) <=> T2Z0, given PAR-Z)
  TG    : no (X,d) has three A-children with values {0,1,2} (Theorem G, proven analytically)
  T1    : f_d(V[x-1]) != f_d(V)  (mex self-exclusion; parity form: in {1-f,2} when f in {0,1})
  T4    : g_d(V[x-1]) != g_d(V)
  FG    : f_d = 2 and g_d = 2 never co-occur at the same d
Usage: python3 z0law.py [S_MAX] [D_MAX]
"""
import sys
from collections import Counter
from engine import H, partitions
from ell import children

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
DMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 13

def dec(X, x):
    Y = list(X); Y.remove(x)
    if x - 1 >= 1: Y.append(x - 1)
    return tuple(sorted(Y))

bad = Counter(); census = Counter(); t2z0 = Counter(); akind = Counter(); fg = Counter()
n_cells = 0
for s in range(1, S_MAX + 1):
    for X in partitions(s):
        for d in range(1, DMAX + 1):
            R = s + d
            n_cells += 1
            f = H(R, X, 0); g = H(R, X, 1)
            if f == 2: t2z0[R % 2] += 1
            fg[(1 if f == 2 else 0, 1 if g == 2 else 0)] += 1
            if f == 2 and g == 2: bad['FG'] += 1
            afs = []; bs = []
            for V, kd, tok in children(X):
                if kd == 'A':
                    v = H(R-1, V, 0); afs.append(v)
                    akind['2' if v == 2 else ('p' if v == sum(V) % 2 else 'u')] += 1
                else:
                    bs.append(H(R-1, V, 1))
            oset = sorted(set(afs) | set(bs))
            census[tuple(oset)] += 1
            if set(oset) == {0, 1, 2}: bad['Z1'] += 1
            if {0, 1, 2} <= set(afs): bad['TG'] += 1
            # T1/T4
            for x in set(X):
                if x < 2: continue
                V = dec(X, x)
                fv = H(R-1, V, 0); gv = H(R-1, V, 1)
                if fv == f: bad['T1'] += 1
                elif f in (0, 1) and fv not in (1 - f, 2): bad['T1p'] += 1
                if gv == g: bad['T4'] += 1
                elif g in (0, 1) and gv not in (1 - g, 2): bad['T4p'] += 1
            if f == 2 and R % 2 == 0: bad['T2Z0'] += 1

print(f"z0law.py: S<={S_MAX} D<={DMAX}, z=0 cells: {n_cells}")
print(f"  Z1  (oset != {{0,1,2}}):          BAD={bad['Z1']}")
print(f"  TG  (A-children cover {{0,1,2}}): BAD={bad['TG']}   [Theorem G: proven impossible]")
print(f"  T2Z0 (z=0 2-cells have R odd):  BAD={bad['T2Z0']}, histogram by R parity: {dict(t2z0)}")
print(f"  T1  (f_d(V^x) != f_d(V)):        BAD={bad['T1']}, parity-form BAD={bad['T1p']}")
print(f"  T4  (g_d(V^x) != g_d(V)):        BAD={bad['T4']}, parity-form BAD={bad['T4p']}")
print(f"  FG  (f=2 and g=2 co-occur):      BAD={bad['FG']}, (f=2,g=2) census: {dict(fg)}")
print(f"  option-set census: {dict(census)}")
print(f"  A-child anchor-kind census: {dict(akind)}")
print("ALL BAD = 0" if sum(bad.values()) == 0 else f"FAILURES: {dict(bad)}")