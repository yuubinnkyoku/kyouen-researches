#!/usr/bin/env python3
"""probe_cm7.py - exploration of (m,b,1^j) on the c=j-7 line (EMPIRICAL).
Cell: H(m+b+2j+z-7, (m,b,1^j), z). Row classification: PURE / FIT@w /
ECHO(w,lo) / OTHER. Looking for: alive band shape, z* law, j-plateau."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def rowvals(b, m, j, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2*j + z - 7
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
    return vals

def classify(b, m, j, zmax):
    sg = (m + b + j) % 2
    vals = rowvals(b, m, j, zmax)
    if not vals:
        return None
    zs = sorted(vals)
    for zstar in [z for z in zs if vals[z] == 2]:
        if all(vals[z] == (2 if z == zstar else ((1 ^ sg) if z < zstar else sg)) for z in zs):
            return ("FIT", zstar)
    if all(vals[z] == sg for z in zs):
        return ("PURE", None)
    for w in zs:
        if vals[w] != 2 or w > 12:
            continue
        for lo in range(0, w + 1):
            ok = True
            for z in zs:
                if z > w: want = sg
                elif z >= lo and (z - w) % 2 == 0: want = 2
                else: want = 0
                if vals[z] != want:
                    ok = False; break
            if ok:
                return ("ECHO", (w, lo))
    return ("OTHER", {z: vals[z] for z in zs})

if __name__ == "__main__":
    bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 22
    jmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    zmax = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    nother = 0
    for b in range(1, bmax + 1):
        print(f"### b={b}")
        for m in range(max(b, 2), mmax + 1):
            line = []
            for j in range(0, jmax + 1):
                r = classify(b, m, j, zmax)
                if r is None:
                    line.append("--"); continue
                t, info = r
                if t == "FIT": line.append(f"F{info}")
                elif t == "PURE": line.append("P")
                elif t == "ECHO": line.append(f"E{info[0]}.{info[1]}")
                else:
                    nother += 1; line.append(f"O{j}:{info}")
            print(f"m={m:3d}: " + " ".join(f"{c:>7s}" for c in line))
    print(f"OTHER count: {nother}")
