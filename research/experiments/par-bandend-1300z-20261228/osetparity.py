#!/usr/bin/env python3
"""osetparity.py - direct empirical verification of the even-column supply law.

On the z=0 row (d >= 1), the option set is O(X,d) = {f_d(A_k)} u {g_d(B)}.
The even-column reduction (PROOF4 §11, conditional on T2Z0) states: any Z1 failure
needs 2 in O, and both supply routes force s+d even. Direct unconditional form:

  SUPPLY: 2 in O(X,d)  =>  R = s(X)+d even
  OS census by R parity: {0,1} only at R odd; {0,2},{1,2} only at R even
  f census by R parity: f = 2 only at R odd (E0-OD)

Usage: python3 osetparity.py [S_MAX] [D_MAX]
"""
import sys
from collections import Counter
from engine import H, partitions
from ell import children

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
DMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 16

bad = Counter(); supply = Counter(); os_rp = Counter(); f_rp = Counter()
n = 0
for s in range(1, S_MAX + 1):
    for X in partitions(s):
        for d in range(1, DMAX + 1):
            R = s + d
            n += 1
            f = H(R, X, 0)
            afs = [H(R - 1, V, 0) for V, kd, tok in children(X) if kd == 'A']
            bs = [H(R - 1, V, 1) for V, kd, tok in children(X) if kd == 'B']
            oset = tuple(sorted(set(afs) | set(bs)))
            os_rp[(oset, R % 2)] += 1
            f_rp[(f, R % 2)] += 1
            if 2 in oset:
                supply[R % 2] += 1
                if R % 2 != 0:
                    bad['SUPPLY'] += 1
            if f == 2 and R % 2 != 1:
                bad['E0OD'] += 1
            if oset == (0, 1, 2):
                bad['Z1'] += 1

print(f"osetparity.py: S<={S_MAX} D<={DMAX}, z=0 cells: {n}")
print(f"  SUPPLY (2 in O => R even): BAD={bad['SUPPLY']}, census by R parity: {dict(supply)}")
print(f"  E0-OD  (f=2 => R odd):      BAD={bad['E0OD']}")
print(f"  Z1     (O != {{0,1,2}}):      BAD={bad['Z1']}")
print("  oset-type x R-parity census:")
for k in sorted(os_rp, key=str):
    print("   ", k, os_rp[k])
print("  (f, R-parity) census:", dict(sorted(f_rp.items(), key=str)))
print("ALL BAD = 0" if sum(bad.values()) == 0 else f"FAILURES: {dict(bad)}")