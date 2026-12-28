#!/usr/bin/env python3
"""probe_cm4c.py - catalog the c=j-4 anomaly rows: spike set S (v=2 positions),
filler value below/between spikes, suffix value. Grid b<=4, m<=18, j<=12, z<=30."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def main():
    bmax, mmax, jmax, zmax = 4, 18, 12, 30
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                sg = (m + b + j) % 2
                vals = {}
                for z in range(0, zmax + 1):
                    R = m + b + 2*j + z - 4
                    if R < 0: continue
                    vals[z] = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
                if not vals: continue
                if all(v == sg for v in vals.values()): continue
                # fit?
                fit = False
                for zstar in [z for z in vals if vals[z] == 2]:
                    if all(v == (2 if z == zstar else ((1^sg) if z < zstar else sg)) for z, v in vals.items()):
                        fit = True; break
                if fit: continue
                S = sorted(z for z in vals if vals[z] == 2)
                below = [vals[z] for z in sorted(vals) if z < S[0]]
                between = [vals[z] for z in sorted(vals) if S[0] < z < S[-1]]
                suffix = [vals[z] for z in sorted(vals) if z > S[-1]]
                def desc(vs):
                    if not vs: return "-"
                    u = sorted(set(vs))
                    return ",".join(str(x) for x in u)
                print(f"b={b} m={m} j={j} sig={sg} S={S} below={desc(below)} between={desc(between)} suffix={desc(suffix)}")

if __name__ == "__main__":
    main()
