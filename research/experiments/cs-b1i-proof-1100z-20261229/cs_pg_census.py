#!/usr/bin/env python3
"""cs_pg_census.py - joint census of (pile-children value set P, g) for the
inductive attack on Conjecture B's even case.

For each parent (c, z) at even level R (children in odd T_{R-1}):
  P = bitmask of pile-children values (bits 0,1,2)
  g = T_{R-1}[lev(c), min(z-1, R-1)]   (z >= 1; the z child is 1 XOR g)
Census of (P, g) over ALL parents.  Forbidden by the even case:
  (0 in P and g == 1) or (1 in P and g == 0).
The allowed combos and their frequencies are the candidate invariant.

Usage: python3 cs_pg_census.py R    (R even)
"""
import sys
import numpy as np
from cs_e_check import get_table, lev_idx


def census(R, T):
    parent_rad = R + 1
    powt = np.array([R ** (R - 2 - j) for j in range(R - 1)], dtype=np.int64)
    zc_v = np.minimum(np.arange(R + 1), R - 1).astype(np.int64)
    zc_1 = np.minimum(np.arange(1, R + 2), R - 1).astype(np.int64)
    zc_z = np.concatenate([[0], np.minimum(np.arange(R), R - 1)]).astype(np.int64)
    LUT = np.array([1, 2, 4], dtype=np.uint8)
    # counters: pg[z>=1][pilemask(0..7)][g(0..2)], p0[z==0][pilemask]
    pg = np.zeros((8, 3), dtype=np.int64)
    p0 = np.zeros(8, dtype=np.int64)
    M = 1 << 20
    npar = parent_rad ** R
    for base in range(0, npar, M):
        n = min(M, npar - base)
        idx = np.arange(base, base + n, dtype=np.int64)
        c = np.empty((n, R), dtype=np.int64)
        for j in range(R - 1, -1, -1):
            c[:, j] = idx % parent_rad
            idx //= parent_rad
        pile = np.zeros((n, R + 1), dtype=np.uint8)
        for v in range(1, R + 1):
            m = c[:, v - 1] > 0
            if not m.any():
                continue
            cp = c.copy()
            cp[:, v - 1] = np.maximum(c[:, v - 1] - 1, 0)
            if v >= 2:
                cp[:, v - 2] += 1
            ti = lev_idx(cp, R, powt)
            zc = zc_v if v >= 2 else zc_1
            vals = T[ti[:, None] * R + zc[None, :]]
            pile |= np.where(m[:, None], LUT[np.minimum(vals, 2)], 0)
        tis = lev_idx(c, R, powt)
        g = T[tis[:, None] * R + zc_z[None, :]]  # col 0 is dummy (z=0)
        # z = 0 column: pile mask census
        p0 += np.bincount(pile[:, 0], minlength=8)[:8]
        # z >= 1 columns: joint (pile, g)
        for zz in range(1, R + 1):
            pv = pile[:, zz].astype(np.int64)
            gv = np.minimum(g[:, zz], 2).astype(np.int64)
            key = pv * 3 + gv
            pg += np.bincount(key, minlength=24).reshape(8, 3)
    return pg, p0


if __name__ == "__main__":
    R = int(sys.argv[1])
    assert R % 2 == 0
    T = get_table(R - 1)
    pg, p0 = census(R, T)
    print(f"R={R} census over all {(R+1)**R} parents x z:")
    print("z=0 pile masks:")
    for pm in range(8):
        if p0[pm]:
            bits = [str(b) for b in range(3) if pm >> b & 1]
            print(f"  P={{{','.join(bits) or ''}}}: {p0[pm]}")
    print("z>=1 joint (P, g):")
    for pm in range(8):
        for gv in range(3):
            if pg[pm, gv]:
                bits = [str(b) for b in range(3) if pm >> b & 1]
                forb = (pm & 1 and gv == 0) or (pm & 2 and gv == 1)
                print(f"  P={{{','.join(bits) or ''}}} g={gv}: {pg[pm, gv]}"
                      f"{'   <-- FORBIDDEN (even-case violation)' if forb else ''}")
    print("NOTE: forbidden = (0 in P and g==0) or (1 in P and g==1);"
          " the z child is 1 XOR g, so these are exactly the pile/z mixings.")
