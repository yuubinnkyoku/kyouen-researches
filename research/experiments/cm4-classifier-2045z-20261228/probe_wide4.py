#!/usr/bin/env python3
"""probe_wide4.py - wide-grid test of the c=j-4 fit law + anomaly catalog.
Grid: b in [1,6], m in [max(b,2),26], j in [0,14], z in [0,36].
Row classification: PURE (all sigma) / FIT (single-spike sandwich) / OTHER.
For FIT rows: compare z* against the two-regime law.
For OTHER rows: catalog spike set / fillers / suffix."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def law_zstar(b, m, j):
    if j <= 3:
        return m - (b + 1) - 2 * (j // 2)
    else:
        return m - 2 * j + (3 - b)

def main():
    bmax, mmax, jmax, zmax = 6, 26, 14, 36
    n_pure = n_fit = n_fitlaw = n_fitother = n_anom = 0
    fitother, anom = [], []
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
                if all(v == sg for v in vals.values()):
                    n_pure += 1
                    continue
                # single-spike sandwich fit?
                fit = None
                for zstar in [z for z in vals if vals[z] == 2]:
                    if all(v == (2 if z == zstar else ((1^sg) if z < zstar else sg)) for z, v in vals.items()):
                        fit = zstar; break
                if fit is not None:
                    n_fit += 1
                    lz = law_zstar(b, m, j)
                    if fit == lz:
                        n_fitlaw += 1
                    else:
                        n_fitother += 1
                        fitother.append((b, m, j, fit, lz))
                    continue
                n_anom += 1
                S = sorted(z for z in vals if vals[z] == 2)
                below = sorted(set(vals[z] for z in sorted(vals) if z < S[0]))
                between = sorted(set(vals[z] for z in sorted(vals) if S[0] < z < S[-1])) if len(S) > 1 else []
                suffix = sorted(set(vals[z] for z in sorted(vals) if z > S[-1]))
                anom.append((b, m, j, sg, S, below, between, suffix))
    print(f"PURE={n_pure} FIT={n_fit} (fit==law {n_fitlaw}, fit-other {n_fitother}) ANOM={n_anom}")
    print("--- fit-other rows (b,m,j,z*,law) ---")
    for r in fitother: print(r)
    print("--- anomaly rows (b,m,j,sig,S,below,between,suffix) ---")
    for r in anom: print(r)

if __name__ == "__main__":
    main()
