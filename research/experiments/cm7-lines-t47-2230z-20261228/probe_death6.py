#!/usr/bin/env python3
"""probe_death6.py - c=j-6 line probe: tests the ORACLE-ALIVENESS/BAND
hypothesis from the c=j-8 study.

HYPOTHESIS (from K3713 vs c=j-8 probe): line c=j-t has B-oracle S_{t+1}
(the b=1, j=0 B-child is the single-token family S_{t+1} at z+1).
By the K3716 alternation law (S_c alive iff c odd):
  t odd  -> S_{t+1} even -> DEAD oracle -> bounded alive band (c=j-7: band
            [max(b,2), b+8], z0 tent saturating at 6);
  t even -> S_{t+1} odd  -> ALIVE oracle -> unbounded right region with
            z0 = m-b-1 growing, j_max = floor(z0/2)+C.
c=j-6 (t=6 even, S7 alive) should show the UNBOUNDED right region.
Also: (1,2) row j_max = k_death(A_{t+2}) - 2 (A8: t=8 even: k>=8 dead ->
j_max=6; check).

EMPIRICAL PROBE ONLY. Engine pin 447f639d."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

LINE = 6  # c = j - 6


def rowvals(b, m, j, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - LINE
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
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
        if vals[w] != 2 or w > 20:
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
    return ("OTHER", None)


def seq_str(b, m, jmax, zmax):
    out = []
    jmax_alive = None
    for j in range(0, jmax + 1):
        r = classify(b, m, j, zmax)
        if r is None:
            out.append("--")
            continue
        t, info = r
        if t == "FIT":
            out.append(f"F{info}")
            jmax_alive = j
        elif t == "ECHO":
            out.append(f"E{info[0]}.{info[1]}")
            jmax_alive = j
        elif t == "PURE":
            out.append("P")
        else:
            out.append(f"O{info}")
            jmax_alive = j
    return out, jmax_alive


if __name__ == "__main__":
    # Part A: b=1..6, m=b..40, jmax=30: z0/j_max map + right-region formula
    # fit z0 = m-b-1, j_max = floor(z0/2)+C; find C from data.
    print("### PART A: row map (jmax=30)")
    C_counts = {}
    for b in range(1, 7):
        for m in range(b, 41):
            seq, jm = seq_str(b, m, 30, 75)
            r0 = classify(b, m, 0, 75)
            z0 = None
            if r0 and r0[0] == "FIT":
                z0 = r0[1]
            elif r0 and r0[0] == "ECHO":
                z0 = r0[1][0]
            z0fit = m - b - 1
            if z0 is not None and z0 == z0fit and jm is not None and jm < 30:
                C = jm - z0fit // 2
                C_counts[C] = C_counts.get(C, 0) + 1
            if z0 is not None and z0 != z0fit and jm is not None and jm < 30:
                print(f"  b={b} m={m:3d}: z0={z0} != fit {z0fit}, jm={jm}")
            if jm == 30:
                print(f"  b={b} m={m:3d}: CAPPED z0={z0} (fit {z0fit})")
    print(f"right-region C values (j_max - floor(z0/2)): {C_counts}")

    # Part B: dead-hole map b=1..8, jmax=24
    print()
    print("### PART B: dead rows (jm=None within jmax=24), b=1..8, m=b..30")
    for b in range(1, 9):
        holes = []
        for m in range(b, 31):
            seq, jm = seq_str(b, m, 24, 60)
            if jm is None:
                holes.append(m)
        print(f"b={b:2d}: dead rows m in {holes}")

    # Part C: b=1 right-side sequences sample (regime structure)
    print()
    print("### PART C: b=1 sequences m=2..26 (jmax=18)")
    for m in range(2, 27):
        seq, jm = seq_str(1, m, 18, 50)
        print(f"m={m:3d} jmax={jm}: " + " ".join(f"{c:>7s}" for c in seq))

    # Part D: (1,2) row: A8 oracle death check (k=j+2 >= 8 dead -> j_max=6?)
    print()
    print("### PART D: (1,2) row vs A8 oracle (predict j_max=6)")
    seq, jm = seq_str(1, 2, 18, 50)
    print(f"(1,2): jmax={jm}: " + " ".join(f"{c:>7s}" for c in seq))
