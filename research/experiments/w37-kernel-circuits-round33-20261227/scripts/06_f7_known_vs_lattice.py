#!/usr/bin/env python3
"""F7 separator: known10080 B-fixed diffs vs K3430 tracked1620 integer trade differences.

Loads F7 RREF basis of exchange span (rank140) saved by 05_f7_full_span.py, and
tracked D.npy (1620x400 integer trade differences from known1621 covers, K3430).
1. Reduce all 10080 B-fixed known differences mod7 against exchange RREF.
2. Reduce all 1620 tracked K3430 trade differences mod7; report outside count/examples.
3. Construct explicit dual w in F7^400 with B w = 0 and w.d0 != 0 for an outside d0.
Writes only under scratch/kernel-circuits-round33.
"""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
p = 7
z = np.load(OUT / "f7_exchange_rref.npz")
B = z["B"].astype(np.int64) % p
P = z["pivots"].astype(np.int64)
r = B.shape[0]
assert r == 140 and B.shape[1] == 400
D = np.load(ROOT / "research/experiments/w37-trade-lattice-round15-20261226/D.npy").astype(np.int64)
assert D.shape == (1620, 400) and set(np.unique(D).tolist()) == {-1, 0, 1}
oc = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
known = [int(h, 16) for h in oc["mask_hex"]]
assert len(known) == 10080
K = np.zeros((10080, 400), dtype=np.int64)
for k, m in enumerate(known):
    for i in range(400):
        K[k, i] = (m >> i) & 1
DK = K - K[0]
assert set(np.unique(DK).tolist()) == {-1, 0, 1}


def residual_nonzero_rows(X):
    Xm = X % p
    R = Xm - Xm[:, P] @ B
    Ri = np.rint(R).astype(np.int64)
    err = float(np.max(np.abs(R - Ri)))
    Rr = Ri % p
    return np.any(Rr != 0, axis=1), err


# sanity B@w for RREF rows not needed yet; check residual of exchange rows 0
nzK, errK = residual_nonzero_rows(DK)
nzD, errD = residual_nonzero_rows(D)
# independent rank of D mod7 via numpy gaussian elimination on 1620x400
A = D.copy() % p
rankD = 0
for c in range(400):
    nz = np.nonzero(A[rankD:, c])[0]
    if nz.size == 0:
        continue
    piv = rankD + int(nz[0])
    if piv != rankD:
        A[[rankD, piv]] = A[[piv, rankD]]
    inv = pow(int(A[rankD, c]), p - 2, p)
    if inv != 1:
        A[rankD] = (A[rankD] * inv) % p
    col = A[rankD + 1:, c].copy()
    nzr = np.nonzero(col)[0]
    if nzr.size:
        A[rankD + 1 + nzr] = (A[rankD + 1 + nzr] - np.outer(col[nzr], A[rankD])) % p
    rankD += 1
    if rankD == A.shape[0]:
        break

res = {
    "prime": p,
    "exchange_F7_rref_shape": [140, 400],
    "known10080_Bfixed_diffs_total": 10080,
    "known10080_diffs_outside_exchange_F7_span": int(nzK.sum()),
    "known10080_all_in_exchange_F7_span": bool(nzK.sum() == 0),
    "tracked_K3430_D_rows": 1620,
    "tracked_K3430_D_rank_F7": int(rankD),
    "tracked_K3430_D_rows_outside_exchange_F7_span": int(nzD.sum()),
    "tracked_K3430_D_rows_in_exchange_F7_span": int((~nzD).sum()),
    "float_rounding_err_known": errK,
    "float_rounding_err_D": errD,
}
assert nzD.any(), "D unexpectedly inside exchange F7 span"
d0_idx = int(np.nonzero(nzD)[0][0])
d0 = D[d0_idx] % p
free_cols = np.array([c for c in range(400) if c not in set(P.tolist())], dtype=np.int64)
assert free_cols.size == 260
# nullspace basis vectors w_f: w[free]=e_f, w[pivots]=-B[:,free]
cand_found = None
for fi, f in enumerate(free_cols):
    w = np.zeros(400, dtype=np.int64)
    w[f] = 1
    w[P] = (-B[:, f]) % p
    assert np.all((B @ w) % p == 0)
    val = int((w @ d0) % p)
    if val != 0:
        cand_found = (int(f), w, val)
        break
assert cand_found is not None
f, w, val = cand_found
# re-verify dual orthogonality to saved full exchange RREF basis and separator
assert np.all((B @ w) % p == 0)
assert int((w @ d0) % p) == val != 0
res["dual_witness_w_F7"] = w.tolist()
res["dual_witness_free_column"] = f
res["dual_witness_support_size"] = int(np.count_nonzero(w))
res["D_outside_example_row_index"] = d0_idx
res["D_outside_example_entries"] = {"+1": int((D[d0_idx] == 1).sum()), "-1": int((D[d0_idx] == -1).sum()), "0": int((D[d0_idx] == 0).sum())}
res["w_dot_D_outside_example_mod7"] = val
res["B_times_w_all_zero_mod7"] = True
# check w orthogonality over all full-stream pairs? B spans full exchange rowspace (certified 05), so B w=0 suffices.
(OUT / "f7_known_vs_lattice.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k not in ("dual_witness_w_F7",)}, indent=1))
