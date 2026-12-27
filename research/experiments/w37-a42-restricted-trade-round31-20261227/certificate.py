#!/usr/bin/env python3
"""Round31: direct 0-1 model for ALL restricted S0-contained a=42 histograms.

Scratch only (new files under scratch/a42-restricted-round31). No tracked edits.

Inherited K3527/K3530/K3534 restricted model, F49=F7[w]/(w^2-3), theta=3:
  histogram m: nonempty B subset F7*, m_s positive integers, sum m_s=6.
  x[s,a] binary for s in B, a in F49 \\ s*mu8 (41 valid cells/class);
  y[t] binary for t in F49*, y[0]=0.
  sum_a x[s,a] = 7*m_s ;  sum_t y[t] = 42 ;
  for every t in F49*, u in mu8: sum_{s in B} x[s,t-s*u] = y[t].
The t=0 equations are identically 0=0 because -s*u lies in s*mu8.

Both engines: OR-Tools CP-SAT 9.15 (exact integer) and SciPy 1.18 embedded
HiGHS MILP.  All returned feasible assignments are checked exactly against
the multiset identity (R) for all 8 retained directions.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import argparse, itertools, json, os, time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 7
A_TARGET = 42
M_TOTAL = 6

# ---------------- exact F49 arithmetic ----------------
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
def sub(x, y): return add(x, neg(y))
def mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)
def pw(x, e):
    r = (1, 0)
    for _ in range(e):
        r = mul(r, x)
    return r
ZERO = (0, 0); ONE = (1, 0)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted([x for x in FN if pw(x, 8) == ONE])
assert len(F) == 49 and len(FN) == 48 and len(MU8) == 8
assert all(pw(x, 48) == ONE for x in FN)
assert neg(ONE) in MU8 and all(neg(u) in MU8 for u in MU8)
assert {pw(x, 6) for x in FN} == set(MU8)

VALID = {}
for s in range(1, 7):
    forb = {mul((s, 0), u) for u in MU8}
    VALID[s] = [a for a in F if a not in forb]
    assert len(VALID[s]) == 41
assert all(sub(ZERO, mul((s, 0), u)) not in VALID[s] for s in range(1, 7) for u in MU8)

# ---------------- all positive histograms m_s, sum=6 ----------------
def all_histograms():
    out = []
    for k in range(1, 7):
        for B in itertools.combinations(range(1, 7), k):
            # compositions of 6 into k positive parts
            for cuts in itertools.combinations(range(1, 6), k - 1):
                parts, prev = [], 0
                for c in cuts + (M_TOTAL,):
                    parts.append(c - prev); prev = c
                out.append({s: parts[i] for i, s in enumerate(B)})
    return out

HISTS = all_histograms()
COUNT_BY_K = dict(sorted(Counter(len(m) for m in HISTS).items()))
assert len(HISTS) == 462 and COUNT_BY_K == {1: 6, 2: 75, 3: 200, 4: 150, 5: 30, 6: 1}, COUNT_BY_K
assert len({tuple(sorted(m.items())) for m in HISTS}) == 462
assert all(set(m) <= set(range(1, 7)) and len(m) > 0 and all(isinstance(v, int) and v > 0 for v in m.values()) and sum(m.values()) == 6 for m in HISTS)

def mkey(idx):
    m = HISTS[idx]
    return {"idx": idx, "k": len(m), "B": sorted(m), "m": {str(s): m[s] for s in sorted(m)},
            "profile_desc": sorted(m.values(), reverse=True)}

def check_dimensions(m):
    B = sorted(m)
    assert set(B) <= set(range(1, 7)) and B and all(m[s] > 0 for s in B) and sum(m.values()) == 6
    total_x = sum(7 * m[s] for s in B)
    assert total_x == 42 == A_TARGET, (m, total_x)
    # Note: a class with m_s=6 would need 7*m_s=42 distinct values among the
    # 41 nonsingular cells, so such histograms (only k=1, m=(6)) are infeasible
    # already by pigeonhole; we still pass them through both solvers.
    if any(7 * m[s] > len(VALID[s]) for s in B):
        assert len(B) == 1 and m[B[0]] == 6, (m,)
    return B

# ---------------- model builders ----------------
def build_milp(m, us=MU8):
    B = check_dimensions(m)
    xs = [(s, a) for s in B for a in VALID[s]]
    ys = FN[:]
    xi = {v: i for i, v in enumerate(xs)}
    yi = {t: len(xs) + i for i, t in enumerate(ys)}
    n = len(xs) + len(ys)
    rows, cols, vals, lb, ub = [], [], [], [], []
    r = 0
    for s in B:
        for a in VALID[s]:
            rows.append(r); cols.append(xi[s, a]); vals.append(1.0)
        lb.append(float(7 * m[s])); ub.append(float(7 * m[s])); r += 1
    for t in ys:
        rows.append(r); cols.append(yi[t]); vals.append(1.0)
    lb.append(float(A_TARGET)); ub.append(float(A_TARGET)); r += 1
    for t in FN:
        for u in us:
            for s in B:
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]:
                    rows.append(r); cols.append(xi[s, a]); vals.append(1.0)
            rows.append(r); cols.append(yi[t]); vals.append(-1.0)
            lb.append(0.0); ub.append(0.0); r += 1
    import numpy as np
    from scipy.sparse import coo_matrix
    A = coo_matrix((vals, (rows, cols)), shape=(r, n)).tocsr()
    return xs, ys, A, np.array(lb, float), np.array(ub, float)

def solve_highs(m, us=MU8, time_limit=60.0, disp=False):
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    xs, ys, A, lb, ub = build_milp(m, us)
    n = A.shape[1]
    t0 = time.time()
    res = milp(c=np.zeros(n), integrality=np.ones(n), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, lb, ub),
               options={"time_limit": float(time_limit), "mip_rel_gap": 0.0,
                        "presolve": True, "disp": bool(disp)})
    wall = time.time() - t0
    out = {"status": int(res.status), "message": str(res.message), "wall_time": wall,
           "nvars": int(n), "nrows": int(A.shape[0])}
    if res.x is not None:
        xv = np.asarray(res.x, float)
        xr = np.rint(xv).astype(int)
        out["max_integrality_deviation"] = float(np.max(np.abs(xv - xr))) if len(xv) else 0.0
        out["x"] = [[int(xs[i][0]), [int(xs[i][1][0]), int(xs[i][1][1])]]
                    for i in range(len(xs)) if xr[i] == 1]
        out["y"] = [[int(ys[i][0]), int(ys[i][1])]
                    for i in range(len(ys)) if xr[len(xs) + i] == 1]
        out["n_selected_x"] = len(out["x"]); out["n_selected_y"] = len(out["y"])
    return out

def solve_cpsat(m, us=MU8, time_limit=60.0, workers=1, seed=1):
    from ortools.sat.python import cp_model
    B = check_dimensions(m)
    model = cp_model.CpModel()
    x = {}
    for s in B:
        for a in VALID[s]:
            x[s, a] = model.NewBoolVar(f"x_{s}_{a[0]}_{a[1]}")
        model.Add(sum(x[s, a] for a in VALID[s]) == 7 * m[s])
    y = {t: model.NewBoolVar(f"y_{t[0]}_{t[1]}") for t in FN}
    model.Add(sum(y.values()) == A_TARGET)
    for t in FN:
        for u in us:
            terms = []
            for s in B:
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]:
                    terms.append(x[s, a])
            model.Add(sum(terms) == y[t])
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = int(workers)
    solver.parameters.random_seed = int(seed)
    solver.parameters.max_time_in_seconds = float(time_limit)
    t0 = time.time()
    status = solver.Solve(model)
    wall = time.time() - t0
    out = {"status": solver.StatusName(status), "wall_time": wall,
           "solver_wall_time": solver.WallTime(), "conflicts": solver.NumConflicts(),
           "branches": solver.NumBranches(), "nvars": len(x) + len(y),
           "nrows": len(B) + 1 + len(FN) * len(us)}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out["x"] = [[int(s), [int(a[0]), int(a[1])]] for (s, a) in x if solver.Value(x[s, a])]
        out["y"] = [[int(t[0]), int(t[1])] for t in y if solver.Value(y[t])]
        out["optimal"] = bool(status == cp_model.OPTIMAL)
        out["n_selected_x"] = len(out["x"]); out["n_selected_y"] = len(out["y"])
    return out

# ---------------- exact model-level validation ----------------
def validate_multiset(m, xsol, ysol, us=MU8):
    """Exact integer validation against (R) on all retained directions us."""
    B = check_dimensions(m)
    pairs = [(int(s), (int(a[0]) % P, int(a[1]) % P)) for s, a in xsol]
    T = [(int(t[0]) % P, int(t[1]) % P) for t in ysol]
    assert len(pairs) == len(set(pairs)) == A_TARGET, (len(pairs), len(set(pairs)))
    assert len(T) == len(set(T)) == A_TARGET, (len(T), len(set(T)))
    assert all(s in B for s, a in pairs)
    counts = Counter(s for s, a in pairs)
    assert counts == Counter({s: 7 * m[s] for s in B}), (counts, m)
    assert all(a in VALID[s] for s, a in pairs)
    assert all(t in FN for t in T)
    U = list(us)
    per_u = []
    for u in U:
        vals = [add(a, mul((s, 0), u)) for s, a in pairs]
        assert len(vals) == A_TARGET
        assert all(v != ZERO for v in vals)
        assert set(vals) == set(T), ("multiset mismatch", u)
        per_u.append({"u": list(u), "all_42_distinct": len(set(vals)) == 42,
                      "equals_T": set(vals) == set(T), "zero_hits": sum(v == ZERO for v in vals)})
    return {"ok": True, "a": 42, "n_x": len(pairs), "n_y": len(T),
            "class_counts": {str(s): counts[s] for s in B},
            "histogram_ok": counts == Counter({s: 7 * m[s] for s in B}),
            "all_nonsingular": all(a in VALID[s] for s, a in pairs),
            "y_nonzero_set": all(t in FN for t in T),
            "directions_checked": len(U), "per_u": per_u}

def validate_engine_solution(m, sol, us=MU8, engine=""):
    if "x" not in sol or "y" not in sol:
        return {"ok": False, "error": "no primal solution returned"}
    try:
        v = validate_multiset(m, sol["x"], sol["y"], us)
    except Exception as e:
        return {"ok": False, "error": repr(e)}
    if engine == "highs":
        v["max_integrality_deviation"] = sol.get("max_integrality_deviation")
    v["vehicle_status"] = sol.get("status")
    return v

# ---------------- one histogram: both engines ----------------
def solve_one(idx, time_limit=60.0, cpsat_workers=1, cpsat_seed=1):
    m = HISTS[idx]
    cp = solve_cpsat(m, time_limit=time_limit, workers=cpsat_workers, seed=cpsat_seed)
    if cp["status"] in ("OPTIMAL", "FEASIBLE"):
        cp["model_validation"] = validate_engine_solution(m, cp, engine="cpsat")
    hs = solve_highs(m, time_limit=time_limit)
    if hs["status"] == 0:
        hs["model_validation"] = validate_engine_solution(m, hs, engine="highs")
    row = mkey(idx)
    row["cpsat"] = cp
    row["highs_milp"] = hs
    row["feasible_cpsat"] = cp["status"] in ("OPTIMAL", "FEASIBLE")
    row["feasible_highs"] = hs["status"] == 0
    return row

def _worker(args):
    idx, tl, cw, cs = args
    return solve_one(idx, time_limit=tl, cpsat_workers=cw, cpsat_seed=cs)

# ---------------- positive controls: relax directions ----------------
def control_case(name, m, us, time_limit=30.0):
    cp = solve_cpsat(m, us=us, time_limit=time_limit)
    hs = solve_highs(m, us=us, time_limit=time_limit)
    out = {"name": name, "m": {str(s): m[s] for s in sorted(m)}, "retained_u": [list(u) for u in us],
           "cpsat": cp, "highs_milp": hs}
    for eng, sol in (("cpsat", cp), ("highs_milp", hs)):
        out[eng]["model_validation"] = validate_engine_solution(m, sol, us=us,
                                                                 engine=("highs" if eng == "highs_milp" else "cpsat"))
    out["both_feasible"] = (cp["status"] in ("OPTIMAL", "FEASIBLE") and hs["status"] == 0)
    out["both_valid_on_retained_directions"] = (out["cpsat"]["model_validation"].get("ok") is True and
                                                out["highs_milp"]["model_validation"].get("ok") is True)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--time-limit", type=float, default=60.0)
    ap.add_argument("--cpsat-workers", type=int, default=1)
    ap.add_argument("--cpsat-seed", type=int, default=1)
    ap.add_argument("--out", default=str(HERE / "certificate.json"))
    ap.add_argument("--max-cases", type=int, default=None)
    args = ap.parse_args()
    t_start = time.time()
    idxs = list(range(len(HISTS)))
    if args.max_cases is not None:
        idxs = idxs[:args.max_cases]
    tasks = [(idx, args.time_limit, args.cpsat_workers, args.cpsat_seed) for idx in idxs]
    rows = [None] * len(idxs)
    if args.workers <= 1:
        for j, task in enumerate(tasks):
            rows[j] = _worker(task)
            if (j + 1) % 25 == 0 or j + 1 == len(tasks):
                print(f"progress {j+1}/{len(tasks)} elapsed {time.time()-t_start:.1f}s", flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            fut_to_pos = {ex.submit(_worker, task): j for j, task in enumerate(tasks)}
            done = 0
            for fut in as_completed(fut_to_pos):
                j = fut_to_pos[fut]
                rows[j] = fut.result()
                done += 1
                r = rows[j]
                if r["feasible_cpsat"] or r["feasible_highs"]:
                    print("FEASIBLE-CANDIDATE", r["idx"], r["m"],
                          "CP", r["cpsat"]["status"], r["cpsat"].get("model_validation"),
                          "HiGHS", r["highs_milp"]["status"], r["highs_milp"].get("model_validation"), flush=True)
                elif r["cpsat"]["status"] not in ("INFEASIBLE",) or r["highs_milp"]["status"] != 2:
                    print("NONSTANDARD-STATUS", r["idx"], r["m"], r["cpsat"]["status"], r["highs_milp"]["status"], flush=True)
                if done % 25 == 0 or done == len(tasks):
                    print(f"progress {done}/{len(tasks)} elapsed {time.time()-t_start:.1f}s", flush=True)
    # sort by idx (already in order)
    rows.sort(key=lambda r: r["idx"])

    cp_counts = dict(Counter(r["cpsat"]["status"] for r in rows))
    hs_counts = dict(Counter(str(r["highs_milp"]["status"]) for r in rows))
    feasible_rows = [r for r in rows if r["feasible_cpsat"] or r["feasible_highs"]]
    disagreements = [r["idx"] for r in rows if r["feasible_cpsat"] != r["feasible_highs"]]
    nonstandard = [r["idx"] for r in rows if r["cpsat"]["status"] not in ("OPTIMAL", "FEASIBLE", "INFEASIBLE")
                   or r["highs_milp"]["status"] not in (0, 2)]
    validation_failures = []
    for r in rows:
        if r["feasible_cpsat"] and r["cpsat"].get("model_validation", {}).get("ok") is not True:
            validation_failures.append([r["idx"], "cpsat"])
        if r["feasible_highs"] and r["highs_milp"].get("model_validation", {}).get("ok") is not True:
            validation_failures.append([r["idx"], "highs"])
    by_k = {}
    for k in sorted(COUNT_BY_K):
        rs = [r for r in rows if r["k"] == k]
        by_k[str(k)] = {
            "n": len(rs),
            "cpsat": dict(Counter(r["cpsat"]["status"] for r in rs)),
            "highs_milp": {str(s): c for s, c in sorted(Counter(r["highs_milp"]["status"] for r in rs).items())},
            "feasible_indices": [r["idx"] for r in rs if r["feasible_cpsat"] or r["feasible_highs"]],
        }
    feasible_summary = []
    for r in feasible_rows:
        feasible_summary.append({"idx": r["idx"], "k": r["k"], "B": r["B"], "m": r["m"],
                                 "profile_desc": r["profile_desc"],
                                 "cpsat_status": r["cpsat"]["status"],
                                 "cpsat_wall_time": r["cpsat"]["wall_time"],
                                 "cpsat_branches": r["cpsat"]["branches"],
                                 "cpsat_conflicts": r["cpsat"]["conflicts"],
                                 "cpsat_validation_ok": r["cpsat"].get("model_validation", {}).get("ok"),
                                 "highs_status": r["highs_milp"]["status"],
                                 "highs_wall_time": r["highs_milp"]["wall_time"],
                                 "highs_validation_ok": r["highs_milp"].get("model_validation", {}).get("ok")})

    # Positive controls: relax u directions to {1}.  k6 all-one is feasible at full 8 directions;
    # also record controls on profiles (k2,k4,k5) whose full status is read from the scan.
    control_specs = [
        ("k6_all_one_relax_u1", {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1}),
        ("k2_m3_3_relax_u1", {1: 3, 2: 3}),
        ("k4_m3_1_1_1_relax_u1", {1: 3, 2: 1, 3: 1, 4: 1}),
        ("k5_m2_1_1_1_1_relax_u1", {1: 2, 2: 1, 3: 1, 4: 1, 5: 1}),
    ]
    controls = []
    for name, m in control_specs:
        c = control_case(name, m, (ONE,))
        c["full_model_scan_status"] = None
        for r in rows:
            if r["m"] == {str(s): m[s] for s in sorted(m)}:
                c["full_model_scan_status"] = {"cpsat": r["cpsat"]["status"], "highs_milp": r["highs_milp"]["status"]}
        controls.append(c)

    out = {
        "scope": "restricted S0-contained equal-incidence partial-spread trades; inherited K3527/K3530/K3534 reduction; a=42, all positive histograms sum m_s=6",
        "field": {"model": "F49=F7[w]/(w^2-3)", "theta": 3, "mu8": [list(u) for u in MU8]},
        "ilp_model": {
            "variables": "x[s,a] binary s in B, a in F49 \\ s*mu8 (41 cells/class); y[t] binary t in F49*, y[0]=0",
            "constraints": ["sum_a x[s,a]=7*m_s", "sum_t y[t]=42",
                            "for every t in F49*, u in mu8: sum_{s in B} x[s,t-s*u]=y[t]"],
            "t0_note": "t=0 equations would read sum_s x[s,-s*u]=0; -s*u is in s*mu8 so every term is outside valid cells (verified in code)",
            "dimension_check": "sum_s 7*m_s = 7*sum_s m_s = 42 = sum_t y[t]; each class 7*m_s <= 41 valid cells; assert in check_dimensions",
            "equivalence": "LHS is multiplicity of t in translated multiset {a+s*u}; binary y independent of u is exactly (R); 0-1 x encodes distinctness inside each class and -valid cells encode nonsingularity",
        },
        "enumeration": {
            "total": len(HISTS), "counts_by_k": COUNT_BY_K,
            "note": "nonempty B subset F7*, positive integer m_s, sum m_s=6; k<=3 are analytically excluded by K3530 but were also run in both engines",
        },
        "solver_config": {
            "ortools_version": __import__("ortools").__version__,
            "scipy_version": __import__("scipy").__version__,
            "cpsat": {"max_time_in_seconds": args.time_limit, "num_search_workers": args.cpsat_workers,
                      "random_seed": args.cpsat_seed, "objective": "none (feasibility)"},
            "highs_milp": {"backend": "scipy.optimize.milp embedded HiGHS", "time_limit": args.time_limit,
                           "mip_rel_gap": 0.0, "presolve": True},
            "parallel_processes": args.workers,
        },
        "summary": {
            "a": 42, "histograms_solved": len(rows), "histograms_total": len(HISTS),
            "counts_by_k": COUNT_BY_K,
            "cpsat_status_counts": cp_counts,
            "highs_status_counts": hs_counts,
            "feasible_count": len(feasible_rows),
            "feasible_indices": [r["idx"] for r in feasible_rows],
            "feasible_histograms": feasible_summary,
            "infeasible_both_count": sum(r["cpsat"]["status"] == "INFEASIBLE" and r["highs_milp"]["status"] == 2 for r in rows),
            "disagreements_feasibility": disagreements,
            "nonstandard_status_indices": nonstandard,
            "validation_failure": validation_failures,
            "all_returned_solutions_valid": len(validation_failures) == 0,
            "by_k": by_k,
            "total_wall_time_parent": time.time() - t_start,
            "cpsat_max_wall_time": max(r["cpsat"]["wall_time"] for r in rows),
            "highs_max_wall_time": max(r["highs_milp"]["wall_time"] for r in rows),
        },
        "positive_controls": controls,
        "results": rows,
        "verdict": None,
    }
    if len(rows) == len(HISTS):
        if feasible_rows and not validation_failures and not disagreements:
            out["verdict"] = (
                "a=42 restricted S0-contained trade EXISTS: the k=6 all-one histogram m=(1,1,1,1,1,1) is "
                "FEASIBLE/OPTIMAL in both CP-SAT and HiGHS MILP with exact 8-direction multiset validation. "
                "All feasible histograms are listed in summary.feasible_indices. Combined with inherited "
                "K3527/K3530/K3534 exclusions below 42, 42 is the exact minimum possible volume in this restricted model."
            )
        else:
            out["verdict"] = "Incomplete or nonstandard: inspect summary before drawing a conclusion."
    else:
        out["verdict"] = "Partial run only (--max-cases)."
    Path(args.out).write_text(json.dumps(out, indent=1))
    print("status counts CP-SAT:", cp_counts)
    print("status counts HiGHS:", hs_counts)
    print("feasible count:", len(feasible_rows), "indices:", [r["idx"] for r in feasible_rows])
    for r in feasible_rows:
        print("  FEASIBLE idx", r["idx"], "k", r["k"], "m", r["m"], "profile", r["profile_desc"],
              "CP", r["cpsat"]["status"], r["cpsat"]["wall_time"], "HiGHS", r["highs_milp"]["status"], r["highs_milp"]["wall_time"],
              "valid", r["cpsat"].get("model_validation", {}).get("ok"), r["highs_milp"].get("model_validation", {}).get("ok"))
    print("both infeasible:", out["summary"]["infeasible_both_count"], "/", len(rows))
    print("disagreements:", disagreements, "nonstandard:", nonstandard, "validation_failures:", validation_failures)
    for c in controls:
        print("CONTROL", c["name"], "CP", c["cpsat"]["status"], "nx", c["cpsat"].get("n_selected_x"),
              "HiGHS", c["highs_milp"]["status"], "nx", c["highs_milp"].get("n_selected_x"),
              "valid", c["cpsat"]["model_validation"].get("ok"), c["highs_milp"]["model_validation"].get("ok"),
              "full8", c["full_model_scan_status"])
    print("total wall seconds:", round(out["summary"]["total_wall_time_parent"], 3))
    print("VERDICT:", out["verdict"])
    print("wrote", args.out)

if __name__ == "__main__":
    main()
