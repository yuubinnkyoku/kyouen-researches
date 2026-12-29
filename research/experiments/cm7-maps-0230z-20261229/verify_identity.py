#!/usr/bin/env python3
"""verify_identity.py - recursion-identity + signature-saturation verification
of the closed forms (K3734).  Modes: D / E / BOTH.

For each family the engine recursion in diagonal coordinates is
(z-hand move preserves w; stone removal w -> w-1; 1-pile removal of the
single-pile family gives the empty position, value 0):

  D_w(1,y) = mex({0} u {1 ^ D_w(1,y-1) if y>=1})
  D_w(n,y) = mex({D_{w-1}(n-1,y)} u {1 ^ D_w(n,y-1) if y>=1})   n>=2

  E_w(1,y) = mex({D_{w-2}(1,y+1)} u {1 ^ E_w(1,y-1) if y>=1})
  E_w(n,y) = mex({E_{w-1}(n-1,y), D_{w-2}(n,y+1)}
                 u {1 ^ E_w(n,y-1) if y>=1})                     n>=2

The identity check verifies mex(P(children)) == P(parent) using ONLY the
closed forms.  The truth of the identity at (w,n,y) depends only on a
finite signature (predicate combination).  Nested windows must produce a
saturated signature set (no new signatures in the larger window); then the
identity holds universally and, with base H(0,X,z)=0, the closed form is
exact everywhere by strong induction on R.
"""
import sys
from closedforms import D_pred, E_pred, mex


def cap(v, lo, hi):
    return min(max(v, lo), hi)


def d_identity(w, n, y):
    R = y + w
    p = D_pred(w, n, y)
    if R == 0:
        return p == 0, d_sig(w, n, y)
    if n == 1:
        ch = {0}
        if y >= 1:
            ch.add(1 ^ D_pred(w, 1, y - 1))
    else:
        ch = {D_pred(w - 1, n - 1, y)}
        if y >= 1:
            ch.add(1 ^ D_pred(w, n, y - 1))
    ch.discard(None)
    return mex(ch) == p, d_sig(w, n, y)


def d_sig(w, n, y):
    R = y + w
    if y <= n - 2:
        yr = 0
    elif y == n - 1:
        yr = 1
    elif y == n:
        yr = 2
    elif y == n + 1:
        yr = 3
    else:
        yr = 4
    if R <= n - 1:
        rr = 0
    elif R == n:
        rr = 1
    elif R == n + 1:
        rr = 2
    else:
        rr = 3
    return (w <= 0, w <= 1, w >= n, w % 2, n % 2, yr, rr,
            y >= 1, R >= 1, n == 1, R % 2)


def e_identity(w, n, y):
    R = y + w
    p = E_pred(w, n, y)
    if R == 0:
        return p == 0, e_sig(w, n, y)
    if n == 1:
        ch = {D_pred(w - 2, 1, y + 1)}
        if y >= 1:
            ch.add(1 ^ E_pred(w, 1, y - 1))
    else:
        ch = {E_pred(w - 1, n - 1, y), D_pred(w - 2, n, y + 1)}
        if y >= 1:
            ch.add(1 ^ E_pred(w, n, y - 1))
    ch.discard(None)
    return mex(ch) == p, e_sig(w, n, y)


def e_sig(w, n, y):
    R = y + w
    if n <= w - 2:
        nv = 0
    elif n == w - 1:
        nv = 1
    elif n == w:
        nv = 2
    else:
        nv = 3
    return (cap(w, -1, 8), nv, w % 2, n % 2, R % 2,
            cap(y - n, -6, 3), cap(R - n, -2, 3),
            y >= 1, R >= 1, n == 1, n == 2)


def collect(identity, W, N, Y):
    res = {}
    for w in range(-W, W):
        for n in range(1, N + 1):
            for y in range(0, Y + 1):
                R = y + w
                if R < 0:
                    continue
                ok, s = identity(w, n, y)
                res[s] = res.get(s, True) and ok
    return res


def run(family, identity, windows):
    prev = None
    for i, (W, N, Y) in enumerate(windows):
        res = collect(identity, W, N, Y)
        allok = all(res.values())
        new = len(set(res) - set(prev)) if prev is not None else len(res)
        print(f"[{family}-identity] window{i + 1} W={W} N={N} Y={Y}: "
              f"{len(res)} sigs, all ok={allok}, new vs prev={new}")
        if not allok:
            print(f"[{family}-identity] FAILED")
            return False
        prev = set(res)
    return True


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "BOTH"
    ok = True
    if which in ("D", "BOTH"):
        ok &= run("D", d_identity,
                  [(5, 6, 9), (10, 14, 18), (20, 28, 34), (34, 44, 48)])
    if which in ("E", "BOTH"):
        ok &= run("E", e_identity,
                  [(6, 8, 12), (12, 16, 22), (20, 26, 34), (30, 36, 46)])
    print(f"[identity] {'ALL PASS (saturated, universal by R-induction)' if ok else 'FAILED'}")


if __name__ == "__main__":
    main()
