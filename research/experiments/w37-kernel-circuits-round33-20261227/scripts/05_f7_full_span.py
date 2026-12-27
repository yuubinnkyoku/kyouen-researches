#!/usr/bin/env python3
"""Round33 kernel-circuits: exact full F7 span of all spread-exchange vectors.

Observation: for tracked spreads U,V, v=1_U-1_V = 1_R-1_A (+1 on R=U\\V, -1 on A=V\\U).
1. Build F7 row-echelon basis from first SEED pairs (scalar incremental); get rank r and RREF.
2. Stream ALL 690,900 unordered pairs in chunks; reduce via BLAS matmul against RREF basis.
   If every residual is zero mod7, span over F7 has rank exactly r (and <=r, >=r).
Also reports rank at checkpoints and verified trade property N v=0 for a sample.
Writes only under scratch/kernel-circuits-round33.
"""
import json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
raw = json.loads(PACK.read_text())
S = np.zeros((1176, 400), dtype=np.uint8)
for i, row in enumerate(raw["spreads"]):
    for x in row:
        S[i, int(x)] = 1
assert (S.sum(axis=1) == 50).all()
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64)
p = 7
t0 = time.time()

def reduce_vec(x):
    rows = basis
    while True:
        nz = np.nonzero(x)[0]
        if nz.size == 0:
            return None, -1
        c = int(nz[0])
        r = rows.get(c)
        if r is None:
            inv = pow(int(x[c]), -1, p)
            if inv != 1:
                x = (x * inv) % p
            return x, c
        factor = int(x[c])
        if factor:
            x = (x - factor * r) % p

basis = {}
rank = 0
SEED = 5000
I_all, J_all = np.triu_indices(1176, 1)
assert I_all.size == 690900
marks = {100, 250, 500, 1000, 1029, 2000, 3000, 5000}
rank_at = {}
trade_checks = 0
for idx in range(SEED):
    i, j = int(I_all[idx]), int(J_all[idx])
    v = (S[i].astype(np.int16) - S[j].astype(np.int16)) % p
    r, c = reduce_vec(v.astype(np.int64))
    if r is not None:
        basis[c] = r.astype(np.int64)
        rank += 1
    if idx + 1 in marks:
        rank_at[idx + 1] = rank
        print("seed pair", idx + 1, "rank", rank, f"{time.time()-t0:.2f}s", flush=True)
    if idx < 40 or (idx + 1) in marks:
        v_int = S[i].astype(np.int64) - S[j].astype(np.int64)
        assert np.all(N @ v_int == 0)
        trade_checks += 1
r_seed = rank
pivots = sorted(basis.keys())

# RREF: row for pivot c normalized with 1 at c and zeros at all other pivot columns.
rows = {c: basis[c].copy() for c in pivots}
for c in pivots:
    rc = rows[c]
    for d in pivots:
        if d == c:
            continue
        fac = int(rows[d][c])
        if fac:
            rows[d] = (rows[d] - fac * rc) % p
B = np.stack([rows[c] for c in pivots]).astype(np.float64)
P = np.array(pivots, dtype=np.int64)
assert B.shape == (r_seed, 400)
# sanity: at pivot cols identity
assert np.array_equal(B[:, P].astype(np.int64) % p, np.eye(r_seed, dtype=np.int64))
print("RREF built", B.shape, f"{time.time()-t0:.2f}s", flush=True)

# Full stream reduction against RREF basis: residual = V - V[:,P] @ B (mod 7)
CH = 8192
bad_rows = 0
bad_examples = []
rounding_err_max = 0.0
processed = 0
for start in range(0, I_all.size, CH):
    sl = slice(start, min(start + CH, I_all.size))
    I = I_all[sl]; J = J_all[sl]
    V = (S[I].astype(np.int16) - S[J].astype(np.int16)) % p
    Vf = V.astype(np.float64)
    R = Vf - Vf[:, P] @ B
    Ri = np.rint(R)
    rounding_err_max = max(rounding_err_max, float(np.max(np.abs(R - Ri))))
    Rr = Ri.astype(np.int64) % p
    nz = np.nonzero(np.any(Rr != 0, axis=1))[0]
    if nz.size:
        bad_rows += int(nz.size)
        if len(bad_examples) < 10:
            for q in nz[:10]:
                ii, jj = int(I[q]), int(J[q])
                bad_examples.append([ii, jj, int(np.count_nonzero(Rr[q]))])
    processed += I.size
    if (start // CH) % 20 == 0:
        print("stream", processed, "bad_rows", bad_rows, f"{time.time()-t0:.2f}s", flush=True)

elapsed = time.time() - t0
res = {
    "prime": p,
    "pairs_total": int(I_all.size),
    "oriented_exchange_vectors_total": int(2 * I_all.size),
    "seed_pairs_used_for_basis": SEED,
    "rank_at_seed_checkpoints": {str(k): v for k, v in rank_at.items()},
    "rank_F7_exchange_span_lower_bound": r_seed,
    "rref_basis_shape": list(B.shape),
    "full_stream_pairs_processed": int(processed),
    "residual_nonzero_rows_over_all_pairs": bad_rows,
    "residual_examples": bad_examples,
    "float_rounding_max_abs_error_before_rint": rounding_err_max,
    "rank_F7_exchange_span_exact": r_seed if bad_rows == 0 and processed == I_all.size else None,
    "full_span_F7_equals_kernel175": bool(bad_rows == 0 and r_seed == 175),
    "codimension_in_kernel_F7": 175 - r_seed if bad_rows == 0 else None,
    "exact_integer_trade_checks": trade_checks,
    "elapsed_seconds": elapsed,
}
np.savez(OUT / "f7_exchange_rref.npz", B=B.astype(np.int8), pivots=P.astype(np.int16))
(OUT / "f7_exchange_span_full.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "rref_basis_shape"}, indent=1))
