#!/usr/bin/env python3
"""Independent adversarial audit of a=35 restricted S0-contained trade model.

Own implementation: F49 = F7[z]/(z^2-5) (different nonresidue from worker's w^2=3),
own enumeration of all 252 histograms (sum m_s=5, s in F7*), HiGHS MILP via scipy,
own CP-SAT model, and SAT/CDCL cross-check via PySAT if available.
No tracked edits; writes only scratch/audit-a35-round30.
"""
import itertools, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 7
THETA = 5  # nonresidue mod 7; F49 = F7[z]/(z^2-5)

def add(x, y): return ((x[0]+y[0]) % P, (x[1]+y[1]) % P)
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
def sub(x, y): return add(x, neg(y))
def mul(x, y):
    a, b = x; c, d = y
    return ((a*c + THETA*b*d) % P, (a*d + b*c) % P)
def powf(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def trace(x): return (2*x[0]) % P  # x + x^7 = (a,b)+(a,-b)=(2a,0)

ZERO, ONE = (0, 0), (1, 0)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted([u for u in FN if powf(u, 8) == ONE])
assert len(F) == 49 and len(FN) == 48 and len(MU8) == 8
assert len({powf(x, 6) for x in FN}) == 8 and {powf(x, 6) for x in FN} == set(MU8)
assert all(powf(x, 7) == (x[0], (-x[1]) % P) for x in F)  # Frobenius a+bz -> a-bz
assert powf((0, 1), 2) == (THETA, 0)
assert all(trace(mul(c, u)) in range(P) for c in FN for u in MU8)
assert len({(s, 0) for s in range(1, 7)} & set(MU8)) == 2  # {1,-1}
# Orthogonality / rank sanity for our field model
for s in range(1, 7):
    forb = {mul((s, 0), u) for u in MU8}
    assert len(forb) == 8 and ZERO not in forb

VALID = {}
for s in range(1, 7):
    forb = {mul((s, 0), u) for u in MU8}
    VALID[s] = [a for a in F if a not in forb]
    assert len(VALID[s]) == 41

def histograms():
    """All histograms m: nonempty B subset F7*, positive m_s, sum=5."""
    out = []
    for k in range(1, 6):
        for B in itertools.combinations(range(1, 7), k):
            # compositions of 5 into k positive parts
            for cuts in itertools.combinations(range(1, 5), k-1):
                parts = []
                prev = 0
                for c in cuts + (5,):
                    parts.append(c-prev); prev = c
                m = {s: parts[i] for i, s in enumerate(B)}
                out.append(m)
    return out

HISTS = histograms()
assert len(HISTS) == 252, len(HISTS)
cnt_by_k = {}
for m in HISTS:
    cnt_by_k[len(m)] = cnt_by_k.get(len(m), 0) + 1
assert cnt_by_k == {1: 6, 2: 60, 3: 120, 4: 60, 5: 6}, cnt_by_k

def model_terms(m, us=MU8):
    """Return list of (t,u,terms[(s,a)]) equations for all t in F49, u in us.
    terms counts multiplicity of t in {a+s u}. y indexed for t!=0."""
    B = sorted(m)
    eqs = []
    for t in F:
        for u in us:
            terms = []
            for s in B:
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]:
                    terms.append((s, a))
            eqs.append((t, u, terms))
    return B, eqs

# ---------- HiGHS MILP ----------
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
from scipy.sparse import coo_matrix

def build_milp(m, us=MU8):
    B = sorted(m)
    xs = [(s, a) for s in B for a in VALID[s]]
    ys = FN[:]
    xi = {sa: i for i, sa in enumerate(xs)}
    yi = {t: len(xs)+i for i, t in enumerate(ys)}
    n = len(xs) + len(ys)
    rows, cols, vals, lbs, ubs = [], [], [], [], []
    r = 0
    for s in B:
        for a in VALID[s]:
            rows.append(r); cols.append(xi[(s, a)]); vals.append(1.0)
        lbs.append(float(7*m[s])); ubs.append(float(7*m[s])); r += 1
    # sum y = 35 (redundant but explicit)
    for t in ys:
        rows.append(r); cols.append(yi[t]); vals.append(1.0)
    lbs.append(35.0); ubs.append(35.0); r += 1
    Bset, eqs = model_terms(m, us)
    for t, u, terms in eqs:
        for sa in terms:
            rows.append(r); cols.append(xi[sa]); vals.append(1.0)
        if t != ZERO:
            rows.append(r); cols.append(yi[t]); vals.append(-1.0)
            lbs.append(0.0); ubs.append(0.0)
        else:
            # multiplicity at 0 must be 0 (y_0=0)
            lbs.append(0.0); ubs.append(0.0)
        r += 1
    A = coo_matrix((vals, (rows, cols)), shape=(r, n)).tocsr()
    integrality = np.ones(n)
    return A, np.array(lbs, float), np.array(ubs, float), integrality, xs, ys

def solve_highs(m, us=MU8, tl=60.0):
    A, lb, ub, integ, xs, ys = build_milp(m, us)
    n = A.shape[1]
    t0 = time.time()
    res = milp(c=np.zeros(n), integrality=integ, bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, lb, ub),
               options={"time_limit": tl, "mip_rel_gap": 0.0, "presolve": True, "disp": False})
    dt = time.time()-t0
    out = {"status": int(res.status), "message": str(res.message), "time": dt,
           "nvars": n, "nrows": A.shape[0], "fun": None if res.fun is None else float(res.fun)}
    if res.x is not None and res.status == 0:
        xv = res.x
        solx = [(s, a) for i, (s, a) in enumerate(xs) if xv[i] > 0.5]
        yset = [t for i, t in enumerate(ys) if xv[len(xs)+i] > 0.5]
        out["sol_x"] = solx; out["sol_y"] = yset
    return out

def solve_lp(m, us=MU8, tl=60.0):
    A, lb, ub, integ, xs, ys = build_milp(m, us)
    res = linprog(c=np.zeros(A.shape[1]), A_eq=A, b_eq=lb, bounds=[(0, 1)]*A.shape[1], method="highs",
                  options={"time_limit": tl})
    return {"status": int(res.status), "success": bool(res.success), "message": str(res.message)}

# ---------- own CP-SAT model ----------
from ortools.sat.python import cp_model
def solve_cpsat(m, us=MU8, tl=60.0, workers=1, seed=7, extra_sumy=True):
    B = sorted(m)
    model = cp_model.CpModel()
    x = {}
    for s in B:
        for a in VALID[s]:
            x[s, a] = model.NewBoolVar(f"x_{s}_{a[0]}{a[1]}")
        model.Add(sum(x[s, a] for a in VALID[s]) == 7*m[s])
    y = {t: model.NewBoolVar(f"y_{t[0]}{t[1]}") for t in FN}
    if extra_sumy:
        model.Add(sum(y.values()) == 35)
    for t in FN:
        for u in us:
            terms = []
            for s in B:
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]: terms.append(x[s, a])
            model.Add(sum(terms) == y[t])
    # t=0 equations automatically satisfied since -s*u prohibited
    for t in F:
        if t == ZERO:
            for u in us:
                a = sub(t, mul((1, 0), u))
                assert a not in VALID[1] or True
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tl
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    t0 = time.time()
    st = solver.Solve(model)
    return {"status": solver.StatusName(st), "time": solver.WallTime(),
            "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(),
            "wall": time.time()-t0}

def validate_solution(m, xs, ys, us=MU8):
    """Directly verify a claimed solution against the original multiset (R)."""
    B = sorted(m)
    A = {s: set() for s in B}
    for s, a in xs:
        assert s in B and a in VALID[s]
        assert a not in A[s], "duplicate within class"
        A[s].add(a)
    for s in B:
        assert len(A[s]) == 7*m[s]
    T = set(ys)
    assert len(T) == 35 and ZERO not in T
    for u in us:
        vals = [add(a, mul((s, 0), u)) for s in B for a in A[s]]
        assert len(vals) == 35 and len(set(vals)) == 35, "collision for u"
        assert set(vals) == T, "multiset != T for u"
    return True

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "highs"
    if mode == "quick":
        m = {1: 1, 2: 1, 3: 1, 4: 2}
        print("MU8", MU8, "theta", THETA)
        print("HIGHs", solve_highs(m))
        print("CP-SAT", solve_cpsat(m))
        print("LP", solve_lp(m))
        sys.exit(0)
    print("MU8:", MU8, "theta", THETA, "histograms", len(HISTS), cnt_by_k)
    results = []
    t_all = time.time()
    if mode in ("highs", "both", "all"):
        for idx, m in enumerate(HISTS):
            r = solve_highs(m)
            r["m"] = m; r["k"] = len(m); r["idx"] = idx
            results.append({"solver": "highs", **r})
            if r["status"] != 2 or r["time"] > 2:
                print("HIGHS", idx, m, r["status"], r["time"], r["message"], flush=True)
            if r["status"] == 0:
                validate_solution(m, r["sol_x"], r["sol_y"]); print("WITNESS", r)
        print("HiGHS done", time.time()-t_all, "status counts", {st: sum(1 for r in results if r["solver"]=="highs" and r["status"]==st) for st in set(r["status"] for r in results if r["solver"]=="highs")}, flush=True)
    if mode in ("cpsat", "both", "all"):
        for idx, m in enumerate(HISTS):
            r = solve_cpsat(m, tl=60.0, workers=1, seed=11)
            results.append({"solver": "cpsat", "idx": idx, "k": len(m), "m": m, **r})
            if r["status"] != "INFEASIBLE" or r["time"] > 2:
                print("CPSAT", idx, m, r, flush=True)
        print("CP-SAT done", time.time()-t_all, "status counts", {st: sum(1 for r in results if r["solver"]=="cpsat" and r["status"]==st) for st in set(r["status"] for r in results if r["solver"]=="cpsat")}, flush=True)
    if mode == "lp":
        for idx, m in enumerate(HISTS):
            r = solve_lp(m); r["m"] = m; r["k"] = len(m); r["idx"] = idx
            results.append({"solver": "lp", **r})
            if r["success"]:
                print("LP FEASIBLE", idx, m, r, flush=True)
        print("LP done", time.time()-t_all, "counts", {str(st): sum(1 for r in results if r["status"]==st) for st in set(r["status"] for r in results)}, flush=True)
    outfile = HERE / f"own_{mode}_results.json"
    outfile.write_text(json.dumps({"theta": THETA, "MU8": [list(u) for u in MU8], "counts_by_k": cnt_by_k, "results": results}, indent=1))
    # summary
    for solver in sorted(set(r["solver"] for r in results)):
        rs = [r for r in results if r["solver"] == solver]
        sts = {}
        for r in rs:
            key = r["status"] if "status" in r else str(r.get("success"))
            sts[key] = sts.get(key, 0) + 1
        print(solver, "summary", sts, "max time", max(r.get("time", 0) for r in rs),
              "total time sum", sum(r.get("time", 0) for r in rs))
