#!/usr/bin/env python3
"""ell.py - band framework with unified eff-conventions + BE3 route census.

Conventions (per position W, diagonal delta):
  anchor cell: type D (delta<=0): (d=0, z=-delta); type Z (delta>=1): (d=delta, z=0).
  value at height h: v_W(h) = H(s(W)+d_h, W, z_h) where type D: (d_h,z_h)=(h, h-delta);
  type Z: (d_h,z_h)=(h+delta, h).
  ell_W(delta) := the last height h >= 0 with v_W(h) != p(W), or -1 if none:
     anchor-u: ell = L (band-end, first child-S height; values u below, 2 at L, p above)
     anchor-2: ell = 0
     anchor-p: ell = -1
  eff of child V in parent P at slot: first parent-height h with V's slot value = p(V):
     A-child: slot (d_h, z_h) -> V's diagonal delta, height h: eff = ell_V(delta)
     B-child: slot (d_h, z_h+1) -> V's diagonal delta-1, height h (type D) / h+1 (type Z):
        child-S at h iff V's value at that cell = p(V) iff (height) > ell_V(delta-1)
        type D: eff = ell_V(delta-1); type Z: eff = ell_V(delta-1) - 1
  Recursion (proven): L_P = 1 + min over children of eff  (first child-S height >= 1)
  BE3 claim: no child V of P has eff_P(V) = ell_P(delta) when ell_P >= 1 (child-T at band-end).
"""
from engine import H, partitions

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)), 'A', x)
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B', 1)

def cell(W, delta, h):
    s = sum(W)
    if delta <= 0:
        return H(s + h, W, h - delta)
    else:
        return H(s + h + delta, W, h)

def anchor_val(W, delta):
    return cell(W, delta, 0)

def ell(W, delta, HMAX=40):
    """unified ell with conventions; returns (ell, kind) kind in {'u','2','p'}"""
    pW = sum(W) % 2
    a = anchor_val(W, delta)
    if a == 1 - pW:
        # anchor-u: find first child-S height
        for h in range(1, HMAX + 1):
            if childS_at(W, delta, h):
                return h, 'u'
        return None, 'u'   # no band in range
    elif a == 2:
        return 0, '2'
    else:
        return -1, 'p'

def childS_at(W, delta, h):
    s_ = sum(W); u = 1 - s_ % 2
    for V, kind, tok in children(W):
        sV = s_ - 1
        if sV == 0:
            if 0 == u: return True
            continue
        pV = sV % 2
        if kind == 'A':
            if cell(V, delta, h) == pV: return True
        else:
            # B-child slot: type D: (h, h-delta+1) -> V diagonal delta-1 height h
            #               type Z: (h+delta, h+1) -> V diagonal delta-1 height h+1
            if delta <= 0:
                if cell(V, delta - 1, h) == pV: return True
            else:
                if cell(V, delta - 1, h + 1) == pV: return True
    return False

def eff(V, kind, P_delta, pP):
    """eff of child V of parent with diagonal P_delta; pP = p(parent)."""
    if kind == 'A':
        e, k = ell(V, P_delta)
    else:
        e, k = ell(V, P_delta - 1)
        if P_delta >= 1:
            e = e - 1
    return e

def dec(X, x):
    """decrement one copy of token x in X"""
    L = list(X)
    i = L.index(x)
    L[i] = x - 1
    return tuple(sorted(L, reverse=True))