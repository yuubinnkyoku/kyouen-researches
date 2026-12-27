#!/usr/bin/env python3
"""Round30 certificate: restricted S0-contained trades with a=35 do not exist.

Scratch only. Exact finite computations:
  1. F49=F7[w]/(w^2-3), mu8, Z_c=Tr(c*mu8), exact ranks mod primes q=1 mod 7.
  2. Exact cyclotomic coefficients of G_Z(X)=prod_{z in Z}(X-zeta^z).
  3. 0-1 linear feasibility for ALL surviving a=35 histograms:
       k=5: 6 supports x 1 profile; k=4 mixed: 15 supports x 4 choices = 60.
     Independent exact CP-SAT (OR-Tools) and HiGHS MILP cross-check.
Writes certificate.json next to this file.
"""
from __future__ import annotations
import hashlib, itertools, json, math, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 7

# ---------------- F49 arithmetic ----------------
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
def sub(x, y): return add(x, neg(y))
def mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)
def pw(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def tr(x): return (2 * x[0]) % P
ZERO = (0, 0); ONE = (1, 0)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted([x for x in FN if pw(x, 8) == ONE])
assert len(F) == 49 and len(FN) == 48 and len(MU8) == 8
assert all(pw(x, 48) == ONE for x in FN)
assert {pw(x, 6) for x in FN} == set(MU8)
assert neg(ONE) in MU8 and all(neg(u) in MU8 for u in MU8)
def slope(c):
    if c[0] == 0: return 'inf'
    return (c[1] * pow(c[0], -1, P)) % P
D_DIRS = [1, 2, 5, 6]; I_DIRS = [0, 3, 4, 'inf']
ALL_DIRS = [0, 1, 2, 3, 4, 5, 6, 'inf']
assert set(D_DIRS) | set(I_DIRS) == set(ALL_DIRS)
assert all(slope(c) in ALL_DIRS for c in FN)

# ---------------- Z_c = Tr(c*mu8) ----------------
Z_of = {}
Zcount = {}
for c in FN:
    Z = tuple(sorted(set(tr(mul(c, u)) for u in MU8)))
    Z_of[c] = Z
    Zcount[Z] = Zcount.get(Z, 0) + 1
    if slope(c) in D_DIRS:
        assert len(Z) == 4 and sum(Z) % P == 0 and tuple(sorted((-z) % P for z in Z)) == Z
    else:
        assert len(Z) == 5 and sum(Z) % P == 0 and tuple(sorted((-z) % P for z in Z)) == Z
DZ = sorted(Z for Z in Zcount if len(Z) == 4)
IZ = sorted(Z for Z in Zcount if len(Z) == 5)
assert len(DZ) == 3 and len(IZ) == 3
assert all(Zcount[Z] == 8 for Z in DZ) and all(Zcount[Z] == 8 for Z in IZ)

# ---------------- exact ranks mod good primes ----------------
def primitive_root(q):
    n = q - 1; fac = set(); d = 2; m = n
    while d * d <= m:
        while m % d == 0: fac.add(d); m //= d
        d += 1
    if m > 1: fac.add(m)
    for g in range(2, q):
        if all(pow(g, n // p, q) != 1 for p in fac): return g
    raise ValueError
def rank_mod(M, q):
    A = [[v % q for v in row] for row in M]
    m = len(A); n = len(A[0]); rank = 0; row = 0
    for col in range(n):
        piv = None
        for r in range(row, m):
            if A[r][col]: piv = r; break
        if piv is None: continue
        A[row], A[piv] = A[piv], A[row]
        inv = pow(A[row][col], -1, q)
        A[row] = [(v * inv) % q for v in A[row]]
        for r in range(row + 1, m):
            f = A[r][col]
            if f: A[r] = [(A[r][c] - f * A[row][c]) % q for c in range(n)]
        rank += 1; row += 1
        if row == m: break
    return rank
PRIMES = [29, 43]
ZETA = {}
for q in PRIMES:
    g = primitive_root(q); z = pow(g, (q - 1) // 7, q)
    assert pow(z, 7, q) == 1 and z != 1
    ZETA[q] = z
def char_matrix(q, c, S):
    z = ZETA[q]
    cols = [[1] * 8]
    for s in S:
        cols.append([pow(z, tr(mul(c, mul((s % P, 0), u))), q) for u in MU8])
    return [[cols[j][i] for j in range(len(cols))] for i in range(8)]
rank_stats = {"primes": PRIMES,
              "k4_S_size4": {"matrices_checked": 0, "all_equal_absZ": True},
              "k5_S_size5": {"matrices_checked": 0, "all_equal_absZ": True}}
for k, key in [(4, "k4_S_size4"), (5, "k5_S_size5")]:
    for S in itertools.combinations(range(1, 7), k):
        for c in FN:
            for q in PRIMES:
                rk = rank_mod(char_matrix(q, c, S), q)
                assert rk == len(Z_of[c]), (k, q, c, S, rk, len(Z_of[c]))
                rank_stats[key]["matrices_checked"] += 1
# row-reduction upper bound: entries depend on u only through z=Tr(cu); |Z_c| distinct rows values
# => rank <= |Z_c|; modular rank equal |Z_c| gives exact rank = |Z_c| over Q(zeta_7).
rank_stats["upper_bound_reason"] = "rows u with same z=Tr(cu) are identical; #distinct z = |Z_c|"

# ---------------- exact cyclotomic arithmetic in Z[zeta], zeta^7=1, Phi7 ----------------
# represent sum_{i=0}^5 a_i zeta^i (basis 1,zeta,...,zeta^5); multiplication reduces with zeta^6=-(1+...+zeta^5)
def cy_add(a, b): return [(a[i] + b[i]) for i in range(6)]
def cy_sub(a, b): return [(a[i] - b[i]) for i in range(6)]
def cy_mul(a, b):
    tmp = [0] * 11
    for i in range(6):
        if a[i]:
            for j in range(6):
                if b[j]: tmp[i + j] += a[i] * b[j]
    # reduce high degrees d>=6 using zeta^d = zeta^{d-6} * zeta^6 = -sum_{k=0}^5 zeta^{d-6+k}
    for d in range(10, 5, -1):
        coef = tmp[d]
        if coef:
            tmp[d] = 0
            for k in range(6): tmp[d - 6 + k] -= coef
    return tmp[:6]
def cy_pow_zeta(e):
    e %= 7
    if e < 6:
        v = [0] * 6; v[e] = 1; return v
    return [-1] * 6
def cy_eval_real(v):
    # numerical value using zeta=e^{2pi i/7}; for real-element sanity display only
    z = complex(math.cos(2 * math.pi / 7), math.sin(2 * math.pi / 7))
    return sum(v[i] * (z ** i) for i in range(6)).real
G = {}
for Z in DZ + IZ:
    poly = [[1] + [0] * 5]  # ascending coefficients; coeff of X^0 first
    for zz in Z:
        r = cy_pow_zeta(zz)
        nr = [(-x) for x in r]
        new = [[0] * 6 for _ in range(len(poly) + 1)]
        for i, a in enumerate(poly):
            new[i] = cy_add(new[i], cy_mul(nr, a))
            new[i + 1] = cy_add(new[i + 1], a)
        poly = new
    G[Z] = poly
D_coeff = {str(Z): [cy_eval_real(v) for v in G[Z]] for Z in DZ}
I_coeff = {str(Z): [cy_eval_real(v) for v in G[Z]] for Z in IZ}
for Z in DZ:
    g = G[Z]
    assert len(g) == 5 and g[4] == [1, 0, 0, 0, 0, 0] and g[0] == [1, 0, 0, 0, 0, 0]
    assert g[1] == g[3]
    assert all(any(v != 0 for v in coef) for coef in g)  # g0..g4 all nonzero
for Z in IZ:
    h = G[Z]
    assert len(h) == 6 and h[5] == [1, 0, 0, 0, 0, 0] and h[0] == [-1, 0, 0, 0, 0, 0]
    assert all(any(v != 0 for v in coef) for coef in h)
    assert h[4] == cy_sub([0] * 6, h[1]) and h[3] == cy_sub([0] * 6, h[2])  # anti-palindromic h_{5-j}=-h_j

# ---------------- 0-1 linear model for a=35 ----------------
# x[s,a] in {0,1}: a belongs to A_s (within-class distinct). row sums = 7 m_s.
# y[t] in {0,1}, t in F49*; y[0]=0.
# For every t in F49 and every u in mu8: sum_s x[s, t - s*u] = y[t].
# For t=0 every summand is x[s, -s*u] with -s*u in s*mu8; those cells are forbidden
# by nonsingularity a not in s*mu8 (and -mu8=mu8), so t=0 is automatically satisfied.
# Equivalence with (R) is exact: LHS is multiplicity of t in {a+s u : a in A_s, s in B}.
MU8_SET = set(MU8)
def valid_cells(s):
    forb = set(mul((s, 0), u) for u in MU8)
    return [a for a in F if a not in forb]
VALID = {s: valid_cells(s) for s in range(1, 7)}
assert all(len(VALID[s]) == 41 for s in range(1, 7))

from ortools.sat.python import cp_model
def solve_cpsat(m, time_limit=30.0):
    B = sorted(m)
    model = cp_model.CpModel()
    x = {}
    for s in B:
        for a in VALID[s]:
            x[s, a] = model.NewBoolVar(f'x_{s}_{a[0]}_{a[1]}')
        # m[s] is m_s, the number of 7-point blocks in class s: |A_s| = 7*m_s
        model.Add(sum(x[s, a] for a in VALID[s]) == 7 * m[s])
    y = {t: model.NewBoolVar(f'y_{t[0]}_{t[1]}') for t in FN}
    # |T| = a = 5 * 7 = 35; NB sum(m.values()) is only 5 (the number of 7-point blocks)
    model.Add(sum(y.values()) == 35)
    for t in FN:
        for u in MU8:
            terms = []
            for s in B:
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]: terms.append(x[s, a])
            model.Add(sum(terms) == y[t])
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 1
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.log_search_progress = False
    status = solver.Solve(model)
    return {"status": solver.StatusName(status), "wall_time": solver.WallTime(),
            "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(),
            "booleans": len(model.Proto().variables)}
assert solve_cpsat({1: 8, 2: 8}, time_limit=1)["status"] in ("OPTIMAL", "FEASIBLE", "UNKNOWN", "INFEASIBLE")

# independent HiGHS MILP model via scipy (floating-point MIP solver, cross-check only)
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
from scipy.sparse import lil_matrix
def build_highs(m):
    B = sorted(m)
    vars_ = [("x", s, a) for s in B for a in VALID[s]] + [("y", t) for t in FN]
    idx = {v: i for i, v in enumerate(vars_)}
    rows = []; lb = []; ub = []
    for s in B:
        rows.append([(idx[("x", s, a)], 1) for a in VALID[s]]); lb.append(7 * m[s]); ub.append(7 * m[s])
    rows.append([(idx[("y", t)], 1) for t in FN]); lb.append(35); ub.append(35)
    for t in FN:
        for u in MU8:
            ent = []
            for s in B:
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]: ent.append((idx[("x", s, a)], 1))
            ent.append((idx[("y", t)], -1))
            rows.append(ent); lb.append(0); ub.append(0)
    A = lil_matrix((len(rows), len(vars_)))
    for i, ent in enumerate(rows):
        for j, v in ent: A[i, j] = v
    return vars_, A.tocsr(), np.array(lb, float), np.array(ub, float)
def solve_highs(m, time_limit=30.0):
    vars_, A, lb, ub = build_highs(m)
    n = len(vars_)
    t0 = time.time()
    res = milp(c=np.zeros(n), integrality=np.ones(n), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, lb, ub),
               options={"time_limit": time_limit, "mip_rel_gap": 0.0, "presolve": True})
    return {"status": int(res.status), "message": res.message, "wall_time": time.time() - t0}
def lp_feasible(m, time_limit=30.0):
    vars_, A, lb, ub = build_highs(m)
    n = len(vars_)
    res = linprog(c=np.zeros(n), A_eq=A, b_eq=lb, bounds=[(0, 1)] * n, method="highs")
    return {"status": int(res.status), "feasible": bool(res.success), "message": res.message}

# ---------------- enumerate all a=35 histograms ----------------
results = []
t_start = time.time()
# k=5: B is F7* minus one r; all m_s=1
for r in range(1, 7):
    B = [s for s in range(1, 7) if s != r]
    m = {s: 1 for s in B}
    assert sum(m.values()) == 5
    cp = solve_cpsat(m); hs = solve_highs(m); lp = lp_feasible(m)
    assert cp["status"] == "INFEASIBLE" and hs["status"] == 2, (m, cp, hs)
    results.append({"a": 35, "kind": "k5", "B": B, "m": {str(s): m[s] for s in B},
                    "cpsat": cp, "highs_milp": hs, "highs_lp_relaxation": lp})
# k=4 mixed profile (2,1,1,1): choose 4-subset B and doubled class in B
for Bt in itertools.combinations(range(1, 7), 4):
    B = list(Bt)
    for big in B:
        m = {s: (2 if s == big else 1) for s in B}
        assert sum(m.values()) == 5 and len(B) == 4
        cp = solve_cpsat(m); hs = solve_highs(m); lp = lp_feasible(m)
        assert cp["status"] == "INFEASIBLE" and hs["status"] == 2, (m, cp, hs)
        assert not lp["feasible"], (m, lp)
        results.append({"a": 35, "kind": "k4_mixed", "B": B, "big": big,
                        "m": {str(s): m[s] for s in B},
                        "cpsat": cp, "highs_milp": hs, "highs_lp_relaxation": lp})
assert len(results) == 66
assert sum(1 for x in results if x["kind"] == "k5") == 6
assert sum(1 for x in results if x["kind"] == "k4_mixed") == 60
assert all(x["cpsat"]["status"] == "INFEASIBLE" for x in results)
assert all(x["highs_milp"]["status"] == 2 for x in results)
assert all((not x["highs_lp_relaxation"]["feasible"]) for x in results if x["kind"] == "k4_mixed")
assert all(x["highs_lp_relaxation"]["feasible"] for x in results if x["kind"] == "k5")

out = {
    "scope": "restricted S0-contained equal-incidence partial-spread trades; inherited round28 reduction (R) and n_s=7m_s, b_i!=0",
    "field": {"model": "F49=F7[w]/(w^2-3)", "mu8": [list(x) for x in MU8],
              "D_dirs": D_DIRS, "I_dirs": I_DIRS},
    "Z_c": {"D_sets": [list(Z) for Z in DZ], "I_sets": [list(Z) for Z in IZ],
            "counts": {str(Z): Zcount[Z] for Z in DZ + IZ}},
    "exact_ranks": rank_stats,
    "G_coefficients": {"D": D_coeff, "I": I_coeff,
                        "note": "D: G=1+g1 X+g2 X^2+g1 X^3+X^4 with g1,g2 nonzero; I: degree5 anti-palindromic with all coefficients nonzero; exact cyclotomic integral vectors verified nonzero in code"},
    "analytic_k4_reduction": {
        "status": "CONDITIONAL / exploratory only; NOT used to force B or to eliminate any histogram",
        "conditional_assumption": "B={1,2,3,4}",
        "conditional_consequences": [
            "for c in I: alpha_c^s=0 for s in B and tau_c=0 (full column rank 5)",
            "for c in D: unique null relation is a multiple of G_Z because P=tau-sum alpha_s X^s has degree<=4 and vanishes on the 4-point K, so P=lambda*G_Z; all g0..g4 are nonzero",
            "under B={1,2,3,4}: alpha_c^4=-lambda_c, tau_c=lambda_c for c in D, both zero for c in I",
            "under B={1,2,3,4}: Parseval gives N4(49-N4)=490 with N4=7m4 in {7,14}, hence N4=14, m4=2, m1=m2=m3=1",
            "under B={1,2,3,4}: g3=g1 and alpha_c^1=alpha_c^3 for all c, so A1=A3 as sets",
            "under B={1,2,3,4}: tau_c=-alpha_c^4 for all c!=0, hence by inverse Fourier A4=F49\\T (|C|=14, 0 in C)"
        ],
        "not_valid_unconditionally": "The claim that B must be {1,2,3,4} or that a class with s in {5,6} has alpha_c^s=0 on D was a null-relation error. For B={1,2,3,5}, missing exponents are 4 and 6; P=a*G_Z(X)*(X-g1) (i.e. G_Z(X)(aX+b) with b=-a*g1) has support {0,1,2,3,5} and nonzero coefficient a at s=5. P is not forced to be a multiple of G_Z alone. All supports other than {1,2,3,4} are therefore handled only by the exact 0-1 model / LP.",
        "counterexample_to_unconditional_relation": {
            "B": [1, 2, 3, 5],
            "missing_exponents": [4, 6],
            "quotient": "aX+b with a*g1+b=0, i.e. proportional to X-g1",
            "support_of_P": [0, 1, 2, 3, 5],
            "coefficient_at_5": "a*g4 = a != 0",
        },
        "note": "The conditional Parseval reduction is genuine but is not a contradiction and does not cover supports other than {1,2,3,4}. Final elimination of all 60 k4 mixed histograms is by the exact 0-1 model: CP-SAT and HiGHS MILP INFEASIBLE for 60/60, and the LP relaxation itself is infeasible for all 60 k4 mixed histograms; the six k5 LP relaxations are feasible and need integrality."},
    "ilp_model": {
        "variables": "x[s,a] binary for s in B, a in F49 \\ s*mu8 (41 cells/class); y[t] binary t in F49*, y[0]=0",
        "constraints": ["sum_a x[s,a] = 7 m_s (7 for every k5 class; 14 for the doubled k4 class and 7 for the other three)", "sum_t y[t] = 35", "for every t in F49*, u in mu8: sum_{s in B} x[s, t - s*u] = y[t]"],
        "t0_note": "t=0 equations reduce to x[s,-s*u]=0, identical to forbidden nonsingular cells since -mu8=mu8",
        "equivalence": "LHS is the multiplicity of t in the multiset {a+s u: a in A_s, s in B}; equality to y[t] independent of u is exactly (R)",
    },
    "results": results,
    "summary": {"a": 35, "histograms_total": 66, "k5_histograms": 6, "k4_mixed_histograms": 60,
                "k_le_3": "excluded analytically by rounds 28/29 (|B|<=3 Fourier rank -> uniform noninteger multiplicity)",
                "cpsat_all_infeasible": True, "highs_milp_all_infeasible": True,
                "k4_mixed_lp_infeasible_all": 60,
                "k5_lp_feasible_all": 6,
                "all_k4_lp_infeasible_only": True,
                "corrected_model_note": "class row sums are |A_s|=7*m_s (7 or14), y sums to |T|=35; an intermediate draft used only m_s=1/2 as row sums and summed y to 5, making INFEASIBLE vacuous; final certificate uses corrected |A_s|=7*m_s and sum y=35",
                "total_wall_time": time.time() - t_start},
    "verdict": "No restricted S0-contained trade with a=35 exists. Combined with 7|a and a=7,14,21,28 exclusions, every nonempty restricted S0-contained trade has a>=42 (existence at 42 not asserted).",
}
out["artifact_sha256"] = None
(HERE / "certificate.json").write_text(json.dumps(out, indent=1, sort_keys=True, default=str))
print("mu8:", MU8)
print("D Z sets:", [list(Z) for Z in DZ], "counts", [Zcount[Z] for Z in DZ])
print("I Z sets:", [list(Z) for Z in IZ], "counts", [Zcount[Z] for Z in IZ])
print("D G coefficients (numeric):")
for Z in DZ: print("  ", Z, [round(v, 5) for v in D_coeff[str(Z)]])
print("I G coefficients (numeric):")
for Z in IZ: print("  ", Z, [round(v, 5) for v in I_coeff[str(Z)]])
print("exact rank checks:", rank_stats["k4_S_size4"], rank_stats["k5_S_size5"])
print("a=35 histograms tested:", len(results), "k5", 6, "k4_mixed", 60)
print("CP-SAT INFEASIBLE:", sum(x["cpsat"]["status"] == "INFEASIBLE" for x in results), "/66")
print("HiGHS MILP infeasible:", sum(x["highs_milp"]["status"] == 2 for x in results), "/66")
print("k4 mixed LP relaxation infeasible:", sum((not x["highs_lp_relaxation"]["feasible"]) for x in results if x["kind"] == "k4_mixed"), "/60")
print("k5 LP relaxation feasible:", sum((x["highs_lp_relaxation"]["feasible"]) for x in results if x["kind"] == "k5"), "/6")
print("all LP relaxations infeasible:", sum((not x["highs_lp_relaxation"]["feasible"]) for x in results), "/66")
print("total wall time:", round(out["summary"]["total_wall_time"], 3))
print("VERDICT:", out["verdict"])
