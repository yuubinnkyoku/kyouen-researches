#!/usr/bin/env python3
"""dstar.py - true stabilization deficit d*(X,z): data collection and law search."""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 20

def dstar(X, z):
    s = sum(X); p = s % 2
    # find min d such that v_d = p and stays = p up to D_MAX; verify against stable value at large R
    big = H(s + len(X) + z + 2, X, z)   # stable by SV bound
    assert big == p, (X, z, big, p)
    seq = [H(s + d, X, z) for d in range(1, D_MAX + 1)]
    for d in range(1, D_MAX + 1):
        if all(seq[k-1] == p for k in range(d, D_MAX + 1)):
            return d, seq
    return None, seq

# value histogram over ALL out-of-domain states d>=1
val_hist = {}
dstar_data = []  # (X, z, n, d*)
law_max_nz = []   # d* > max(n,z) cases
law_nz = []       # d* > n+z cases
for s_ in range(1, S_MAX + 1):
    for X in partitions(s_):
        n = len(X)
        for z in range(0, Z_MAX + 1):
            d, seq = dstar(X, z)
            dstar_data.append((X, z, n, d))
            if d > max(n, z): law_max_nz.append((X, z, n, d))
            if d > n + z: law_nz.append((X, z, n, d))
            for dd in range(1, D_MAX + 1):
                v = H(s_ + dd, X, z)
                val_hist[v] = val_hist.get(v, 0) + 1

print(f"value histogram over ALL out-of-domain states: {sorted(val_hist.items())}")
print(f"d* > max(n,z) cases: {len(law_max_nz)}", law_max_nz[:20])
print(f"d* > n+z cases: {len(law_nz)}", law_nz[:10])
# distribution of d* - max(n,z)
diffs = {}
for X, z, n, d in dstar_data:
    diffs[d - max(n, z)] = diffs.get(d - max(n, z), 0) + 1
print(f"histogram of d* - max(n,z): {sorted(diffs.items())}")
# d* as function of z for fixed X: monotone?
nonmono = []
from collections import defaultdict
byX = defaultdict(list)
for X, z, n, d in dstar_data:
    byX[X].append((z, d))
for X, lst in byX.items():
    lst.sort()
    ds = [d for _, d in lst]
    if any(ds[i] > ds[i+1] for i in range(len(ds)-1)):
        nonmono.append((X, lst))
print(f"X with non-monotone d*(z): {len(nonmono)}", nonmono[:8])
# examples: single tokens
print("\nSingle tokens d*(z): ")
for x in range(1, 8):
    X = (x,)
    lst = [(z, d) for Xx, z, n, d in dstar_data if Xx == X]
    print(f"  X=[{x}]: {lst}")
print("\nAll-ones d*(z): ")
for k in range(1, 7):
    X = tuple([1]*k)
    lst = [(z, d) for Xx, z, n, d in dstar_data if Xx == X]
    print(f"  X=[1^{k}]: {lst}")
