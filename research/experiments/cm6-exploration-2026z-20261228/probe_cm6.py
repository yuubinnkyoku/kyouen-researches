#!/usr/bin/env python3
"""probe_cm6.py - (m,b,1^j) on the c=j-6 line (s=6, EVEN -> non-collapse predicted
by K3694 observation A: z* m-slope alternates +1/-1 with s parity).
C_b(m,j,z) = H(m+b+2j+z-6, (m,b,1^j), z), z >= 0, R >= 0.
Fit sandwich: 2 @ z=z*, 1^sig below, sig above (sig = (m+b+j) mod 2).
Report every row: fit / PURE / ANOMALY (with full table).
EMPIRICAL PROBE ONLY - no proof claims."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def probe(b, mmax, jmax, zmax, out):
    for m in range(max(b, 2), mmax + 1):
        for j in range(0, jmax + 1):
            sg = (m + b + j) % 2
            vals = {}
            for z in range(0, zmax + 1):
                R = m + b + 2*j + z - 6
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
    out = [f"### b={b} c=j-6 line (full z>=0 domain)"]
    probe(b, mmax, jmax, zmax, out)
    txt = "\n".join(out)
    with open(f"output/probe6_b{b}.txt", "w") as f:
        f.write(txt + "\n")
    nfit = sum(1 for l in out if "z*=" in l)
    nanom = sum(1 for l in out if "ANOMALY" in l)
    npure = sum(1 for l in out if "PURE" in l)
    print(f"b={b}: rows fit={nfit} pure={npure} anomaly={nanom}")
    for l in out:
        if "ANOMALY" in l:
            print(l)
