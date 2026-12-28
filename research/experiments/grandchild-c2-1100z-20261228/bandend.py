#!/usr/bin/env python3
"""bandend.py - band-end characterization audit.

Definitions (per anchor-u diagonal delta of X, heights h = deficit d for type D,
h = z for type Z; anchor at h=0):
  L_X(delta) := first height h >= 1 with child-S at h (child value = p(child) = u(X)).
Claims to verify (shape theorem, all cells):
  BE1: values at heights 1..L-1 are u(X)  (no child-S below L by definition; value = u)
  BE2: child-S exists at h = L (by definition) and Cval = u there (in-band below)
  BE3: value at h = L is 2  (i.e. no child-T at band-end)   [the open cell, empirical]
  BE4: values at h > L are p(X) (above-band stability: C2 at L+1... via DC/CB)
  BE5: v >= 3 anywhere implies it is at a band-end height with child-T (should never occur; census)
  BE6: anchor-2 diagonals: value 2 at anchor, p above (C2)
  BE7: anchor-p diagonals: p everywhere
Also: no child-S at any in-band non-band-end cell (tautological given L def, but check
      that "first child-S height" is well-defined and matches the u-run length).
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
H_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 14

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

def cell(X, z, d):
    return H(len(X) and sum(X) + d, X, z)

bad = {k: [] for k in ['BE1','BE2','BE3','BE4','BE5','BE6','BE7','LDEF']}
stats = {'anchor_u': 0, 'anchor_2': 0, 'anchor_p': 0, 'bandends': 0}
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        # child values at (z, d) slots: A at (z,d), B at (z+1,d)
        def childS(z, d):
            for Y, kind in children(X):
                sY = s_ - 1
                if sY == 0:
                    if 0 == u: return True
                    continue
                pY = sY % 2
                w = z if kind == 'A' else z + 1
                if H(sY + d, Y, w) == pY: return True
            return False
        def childT(z, d):
            for Y, kind in children(X):
                sY = s_ - 1
                if sY == 0: continue
                w = z if kind == 'A' else z + 1
                if H(sY + d, Y, w) == 2: return True
            return False
        # diagonals: delta = d - z. For each delta, walk heights.
        # type D (delta <= 0): anchor (0, -delta), height h = d, z = h - delta.
        # type Z (delta >= 1): anchor (delta, 0) [out-of-domain start], height h = z, d = h + delta.
        for delta in range(-6, 7):
            if delta <= 0:
                anchor = H(s_, X, -delta)
                cells = [(h, h - delta) for h in range(0, H_MAX + 1)]  # (h, z); d = h
            else:
                anchor = H(s_ + delta, X, 0)
                cells = [(h, h) for h in range(0, H_MAX + 1)]  # z = h; d = h + delta
            if anchor == u:
                stats['anchor_u'] += 1
                # find L = first h >= 1 with child-S
                L = None
                for h, z in cells[1:]:
                    d = h if delta <= 0 else h + delta
                    if childS(z, d): L = h; break
                if L is None: continue
                stats['bandends'] += 1
                for h, z in cells[1:]:
                    d = h if delta <= 0 else h + delta
                    v = H(s_ + d, X, z)
                    if h < L:
                        if v != u: bad['BE1'].append((X, delta, h, v))
                    elif h == L:
                        if not childS(z, d): bad['BE2'].append((X, delta, h, 'noS'))
                        # Cval = value at h-1
                        vbelow = H(s_ + (d - 1), X, z - 1) if z >= 1 else None
                        if vbelow != u: bad['BE2'].append((X, delta, h, 'Cval', vbelow))
                        if v != 2: bad['BE3'].append((X, delta, h, v))
                        if childT(z, d): bad['BE3'].append((X, delta, h, 'childT!'))
                    else:
                        if v != p: bad['BE4'].append((X, delta, h, v))
                    if v >= 3: bad['BE5'].append((X, delta, h, v))
            elif anchor == 2:
                stats['anchor_2'] += 1
                for h, z in cells:
                    d = h if delta <= 0 else h + delta
                    v = H(s_ + d, X, z)
                    if h == 0:
                        if v != 2: bad['BE6'].append((X, delta, 0, v))
                    else:
                        if v != p: bad['BE6'].append((X, delta, h, v))
                    if v >= 3: bad['BE5'].append((X, delta, h, v))
            else:
                stats['anchor_p'] += 1
                for h, z in cells:
                    d = h if delta <= 0 else h + delta
                    v = H(s_ + d, X, z)
                    if v != p: bad['BE7'].append((X, delta, h, v))
                    if v >= 3: bad['BE5'].append((X, delta, h, v))

print(f"bandend S_MAX={S_MAX} H_MAX={H_MAX} deltas -6..6")
print(f"  anchors: u={stats['anchor_u']} 2={stats['anchor_2']} p={stats['anchor_p']}  band-ends found={stats['bandends']}")
for k in ['BE1','BE2','BE3','BE4','BE5','BE6','BE7']:
    print(f"  {k}: BAD {len(bad[k])}", bad[k][:4])
