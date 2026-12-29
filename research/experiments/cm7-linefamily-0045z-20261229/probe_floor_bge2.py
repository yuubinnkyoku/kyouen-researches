#!/usr/bin/env python3
"""probe_floor_bge2.py - t=1 mod 4 line family (m,b,1^j), b>=2: FIT floor structure.

Alive rows (never die, per probe_bge2). Question: does the large-j column
stabilize to FIT@f (three-value form), and does f transfer along
anti-diagonals like the death index does for t=3 mod 4?
Reference floors (b=1, s=t+1=2 mod 4, from K3728/K3731):
  even m': f = s/2 - 2*floor((m'+1)/4)   [K3728 W2]
  odd  m': f = (s-m'+3)/2 (m'=1 mod 4) / (s-m'+1)/2 (m'=3 mod 4)   [K3731]
"""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def rowvals(b, m, j, zmax, t):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - t
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
    return vals

def fit_head(vals, sg):
    """If column matches FIT@f with sign sg, return f, else None."""
    f = None
    for z, v in vals.items():
        if v == 2:
            if f is not None:
                return None  # multiple 2s -> not FIT
            f = z
    if f is None:
        return None
    for z, v in vals.items():
        if z < f and v != (1 ^ sg):
            return None
        if z > f and v != sg:
            return None
    return f

def ref_floor(t, mp):
    s = t + 1
    if mp % 2 == 0:
        return s // 2 - 2 * ((mp + 1) // 4)
    if mp % 4 == 1:
        return (s - mp + 3) // 2
    return (s - mp + 1) // 2

def main():
    zmax = 40
    for t in (5, 9):
        s = t + 1
        print(f"=== t={t} (s={s}) ===")
        for b in range(1, 5):
            out = []
            for m in range(b, b + t + 2):
                heads = []
                for j in (20, 22, 24):
                    vals = rowvals(b, m, j, zmax, t)
                    sg = (m + b + j) % 2
                    h = fit_head(vals, sg)
                    heads.append(h)
                stable = heads[0] is not None and heads[0] == heads[1] == heads[2]
                mp = m + b - 1
                rf = ref_floor(t, mp) if mp <= t + 1 else None
                mark = ""
                if stable:
                    mark = " =ref" if rf == heads[0] else f" ref={rf}"
                else:
                    mark = f" UNSTABLE {heads}"
                out.append(f"m{m}:{heads[0] if stable else '?'}{mark}")
            print(f" b={b}: " + " ".join(out))

if __name__ == "__main__":
    main()
