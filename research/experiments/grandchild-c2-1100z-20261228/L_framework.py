#!/usr/bin/env python3
"""L_framework.py - the L-array (u-run length per diagonal) and its laws.

Diagonal delta = d - z of the array A_X(d,z) = H(s+d, X, z)  (d>=0; d=0 in-domain column).
Cells: delta>=0: (delta+k, k), k>=0 (anchor (delta,0), z=0 layer);
       delta<0:  (k, k-delta), k>=0 (anchor (0,-delta), in-domain column).
L_X(delta) := length of the consecutive u(X)-run from the anchor (0 if anchor != u).

Shape claim (given DC): value at height h:  h < L -> u; h == L -> 2; h > L -> p.

Experiments:
  X1: verify shape claim from raw values (all X, delta range).
  X2: verify L-recursion: anchor==u => L = 1 + min(min_A L_Y(delta), min_B L_Y(delta-1) - (1 if delta>=1 else 0)).
  X3: C2 in L-language: L_X(delta)=h-1 (band-end at h-1) => all children L <= h_Y.
      Equivalently test spread: max_A L_Y(delta) - min_A L_Y(delta) <= ? and relation to L_X.
  X4: Lipschitz: |L_Y(delta) - L_X(delta)| <= 1 for A-children; B-children on delta-1.
  X5: direct formula search for L_X(delta).
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
DELTA_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8   # |delta| <= DELTA_MAX
H_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 30       # height range for run measurement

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
    """value of X's cell at height h on diagonal delta"""
    if delta >= 0:
        d, z = delta + h, h
    else:
        d, z = h, h - delta
    return H(sum(X) + d, X, z)

def L_run(X, delta):
    """u-run length from anchor; also returns anchor value and shape-check data"""
    s = sum(X); p = s % 2; u = 1 - p
    L = 0
    h = 0
    while h < H_MAX:
        v = cell(X, delta, h)
        if v == u:
            L = h + 1
        elif v == p or v == 2:
            break
        else:
            return None, v, None  # value >= 3: BND violation!
        h += 1
    anchor = cell(X, delta, 0)
    return L, anchor, (L, anchor)

# ---------- compute L for all X, delta ----------
Ltab = {}   # (X, delta) -> (L, anchor)
for s_ in range(0, S_MAX + 1):
    for X in partitions(s_):
        for delta in range(-DELTA_MAX, DELTA_MAX + 1):
            L, anchor, _ = L_run(X, delta)
            Ltab[(X, delta)] = (L, anchor)

# ---------- X1: shape claim ----------
x1_bad = []
for (X, delta), (L, anchor) in Ltab.items():
    s = sum(X); p = s % 2; u = 1 - p
    for h in range(0, H_MAX):
        v = cell(X, delta, h)
        expect = u if h < L else (2 if h == L else p)
        if h < L and v != u:
            x1_bad.append((X, delta, h, v, 'in-run not u')); break
        if h == L and v not in (2, u):
            # band-end should be 2; but if run continues beyond H_MAX we mis-measured; skip
            if v != 2: x1_bad.append((X, delta, h, v, 'band-end not 2')); break
        if h > L and v != p:
            x1_bad.append((X, delta, h, v, 'above-band not p')); break
print("X1 shape violations:", len(x1_bad), x1_bad[:8])

# ---------- X2: L-recursion ----------
x2_bad = []
x2_check = 0
for (X, delta), (L, anchor) in Ltab.items():
    if sum(X) == 0: continue
    s = sum(X); p = s % 2; u = 1 - p
    if anchor != u:
        if L != 0: x2_bad.append((X, delta, L, anchor, 'anchor!=u but L>0'))
        continue
    # anchor == u: L = 1 + min(min_A L_Y(delta), min_B L_Y(delta-1) - (1 if delta>=1 else 0))
    vals = {'A': [], 'B': []}
    for Y, kind in children(X):
        if sum(Y) == 0:
            # empty child: value 0 always; L of empty multiset on any diagonal:
            vals[kind].append(Ltab[(Y, delta if kind == 'A' else delta - 1)][0])
            continue
        key = (Y, delta) if kind == 'A' else (Y, delta - 1)
        if key not in Ltab: continue
        vals[kind].append(Ltab[key][0])
    cand = []
    if vals['A']: cand.append(min(vals['A']))
    if vals['B']:
        mb = min(vals['B']) - (1 if delta >= 1 else 0)
        cand.append(mb)
    if not cand:
        pred = None  # X=(1): only B-child empty; empty multiset L: anchor H(0,[],z')=0=p([])=u? p([])=0, u([])=1; anchor value 0 != u -> L=0
        pred = 1 + 0  # min over empty child L=0? handle: empty child is always stable (value 0), never S? hmm
    else:
        pred = 1 + min(cand)
    x2_check += 1
    if pred != L:
        x2_bad.append((X, delta, L, pred, vals))
print("X2 recursion: checked", x2_check, "violations:", len(x2_bad), x2_bad[:10])

# ---------- X3/X4: spread & Lipschitz ----------
x4_spread_A = []
x4_spread_B = []
lip_A_bad = []
lip_B_bad = []
for (X, delta), (L, anchor) in Ltab.items():
    if sum(X) == 0: continue
    for Y, kind in children(X):
        if sum(Y) == 0: continue
        key = (Y, delta) if kind == 'A' else (Y, delta - 1)
        if key not in Ltab: continue
        LY = Ltab[key][0]
        if kind == 'A':
            x4_spread_A.append(LY - L)
            if abs(LY - L) > 1: lip_A_bad.append((X, Y, delta, L, LY))
        else:
            x4_spread_B.append(LY - L)
            if abs(LY - L + (1 if delta >= 1 else 0)) > 1: lip_B_bad.append((X, Y, delta, L, LY))
from collections import Counter
print("X4 A-children L diff (L_Y - L_X) histogram:", dict(Counter(x4_spread_A)))
print("X4 B-children L diff (L_Y - L_X) histogram:", dict(Counter(x4_spread_B)))
print("X4 Lipschitz |A diff|<=1 violations:", len(lip_A_bad), lip_A_bad[:8])
print("X4 Lipschitz |B diff - offset|<=1 violations:", len(lip_B_bad), lip_B_bad[:8])

# ---------- X5: formula search ----------
# print L table for small X to eyeball
print("X5 L-table samples (X: delta -> L for delta in [-4..6]):")
for s_ in range(1, min(S_MAX, 10) + 1):
    for X in partitions(s_):
        if s_ >= 8 and X not in [(s_,), (1,)*s_, (2, 1)*(s_//3)]: continue
        row = []
        for delta in range(-4, 7):
            if (X, delta) in Ltab:
                row.append(f"{delta}:{Ltab[(X,delta)][0]}")
        print("   ", X, " ".join(row))
