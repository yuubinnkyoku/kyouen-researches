"""Step 4: explicit Singer order-25 element on W(3,7) and exact invariant monomial counts.

DeepSeek claimed invariant ambient dim deg<=3 is ~436321.  We construct an
explicit g in Sp(4,7) (order 25), verify its action on the frame_data points and
lines, and compute Burnside orbit counts of monomials of degree <= 3 in the 400
x-variables (where g acts by permuting variables, so invariants are monomial).
"""
import itertools
import json
import pathlib
import sys
import time
from fractions import Fraction

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, load_frame_data, incidence_from_lines, rref_mod, save_json

OUT = pathlib.Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)
p = 7

# ---- explicit order-25 matrix C over F7 with invariant alternating form J ----
# f = x^4 + 2 x^3 + 4 x^2 + 2 x + 1 is an irreducible factor of Phi_25 over F7.
C = np.array([[0, 0, 0, 6], [1, 0, 0, 5], [0, 1, 0, 3], [0, 0, 1, 5]], dtype=np.int64) % p
J = np.array([[0, 0, 1, 5], [0, 0, 0, 1], [6, 0, 0, 0], [2, 6, 0, 0]], dtype=np.int64) % p
assert np.array_equal(np.linalg.matrix_power(C, 25) % p, np.eye(4, dtype=np.int64))
assert not np.array_equal(np.linalg.matrix_power(C, 5) % p, np.eye(4, dtype=np.int64))
assert np.array_equal(C.T @ J @ C % p, J), "C does not preserve J"
print("C order 25 (C^25=I, C^5!=I); C^T J C=J verified")

# ---- conjugate to the standard symplectic form of wplane.py / frame_data.txt ----
J0 = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=np.int64) % p
T = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 2], [0, 0, 0, 1]], dtype=np.int64) % p
assert np.array_equal(T.T @ J @ T % p, J0), "T not symplectic equivalence"
Tinv = np.round(np.linalg.inv(T.astype(float))).astype(np.int64) % p
assert np.array_equal(T @ Tinv % p, np.eye(4, dtype=np.int64))
g = (Tinv @ C @ T) % p
assert np.array_equal(g.T @ J0 @ g % p, J0), "g not in Sp(J0)"
assert np.array_equal(np.linalg.matrix_power(g, 25) % p, np.eye(4, dtype=np.int64))
print("g = T^{-1} C T in Sp(4,7) wrt standard form:\n", g.tolist())

# ---- action on frame_data points and lines ----
points, lines, rest = load_frame_data()
idx = {q: i for i, q in enumerate(points)}


def canon(v):
    v = tuple(int(x) % p for x in v)
    for c in v:
        if c:
            inv = pow(c, -1, p)
            return tuple((x * inv) % p for x in v)
    return None


def act_point(q):
    return canon((g @ np.array(q, dtype=np.int64)) % p)


permP = [idx[act_point(q)] for q in points]
assert sorted(permP) == list(range(400))
# induced action on lines
line_sets = {frozenset(L): i for i, L in enumerate(lines)}
permL = []
for L in lines:
    img = frozenset(permP[x] for x in L)
    assert img in line_sets, "g does not map isotropic line to an isotropic line in frame_data"
    permL.append(line_sets[img])
assert sorted(permL) == list(range(400))


def cycles(perm):
    n = len(perm)
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        j = i
        cyc = []
        while not seen[j]:
            seen[j] = True
            cyc.append(j)
            j = perm[j]
        out.append(cyc)
    return out


def compose(a, b):
    return [a[b[i]] for i in range(len(a))]


# order checks on permutations
def perm_power(k):
    M = list(range(400))
    for _ in range(k):
        M = compose(permP, M)
    return M


assert perm_power(25) == list(range(400))
assert perm_power(5) != list(range(400))
cycP = cycles(permP)
cycL = cycles(permL)
print("point orbits:", len(cycP), "sizes:", sorted(set(len(c) for c in cycP)))
print("line orbits: ", len(cycL), "sizes:", sorted(set(len(c) for c in cycL)))
assert sorted(len(c) for c in cycP) == [25] * 16
assert sorted(len(c) for c in cycL) == [25] * 16

# ---- Burnside counts of monomial orbits of exact degree d in 400 x-variables ----
def fixed_monomials_exact(perm, d):
    """Number of monomials of exact total degree d fixed by permutation on variables.
    Cycles of length l: fixed monomial is product over cycles of monomial in l variables
    all with equal exponent m>=0; contributes degree m*l. Generating function prod (1-t^l)^-1.
    """

    def gen(perm):
        # polynomial coeff up to degree d
        f = [0] * (d + 1)
        f[0] = 1
        for cyc in cycles(perm):
            l = len(cyc)
            # multiply by 1 + t^l + t^{2l} + ...
            nf = f[:]
            for k in range(1, d // l + 1):
                shift = k * l
                for t in range(d - shift + 1):
                    nf[t + shift] += f[t]
            f = nf
        return f

    return gen(perm)[d]


burn = {}
for d in range(4):
    total = 0
    details = []
    for k in range(25):
        pk = perm_power(k)
        fxd = fixed_monomials_exact(pk, d)
        total += fxd
        if k in (0, 1, 5):
            details.append({"k": k, "fixed_exact_d": fxd, "cycle_lengths": sorted(set(len(c) for c in cycles(pk)))})
    assert total % 25 == 0, (d, total)
    burn[d] = {"exact_d_orbits": total // 25, "burnside_sum": total, "details": details}
    print(f"degree exactly {d}: Burnside sum {total}, orbits/invariant dim = {total // 25}")

# sanity: total monomials exact degree d in 400 variables
tot_exact = {0: 1, 1: 400, 2: 400 * 401 // 2, 3: 400 * 401 * 402 // 6}
inv_exact = {d: burn[d]["exact_d_orbits"] for d in range(4)}
for d in range(4):
    assert inv_exact[d] == (tot_exact[d] + 24 * (1 if d == 0 else 0)) // 25
assert inv_exact == {0: 1, 1: 16, 2: 3208, 3: 429872}
cum = {}
s = 0
for d in range(4):
    s += inv_exact[d]
    cum[d] = s
print("invariant dim R_<=d in x variables:", cum)

res = {
    "C": C.tolist(), "J": J.tolist(), "T": T.tolist(), "g_std": g.tolist(),
    "point_orbit_sizes": sorted(len(c) for c in cycP),
    "line_orbit_sizes": sorted(len(c) for c in cycL),
    "num_point_orbits": len(cycP), "num_line_orbits": len(cycL),
    "monomials_exact_degree": tot_exact,
    "fixed_monomials_nonidentity": {str(k): fixed_monomials_exact(perm_power(k), 3) for k in (1, 5, 10, 20, 24)},
    "invariant_exact_orbits": inv_exact,
    "invariant_dim_upto": cum,
    "deepseek_claim_invariant_dim_upto3": 436321,
    "deepseek_claim_error": 436321 - cum[3],
    "invariant_domain_dim_degree3_certificate": 16 * cum[2] + 16 * cum[1],
    "invariant_domain_breakdown": {"line_orbits_times_R_le2_inv": 16 * cum[2],
                                   "point_orbits_times_R_le1_inv": 16 * cum[1]},
    "full_x_macaulay_dimensions_degree3": {"ambient_rows": sum(tot_exact.values()),
                                          "columns_linear_generators": 400 * (1 + 400 + tot_exact[2]),
                                          "columns_quadratic_generators": 400 * (1 + 400)},
    "full_affine_z_macaulay_dimensions_degree3": {"ambient_rows": 1 + 175 + 15400 + 908600,
                                                  "columns": 400 * (1 + 175)},
}
save_json(OUT / "step4_singer_counts.json", res)
print("saved", OUT / "step4_singer_counts.json")
