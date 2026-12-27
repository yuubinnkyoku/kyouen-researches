#!/usr/bin/env python3
"""Round34 F7 module: PSp(4,7) action on K/E (dim35) via five transvections.
Reads saved bases from results/bases_f7.npz, tracked clean-room geometry read-only.
Writes results/psp_quotient.json.
"""
import json, sys, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
p = 7
t0 = time.time()
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "research/experiments/w37-global-spreads-round30-20261227"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-spread-orbits-round33-20261227/scripts"))
import geom33  # noqa: E402
import group_transitivity as G  # noqa: E402

z = np.load(OUT / "bases_f7.npz")
B = z["B_exchange"].astype(np.int64) % p
R_N = z["R_rowspaceN"].astype(np.int64) % p
D = z["D_dual_complement"].astype(np.int64) % p
C = z["C_trade_complement"].astype(np.int64) % p
PE = z["pivE"].astype(np.int64)
PN = z["pivN"].astype(np.int64)
PD = z["pivD"].astype(np.int64)
PC = z["pivC"].astype(np.int64)
w25 = z["w25"].astype(np.int64) % p
assert B.shape == (140, 400) and C.shape == (35, 400) and D.shape == (35, 400) and R_N.shape == (225, 400)
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64) % p

# geometry + incidence check
geo = geom33.build()
Ngeo = np.zeros((400, 400), dtype=np.int64)
for L, pts in enumerate(geo["lines"]):
    for q in pts:
        Ngeo[q, L] = 1
assert np.array_equal(Ngeo, N), "clean-room geom33 ordering/incidence differs from tracked N"
vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 0, 0)]
perms = []
for v in vecs:
    pt_perm, line_perm = G.transvection_tables(geo, v)
    assert sorted(line_perm) == list(range(400))
    perms.append(np.array(line_perm, dtype=np.int64))
assert len({tuple(pp.tolist()) for pp in perms}) == 5


def rref(M):
    A = np.array(M, dtype=np.int64) % p
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        if inv != 1:
            A[r] = (A[r] * inv) % p
        col = A[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if nzr.size:
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        piv.append(c)
        r += 1
    return A[:r].copy(), np.array(piv, dtype=np.int64)


def reduce_mod(x, R, piv):
    return (x - x[piv] @ R) % p


def push(perm, x):
    """Line-coordinate pushforward: (g.x)[perm[L]] = x[L]."""
    y = np.zeros(400, dtype=np.int64)
    y[perm] = x
    return y


def quotient_coords(y):
    """For y in K return coordinates of class y+E in K/E relative to C basis."""
    yr = reduce_mod(y, B, PE)
    coords = yr[PC].copy()
    assert np.array_equal((coords @ C) % p, yr)
    return coords


# Verify E stable and build 35x35 matrices (columns = image of C_j)
mats = []
gen_info = []
E_stable = True
for gi, perm in enumerate(perms):
    # E invariant: images of B rows reduce to zero mod E
    max_res = 0
    for row in B:
        y = push(perm, row)
        rad = reduce_mod(y, B, PE)
        if rad.any():
            E_stable = False
        max_res = max(max_res, int(np.count_nonzero(rad)))
    assert E_stable
    M = np.zeros((35, 35), dtype=np.int64)
    for j, cj in enumerate(C):
        y = push(perm, cj)
        assert not ((N @ y) % p).any(), "K not invariant"
        M[:, j] = quotient_coords(y)
    mats.append(M)
    # sanity: M acts as g on every C row: sum_i M[i,j] C_i + e = g(C_j)
    for j in range(35):
        img = (M[:, j] @ C) % p
        diff = (img - push(perm, C[j])) % p
        assert not reduce_mod(diff, B, PE).any()
    # powers / order
    P = np.eye(35, dtype=np.int64)
    pow_ranks = {}
    Nk = np.eye(35, dtype=np.int64)
    Dm = (M - np.eye(35, dtype=np.int64)) % p
    for k in range(1, 8):
        P = (P @ M) % p
        Nk = (Nk @ Dm) % p
        # rank by rref
        rk, _ = rref(Nk)
        pow_ranks[str(k)] = int(rk.shape[0])
    order = None
    P = np.eye(35, dtype=np.int64)
    for k in range(1, 8):
        P = (P @ M) % p
        if np.array_equal(P, np.eye(35, dtype=np.int64)):
            order = k
            break
    tr = int(np.trace(M) % p)
    # Jordan block counts from nullities of (M-I)^k
    nulls = {k: 35 - pow_ranks[str(k)] for k in range(1, 8)}
    assert nulls[7] == 35, (gi, nulls, pow_ranks)
    blocks_ge = {k: (nulls[k] - (nulls[k - 1] if k > 1 else 0)) for k in range(1, 8)}
    jordan = []
    for k in range(1, 8):
        cnt = blocks_ge[k] - (blocks_ge[k + 1] if k < 7 else 0)
        jordan += [k] * cnt
    gen_info.append({
        "generator_index": gi,
        "vector": list(vecs[gi]),
        "matrix_order_on_quotient": order,
        "trace_mod7": tr,
        "rank_M_minus_I": pow_ranks["1"],
        "nullity_M_minus_I": nulls[1],
        "ranks_M_minus_I_powers": pow_ranks,
        "jordan_block_sizes_at_eigenvalue1": jordan,
        "jordan_partition": {str(k): jordan.count(k) for k in sorted(set(jordan))},
    })
assert E_stable

# ---------- invariants / coinvariants ----------
stack = np.vstack([(M - np.eye(35, dtype=np.int64)) % p for M in mats])
Rstack, _ = rref(stack)
inv_dim = 35 - Rstack.shape[0]
coin_rank = Rstack.shape[0]  # span of images (M_i-I)F7^35 = 35 - dim coinvariants? coinvariants = V / span images => dim = 35-rank
coin_dim = 35 - coin_rank
assert inv_dim == 35 - Rstack.shape[0]
# Dual invariants: fixed vectors of M_i^T; rank of stacked (M_i^T-I)
stackT = np.vstack([(M.T - np.eye(35, dtype=np.int64)) % p for M in mats])
RT, _ = rref(stackT)
dual_inv_dim = 35 - RT.shape[0]

# ---------- cyclic submodule dimensions ----------
def echelon_reduce(x, basis, n):
    x = np.array(x, dtype=np.int64) % p
    while True:
        nz = np.nonzero(x)[0]
        if nz.size == 0:
            return None, -1
        c = int(nz[0])
        r = basis.get(c)
        if r is None:
            inv = pow(int(x[c]), p - 2, p)
            if inv != 1:
                x = (x * inv) % p
            return x, c
        x = (x - int(x[c]) * r) % p


def cyclic_span_dim(v):
    basis = {}
    r, c = echelon_reduce(v, basis, 35)
    if r is None:
        return 0
    basis[c] = r
    queue = [r]
    while queue:
        a = queue.pop()
        for M in mats:
            b = (M @ a) % p
            rr, cc = echelon_reduce(b, basis, 35)
            if rr is not None:
                basis[cc] = rr
                queue.append(rr)
    return len(basis)


rng = np.random.default_rng(340034)
cyclic_std = [cyclic_span_dim(np.eye(35, dtype=np.int64)[j]) for j in range(35)]
cyclic_rand = {}
for ntest in (5, 20, 100):
    dims = []
    for _ in range(ntest):
        v = rng.integers(0, p, size=35, dtype=np.int64)
        dims.append(cyclic_span_dim(v))
    cyclic_rand[str(ntest)] = {"hist": {str(k): int(c) for k, c in zip(*np.unique(dims, return_counts=True))}, "min": int(min(dims)), "max": int(max(dims))}
# structured vectors: all-ones, w25 quotient coords? w25 is functional; C-coords of D row etc.
struct = {}
for name, v in [("ones", np.ones(35, dtype=np.int64)), ("w25_coeff_on_D", None)]:
    if v is not None:
        struct[name] = cyclic_span_dim(v)
# vectors from classes of K3430 D rows: quotient coords DQ relative C for first few D rows
Dmat = np.load(ROOT / "research/experiments/w37-trade-lattice-round15-20261226/D.npy").astype(np.int64) % p
Dred = np.array([reduce_mod(d, B, PE) for d in Dmat], dtype=np.int64)
DQ = Dred[:, PC].copy()
struct["K3430_D_rows_first20"] = [cyclic_span_dim(DQ[i]) for i in range(20)]
struct["known10080_diff_first20"] = []
# compute known diff classes quickly via Xk
oc = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
m0 = int(oc["mask_hex"][0], 16)
X0 = np.array([[(m0 >> j) & 1 for j in range(400)]], dtype=np.int64)
k0 = X0[0]
Ds = []
cnt = 0
for h in oc["mask_hex"][1:]:
    m = int(h, 16)
    d = np.array([(m >> j) & 1 for j in range(400)], dtype=np.int64) - k0
    dr = reduce_mod(d % p, B, PE)
    dq = dr[PC]
    Ds.append(cyclic_span_dim(dq))
    cnt += 1
    if cnt >= 20:
        break
struct["known10080_diff_first20"] = Ds

# ---------- random group algebra elements: span rank of random group elements ----------
def word_matrix(length, rng):
    W = np.eye(35, dtype=np.int64)
    for _ in range(length):
        W = (W @ mats[int(rng.integers(0, 5))]) % p
    return W


# incremental echelon basis of 35x35 matrices flattened
basis = {}
nwords = 0
target_rank = 1225
search_deadline = time.time() + 75.0
stopped = False
while len(basis) < target_rank and nwords < 5000:
    if time.time() > search_deadline:
        stopped = True
        break
    W = word_matrix(int(rng.integers(1, 25)), rng)
    # every so often include random algebra combinations to boost generality
    flat = W.reshape(-1)
    r, c = echelon_reduce(flat, basis, 1225)
    if r is not None:
        basis[c] = r
    nwords += 1
algebra_rank_group_words = len(basis)

# also random algebra linear combinations rank (should equal once full)
basis2 = dict(basis)
ncombo = 0
combo_stopped = False
combo_deadline = time.time() + 20.0
while len(basis2) < target_rank and ncombo < 500:
    if time.time() > combo_deadline:
        combo_stopped = True
        break
    nterm = int(rng.integers(2, 10))
    X = np.zeros((35, 35), dtype=np.int64)
    for _ in range(nterm):
        X = (X + int(rng.integers(1, p)) * word_matrix(int(rng.integers(1, 10)), rng)) % p
    if not X.any():
        continue
    r, c = echelon_reduce(X.reshape(-1), basis2, 1225)
    if r is not None:
        basis2[c] = r
    ncombo += 1
algebra_rank_random_elements = len(basis2)

# Random nonzero algebra element invertibility test on generated algebra:
# test random linear combos of random words; count kernels with dim 1..34
singular_tests = []
invertible = 0
zero_count = 0
trials = 60
trial_deadline = time.time() + 15.0
for _ in range(trials):
    if time.time() > trial_deadline:
        break
    nterm = int(rng.integers(2, 8))
    X = np.zeros((35, 35), dtype=np.int64)
    for _ in range(nterm):
        X = (X + int(rng.integers(1, p)) * word_matrix(int(rng.integers(1, 15)), rng)) % p
    if not X.any():
        zero_count += 1
        continue
    Rk, _ = rref(X)
    rk = Rk.shape[0]
    if rk == 35:
        invertible += 1
    else:
        singular_tests.append({"rank": int(rk), "kernel_dim": int(35 - rk)})

res = {
    "group_generators": {"vectors": [list(v) for v in vecs], "count": 5, "note": "same five transvections as K3554; clean-room geometry equals tracked N"},
    "quotient_dim": 35,
    "all_generators_preserve_E": True,
    "generator_quotient_matrices": [M.tolist() for M in mats],
    "generator_info": gen_info,
    "invariants_dim_VG": int(inv_dim),
    "coinvariants_dim": int(coin_dim),
    "dual_invariants_dim": int(dual_inv_dim),
    "cyclic_submodule_dims": {
        "standard_basis_35": cyclic_std,
        "standard_basis_hist": {str(k): int(c) for k, c in zip(*np.unique(cyclic_std, return_counts=True))},
        "random_by_count": cyclic_rand,
        "structured": struct,
    },
    "generated_algebra_rank": {
        "ambient_M35_dim": 1225,
        "rank_from_random_group_words": int(algebra_rank_group_words),
        "words_tested": int(nwords),
        "stopped_by_time_before_target": bool(stopped),
        "rank_after_random_element_combos": int(algebra_rank_random_elements),
        "combos_tested": int(ncombo),
        "combo_stopped_by_time": bool(combo_stopped),
        "full_matrix_algebra_proved": bool(algebra_rank_random_elements == 1225),
    },
    "random_algebra_element_rank_test": {
        "trials": trials,
        "invertible_count": invertible,
        "zero_count": zero_count,
        "singular_count": len(singular_tests),
        "singular_examples": singular_tests[:10],
    },
    "elapsed_s": round(time.time() - t0, 2),
}
(OUT / "psp_quotient.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "generator_quotient_matrices"}, indent=1))
print("wrote psp_quotient.json", round(time.time() - t0, 2), "s")
