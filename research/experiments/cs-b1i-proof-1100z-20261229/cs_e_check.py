#!/usr/bin/env python3
"""cs_e_check.py - verify the EVEN case of Conjecture B at level R (R even).

Computes the full value distribution of T_R WITHOUT storing T_R, by
evaluating mex(opts) parent-by-parent from T_{R-1} (numpy, chunked over
the truncated count space c in {0..R}^R, z in {0..R}).

E_R (even case of Conjecture B) holds iff no parent (c,z) has {0,1} ⊆ opts,
equivalently max(T_R) <= 1.  Also counts:
  - B1 violations: pile children alone mixing 0 and 1
  - z-mixing: pile child 0 with z-child 1, or pile child 1 with z-child 0
  - total E_R violations (must all be 0 for Conjecture B)

Child conventions (identical to cs_table_dp.py, engine-validated):
  T_{R-1} index: digits t_1..t_{R-1} radix R (t_1 most significant), z 0..R-1
  least significant: flat = t_idx * R + zc.
  lev_{R-1}(c'): t_u = min(c'_u, R-1) for u <= R-2,
                 t_{R-1} = min(c'_{R-1} + c'_R, R-1)   (value-R piles bucket)
  children of parent (c, z):
    v >= 2, c_v >= 1: c'_v -= 1, c'_{v-1} += 1, zc = min(z, R-1)
    v == 1, c_1 >= 1: c'_1 -= 1 (pile removed), zc = min(z+1, R-1)
    z >= 1: self key lev(c), zc = min(z-1, R-1), value 1 XOR T_{R-1}[...]

Usage: python3 cs_e_check.py R      (R even; R<=6 validates vs known dists)
"""
import os
import sys
import numpy as np
from cs_table_dp import build_tables


def get_table(R, cache_dir="output"):
    """T_R as np.uint8 array, cached to output/tR.npy."""
    fn = os.path.join(cache_dir, f"t{R}.npy")
    if os.path.exists(fn):
        return np.load(fn)
    tables = build_tables(R, verbose=False)
    t = np.frombuffer(bytes(tables[R]), dtype=np.uint8)
    os.makedirs(cache_dir, exist_ok=True)
    np.save(fn, t)
    return t


def lev_idx(cp, R, powt):
    """lev_{R-1} c-part index of count matrix cp (n, R) (values 1..R columns)."""
    t = np.minimum(cp[:, :R - 2], R - 1)
    ttop = np.minimum(cp[:, R - 2] + cp[:, R - 1], R - 1)
    ti = t @ powt[:R - 2] if R > 2 else np.zeros(len(cp), dtype=np.int64)
    return ti + ttop * powt[R - 2]


def e_check(R, T):
    """Full distribution of T_R values + violation counts, chunked."""
    parent_rad = R + 1
    powt = np.array([R ** (R - 2 - j) for j in range(R - 1)], dtype=np.int64)
    zc_v = np.minimum(np.arange(R + 1), R - 1).astype(np.int64)            # v>=2
    zc_1 = np.minimum(np.arange(1, R + 2), R - 1).astype(np.int64)        # v=1
    zc_z = np.concatenate([[0], np.minimum(np.arange(R), R - 1)]).astype(np.int64)
    LUT1 = np.array([1, 2, 4, 8], dtype=np.uint8)                        # 1 << val
    MEX = np.zeros(16, dtype=np.uint8)
    for m in range(16):
        x = 0
        while m >> x & 1:
            x += 1
        MEX[m] = x
    dist = np.zeros(8, dtype=np.int64)
    eviol = b1viol = zmix = 0
    M = 1 << 20
    npar = parent_rad ** R
    for base in range(0, npar, M):
        n = min(M, npar - base)
        idx = np.arange(base, base + n, dtype=np.int64)
        c = np.empty((n, R), dtype=np.int64)
        for j in range(R - 1, -1, -1):
            c[:, j] = idx % parent_rad
            idx //= parent_rad
        pileopts = np.zeros((n, R + 1), dtype=np.uint8)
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
            pileopts |= np.where(m[:, None], LUT1[np.minimum(vals, 3)], 0)
        tis = lev_idx(c, R, powt)
        g = T[tis[:, None] * R + zc_z[None, :]]
        zcontrib = np.zeros((n, R + 1), dtype=np.uint8)
        zcontrib[:, 1:] = LUT1[np.minimum(1 ^ g[:, 1:], 3)]
        opts = pileopts | zcontrib
        mex = MEX[np.minimum(opts, 15)]
        dist += np.bincount(mex.ravel(), minlength=8)[:8]
        p0 = (pileopts & 1) > 0
        p1 = (pileopts & 2) > 0
        z0 = (zcontrib & 1) > 0
        z1 = (zcontrib & 2) > 0
        b1viol += int((p0 & p1).sum())
        zmix += int((p0 & z1).sum() + (p1 & z0).sum())
        eviol += int((((opts & 1) > 0) & ((opts & 2) > 0)).sum())
    total = int(dist.sum())
    return dist, eviol, b1viol, zmix, total


if __name__ == "__main__":
    R = int(sys.argv[1])
    assert R % 2 == 0, "R must be even"
    T = get_table(R - 1)
    dist, eviol, b1viol, zmix, total = e_check(R, T)
    d = {v: int(dist[v]) for v in range(8) if dist[v]}
    print(f"E{R}: total keys {total} (expect {(R+1)**(R+1)})")
    print(f"E{R}: distribution {d}, max={max(d)}")
    print(f"E{R}: violations: E={eviol}, B1(pile-mix)={b1viol}, z-mix={zmix}")
    ok = (eviol == 0 and b1viol == 0 and zmix == 0 and total == (R + 1) ** (R + 1) and max(d) <= 1)
    print(f"E{R}: RESULT:", "PASS (Conjecture B even case holds at R)" if ok else "FAIL")
