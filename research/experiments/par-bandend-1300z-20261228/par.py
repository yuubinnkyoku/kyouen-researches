#!/usr/bin/env python3
"""par.py - hunt the parity invariant of ell.
For every anchor-u (X, delta): compute L and all children effs.
Test: (a) all effs congruent mod 2 (and = L+1 mod 2)?
      (b) candidate invariants for (L + 1) mod 2 or L mod 2:
          L+s, L+s+delta, L+delta, L+s+z_anchor(=max(0,-delta)), etc.
Census BAD counts per type (D: delta<=0, Z: delta>=1)."""
from engine import H, partitions
from ell import children, cell, anchor_val, ell, dec
from collections import Counter

S_MAX = 10
DMAX = 6

def effs_of(X, delta):
    s = sum(X); u = 1 - s % 2
    out = []
    for V, kd, tok in children(X):
        if s - 1 == 0:
            out.append((V, kd, -1 if u == 0 else 10**9))
            continue
        if kd == 'A':
            e, k = ell(V, delta)
        else:
            e, k = ell(V, delta - 1)
            if delta >= 1: e -= 1
        out.append((V, kd, e))
    return out

bad_unif = Counter(); cnt = Counter(); ex = {}
patD = Counter(); patZ = Counter()
for s in range(1, S_MAX + 1):
    for X in partitions(s):
        for delta in range(-DMAX, DMAX + 1):
            L, kind = ell(X, delta)
            if kind != 'u' or L is None: continue
            effs = effs_of(X, delta)
            # (a) uniformity of eff parity (exclude empty-child inf)
            par = set(e % 2 for _, kd, e in effs if e < 10**8 and e >= -1)
            typ = 'D' if delta <= 0 else 'Z'
            cnt[typ] += 1
            if len(par) != 1:
                bad_unif[typ] += 1
                if typ not in ex: ex[typ] = (X, delta, L, [(V,kd,e) for V,kd,e in effs])
            # eff parity should be (L+1) mod 2 since L = 1 + min eff and all same parity
            if par and (L + 1) % 2 not in par:
                bad_unif[typ+'_L1'] += 1
            # (b) invariants
            if typ == 'D':
                patD[(L % 2, s % 2, delta % 2, (-delta) % 2)] += 1
            else:
                patZ[(L % 2, s % 2, delta % 2)] += 1
print("eff-parity uniformity (per anchor-u X):")
for k in ['D','Z','D_L1','Z_L1']:
    print(f"  {k}: checked {cnt[k] if k in cnt else cnt[k[:1]]}, BAD {bad_unif[k]}  ex={ex.get(k[:1])}")
print("\nPattern census (L%2, s%2, delta%2, (-delta)%2):")
print("  type D:", dict(patD))
print("  type Z (L%2, s%2, delta%2):", dict(patZ))