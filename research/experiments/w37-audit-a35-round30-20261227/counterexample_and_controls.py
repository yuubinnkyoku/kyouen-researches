#!/usr/bin/env python3
"""Controls for the audit model + explicit counterexample to worker's old B-forcing step.

(a) Positive controls: relaxing the 8-direction independence to a single u in mu8
    makes the same MILP/equations feasible; decode and directly validate multiset.
(b) Counterexample to REPORT earlier Step1 inference: in worker field F49=F7[w]/(w^2-3),
    c=(1,1) direction D, B={1,2,3,5}: rank M(c,B)=4, unique null relation is G_Z(X)*(X-g1),
    whose X^5 coefficient is nonzero, so alpha_c^(5) is not forced zero by (F).
(c) LP status by k, already from own_lp_results.json.
"""
import json, sys, cmath, itertools
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit_a35 as a

out = {}
# ---------- (a) positive controls ----------
controls = []
for m in [{1: 1, 2: 1, 3: 1, 4: 2}, {2: 1, 3: 1, 4: 1, 5: 1, 6: 1}, {1: 1, 2: 4}, {1: 5}]:
    for us_name, us in [("single_u_1", (a.ONE,)), ("two_u_plusminus1", (a.ONE, a.neg(a.ONE)))]:
        r = a.solve_highs(m, us=us, tl=30.0)
        rec = {"m": {str(s): m[s] for s in m}, "us": us_name, "status": r["status"], "time": r["time"]}
        if r["status"] == 0:
            ok = a.validate_solution(m, r["sol_x"], r["sol_y"], us=us)
            # also confirm it FAILS at least one full 8-u check if validation full is not applicable
            rec["validated_on_us"] = ok
            rec["selected_x_count"] = len(r["sol_x"])
        controls.append(rec)
out["positive_controls"] = controls
print("POSITIVE CONTROLS:")
for r in controls:
    print(" ", r)

# ---------- (b) explicit null-relation counterexample in worker's field model theta=3 ----------
P = 7
def mul3(x, y):
    a, b = x; c, d = y
    return ((a*c + 3*b*d) % P, (a*d + b*c) % P)
def pw3(x, e):
    r = (1, 0)
    for _ in range(e): r = mul3(r, x)
    return r
def tr3(x): return (2*x[0]) % P
F = [(i, j) for i in range(P) for j in range(P)]
FN = [x for x in F if x != (0, 0)]
MU = sorted([x for x in FN if pw3(x, 8) == (1, 0)])
# complex zeta
z = cmath.exp(2j*cmath.pi/7)
def chi(c, x, q=0):
    # return zeta^Tr(c x) numerically (or mod q when q)
    e = tr3(mul3(c, x))
    return (pow(ZQ, e, q) if q else z**e)
c = (1, 1)  # direction D in theta=3 model: Z={2,3,4,5}
# c=(1,1) has Tr(c u)
Z = sorted(set(tr3(mul3(c, u)) for u in MU))
assert Z == [2, 3, 4, 5], Z
# exact polynomial G_Z(X)=prod_{zz in Z}(X - zeta^zz) coefficients in Q(zeta) represented numeric complex high precision via mpmath? use exact integer cyclotomic ops copied conceptually
# Use Python's decimal? Instead use exact integer polynomial in t=zeta with Phi7 relation via sympy minimal? Implement Z[zeta] vectors independent.
def cy_add(a, b): return [a[i] + b[i] for i in range(6)]
def cy_mul(a, b):
    tmp = [0]*11
    for i in range(6):
        if a[i]:
            for j in range(6):
                if b[j]: tmp[i+j] += a[i]*b[j]
    for d in range(10, 5, -1):
        coef = tmp[d]
        if coef:
            tmp[d] = 0
            for k in range(6): tmp[d-6+k] -= coef
    return tmp[:6]
def cy_zeta(e):
    e %= 7
    if e < 6:
        v = [0]*6; v[e] = 1; return v
    return [-1]*6
def cy_sub(a, b): return [a[i]-b[i] for i in range(6)]
poly = [[1, 0, 0, 0, 0, 0]]
for zz in Z:
    root = cy_zeta(zz)
    new = [[0]*6 for _ in range(len(poly)+1)]
    for i, aa in enumerate(poly):
        new[i] = cy_add(new[i], cy_mul([-x for x in root], aa))
        new[i+1] = cy_add(new[i+1], aa)
    poly = new
g = poly  # g[0..4]
assert len(g) == 5 and g[4] == [1, 0, 0, 0, 0, 0] and g[0] == [1, 0, 0, 0, 0, 0]
assert g[1] == g[3]
# P = G_Z * (X - g1): coefficients p_j = g_{j-1} - g1*g_j (with g out of range 0)
def cy_iszero(v): return all(x == 0 for x in v)
p = []
for j in range(7):
    term = cy_sub(g[j-1] if 0 <= j-1 < len(g) else [0]*6,
                  cy_mul(g[1], g[j]) if j < len(g) else [0]*6)
    p.append(term)
# p[0] should = -g1, p[5]=g4=1, p[4]=0, p[6]=0
assert p[4] == [0]*6 and p[5] == [1, 0, 0, 0, 0, 0] and cy_iszero(p[6]) and not cy_iszero(p[0])
assert p[5] == g[4]
# support
support = [j for j in range(7) if not cy_iszero(p[j])]
assert support == [0, 1, 2, 3, 5], support
B = [1, 2, 3, 5]
# build complex matrix M rows u in MU, cols 1 then chi(c*s,u) for s in B
M = []
for u in MU:
    row = [1.0 + 0j]
    for s in B:
        row.append(z ** tr3(mul3(c, mul3((s, 0), u))))
    M.append(row)
# Gaussian elimination complex for rank and nullspace
def rref_null(M):
    A = [row[:] for row in M]
    rows, cols = len(A), len(A[0])
    pivots = []
    r = 0
    for col in range(cols):
        piv = None
        for rr in range(r, rows):
            if abs(A[rr][col]) > 1e-9: piv = rr; break
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv = 1.0 / A[r][col]
        A[r] = [v * inv for v in A[r]]
        for rr in range(rows):
            if rr != r and abs(A[rr][col]) > 1e-12:
                f = A[rr][col]
                A[rr] = [A[rr][k] - f * A[r][k] for k in range(cols)]
        pivots.append(col); r += 1
    free = [j for j in range(cols) if j not in pivots]
    null = []
    for f in free:
        v = [0j]*cols; v[f] = 1.0
        for ri, pc in enumerate(pivots):
            v[pc] = -A[ri][f]
        null.append(v)
    return pivots, null, A
pivots, null, _ = rref_null(M)
assert len(pivots) == 4 and len(null) == 1, (len(pivots), len(null))
nv = null[0]
# compare null vector to p coefficients on columns [0,1,2,3,5]
pv = [sum(p[j][k] * z**k for k in range(6)) for j in [0, 1, 2, 3, 5]]
# ratio nv / pv
ratios = [nv[i]/pv[i] for i in range(5)]
assert max(abs(ratios[i]-ratios[0]) for i in range(5)) < 1e-8
L = ratios[0]
alpha_ratio = [-L*x for x in pv]  # (tau, -alpha_s)=L*pv -> tau=L*p0, alpha_s=-L*p_s
out["counterexample_B1235"] = {
    "field": "F49=F7[w]/(w^2-3)", "c": list(c), "B": B, "Z": Z,
    "rank_M": len(pivots), "nullity": len(null),
    "G_support": [j for j in range(5) if not cy_iszero(g[j])],
    "G_coeffs_numeric": [round(sum(g[j][k]*z**k for k in range(6)).real, 8) for j in range(5)],
    "P=G*(X-g1)_support": support,
    "P_coeffs_degree0..6_numeric": [round(sum(p[j][k]*z**k for k in range(6)).real, 8) for j in range(7)],
    "null_relation_coeff_on_s1_s2_s3_s5": [round(x.real, 8) + 1j*round(x.imag, 8) for x in pv[1:]],
    "nonzero_X5_coefficient": p[5],
    "conclusion": "(F) for c in D leaves (tau,-alpha_s) proportional to this null vector; coefficient on alpha_c^(5) is nonzero (X^5 coeff 1). alpha_c^(5) is NOT forced to 0. Old Step1 inference is invalid; B={1,2,3,4} not established.",
}
out["counterexample_B1235"]["null_relation_coeff_on_s1_s2_s3_s5"] = [str(x) for x in out["counterexample_B1235"]["null_relation_coeff_on_s1_s2_s3_s5"]]
print("COUNTEREXAMPLE:", json.dumps(out["counterexample_B1235"], indent=1))

# ---------- (c) LP summary ----------
d = json.load(open(HERE / "own_lp_results.json"))
from collections import Counter
lp_by_k = {}
for r in d["results"]:
    lp_by_k.setdefault(str(r["k"]), Counter())[f"status={r['status']} success={r['success']}"] += 1
out["lp_by_k"] = {k: dict(v) for k, v in lp_by_k.items()}
print("LP BY K:", out["lp_by_k"])
(HERE / "counterexample_controls_results.json").write_text(json.dumps(out, indent=1, default=str))
