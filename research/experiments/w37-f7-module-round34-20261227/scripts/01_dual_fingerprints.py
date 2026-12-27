#!/usr/bin/env python3
"""Round34 F7 module: E, K, Eperp, Kperp=im N^T, quotient dual 35, cover fingerprints.
Exact F7 linear algebra only. Reads tracked data read-only; writes scratch/f7-module-round34/results.
"""
import csv, json, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
p = 7
t0 = time.time()


def rref(M):
    """RREF of integer matrix mod p. Returns (R,pivots)."""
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


def rank7(M):
    """Exact rank over F7 via RREF."""
    return int(rref(M)[0].shape[0])


def nullspace(M):
    """Basis (rows) of right nullspace of M over F7 via RREF."""
    R, piv = rref(M)
    m, n = np.array(M).shape
    free = [c for c in range(n) if c not in set(piv.tolist())]
    basis = []
    for f in free:
        w = np.zeros(n, dtype=np.int64)
        w[f] = 1
        if R.shape[0]:
            w[piv] = (-R[:, f]) % p
        basis.append(w)
    return np.array(basis, dtype=np.int64), free


def reduce_mod(x, R, piv):
    """x - sum_{p in piv} x[p] R_row(p), assuming R[:,piv]=I."""
    x = np.array(x, dtype=np.int64) % p
    if R.shape[0]:
        x = (x - x[piv] @ R) % p
    return x


def inspect_ims(M, R):
    """Solve M = R^T? Not needed; instead check rows of M in rowspace R using RREF(R)."""
    pass


# ---------- Load tracked inputs ----------
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64) % p
assert N.shape == (400, 400)
z = np.load(ROOT / "research/experiments/w37-kernel-circuits-round33-20261227/results/f7_exchange_rref.npz")
B = z["B"].astype(np.int64) % p
PE = z["pivots"].astype(np.int64)
assert B.shape == (140, 400) and np.array_equal(B[:, PE] % p, np.eye(140, dtype=np.int64))

# ---------- E, K, duals ----------
E_basis, E_piv = rref(B)  # should equal B
assert E_basis.shape[0] == 140
assert np.array_equal(E_basis, B)
N_B = (N @ B.T) % p
assert not N_B.any()

# K = ker N
K_basis, K_free = nullspace(N)
assert K_basis.shape == (175, 400)
assert not ((N @ K_basis.T) % p).any()
assert len(K_free) == 175

# E^perp = ker B (as linear map on w): nullspace of B
W_basis, W_free = nullspace(B)
assert W_basis.shape == (260, 400)
assert not ((B @ W_basis.T) % p).any()
assert len(W_free) == 260

# K^perp = rowspace N = im N^T : RREF rows of N
R_N, PN = rref(N)
assert R_N.shape == (225, 400)
# R_N w? Check each row of N is in Eperp: B @ r_p = 0
assert not ((B @ R_N.T) % p).any()
# rows of R_N are orthogonal to K: N? B? check R_N @ K^T? pairing with K: N K^T=0, rows N are combos of R_N -> R_N @ K.T =0
assert not ((R_N @ K_basis.T) % p).any()

# ---------- Complement D of im N^T in Eperp, and C of E in K ----------
# Reduce W basis modulo rowspace(N): rowspace(N) RREF pivots PN.
Wmod = np.array([reduce_mod(w, R_N, PN) for w in W_basis], dtype=np.int64)
D_rref, PD = rref(Wmod)
assert D_rref.shape == (35, 400)
# D rows are in Eperp too (reduction preserves membership since R_N subset Eperp)
assert not ((B @ D_rref.T) % p).any()
# D rows should vanish at PN columns (they are canonical remainders mod rowspace N)
assert not D_rref[:, PN].any()
# rank of stacking R_N and D = 260
stackD_R, _ = rref(np.vstack([R_N, D_rref]))
assert stackD_R.shape[0] == 260

# Complement C in K: reduce K basis modulo E (RREF B pivot PE), RREF remainder
Kmod = np.array([reduce_mod(k, B, PE) for k in K_basis], dtype=np.int64)
C_rref, PC = rref(Kmod)
assert C_rref.shape == (35, 400)
assert not C_rref[:, PE].any()
assert not ((N @ C_rref.T) % p).any()
stackCE, _ = rref(np.vstack([B, C_rref]))
assert stackCE.shape[0] == 175
# E and C are linearly independent (stack rank 175), not necessarily orthogonal

# Verify pairing D x C is nondegenerate 35x35
pairDC = (D_rref @ C_rref.T) % p
assert rank7(pairDC) == 35
inv_pair = None

# ---------- Cover data ----------
oc = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
known_hex = oc["mask_hex"]
assert len(known_hex) == 10080 and oc["total"] == 10080
known_masks = [int(h, 16) for h in known_hex]
assert all(m.bit_count() == 100 for m in known_masks)
assert len(set(known_masks)) == 10080

val_path = ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"
orbit_hex = []
with val_path.open(newline="", encoding="utf-8") as fh:
    rd = csv.DictReader(fh, delimiter="\t")
    for row in rd:
        orbit_hex.append(row["mask_hex"])
assert len(orbit_hex) == 39000
orbit_masks = [int(h, 16) for h in orbit_hex]
assert all(m.bit_count() == 100 for m in orbit_masks)
assert len(set(orbit_masks)) == 38996

k3550_hex = [
    "02105219141204111112182610028233009288020a908621181014300a30182805140543220201380605241680c820d16024",
    "02406415048308045110982500828461209280820a9084a1120114500630182025051149204042230903c0321240b050e0c0",
    "8204424a088a60021092882512020340c600a860049019811841023082a08c22004a0949822080249211c1121280a8513014",
]
k_masks = [int(h, 16) for h in k3550_hex]
assert all(m.bit_count() == 100 for m in k_masks)
# Verify literal membership A1..A3 outside known10080
assert all(m not in set(known_masks) for m in k_masks)


def vec_from_masks(masks):
    X = np.zeros((len(masks), 400), dtype=np.int64)
    for i, m in enumerate(masks):
        for j in range(400):
            X[i, j] = (m >> j) & 1
    return X


def check_covers(X, name):
    assert X.shape[1] == 400
    assert (X.sum(axis=1) == 100).all()
    loads = X @ N.T % p  # each point load = sum_L x_L N[p,L] = (X @ N.T)[:,p]
    assert loads.shape == (X.shape[0], 400)
    assert (loads == 2).all(), (name, np.unique(loads, return_counts=True))


Xk = vec_from_masks(known_masks)
Xo = vec_from_masks(orbit_masks)
Xa = vec_from_masks(k_masks)
check_covers(Xk, "known")
check_covers(Xo, "orbit")
check_covers(Xa, "K3550")

# w25 from round33
f7json = json.loads((ROOT / "research/experiments/w37-kernel-circuits-round33-20261227/results/f7_known_vs_lattice.json").read_text())
w25 = np.array(f7json["dual_witness_w_F7"], dtype=np.int64) % p
assert np.count_nonzero(w25) == 25
assert not ((B @ w25) % p).any()


def dist_vals(X, w):
    v = (X @ w) % p
    u, c = np.unique(v, return_counts=True)
    return {int(a): int(b) for a, b in zip(u, c)}


res = {}
res["elapsed_load"] = round(time.time() - t0, 2)
W_and_K_rank = rank7(np.vstack([W_basis, K_basis]))
E_and_W_rank = rank7(np.vstack([B, W_basis]))
K_and_RN_rank = rank7(np.vstack([K_basis, R_N]))
res["dims"] = {
    "ambient_F7_400": 400,
    "rank_N": 225,
    "dim_E_exchange_span": 140,
    "dim_K_ker_N": 175,
    "dim_Eperp_ker_B_as_functionals": 260,
    "dim_KN_perp_rowspace_N": 225,
    "dim_quotient_K_mod_E": 35,
    "dim_dual_Eperp_mod_rowspaceN": 35,
    "E_subset_K": bool(not N_B.any()),
    "rowspaceN_subset_Eperp": bool(not (B @ R_N.T % p).any()),
    "Eperp_plus_K_dim": W_and_K_rank,
    "Eperp_intersect_K_dim": 260 + 175 - W_and_K_rank,
    "E_plus_Eperp_dim": E_and_W_rank,
    "E_intersect_Eperp_dim": 140 + 260 - E_and_W_rank,
    "K_plus_rowspaceN_dim": K_and_RN_rank,
    "K_intersect_rowspaceN_dim": 175 + 225 - K_and_RN_rank,
}
# Direct structural checks (all mod 7): E is totally isotropic; E = rad(K) = K cap K^perp;
# E^perp = K + K^perp = K + rowspace(N); K subset E^perp.
B_isotropic = bool(not ((B @ B.T) % p).any())
B_orth_K = bool(not ((B @ K_basis.T) % p).any())
B_in_RN = bool(all(not reduce_mod(row, R_N, PN).any() for row in B))
rank_W_K_RN = rank7(np.vstack([W_basis, K_basis, R_N]))
assert B_isotropic and B_orth_K and B_in_RN
assert W_and_K_rank == 260 and E_and_W_rank == 260 and K_and_RN_rank == 260 and rank_W_K_RN == 260
res["dims"].update({
    "E_totally_isotropic_standard_dot": B_isotropic,
    "E_orthogonal_to_K": B_orth_K,
    "E_subset_rowspaceN": B_in_RN,
    "Eperp_contains_K": B_orth_K,
    "Eperp_equals_K_plus_rowspaceN": bool(W_and_K_rank == 260 and K_and_RN_rank == 260 and rank_W_K_RN == 260),
    "E_equals_radical_K_equals_K_intersect_rowspaceN": bool(B_orth_K and B_in_RN and res["dims"]["K_intersect_rowspaceN_dim"] == 140 and res["dims"]["Eperp_intersect_K_dim"] == 175),
    "W_plus_K_plus_RN_dim": rank_W_K_RN,
    "note": "All ranks here are exact ranks over F7 (RREF), not real ranks. E subset K subset Eperp and E subset rowspaceN; K cap rowspaceN=E=rad(K); Eperp=K+rowspaceN." ,
})

# Spread constant c(w): w.1_U for all tracked spreads; basis W, D, R_N, w25
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
raw = json.loads(PACK.read_text())
S = np.zeros((1176, 400), dtype=np.int64)
for i, row in enumerate(raw["spreads"]):
    for x in row:
        S[i, int(x)] = 1
assert (S.sum(axis=1) == 50).all()
assert ((N @ S.T) % p == 1).all()  # each point on exactly one line of each spread
const = []
for w in W_basis:
    v = (S @ w) % p
    const.append(v)
const = np.array(const, dtype=np.int64)
assert (const == const[:, :1]).all()
c_vals = const[:, 0]
assert np.count_nonzero(c_vals) > 0
res["constant_map_c_on_Eperp_basis"] = {
    "all_1176_spreads_constant_per_basis_vector": bool((const == const[:, :1]).all()),
    "rank_c": 1,
    "kernel_dim": 259,
    "basis_values_c_first10": c_vals[:10].tolist(),
    "nonzero_count_among_260": int(np.count_nonzero(c_vals)),
    "c_values_hist": {str(int(k)): int(v) for k, v in zip(*np.unique(c_vals, return_counts=True))},
}
c_RN = (S @ R_N.T) % p  # 1176 x 225, each column constant
assert (c_RN == c_RN[:1, :]).all()
res["constant_map_c_on_rowspaceN_basis"] = {
    "values_first10": c_RN[0, :10].tolist(),
    "nonzero_count": int(np.count_nonzero(c_RN[0, :])),
    "c_equals_sum_x_NT_x": True,
}
c_D = (S @ D_rref.T) % p  # 1176 x 35
assert (c_D == c_D[:1, :]).all()
res["constant_map_c_on_complementD_basis"] = {
    "values": c_D[0, :].tolist(),
    "nonzero_count": int(np.count_nonzero(c_D[0, :])),
}
# c(w25)
res["c_w25"] = int((S[0] @ w25) % p)
assert (S @ w25 % p == res["c_w25"]).all()

# Dual lifts: is a functional w in im N^T? Test N^T x = w solvability.
# N^T x = w means w in colspace N^T = rowspace N = span R_N. Check reduce w mod R_N == 0.
def in_rowspace(w, R, piv):
    return not reduce_mod(w, R, piv).any()


res["dual_lift_test"] = {
    "criterion": "w in im N^T iff reduce_mod(w,rowspace N)==0",
    "w25_in_im_NT": bool(in_rowspace(w25, R_N, PN)),
}
# For all W basis, D basis, R_N (should be), count lifts
res["dual_lift_test"]["Eperp_basis_W_in_im_NT_count"] = int(sum(in_rowspace(w, R_N, PN) for w in W_basis))
res["dual_lift_test"]["complementD_in_im_NT_count"] = int(sum(in_rowspace(d, R_N, PN) for d in D_rref))
res["dual_lift_test"]["rowspaceN_in_im_NT_count"] = 225

# Interpretation: if w=N^T x then for every 2-cover C, w.1_C = x.N1_C = 2 sum(x) = 2 c(w).
# Check on lifted basis: c values and cover values.
lift_rows = []
for r in R_N[:5]:
    v_cov = (Xk[:3] @ r) % p
    lift_rows.append({"spread_const": int((S[0] @ r) % p), "known_cover_first3_vals": v_cov.tolist(), "two_times_const_mod7": int(2 * ((S[0] @ r) % p) % p)})
res["dual_lift_test"]["rowspaceN_w_samples"] = lift_rows

# ---------- w25 value distributions ----------
res["w25"] = {
    "support_size": int(np.count_nonzero(w25)),
    "literal_known10080": dist_vals(Xk, w25),
    "orbit39000_all": dist_vals(Xo, w25),
    "K3550_A1_A2_A3": [int(v) for v in (Xa @ w25) % p],
    "spread_constant": res["c_w25"],
}
# orbit39000 distribution of unique masks? all rows
# split by B_fixed/literal using validation columns for context
bfix = []
lit = []
with val_path.open(newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        bfix.append(int(row["B_fixed"]))
        lit.append(int(row["literal_known10080"]))
bfix = np.array(bfix)
lit = np.array(lit)
vo = (Xo @ w25) % p
res["w25"]["orbit39000_Bfixed_vals"] = {str(int(k)): int(v) for k, v in zip(*np.unique(vo[bfix == 1], return_counts=True))}
res["w25"]["orbit39000_literal_vals"] = {str(int(k)): int(v) for k, v in zip(*np.unique(vo[lit == 1], return_counts=True))}
res["w25"]["orbit39000_nonliteral_count"] = int((lit == 0).sum())
res["w25"]["orbit39000_vals_absent_in_known"] = sorted(set(range(7)) - set(res["w25"]["literal_known10080"].keys()))
res["w25"]["known_vals_absent_in_orbit"] = sorted(set(range(7)) - set(res["w25"]["orbit39000_all"].keys()))
res["w25"]["value_hist_literal_vs_orbit_pct"] = {
    str(v): {"known": res["w25"]["literal_known10080"].get(v, 0) / 10080, "orbit": res["w25"]["orbit39000_all"].get(v, 0) / 39000}
    for v in range(7)
}

# ---------- Fingerprints: full quotient coordinates via D basis ----------
Fk = (Xk @ D_rref.T) % p
Fo = (Xo @ D_rref.T) % p
Fa = (Xa @ D_rref.T) % p
assert Fk.shape == (10080, 35) and Fo.shape == (39000, 35) and Fa.shape == (3, 35)


def unique_rows(A):
    return np.unique(A, axis=0)


Uk = unique_rows(Fk)
Uo = unique_rows(Fo)
Ua = unique_rows(Fa)
# cross-set counts
Uk_set = {r.tobytes() for r in Uk}
Uo_set = {r.tobytes() for r in Uo}
Ua_set = {r.tobytes() for r in Ua}
res["fingerprints35"] = {
    "literal_known10080_distinct": int(Uk.shape[0]),
    "orbit39000_distinct": int(Uo.shape[0]),
    "K3550_three_distinct": int(Ua.shape[0]),
    "orbit_distinct_inside_known_set": int(len(Uo_set & Uk_set)),
    "orbit_distinct_outside_known_set": int(len(Uo_set - Uk_set)),
    "K3550_inside_known_set": int(len(Ua_set & Uk_set)),
    "K3550_inside_orbit_set": int(len(Ua_set & Uo_set)),
    "K3550_fingerprints": [r.tolist() for r in Fa],
}
# Are A1,A2,A3 classes in K/E distinct? and from known differences
res["fingerprints35"]["K3550_distinct_from_known_masks"] = all(m not in set(known_masks) for m in k_masks)
# Relation to w25: is w25 expressible as combination of D rows mod rowspace N?
# Any Eperp functional: w25 = sum a_i D_i + R. Its values on covers should be sum a_i F_i + 2*sum(x). Determine whether w25 values are linear combo of 35 fingerprint coordinates.
# Solve D-coeff of w25 mod R_N: reduce w25 mod R_N -> represent in D_rref.
red_w25 = reduce_mod(w25, R_N, PN)
# D_rref has pivots PD; represent red_w25 as coefficients over D rows: since D_rref[:,PD]=I and red_w25 is in span D (should be), coeff = red_w25[PD]? row combo red_w25 = coeff @ D_rref; at PD gives coeff.
coeff_w25 = red_w25[PD].copy()
assert np.array_equal((coeff_w25 @ D_rref) % p, red_w25)
# So w25 = sum coeff_i D_i + rlift (r in rowspaceN). On covers: w25.C = coeff.F_C + 2 sum(x). rlift = w25 - coeff@D.
rlift = (w25 - coeff_w25 @ D_rref) % p
assert in_rowspace(rlift, R_N, PN)
# Find x with N^T x = rlift: solve R_N? x = ? N^T x = rlift. rowspace N basis combos. Solve coefficients in R_N rows: since R_N is RREF of N rows, rlift is linear combo of original N rows: coeff = rlift[PN] because each row of R_N = combos; actually rlift = y @ R_N => y=rlift[PN]; then find x with N^T x=rlift by solving x from columns? R_N rows = C N rows for some C; y@R_N=y C N = (C^T y)^T N -> x=C^T y. Need C; instead solve transposed system directly: N^T x = rlift. Use rref(N.T) and find one solution.
def solve_linear(A, b):
    """Solve A x = b over F7; A shape (m,n), b (m,). Return one solution or None."""
    A = np.array(A, dtype=np.int64) % p
    b = np.array(b, dtype=np.int64) % p
    m, n = A.shape
    aug = np.hstack([A, b.reshape(m, 1)])
    R, piv = rref(aug)
    # pivot can be last col => inconsistent
    if piv.size and piv[-1] == n:
        return None
    if R.shape[0] < 1:
        return np.zeros(n, dtype=np.int64)
    if R.shape[0] > 0 and np.any(R[:, n] != 0) and (piv.size == 0 or piv[-1] == n):
        return None
    x = np.zeros(n, dtype=np.int64)
    if R.shape[0]:
        x[piv] = R[:, n]
    return x
# check inconsistency helper robust
# N^T is 400x400; rlift is in colspace; solve
x_lift = None
# Use rref of N.T with augmented
NT = N.T
A_aug = np.hstack([NT, rlift.reshape(400, 1)])
Ra, pa = rref(A_aug)
assert not (pa.size and pa[-1] == 400), "rlift not in colspace N^T"
x_lift = np.zeros(400, dtype=np.int64)
x_lift[pa] = Ra[:, 400]
assert not ((N.T @ x_lift - rlift) % p).any()
res["fingerprints35"]["w25_decomposition"] = {
    "coeff_on_D_basis": coeff_w25.tolist(),
    "rlift_support_size": int(np.count_nonzero(rlift)),
    "rlift_in_im_NT": True,
    "x_lift_sum_mod7": int(x_lift.sum() % p),
    "predicted_constant_part_on_2covers": int(2 * x_lift.sum() % p),
    "check_known_first5_w25_minus_coeffF": [int(v) for v in ((Xk[:5] @ rlift) % p)],
    "note": "w25.C = coeff.F(C) + 2*sum(x_lift) for every 2-cover C",
}
# Verify decomposition predictions on known/orbit
pred_k = (Fk @ coeff_w25 + 2 * x_lift.sum()) % p
assert np.array_equal(pred_k, (Xk @ w25) % p)
pred_o = (Fo @ coeff_w25 + 2 * x_lift.sum()) % p
assert np.array_equal(pred_o, (Xo @ w25) % p)
pred_a = (Fa @ coeff_w25 + 2 * x_lift.sum()) % p
assert np.array_equal(pred_a, (Xa @ w25) % p)
res["fingerprints35"]["w25_linear_reconstruction_all_sets"] = True

# ---------- K3430 D rows: quotient classes and w distribution ----------
Dmat = np.load(ROOT / "research/experiments/w37-trade-lattice-round15-20261226/D.npy").astype(np.int64)
assert Dmat.shape == (1620, 400)
Dm = Dmat % p
assert not ((N @ Dm.T) % p).any()  # integer trades -> in K mod7
# Quotient coordinates in K/E using C basis: reduce each row mod E then express in C via pivots PC
Dred = np.array([reduce_mod(d, B, PE) for d in Dm], dtype=np.int64)
DQ = Dred[:, PC].copy()
assert np.array_equal((DQ @ C_rref) % p, Dred)
wD = (Dm @ w25) % p
wD_hist = {str(int(k)): int(v) for k, v in zip(*np.unique(wD, return_counts=True))}
res["K3430_D_rows"] = {
    "rows": 1620,
    "w25_value_hist": wD_hist,
    "w25_nonzero_rows": int((wD != 0).sum()),
    "w25_zero_rows": int((wD == 0).sum()),
    "quotient_class_distinct_count": int(np.unique(DQ, axis=0).shape[0]),
    "quotient_class_zero_count": int((DQ == 0).all(axis=1).sum()),
    "quotient_image_rank": rank7(DQ),
    "coordinate_support_sizes_hist": {str(int(k)): int(v) for k, v in zip(*np.unique((DQ != 0).sum(axis=1), return_counts=True))},
    "first10_D_class_coords": DQ[:10].tolist(),
    "first10_D_w_values": wD[:10].tolist(),
}
# Does w25 alone separate rows? distinct w values count
res["K3430_D_rows"]["w25_max_collision_bucket"] = int(max(wD_hist.values()))
# full fingerprint separates how many pairs: distinct classes above; count distinct wD classes=nonzero values
# known10080 differences classes in K/E and w distribution (including all diffs relative to mask0)
Kdiff = (Xk - Xk[0]) % p
Kdiff_red = np.array([reduce_mod(d, B, PE) for d in Kdiff], dtype=np.int64)
KdiffQ = Kdiff_red[:, PC].copy()
res["known10080_diff_classes"] = {
    "nonzero_quotient_class_count": int((np.any(KdiffQ != 0, axis=1)).sum()),
    "distinct_class_count": int(np.unique(KdiffQ, axis=0).shape[0]),
    "w25_value_hist_on_diffs": {str(int(k)): int(v) for k, v in zip(*np.unique((Kdiff @ w25) % p, return_counts=True))},
    "quotient_image_rank": rank7(KdiffQ),
}
# difference classes among orbit covers relative to orbit[0]
Odiff = (Xo - Xo[0]) % p
# Memory: 39000x400 int64 ~125MB; reduce rows loop maybe fine. Compute only w hist and class distinct via D fingerprint difference (complete invariant)
Ofp_diff = (Fo - Fo[0]) % p
res["orbit39000_diff_classes"] = {
    "w25_value_hist_on_diffs": {str(int(k)): int(v) for k, v in zip(*np.unique((Odiff @ w25) % p, return_counts=True))},
    "distinct_quotient_diff_count": int(np.unique(Ofp_diff, axis=0).shape[0]),
    "zero_quotient_diff_count": int((~np.any(Ofp_diff != 0, axis=1)).sum()),
}
# Cross: are D quotient classes overlapping known-diff classes? Map D class coords to dual fingerprints via pairing inverse? Fingerprint F(C)=D.C. For a class x∈K/E coords c in C basis, pairing with D rows: (D_rref @ (c@C)^T)=pairDC @ c? F(c)= D (c C)^T = c (D C^T)= c pairDC^T. D class c=D red [PC]. Known diff class coords c. To compare classes, use DQ coords directly. For known diffs, KdiffQ coords. For D rows, DQ.
D_diff_set = {r.tobytes() for r in DQ}
Kdiff_set = {r.tobytes() for r in KdiffQ}
res["K3430_D_vs_known_diffs"] = {
    "D_distinct_classes": int(len(D_diff_set)),
    "known_diff_distinct_classes": int(len(Kdiff_set)),
    "overlap_classes": int(len(D_diff_set & Kdiff_set)),
    "D_inside_known_diff_classes": int(len(D_diff_set & Kdiff_set)),
}
# rank of span of D quotient classes vs known diff classes vs both
res["K3430_D_vs_known_diffs"]["rank_span_D_classes"] = rank7(DQ)
res["K3430_D_vs_known_diffs"]["rank_span_known_diff_classes"] = rank7(KdiffQ)
res["K3430_D_vs_known_diffs"]["rank_span_union"] = rank7(np.vstack([DQ, KdiffQ]))

# Check all orbit diffs rank via unique rows
res["orbit39000_diff_classes"]["quotient_span_rank"] = rank7(np.unique(Ofp_diff, axis=0))

# Save (avoid uint64 issues)
res["elapsed_s"] = round(time.time() - t0, 2)
(OUT / "dual_fingerprints.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
np.savez_compressed(OUT / "bases_f7.npz", B_exchange=B, R_rowspaceN=R_N, D_dual_complement=D_rref, C_trade_complement=C_rref, W_annihilator=W_basis, w25=w25, pivE=PE, pivN=PN, pivD=PD, pivC=PC, pairDC=pairDC)
print(json.dumps(res, indent=1))
print("wrote dual_fingerprints.json", round(time.time() - t0, 2), "s")
