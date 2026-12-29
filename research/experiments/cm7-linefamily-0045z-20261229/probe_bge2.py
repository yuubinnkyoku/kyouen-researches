#!/usr/bin/env python3
"""probe_bge2.py - K3719 line family (m,b,1^j) for b>=2: correct death index / floor.

Question: K3730 showed b=1 rows never die at t=1 mod 4. Does this hold for b>=2?
And for t=3 mod 4, what is the correct jm(t,b,m) for b>=2?

Row of line c=j-t: cells H(m+b+2j+z-t, (m,b,1^j), z), j=0.., z=0..zmax, R>=0.
A column j is PURE if all its values equal sg=(m+b+j)%2. Row "dies" at jm if
columns jm+1.. are all PURE and jm is the last non-PURE column.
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

def is_pure(b, m, j, vals):
    sg = (m + b + j) % 2
    return all(v == sg for v in vals.values())

def max2z(vals):
    best = None
    for z, v in vals.items():
        if v == 2 and (best is None or z > best):
            best = z
    return best

def row_profile(t, b, m, jcap, zmax, pure_run=4):
    """Scan columns; return (jm_actual or None-if-alive-through-cap, z0, floor_head)."""
    jm = None
    pure_streak = 0
    last_alive_head = None
    for j in range(0, jcap + 1):
        vals = rowvals(b, m, j, zmax, t)
        if not vals:
            continue
        if is_pure(b, m, j, vals):
            pure_streak += 1
        else:
            jm = j
            pure_streak = 0
            last_alive_head = max2z(vals)
        if pure_streak >= pure_run and jm is not None:
            # dead: columns after jm pure for `pure_run` consecutive
            return jm, "DEAD", last_alive_head
    return (jm, "ALIVE-CAP" if jm is not None else "ALL-PURE", last_alive_head)

def main():
    zmax = 50
    jcap = 22
    print(f"probe_bge2: t x b x m row profiles, jcap={jcap}, zmax={zmax}")
    for t in (5, 7, 9, 11, 13):
        print(f"\n=== t={t} ({'1' if t%4==1 else '3'} mod 4) ===")
        for b in range(1, 7):
            rows = []
            for m in range(max(b, 1), b + t + 3):
                jm, status, head = row_profile(t, b, m, jcap, zmax)
                z0v = max2z(rowvals(b, m, 0, zmax, t))
                rows.append((m, jm, status, z0v, head))
            # compact print
            desc = " ".join(
                (f"m{m}:jm={jm if jm is not None else '-'}{'' if status=='DEAD' else '*'}" 
                 for (m, jm, status, h0, h1) in rows))
            print(f" b={b}: {desc}")
    print("\n(* = alive through cap / all-pure; jm=- never non-pure)")

if __name__ == "__main__":
    main()
