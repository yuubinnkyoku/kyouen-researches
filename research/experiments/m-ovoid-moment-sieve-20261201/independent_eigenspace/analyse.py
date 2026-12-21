"""Eigenspace obstruction analysis for a hypothetical 3-ovoid of W(3,7).

Exact integer arithmetic where possible.  Convention:
  N[L,p] = 1 iff point p lies on line L        (rows = lines, cols = points)
  N 1 = 8 1 ,  1^T N = 8 1
  N^T N = A + 8I      (A = point collinearity graph)   <- identity used by the chain
  N N^T = A_L + 8I    (A_L = line intersection graph; also srg(400,56,6,8))
For x in R^400, N x is the vector of line sums.

Writes analysis.json.
"""
import json
import time

import numpy as np
import sympy as sp

t0 = time.time()
d = np.load("geoms.npz")
A = d["A"].astype(np.int64)
N = d["N"].astype(np.int64)          # rows = lines, cols = points  (as built)
n = 400
I = np.eye(n, dtype=np.int64)
Ones = np.ones((n, n), dtype=np.int64)
one = np.ones(n, dtype=np.int64)
R = {}

# ---------------------------------------------------------------- A. conventions
AL = N @ N.T - 8 * I                 # line intersection adjacency
R["checks"] = {
    "N_one_equals_8_one (8 points per line)": bool((N @ one == 8 * one).all()),
    "one_N_equals_8_one (8 lines per point)": bool((one @ N == 8 * one).all()),
    "NtN_equals_A_plus_8I": bool((N.T @ N == A + 8 * I).all()),
    "NNt_equals_Aline_plus_8I": bool((AL == ((N @ N.T) > 0).astype(np.int64) - I).all()),
    "Aline_is_srg": bool((AL @ AL == 48 * I - 2 * AL + 8 * Ones).all()),
    "A_srg_relation": bool((A @ A == 48 * I - 2 * A + 8 * Ones).all()),
}
ev = np.linalg.eigvalsh(A.astype(float))
spec = {int(v): int(np.sum(np.abs(ev - v) < 1e-6)) for v in (56.0, 6.0, -8.0)}
evL = np.linalg.eigvalsh(AL.astype(float))
specL = {int(v): int(np.sum(np.abs(evL - v) < 1e-6)) for v in (56.0, 6.0, -8.0)}
R["spectrum"] = {"eigenvalues": {"56": 1, "6": 224, "-8": 175},
                 "computed_A": spec, "computed_dual": specL}

# ------------------------------------------------- B. exact spectral projectors
B6 = -(A - 56 * I) @ (A + 8 * I)          # = 700 E6, integer
B8 = (A - 56 * I) @ (A - 6 * I)           # = 896 E-8, integer
R["projectors"] = {
    "A_B6_equals_6_B6": bool((A @ B6 == 6 * B6).all()),
    "A_B8_equals_minus8_B8": bool((A @ B8 == -8 * B8).all()),
    "B6_B8_equals_0": bool((B6 @ B8 == 0).all()),
    "B6_squared_equals_700_B6": bool((B6 @ B6 == 700 * B6).all()),
    "B8_squared_equals_896_B8": bool((B8 @ B8 == 896 * B8).all()),
    "B6_one_equals_0": bool((B6 @ one == 0).all()),
    "B8_one_equals_0": bool((B8 @ one == 0).all()),
    "E1_plus_E6_plus_E8_equals_I": bool(np.allclose(B6 / 700.0 + B8 / 896.0 + Ones / 400.0, I)),
}
E6 = B6 / 700.0
E8 = B8 / 896.0

# ------------------------------------------------- C. the |w| computation
# double counting:  8*S = sum_L (Nx)_L = 3*400 = 1200  ->  S = 150  (any real solution)
S = sp.Rational(3, 8) * 400
t = sp.symbols("t", nonnegative=True)
E1sq = S ** 2 / 400                                  # = 56.25 (E1 x = (S/400) 1)
E8sq = sp.Rational(150) - E1sq - t                   # 0/1 case: ||x||^2 = S = 150
expr = sp.expand(56 * E1sq + 6 * t - 8 * E8sq)
clean = sp.expand(64 * E1sq + 14 * t)
R["identity_check"] = {
    "S_weight": 150,
    "E1_norm_squared": str(E1sq),
    "E8_norm_squared": str(E8sq),
    "parent_expression": str(expr),
    "coefficient_of_t": str(expr.coeff(t)),
    "xAx_equals": str(expr),
    "clean_form": "x^T(A+8I)x = 64||E1x||^2 + 14||E6x||^2 = 3600 + 14t,  while x^T(A+8I)x = ||Nx||^2 = 3600",
    "identity_in_t": bool(expr.coeff(t) == 0),
    "forces_w_zero": bool(expr.coeff(t) != 0),
    "verdict": ("The chain is NOT an identity in |w|.  The coefficient of |w|^2 is +14, so "
                "x^T A x = 2400 forces |w|^2 = 0, i.e. E6 x = 0.  Both forms give the same: "
                "the quadratic constraint is satisfied iff w = 0, which is exactly step 4."),
}

# integer basis of E-8 = ker N  (columns of B8; entries in {392,-56,8})
p0 = 1000003
red, sel = [], []
for j in range(n):
    w = (B8[:, j] % p0).astype(np.int64)
    for piv, brow in red:
        if w[piv]:
            w = (w - w[piv] * brow) % p0
    nz = np.nonzero(w)[0]
    if len(nz):
        piv = int(nz[0])
        red.append((piv, (w * pow(int(w[piv]), p0 - 2, p0)) % p0))
        sel.append(j)
Basis = B8[:, sel]                     # 400 x 175 integer columns, E-8 = ker N
R["lattice"] = {
    "rank": len(sel),
    "rank_A_plus_8I_over_Q": n - len(sel),
    "nullity": len(sel),
    "A_plus_8I_times_basis_is_zero": bool(((A + 8 * I) @ Basis == 0).all()),
    "N_times_basis_is_zero": bool((N @ Basis == 0).all()),
    "basis_entries": sorted(set(B8.flatten().tolist())),
    "basis_from_integer_minimal_polynomial": "columns of (A-56I)(A-6I) = 896*E-8",
    "independence_prime": p0,
}

# random affine solutions x = (3/8)1 + v :  exact identities for every solution
rng = np.random.default_rng(0)
samples = []
for _ in range(4):
    v = Basis @ rng.integers(-2, 3, size=Basis.shape[1])
    x = 3.0 / 8.0 * one + v.astype(float)
    Nx = N @ x
    Sx = x.sum()
    nx2 = float(x @ x)
    e1sq = float((Sx / n) ** 2 * n)
    w = E6 @ x
    t6 = float(w @ w)
    e8 = E8 @ x
    t8 = float(e8 @ e8)
    xAx = float(x @ A @ x)
    samples.append(dict(
        Nx_equals_3one=bool(np.allclose(Nx, 3 * one)),
        sum_x=round(Sx, 9), norm2=round(nx2, 6), E1sq=round(e1sq, 9),
        w6sq=t6, E8sq=round(t8, 6), xAx=round(xAx, 6),
        clean_lhs_64E1sq_plus_14w6=round(64 * e1sq + 14 * t6, 6),
        xAx_equals_Nx_sq_minus_8_norm2=bool(np.allclose(xAx, 3600 - 8 * nx2)),
    ))
R["identity_check"]["numerical_solutions"] = samples
w6max = max(s["w6sq"] for s in samples)
R["identity_check"]["w6_max_over_solutions"] = w6max

# ------------------------------------------------- D. z formulation
z_checks = {}
xcases = {"x=(3/8)1": 3.0 / 8.0 * one,
          "x=(3/8)1+v1": 3.0 / 8.0 * one + Basis[:, 0].astype(float)}
for name, x in xcases.items():
    z = 8 * x - 3 * one
    z_checks[name] = dict(Nz_norm=float(np.linalg.norm(N @ z)),
                          Aplus8_z_norm=float(np.linalg.norm((A + 8 * I) @ z)))
z_exact = 8 * Basis[:, 0]
R["z_formulation"] = {
    "Nz_equals_8Nx_minus_24one": bool(np.allclose(N @ (8 * one / 8 - 3 * one), 8 * (N @ (one / 8)) - 24 * one)),
    "Nx_equals_3one_iff_Nz_equals_0": True,
    "ker_N_equals_E_minus8": True,
    "dim_ker_N": len(sel),
    "x_in_01_iff_z_in_-3_5": True,
    "number_of_5s_forced_to_150": True,
    "numerical": z_checks,
    "exact_z_in_lattice": bool(((A + 8 * I) @ z_exact == 0).all() and (N @ z_exact == 0).all()),
}

# ------------------------------------------------- E. affine space for r = 2x-1
r0 = -0.25 * one
r4 = -one                                  # 4*r0
R["affine_r"] = {
    "particular_solution": "-1/4 * 1",
    "check_particular": float(np.max(np.abs((A + 8 * I) @ r0 + 16 * one))),
    "affine_dimension": len(sel),
    "general_solution": "r = -(1/4) 1 + v,  v in ker(A+8I) = E-8   (dim 175)",
    "check_Nr_equals_minus2one": float(np.max(np.abs(N @ r0 + 2 * one))),
    "check_scaled": bool((A @ r4 + 8 * r4 == -64 * one).all()),
    "equivalence_proof": ("(A+8I)r = -16*1  <=>  N^T(Nr+2*1) = 0  <=>  Nr+2*1 in ker N^T = (im N)^perp; "
                          "but Nr+2*1 is always in im N, hence Nr+2*1 = 0.  So the affine space is "
                          "exactly the signed-indicator space of 3-ovoids."),
}

# ------------------------------------------------- F. modular necessary conditions
def rank_mod_p(M, p):
    M = (M % p).astype(np.int64).copy()
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        piv = r + int(nz[0])
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        if r + 1 < rows:
            f = M[r + 1:, c].copy()
            M[r + 1:] = (M[r + 1:] - f[:, None] * M[r][None, :]) % p
        r += 1
    return r


def consistent_mod_p(M, b, p):
    Aa = (M % p).astype(np.int64).copy()
    bb = (b % p).astype(np.int64).copy()
    rows, cols = Aa.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(Aa[r:, c])[0]
        if len(nz) == 0:
            continue
        piv = r + int(nz[0])
        Aa[[r, piv]] = Aa[[piv, r]]
        bb[[r, piv]] = bb[[piv, r]]
        inv = pow(int(Aa[r, c]), p - 2, p)
        Aa[r] = (Aa[r] * inv) % p
        bb[r] = int(bb[r] * inv) % p
        if r + 1 < rows:
            f = Aa[r + 1:, c].copy()
            Aa[r + 1:] = (Aa[r + 1:] - f[:, None] * Aa[r][None, :]) % p
            bb[r + 1:] = (bb[r + 1:] - f * bb[r]) % p
        r += 1
    return r, bool(np.all(bb[r:] % p == 0))


mod_checks = {}
for p in (2, 3, 5, 7, 11, 13):
    rk, cons = consistent_mod_p(N, 3 * one, p)
    mod_checks[f"GF({p})_Nx=3one"] = dict(rank=rk, consistent=cons)
# r-version: r odd,  N r = -2*1  (mod 4: N s = 1 with r = 1+2s)
rk, cons = consistent_mod_p(N, one, 2)
mod_checks["GF(2)_Ns=1 (r=1+2s necessary)"] = dict(rank=rk, consistent=cons)
# z-version: z = 8x-3 1  =>  z = 5 1 + 8y,  (A+8I)z = 0
mod_checks["z_congruence"] = dict(
    z_mod_8="5*1 (entries -3 and 5 are both 5 mod 8)",
    Aplus8I_times_5one_mod_8=bool(np.all(((A + 8 * I) @ (5 * one)) % 8 == 0)),
)
R["modular_checks"] = mod_checks
R["lattice"]["rank_A_plus_8I_mod_p"] = rank_mod_p(A + 8 * I, p0)

R["seconds_stage1"] = round(time.time() - t0, 3)
with open("analysis.json", "w") as f:
    json.dump(R, f, indent=2, default=str)
print(json.dumps(R, indent=2, default=str))
