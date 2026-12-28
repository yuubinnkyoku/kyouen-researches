#!/usr/bin/env python3
"""L_verify.py - clean verification of the L-framework package (no boundary artifacts).

Package (for all X with s(X)<=S_MAX, all diagonals delta in [-D+2, D-2] so that
children's diagonals delta / delta-1 are also in range):

 (SHAPE)  value at height h on diagonal delta:  h < L -> u;  h == L -> 2 (band-end,
          only if L>=1);  h > L -> p.  [anchor=p: all p; anchor=2: 2 at h=0 then p]
 (REC)    anchor==u  =>  L = 1 + min( min_A L_Y(delta), min_B L_Y(delta-1) - off ),
          off = 1 if delta>=1 else 0.   anchor!=u => L = 0.
 (LIP-A)  A-children: L_Y(delta) in [L_X(delta)-1, L_X(delta)+1].
 (LIP-BZ) B-children, delta>=1: L_Y(delta-1) in [L_X(delta), L_X(delta)+2].
 (LIP-BD) B-children, delta<=0: L_Y(delta-1) in [L_X(delta)-1, L_X(delta)+1].
 (NT)     global no-triple: at every cell (z,d), never child-U & child-S & child-T.
 (NSA')   at cells with Cval==u: never child-S & child-T.
 (C2)     at cells with Cval==2: never child-U.  [== LIP upper bounds]
 (F1)     child-U at (d,w) => child value at (d-1,w-1) == u(Y)  (w>=1,d>=2).
"""
import sys
from collections import Counter
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
D_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 7    # delta in [-(D-2), D-2]
H_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 26

LO = -(D_MAX - 2)
HI = D_MAX - 2

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

def cell(X, delta, h):
    if delta >= 0:
        d, z = delta + h, h
    else:
        d, z = h, h - delta
    return H(sum(X) + d, X, z)

def measure(X, delta):
    """return (L, anchor) with L = u-run length; None if value >=3 seen (BND violation)"""
    s = sum(X); p = s % 2; u = 1 - p
    L = 0
    for h in range(H_MAX):
        v = cell(X, delta, h)
        if v == u:
            L = h + 1
        else:
            break
    return L, cell(X, delta, 0)

Ltab = {}
for s_ in range(0, S_MAX + 1):
    for X in partitions(s_):
        for delta in range(LO, HI + 1):
            Ltab[(X, delta)] = measure(X, delta)

bad = Counter()
examples = {}

def note(tag, tup):
    bad[tag] += 1
    examples.setdefault(tag, []).append(tup)

# SHAPE + REC + LIP
for (X, delta), (L, anchor) in Ltab.items():
    s = sum(X)
    if s == 0:
        continue
    p = s % 2; u = 1 - p
    # SHAPE
    # anchor=p: all cells p (no band). anchor=2: 2 at h=0, then p. anchor=u: u-run, 2 at h=L, p above.
    for h in range(H_MAX):
        v = cell(X, delta, h)
        if h < L:
            if v != u: note('SHAPE-inrun', (X, delta, h, v))
        elif h == L:
            if anchor == u:
                if v != 2: note('SHAPE-bandend', (X, delta, h, v, L, anchor))
            elif anchor == 2:
                if h == 0:
                    if v != 2: note('SHAPE-bandend', (X, delta, h, v, L, anchor))
                else:
                    if v != p: note('SHAPE-above', (X, delta, h, v, L))
            else:  # anchor == p
                if v != p: note('SHAPE-above', (X, delta, h, v, L))
        else:
            if v != p: note('SHAPE-above', (X, delta, h, v, L))
        if bad['SHAPE-inrun'] or bad['SHAPE-bandend'] or bad['SHAPE-above']:
            break
    # REC
    if anchor != u:
        if L != 0: note('REC-anchor', (X, delta, L, anchor))
    else:
        cand = []
        for Y, kind in children(X):
            if sum(Y) == 0:
                cand.append(0)  # empty child: stable forever, L=0
                continue
            key = (Y, delta) if kind == 'A' else (Y, delta - 1)
            if key not in Ltab:
                cand = None; break
            cand.append(Ltab[key][0] - (1 if (kind == 'B' and delta >= 1) else 0))
        if cand is not None:
            pred = 1 + min(cand)
            if pred != L: note('REC', (X, delta, L, pred))
    # LIP
    for Y, kind in children(X):
        if sum(Y) == 0: continue
        key = (Y, delta) if kind == 'A' else (Y, delta - 1)
        if key not in Ltab: continue
        LY = Ltab[key][0]
        if kind == 'A':
            if not (L - 1 <= LY <= L + 1): note('LIP-A', (X, Y, delta, L, LY))
        else:
            if delta >= 1:
                if not (L <= LY <= L + 2): note('LIP-BZ', (X, Y, delta, L, LY))
            else:
                if not (L - 1 <= LY <= L + 1): note('LIP-BD', (X, Y, delta, L, LY))

# NT / NSA' / C2 / F1  (direct value checks, independent of L machinery)
Z_MAX = 10
D_RANGE = 18
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        n = len(X)
        for z in range(0, Z_MAX + 1):
            for d in range(1, D_RANGE + 1):
                v = H(s_ + d, X, z)
                cst = None
                if z >= 1:
                    cv = H(s_ + d - 1, X, z - 1)
                    cst = 'U' if cv == u else ('P' if cv == p else ('T' if cv == 2 else '?'))
                cU = cS = cT = False
                for Y, kind in children(X):
                    sY = s_ - 1
                    if sY == 0:
                        cS = True  # empty child value 0 = p([]); S iff 0==u(X) i.e. s odd; but only X=(1) -> s=1 odd -> S
                        continue
                    pY = sY % 2
                    w = z if kind == 'A' else z + 1
                    cvv = H(sY + d, Y, w)
                    if cvv == pY: cS = True
                    elif cvv == (1 - pY): cU = True
                    elif cvv == 2: cT = True
                if cU and cS and cT: note('NT', (X, z, d, v, cst))
                if cst == 'U' and cS and cT: note('NSA', (X, z, d, v))
                if cst == 'T' and cU: note('C2', (X, z, d, v))
                # F1
                if d >= 2:
                    for Y, kind in children(X):
                        sY = s_ - 1
                        if sY == 0: continue
                        pY = sY % 2
                        w = z if kind == 'A' else z + 1
                        if H(sY + d, Y, w) == (1 - pY) and w >= 1:
                            if H(sY + d - 1, Y, w - 1) != (1 - pY):
                                note('F1', (X, Y, kind, z, d))

print(f"S_MAX={S_MAX} delta in [{LO},{HI}] H_MAX={H_MAX}")
for tag in ['SHAPE-inrun', 'SHAPE-bandend', 'SHAPE-above', 'REC-anchor', 'REC', 'LIP-A', 'LIP-BZ', 'LIP-BD', 'NT', 'NSA', 'C2', 'F1']:
    print(f"  {tag}: {bad[tag]} violations", examples.get(tag, [])[:3])
