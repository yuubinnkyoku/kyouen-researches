#!/usr/bin/env python3
"""verify_death7.py - verify the empirical death-condition classifier for
(m,b,1^j) on the c=j-7 line, including HELD-OUT b=7,8.

Classifier conjecture (EMPIRICAL, fitted on b<=6 then held-out tested on
b=7,8; see NOTES-cm7death.md for the fit history - the first left-side fit
z0-2-floor((z0-6)/3) failed at (b,m)=(5,6) and was corrected):
  alive band: m in [max(b,2), b+8]; all rows outside are PURE (dead).
  z0(b,m) (j=0 sandwich/echo position):
    cand = (b+7) - |m-7|;  z0 = cand if cand >= 6 else 6 + ((b+m) % 2)
    (the parity branch fires only in the corner b+m <= 5, m < 7)
  j_max(b,m) (last alive j; PURE for all j > j_max, within the probed grid):
    (b,m) = (1,2): 3                        [A9-oracle row]
    m < 7 and z0 = 6: 4                     [left minimum]
    m <= 7 (left incl. m=7): floor(z0/2) + 2
    m >= 8 (right):        floor(z0/2) + 3
  The (z0,P)-universality break (K3705 obs. 3) is thus a SIDE parameter:
  j_max depends on z0 AND on which side of m=7.5 the row sits.
  EMPIRICAL VERIFICATION ONLY - nothing proved."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(b, m, j, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - 7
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
        if vals[w] != 2 or w > 14:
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


def z0_formula(b, m):
    cand = (b + 7) - abs(m - 7)
    if cand >= 6:
        return cand
    return 6 + ((b + m) % 2)


def jmax_formula(b, m):
    if (b, m) == (1, 2):
        return 3
    z0 = z0_formula(b, m)
    if m < 7 and z0 == 6:
        return 4
    if m <= 7:
        return z0 // 2 + 2
    return z0 // 2 + 3


if __name__ == "__main__":
    bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    jmax_grid = int(sys.argv[3]) if len(sys.argv) > 3 else 18
    zmax = int(sys.argv[4]) if len(sys.argv) > 4 else 50

    BAD_z0 = 0
    BAD_jmax = 0
    BAD_band = 0
    TOT_band = 0
    TOT_dead = 0
    mism = []

    # 1. dead-band check: every row OUTSIDE [max(b,2), b+8] is PURE for all j
    for b in range(1, bmax + 1):
        for m in range(2, mmax + 1):
            if m < b:
                continue
            in_band = (m >= max(b, 2)) and (m <= b + 8)
            if in_band:
                continue
            for j in range(0, jmax_grid + 1):
                r = classify(b, m, j, zmax)
                if r and r[0] != "PURE":
                    BAD_band += 1
                    if len(mism) < 30:
                        mism.append(f"BAND-ALIVE b={b} m={m} j={j} {r}")
            TOT_dead += 1

    # 2. in-band checks: z0 formula and j_max formula
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), min(b + 8, mmax) + 1):
            TOT_band += 1
            # z0: j=0 classification position
            r0 = classify(b, m, 0, zmax)
            if r0 is None:
                BAD_z0 += 1
                mism.append(f"Z0-NONE b={b} m={m}")
                continue
            if r0[0] == "FIT":
                obs_z0 = r0[1]
            elif r0[0] == "ECHO":
                obs_z0 = r0[1][0]
            else:
                obs_z0 = None
            want_z0 = z0_formula(b, m)
            if obs_z0 != want_z0:
                BAD_z0 += 1
                if len(mism) < 30:
                    mism.append(f"Z0 b={b} m={m}: obs={obs_z0} want={want_z0}")
            # j_max: last non-PURE j in the grid
            obs_jmax = None
            for j in range(0, jmax_grid + 1):
                r = classify(b, m, j, zmax)
                if r and r[0] != "PURE":
                    obs_jmax = j
            want_jmax = jmax_formula(b, m)
            if obs_jmax != want_jmax:
                BAD_jmax += 1
                if len(mism) < 30:
                    mism.append(f"JMAX b={b} m={m}: obs={obs_jmax} want={want_jmax}")

    print(f"dead-band rows checked (all j PURE): {TOT_dead} rows x j<= {jmax_grid}, BAD={BAD_band}")
    print(f"in-band rows: {TOT_band}, z0 formula BAD={BAD_z0}, j_max formula BAD={BAD_jmax}")
    for s in mism:
        print("  " + s)
    print("ALL PASS" if (BAD_z0 + BAD_jmax + BAD_band) == 0 else "FAILED")
