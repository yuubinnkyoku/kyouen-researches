#!/usr/bin/env python3
"""audit_lemmas.py - direct audit of L-CU and L-NSA (BND-OD reduction lemmas).
L-CU: deviation at (X,z,d) => C-value(X,z-1,d-1) == u(X)   [C-value: v_{d-1} for d>=2, tau for d=1]
L-NSA: at deviation states, children never mix S (stable) and T (value 2).
Stronger observed pattern: at deviation states, C-status in {U, None}; X is T iff some child S.
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 16

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

lcu_bad = []; lnsa_bad = []; pat_bad = []
dev_count = 0
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        n = len(X)
        bound = None
        for z in range(0, Z_MAX + 1):
            b = max(1, n + z - 1)
            for d in range(1, min(D_MAX, b + 2) + 1):
                v = H(s_ + d, X, z)
                if v == p: continue
                dev_count += 1
                # L-CU
                if z >= 1:
                    cv = H(s_ + d - 1, X, z - 1) if d >= 2 else H(s_, X, z - 1)
                    if cv != u:
                        lcu_bad.append((X, z, d, v, cv, u))
                # children statuses
                hasS = hasT = False
                for Y, kind in children(X):
                    sY = s_ - 1
                    if sY == 0: hasS = True; continue
                    w = z if kind == 'A' else z + 1
                    cvv = H(sY + d, Y, w)
                    pY = sY % 2
                    if cvv == pY: hasS = True
                    elif cvv == 2: hasT = True
                if hasS and hasT:
                    lnsa_bad.append((X, z, d, v))
                # stronger pattern: X is T (v==2) iff child-S present (given deviation)
                if (v == 2) != hasS:
                    pat_bad.append((X, z, d, v, hasS, hasT))

print(f"S_MAX={S_MAX} Z_MAX={Z_MAX} D_MAX={D_MAX} deviation states: {dev_count}")
print(f"L-CU violations: {len(lcu_bad)}", lcu_bad[:8])
print(f"L-NSA violations: {len(lnsa_bad)}", lnsa_bad[:8])
print(f"pattern [X T <=> child-S] violations: {len(pat_bad)}", pat_bad[:8])
