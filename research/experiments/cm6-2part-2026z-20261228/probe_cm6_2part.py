#!/usr/bin/env python3
"""probe_cm6_2part.py - 2-part family (m,1^j) on the c=j-6 line.
R = m+2j+z-6 >= 0. This is the b-boundary of the (m,b,1^j) family
(b-move from b=1 removes the token -> 2-part family), needed for prove_cm6.py.
EMPIRICAL PROBE ONLY."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def classify(m, j, zmax):
    sg = (m + j) % 2
    vals = {}
    for z in range(0, zmax + 1):
        R = m + 2*j + z - 6
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m,) + (1,)*j, reverse=True)), z)
    if not vals:
        return None
    zs = sorted(vals)
    for zstar in [z for z in zs if vals[z] == 2]:
        if all(vals[z] == (2 if z == zstar else ((1 ^ sg) if z < zstar else sg)) for z in zs):
            return ("SANDWICH", zstar)
    if all(vals[z] == sg for z in zs):
        return ("PURE", None)
    for w in zs:
        if vals[w] != 2 or w > 8:
            continue
        for lo in range(0, w + 1):
            ok = True
            for z in zs:
                want = sg if z > w else (2 if (z >= lo and (z - w) % 2 == 0) else 0)
                if vals[z] != want:
                    ok = False; break
            if ok:
                return ("ECHO", (w, lo))
    return ("OTHER", {z: vals[z] for z in zs})

if __name__ == "__main__":
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    jmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    zmax = int(sys.argv[3]) if len(sys.argv) > 3 else 50
    nother = 0
    for m in range(1, mmax + 1):
        line = []
        for j in range(0, jmax + 1):
            r = classify(m, j, zmax)
            if r is None:
                line.append("--"); continue
            t, info = r
            if t == "SANDWICH":
                line.append(f"S{info}")
            elif t == "PURE":
                line.append("P")
            elif t == "ECHO":
                line.append(f"E{info[0]}.{info[1]}")
            else:
                nother += 1
                line.append(f"O:{info}")
        print(f"m={m:3d}: " + " ".join(f"{c:>9s}" for c in line))
    print(f"OTHER count: {nother}")
