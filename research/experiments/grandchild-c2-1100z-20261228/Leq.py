#!/usr/bin/env python3
"""Leq.py - why no child-T at band-end? Test L-value relations between X and children.

For anchor-u diagonals delta of X with band L_X(delta) (first child-S height):
  A-child Y:  child-T at X's band-end  <=> L_Y(delta) = L_X(delta)
  B-child Y (type D, delta<=0): child-T <=> L_Y(delta-1) = L_X(delta)
  B-child Y (type Z, delta>=1): child-T <=> L_Y(delta-1) = L_X(delta) + 1
Census: how often do these equalities occur (they should be 0 = BE3)?
Also census the general relation: L_child vs L_X - 1 (binding/S-child), L_X (T), other.
And: does L_Y(delta) = L_X(delta) EVER occur for A-children (any height, not just band-end)?
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
H_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

def bandL(X, delta):
    """first child-S height on anchor-u diagonal delta, else None."""
    s_ = sum(X); u = 1 - s_ % 2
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
    if delta <= 0:
        anchor = H(s_, X, -delta)
        if anchor != u: return None
        for h in range(1, H_MAX + 1):
            if childS(h - delta, h): return h
    else:
        anchor = H(s_ + delta, X, 0)
        if anchor != u: return None
        for h in range(1, H_MAX + 1):
            if childS(h, h + delta): return h
    return None

eqT = {'A': 0, 'BD': 0, 'BZ': 0}
eqAny = {'A': 0, 'BD': 0, 'BZ': 0}   # L equality anywhere (not just at band-end)
hist = {'A': {}, 'BD': {}, 'BZ': {}}
for s_ in range(2, S_MAX + 1):
    for X in partitions(s_):
        for delta in range(-5, 6):
            LX = bandL(X, delta)
            if LX is None: continue
            for Y, kind in children(X):
                sY = s_ - 1
                if sY == 0: continue
                if kind == 'A':
                    LY = bandL(Y, delta)
                    if LY is None: continue
                    dLY = LY - LX
                    hist['A'][dLY] = hist['A'].get(dLY, 0) + 1
                    if LY == LX:
                        eqAny['A'] += 1
                else:
                    d2 = delta - 1
                    if d2 < -5 or d2 > 5: continue
                    LY = bandL(Y, d2)
                    if LY is None: continue
                    if delta <= 0:
                        dLY = LY - LX
                        hist['BD'][dLY] = hist['BD'].get(dLY, 0) + 1
                        if LY == LX: eqAny['BD'] += 1
                    else:
                        dLY = LY - LX - 1
                        hist['BZ'][dLY] = hist['BZ'].get(dLY, 0) + 1
                        if LY == LX + 1: eqAny['BZ'] += 1
print(f"Leq S_MAX={S_MAX} H_MAX={H_MAX} deltas -5..5")
print(f"  L_child == L_X (T-config, A-children): {eqAny['A']}")
print(f"  L_child == L_X (T-config, B type D):    {eqAny['BD']}")
print(f"  L_child == L_X+1 (T-config, B type Z):  {eqAny['BZ']}")
for k in ['A', 'BD', 'BZ']:
    items = sorted(hist[k].items())
    print(f"  hist {k} (L_child - L_X{' -1' if k=='BZ' else ''}): {items[:14]}")
