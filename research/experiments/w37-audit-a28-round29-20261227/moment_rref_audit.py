#!/usr/bin/env python3
"""Fresh dense-F7 reproduction of the exploratory linear moment RREF.

This is not needed for the Fourier/geometry proof; it audits REPORT.md sec.6.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
P = 7
NV = 49 * 6

def var_index(aexp, bexp):
    if aexp == 0:
        r = 0
    else:
        r = aexp % 48
        if r == 0:
            r = 48
    return r * 6 + (bexp % 6)

def build_rows(JMAX):
    rows = []
    for j in range(1, JMAX + 1):
        # Independent coefficient computation: direct math.comb mod 7.
        # Bucket u^k by exponent modulo 8; each nonzero coefficient of
        # u^rho (rho=1..7) gives ONE equation summed over k == rho (mod 8).
        buckets = [[0] * NV for _ in range(8)]
        for k in range(j + 1):
            rho = k % 8
            if rho == 0:
                continue
            coef = math.comb(j, k) % P
            if coef == 0:
                continue
            idx = var_index(j - k, k)
            buckets[rho][idx] = (buckets[rho][idx] + coef) % P
        for rho in range(1, 8):
            if any(buckets[rho]):
                rows.append(buckets[rho])
    return np.asarray(rows, dtype=np.int64)

def rref_mod7(rows):
    A = rows.copy() % P
    # Drop identically zero rows.
    A = A[np.any(A != 0, axis=1)]
    nrows, ncols = A.shape
    rank = 0
    pivcols = []
    for col in range(ncols):
        nz = np.flatnonzero(A[rank:, col])
        if nz.size == 0:
            continue
        p = rank + int(nz[0])
        if p != rank:
            A[[rank, p]] = A[[p, rank]]
        inv = pow(int(A[rank, col]), -1, P)
        A[rank] = (A[rank] * inv) % P
        factors = A[:, col].copy()
        factors[rank] = 0
        idx = np.flatnonzero(factors)
        if idx.size:
            A[idx] = (A[idx] - factors[idx, None] * A[rank][None, :]) % P
        pivcols.append(col)
        rank += 1
        if rank == nrows:
            break
    return A[:rank], pivcols

def analyse(JMAX):
    rows = build_rows(JMAX)
    R, pivcols = rref_mod7(rows)
    forced = []
    for r, col in enumerate(pivcols):
        nz = np.flatnonzero(R[r])
        if len(nz) == 1 and int(nz[0]) == col:
            forced.append(col)
    forced_rc = sorted((c // 6, c % 6) for c in forced)
    return {
        "JMAX": JMAX,
        "raw_equation_rows": int(rows.shape[0]),
        "rank": len(pivcols),
        "nullity": NV - len(pivcols),
        "forced_zero_count": len(forced_rc),
        "forced_zero_vars": [[r, c] for r, c in forced_rc],
        "M1c_all_zero": all((1, c) in forced_rc for c in range(6)),
        "M7c_all_zero": all((7, c) in forced_rc for c in range(6)),
    }

out = {}
for J in (6, 7, 13, 21, 28, 36, 42, 48, 480):
    res = analyse(J)
    out[str(J)] = res
    if J in (48, 480):
        (HERE / f"moment_forced_J{J}.json").write_text(json.dumps(res, indent=1))
    print(f"J={J}: raw={res['raw_equation_rows']} rank={res['rank']} "
          f"nullity={res['nullity']} forced={res['forced_zero_count']} "
          f"M1c0={res['M1c_all_zero']} M7c0={res['M7c_all_zero']}")

assert out["48"]["rank"] == 168 and out["48"]["nullity"] == 126
assert out["480"]["rank"] == 168 and out["480"]["nullity"] == 126
assert out["48"]["forced_zero_count"] == 89
assert out["480"]["forced_zero_count"] == 89
assert out["48"]["M1c_all_zero"] and out["480"]["M1c_all_zero"]
assert out["48"]["M7c_all_zero"] and out["480"]["M7c_all_zero"]
assert out["48"]["forced_zero_vars"] == out["480"]["forced_zero_vars"]
(HERE / "moment_rref_results.json").write_text(json.dumps(out, indent=1, sort_keys=True))
