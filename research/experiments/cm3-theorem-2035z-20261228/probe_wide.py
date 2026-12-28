#!/usr/bin/env python3
"""probe_wide.py - wide probe of the c=j-3 line: is the non-pure region
bounded in m?  Scan b in {1,2,3}, m in [b..25], j in [0..8], z in [0..30].
Report every row that is not pure-sigma, with its full value table.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def run(b, mmax, jmax, zmax):
    rows = []
    for m in range(max(b, 2), mmax + 1):
        for j in range(0, jmax + 1):
            sg = (m + b + j) % 2
            vals = []
            for z in range(0, zmax + 1):
                R = m + b + 2*j + z - 3
                if R < 0:
                    continue
                v = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
                vals.append((z, v))
            if any(v != sg for z, v in vals):
                rows.append((m, j, sg, vals))
    return rows

if __name__ == "__main__":
    b = int(sys.argv[1]); mmax = int(sys.argv[2]); jmax = int(sys.argv[3]); zmax = int(sys.argv[4])
    rows = run(b, mmax, jmax, zmax)
    print(f"b={b}: non-pure rows = {len(rows)}")
    for m, j, sg, vals in rows:
        table = " ".join(f"z{z}={v}" for z, v in vals)
        print(f"  m={m} j={j} sig={sg}: {table}")
