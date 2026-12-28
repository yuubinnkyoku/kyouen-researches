#!/usr/bin/env python3
"""probe_cm3b.py - (m,b,1^j) on the c=j-3 line, FULL z>=0 domain (no d>=1
restriction), matching the master-theorem series convention (K3687/88/89).

C_b(m,j,z) = H(m+b+2j+z-3, (m,b,1^j), z), z >= 0, R >= 0.
Fit sandwich: 2 @ z=z*, 1^sig below, sig above (sig = (m+b+j) mod 2).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def probe(b, mmax, jmax, zmax, out):
    for m in range(max(b, 2), mmax + 1):
        for j in range(0, jmax + 1):
            s = m + b + j
            sg = s % 2
            vals = {}
            for z in range(0, zmax + 1):
                R = m + b + 2*j + z - 3
                if R < 0:
                    continue
                vals[z] = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
            if not vals:
                continue
            zs = sorted(vals)
            fit_z = None
            for zstar in [z for z in zs if vals[z] == 2]:
                ok = True
                for z in zs:
                    want = 2 if z == zstar else ((1 ^ sg) if z < zstar else sg)
                    if vals[z] != want:
                        ok = False
                        break
                if ok:
                    fit_z = zstar
                    break
            table = " ".join(f"z{z}={vals[z]}" for z in zs)
            if fit_z is None:
                pure = all(vals[z] == sg for z in zs)
                tag = "PURE" if pure else "ANOMALY"
                out.append(f"  b={b} m={m} j={j} sig={sg}: {tag}  {table}")
            else:
                out.append(f"  b={b} m={m} j={j} sig={sg}: z*={fit_z}  {table}")

if __name__ == "__main__":
    b = int(sys.argv[1]); mmax = int(sys.argv[2]); jmax = int(sys.argv[3]); zmax = int(sys.argv[4])
    out = [f"### b={b} (full z>=0 domain)"]
    probe(b, mmax, jmax, zmax, out)
    txt = "\n".join(out)
    with open(f"probe_b{b}_full.txt", "w") as f:
        f.write(txt + "\n")
    nfit = sum(1 for l in out if "z*=" in l)
    nanom = sum(1 for l in out if "ANOMALY" in l)
    npure = sum(1 for l in out if "PURE" in l)
    print(f"b={b}: rows fit={nfit} pure={npure} anomaly={nanom}")
    for l in out:
        if "ANOMALY" in l:
            print(l)
