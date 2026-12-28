#!/usr/bin/env python3
"""classify_cm6.py - systematic classification of (m,b,1^j) rows on the c=j-6 line.
Row types:
  SANDWICH@z*: 2@z*, 1^sig @ z<z*, sig @ z>z*  (predicted z* = m-b-1-2*floor(j/2))
  PURE: all sig
  ECHO(w,lo): 2 @ {z: lo<=z<=w, z==w mod 2}, 0 @ other z<=w, sig @ z>w
  OTHER: none of the above (print full table)
EMPIRICAL PROBE ONLY."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def classify(b, m, j, zmax):
    sg = (m + b + j) % 2
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2*j + z - 6
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
    if not vals:
        return None
    zs = sorted(vals)
    # sandwich?
    for zstar in [z for z in zs if vals[z] == 2]:
        ok = all(vals[z] == (2 if z == zstar else ((1 ^ sg) if z < zstar else sg)) for z in zs)
        if ok:
            return ("SANDWICH", zstar)
    # pure?
    if all(vals[z] == sg for z in zs):
        return ("PURE", None)
    # echo(w, lo)?
    for w in zs:
        if vals[w] != 2 or w > 8:
            continue
        for lo in range(0, w + 1):
            ok = True
            for z in zs:
                if z > w:
                    want = sg
                elif z >= lo and (z - w) % 2 == 0:
                    want = 2
                else:
                    want = 0
                if vals[z] != want:
                    ok = False
                    break
            if ok:
                return ("ECHO", (w, lo))
    return ("OTHER", {z: vals[z] for z in zs})

if __name__ == "__main__":
    bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    jmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    zmax = int(sys.argv[4]) if len(sys.argv) > 4 else 50
    nother = 0
    for b in range(1, bmax + 1):
        print(f"### b={b}")
        for m in range(max(b, 2), mmax + 1):
            line = []
            for j in range(0, jmax + 1):
                r = classify(b, m, j, zmax)
                if r is None:
                    line.append("--")
                    continue
                t, info = r
                if t == "SANDWICH":
                    pred = m - b - 1 - 2*(j//2)
                    mark = "" if pred == info else f"!PRED{pred}"
                    line.append(f"S{info}{mark}")
                elif t == "PURE":
                    line.append("P")
                elif t == "ECHO":
                    line.append(f"E{info[0]}.{info[1]}")
                else:
                    nother += 1
                    line.append(f"OTHER{j}:{info}")
            print(f"m={m:3d}: " + " ".join(f"{c:>8s}" for c in line))
    print(f"OTHER count: {nother}")
