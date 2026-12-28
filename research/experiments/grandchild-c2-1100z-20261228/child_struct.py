#!/usr/bin/env python3
"""child_struct.py - child-status configuration census for proving C2 and L-NSA.

Framework (values in {p,u,2} assumed below by BND audit):
  cell (X,z,d): S = child-values(A: slot z, B: slot z+1, deficit d) + C-entry(1 XOR A(d-1,z-1)).
  child-S: A_Y(d,w) = p(Y) = u(X)   [child stable]
  child-U: A_Y(d,w) = u(Y) = p(X)   [child deviates with value u]
  child-T: A_Y(d,w) = 2             [child deviates with value 2]
  C-status of the cell below: U if A(d-1,z-1)=u(X), P if =p(X), T if =2, None if z=0.

C2 target: C-status T => no child-U.
L-NSA' target: C-status U => not (child-S and child-T).
Extra: value-2 characterization: v=2 <=> (child-U or C-U) and (child-S or C-P...) etc.

Censuses:
  C1: (C-status, child-status-multiset, v) cross-tab over all cells (d>=1).
  C2: at cells with C-status T: does any child-U occur? (C2 check, per d)
  C3: at cells with C-status U: S/T mixing? and value distribution by child config.
  C4: child-S upward monotonicity along diagonal: child-S at (d-1,w-1) => child-S at (d,w)?
  C5: child-U downward: child-U at (d,w) => child-U at (d-1,w-1)? (Fact 1; needs w>=1,d>=2)
  C6: child-T downward: child-T at (d,w) => ? at (d-1,w-1).
  C7: at 2-cells (v=2): child config decomposition (child-U vs C-U source of p in S).
"""
import sys
from collections import Counter
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 12

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

def A(X, d, z):
    return H(sum(X) + d, X, z)

c1 = Counter()
c2_bad = []      # C-status T with child-U
c3_bad = []      # C-status U with child-S and child-T
c4_bad = []      # child-S not upward-monotone
c4_cnt = 0
c5_bad = []      # child-U not downward
c5_cnt = 0
c6 = Counter()   # child-T at (d,w) => status at (d-1,w-1)
c7 = Counter()    # at v=2 cells: (source of p in S, child config)

for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        n = len(X)
        for z in range(0, Z_MAX + 1):
            for d in range(1, D_MAX + 1):
                v = A(X, d, z)
                # C-status
                if z >= 1:
                    cv = A(X, d - 1, z - 1)
                    cst = 'U' if cv == u else ('P' if cv == p else ('T' if cv == 2 else '?'))
                else:
                    cst = None
                # child statuses at deficit d
                stats = []
                childU = childS = childT = False
                for Y, kind in children(X):
                    sY = s_ - 1
                    if sY == 0:
                        stats.append(('S', Y, kind, z)); childS = True  # empty child: value 0; 0=u(X) iff s odd; handled as S/U below
                        continue
                    pY = sY % 2
                    w = z if kind == 'A' else z + 1
                    cvv = A(Y, d, w)
                    if cvv == pY:
                        st = 'S'; childS = True
                    elif cvv == (1 - pY):
                        st = 'U'; childU = True
                    elif cvv == 2:
                        st = 'T'; childT = True
                    else:
                        st = '?'
                    stats.append((st, Y, kind, w))
                cfg = ''.join(sorted(st for st, *_ in stats))
                c1[(cst, cfg, v)] += 1
                # C2 check
                if cst == 'T' and childU:
                    c2_bad.append((X, z, d, v, cfg))
                # L-NSA' check
                if cst == 'U' and childS and childT:
                    c3_bad.append((X, z, d, v, cfg))
                # C4: child-S upward: child-S at (d-1, w-1) => child-S at (d, w)?
                # C5: child-U downward
                if d >= 2:
                    for (st, Y, kind, w) in stats:
                        if w >= 1:
                            below = A(Y, d - 1, w - 1)
                            pY = (s_ - 1) % 2
                            if st == 'S':
                                c4_cnt += 1
                                if below != pY:
                                    c4_bad.append((X, Y, kind, z, d, below, pY))
                            if st == 'U':
                                c5_cnt += 1
                                if below != (1 - pY):
                                    c5_bad.append((X, Y, kind, z, d, below, 1 - pY))
                            if st == 'T':
                                c6[('T-below', below)] += 1
                # C7: v=2 decomposition
                if v == 2:
                    # p in S from child-U or C-U; u in S from child-S (C-P impossible: CB)
                    src = 'CU' if childU else (('C-U' if cst == 'U' else '??'))
                    c7[(src, cst, cfg)] += 1

print("C1 cross-tab (C-status, child-cfg, v): count  [cfg: sorted child statuses, E=empty-child as S]")
for k, cnt in sorted(c1.items(), key=lambda kv: (str(kv[0]), kv[1])):
    print("   ", k, cnt)
print("C2 (C-status T + child-U) violations:", len(c2_bad), c2_bad[:8])
print("C3 (C-status U + childS&childT) violations:", len(c3_bad), c3_bad[:8])
print("C4 child-S upward-monotone along diagonal: checked", c4_cnt, "violations:", len(c4_bad), c4_bad[:8])
print("C5 child-U downward (Fact 1): checked", c5_cnt, "violations:", len(c5_bad), c5_bad[:8])
print("C6 child-T: status one step down:", dict(c6))
print("C7 v=2 decomposition (p-source, C-status, cfg):")
for k, cnt in sorted(c7.items(), key=lambda kv: (str(kv[0]), kv[1])):
    print("   ", k, cnt)
