#!/usr/bin/env python3
"""Sample exact 175x175 maximal minors of the full 1175 spread-exchange generator
matrix; each is an integer multiple of d(L_ex)=[K_Z:L_ex]. Reports exact det
factorization/v7 and gcd of minors. Uses scratch det_tool.exe (GMP Bareiss)."""
import json, random, subprocess, sys, time
from pathlib import Path
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
EXE = HERE / "scripts" / "det_tool.exe"
P = 1000003
t0 = time.time()
R = np.load(OUT / "R_exchange_1175.npy").astype(np.int64)
assert R.shape == (1175, 400)
M, Ncol = R.shape


def mod_rref_rows(indices):
    """Return echelon data for selected rows mod P; also rank."""
    basis = []
    for i in indices:
        v = R[i] % P
        for piv, row in basis:
            c = int(v[piv])
            if c:
                v = (v - c * row) % P
        nz = np.nonzero(v)[0]
        if nz.size:
            piv = int(nz[0])
            v = (v * pow(int(v[piv]), P - 2, P)) % P
            basis.append((piv, v))
            basis.sort(key=lambda x: x[0])
    return basis


def pick_rows(rng, target=175):
    order = list(range(M))
    rng.shuffle(order)
    basis = []
    rows = []
    for i in order:
        v = R[i] % P
        for piv, row in basis:
            c = int(v[piv])
            if c:
                v = (v - c * row) % P
        nz = np.nonzero(v)[0]
        if nz.size:
            piv = int(nz[0])
            v = (v * pow(int(v[piv]), P - 2, P)) % P
            # eliminate new pivot from existing basis rows not required; append sorted
            basis.append((piv, v))
            basis.sort(key=lambda x: x[0])
            rows.append(i)
            if len(rows) == target:
                break
    return rows


def mod_det(Msub, p):
    A = Msub.astype(np.int64).copy() % p
    n = A.shape[0]
    det = 1
    for k in range(n):
        idx = np.nonzero(A[k:, k])[0]
        if idx.size == 0:
            return 0
        i = k + int(idx[0])
        if i != k:
            A[[k, i]] = A[[i, k]]
            det = -det
        piv = int(A[k, k])
        det = det * piv % p
        inv = pow(piv, p - 2, p)
        if k + 1 < n:
            factors = (A[k + 1:, k] * inv) % p
            A[k + 1:, k + 1:] = (A[k + 1:, k + 1:] - np.outer(factors, A[k, k + 1:])) % p
    return det % p


def pick_cols(rng, rows):
    X = R[rows]
    for attempt in range(100):
        cols = sorted(rng.sample(range(Ncol), 175))
        if mod_det(X[:, cols], P) != 0:
            return cols
    raise RuntimeError("no cols")


def exact_det(rows, cols, tag):
    X = R[rows][:, cols]
    txt = OUT / f"minor_{tag}.txt"
    with txt.open("w") as f:
        for row in X:
            f.write(" ".join(str(int(x)) for x in row) + "\n")
    p = subprocess.run([str(EXE), str(txt)], capture_output=True, text=True, check=True)
    d = abs(int(p.stdout.strip()))
    v = 0
    y = d
    while y % 7 == 0 and y:
        y //= 7
        v += 1
    return d, v, txt


rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261228)
nsamples = int(sys.argv[2]) if len(sys.argv) > 2 else 12
records = []
g = 0
for s in range(nsamples):
    rows = pick_rows(rng)
    cols = pick_cols(rng, rows)
    # quick modular det kept to ensure nonzero
    d, v, txt = exact_det(rows, cols, f"s{rng.randint(0,999999)}_{s}")
    fac = sp.factorint(d)
    g = int(sp.gcd(g, d)) if g else d
    rec = {"sample": s, "rows": rows, "cols": cols, "det_abs": str(d), "v7": v,
           "det_factorization": {str(k): int(e) for k, e in fac.items()},
           "det_digits": len(str(d)), "elapsed_s": round(time.time() - t0, 2), "minor_txt": txt.name}
    records.append(rec)
    print(json.dumps({k: rec[k] for k in ["sample", "v7", "det_digits", "det_factorization", "elapsed_s"]}), flush=True)

gfac = sp.factorint(g)
out = {"seed": int(sys.argv[1]) if len(sys.argv) > 1 else 20261228,
       "prime_for_selection": P, "samples": records,
       "gcd_all_sampled_minors": str(g), "gcd_factorization": {str(k): int(e) for k, e in gfac.items()},
       "min_v7_sampled": min(r["v7"] for r in records), "max_v7_sampled": max(r["v7"] for r in records),
       "elapsed_s": round(time.time() - t0, 2)}
(OUT / f"sampled_minors_seed{out['seed']}.json").write_text(json.dumps(out, indent=1) + "\n")
print("GCD", gfac, "min_v7", out["min_v7_sampled"], "max_v7", out["max_v7_sampled"], "elapsed", out["elapsed_s"])
