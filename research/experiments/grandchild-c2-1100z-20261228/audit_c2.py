#!/usr/bin/env python3
"""audit_c2.py - final audit for the grandchild-theorem session (C2/DC/BND-reduction).

Checks (all values, direct from engine):
 T-DC :  deviation at (X,z,d)  <=>  A_X(d-1,z-1) == u(X)   [z>=1,d>=1]  (both directions)
 T-C2 :  A_X(d-1,z-1) == 2  =>  A_X(d,z) == p(X)                       (grandchild theorem)
 T-CB :  A_X(d-1,z-1) == p(X) => A_X(d,z) == p(X)
 T-F1 :  child-U at (X,z,d) => child value at (d-1,w-1) == u(Y)        (w>=1)
 T-LNSA: at deviation cells, never (child-S and child-T)
 T-NT0 : at z=0 deviation cells, never (child-S and child-T)  (= L-NSA instance; with child-U present)
 T-BND :  all values <= 2 (out-of-domain)
 T-E0E1: s even => H(s,X,z) != 2 for all z (in-domain anchor never 2)  [d=1 C2 case input]
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 11
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 14

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

bad = {k: [] for k in ['DC', 'DCfwd', 'DCback', 'C2', 'CB', 'F1', 'LNSA', 'NT0', 'BND', 'E0E1']}
counts = {k: 0 for k in bad}
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        n = len(X)
        # E0E1: s even => in-domain column at R=s never 2
        if s_ % 2 == 0:
            for z in range(0, Z_MAX + 2):
                if H(s_, X, z) == 2:
                    bad['E0E1'].append((X, z))
        for z in range(0, Z_MAX + 1):
            for d in range(1, D_MAX + 1):
                v = H(s_ + d, X, z)
                counts['BND'] += 1
                if v > 2: bad['BND'].append((X, z, d, v))
                if z >= 1:
                    cv = H(s_ + d - 1, X, z - 1)
                    dev = (v != p)
                    # DC both directions
                    if dev:
                        counts['DCfwd'] += 1
                        if cv != u: bad['DCfwd'].append((X, z, d, v, cv))
                        if cv == 2: bad['C2'].append((X, z, d, v))
                        if cv == p: bad['CB'].append((X, z, d, v))
                    else:
                        if cv == u:
                            counts['DCback'] += 1
                            bad['DCback'].append((X, z, d, v))
                    if cv == 2:
                        counts['C2'] += 0  # counted above when dev; here test conclusion:
                        if v != p: bad['C2'].append((X, z, d, v, 'C2hypo'))
                    if cv == p and v != p:
                        bad['CB'].append((X, z, d, v, 'CBhypo'))
                # children statuses
                cU = cS = cT = False
                for Y, kind in children(X):
                    sY = s_ - 1
                    if sY == 0:
                        cS = cS or (0 == u)  # empty child value 0; S iff 0==u(X)
                        continue
                    pY = sY % 2
                    w = z if kind == 'A' else z + 1
                    cvv = H(sY + d, Y, w)
                    if cvv == pY: cS = True
                    elif cvv == (1 - pY): cU = True
                    elif cvv == 2: cT = True
                    # F1
                    if cvv == (1 - pY) and w >= 1:
                        counts['F1'] += 1
                        if H(sY + d - 1, Y, w - 1) != (1 - pY):
                            bad['F1'].append((X, Y, kind, z, d))
                if v != p:  # deviation cell
                    if cS and cT:
                        bad['LNSA'].append((X, z, d, v))
                        if z == 0: bad['NT0'].append((X, z, d, v))
                    counts['LNSA'] += 1

print(f"audit_c2 S_MAX={S_MAX} Z_MAX={Z_MAX} D_MAX={D_MAX}")
print(f"  BND: {counts['BND']} cells checked, violations {len(bad['BND'])}", bad['BND'][:4])
print(f"  DCfwd (deviation => C=u): {counts['DCfwd']} checked, BAD {len(bad['DCfwd'])}", bad['DCfwd'][:4])
print(f"  DCback (C=u => deviation): BAD {len(bad['DCback'])}", bad['DCback'][:4])
print(f"  C2 (C=2 => stable): BAD {len(bad['C2'])}", bad['C2'][:4])
print(f"  CB (C=p => stable): BAD {len(bad['CB'])}", bad['CB'][:4])
print(f"  F1 (child-U downward): {counts['F1']} checked, BAD {len(bad['F1'])}", bad['F1'][:4])
print(f"  L-NSA (no S/T mix at deviations): {counts['LNSA']} deviation cells, BAD {len(bad['LNSA'])}", bad['LNSA'][:4])
print(f"  NT0 (z=0 instance): BAD {len(bad['NT0'])}", bad['NT0'][:4])
print(f"  E0E1 (s even => anchor never 2): BAD {len(bad['E0E1'])}", bad['E0E1'][:4])
