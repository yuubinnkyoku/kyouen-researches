#!/usr/bin/env python3
"""Independent audit of the worker's full a=42 positive-histogram scan.

Two layers:
  A. Structural/summary audit of worker certificate.json: independently
     enumerate all positive histograms m_s (nonempty B subset F7*, sum m_s=6),
     verify every row/key/status/summary field from the raw per-row records.
  B. Independent own rerun of the exact 0-1 multiset model for ALL 462
     histograms with our own CP-SAT and SciPy/HiGHS code (using audit_witness
     field arithmetic and model equations, not worker code).

Writes only under scratch/audit-a42-round31/.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True

import argparse
import hashlib
import itertools
import json
import os
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

AUDIT_DIR = Path(__file__).resolve().parent
ROOT = AUDIT_DIR.parents[1]
WORKER_DIR = ROOT / "scratch" / "a42-restricted-round31"
CERT_PATH = WORKER_DIR / "certificate.json"
sys.path.insert(0, str(AUDIT_DIR))
import audit_witness as aw  # noqa: E402  (pure field/model definitions; main not run)

P = aw.P
MU8 = aw.MU8
FN = aw.FN
F = aw.F
ZERO = aw.ZERO
ONE = aw.ONE
VALID = aw.VALID
M_TOTAL = 6
A_TARGET = 42


def all_histograms():
    """Own enumeration of all positive m_s on nonempty B subset F7*, sum=6."""
    out = []
    for k in range(1, 7):
        for B in itertools.combinations(range(1, 7), k):
            for cuts in itertools.combinations(range(1, M_TOTAL), k - 1):
                parts = []
                prev = 0
                for c in cuts + (M_TOTAL,):
                    parts.append(c - prev)
                    prev = c
                m = {s: parts[i] for i, s in enumerate(B)}
                out.append(m)
    return out


HISTS = all_histograms()
COUNT_BY_K = dict(sorted(Counter(len(m) for m in HISTS).items()))
assert len(HISTS) == 462 and COUNT_BY_K == {1: 6, 2: 75, 3: 200, 4: 150, 5: 30, 6: 1}
assert len({tuple(sorted(m.items())) for m in HISTS}) == 462


def mkey(m):
    return (len(m), tuple(sorted(m)), tuple(m[s] for s in sorted(m)))


WORKER_KEYS = {mkey(m) for m in HISTS}


def validate_solution(m, X, Y, us=MU8):
    """Independent exact validation of a returned assignment."""
    X, Y = list(X), list(Y)
    Xs, Ys = set(X), set(Y)
    assert len(X) == len(Xs) == A_TARGET, (len(X), len(Xs))
    assert len(Y) == len(Ys) == A_TARGET, (len(Y), len(Ys))
    assert all(t != ZERO for t in Ys)
    cc = Counter(s for s, a in X)
    assert set(cc) == set(m) and all(cc[s] == 7 * m[s] for s in m), (cc, m)
    B = sorted(m)
    for s, a in X:
        assert a in VALID[s], (s, a)
        det, ker = aw.CELL_CLASS[(a, s)]
        assert det != 0 and ker == []
    # all 384 equations
    rows_eq = mismatches = 0
    for t in FN:
        rhs = 1 if t in Ys else 0
        for u in MU8:
            lhs = sum(1 for s in B if (s, aw.fsub(t, aw.fmul(aw.scalar(s), u))) in Xs)
            rows_eq += 1
            mismatches += int(lhs != rhs)
    assert rows_eq == 384 and mismatches == 0
    # multiset identity for retained directions
    per_u = []
    for u in us:
        vals = [aw.fadd(a, aw.fmul(aw.scalar(s), u)) for s, a in X]
        assert len(vals) == 42 and ZERO not in vals and set(vals) == Ys
        per_u.append({"u": [u[0], u[1]], "distinct": len(set(vals)), "equals_T": True})
    return {
        "ok": True,
        "a": len(X),
        "n_x": len(X),
        "n_y": len(Y),
        "class_counts": {str(s): cc[s] for s in sorted(cc)},
        "histogram_expected_class_counts": {str(s): 7 * m[s] for s in sorted(m)},
        "all_nonsingular": True,
        "y_nonzero_set": True,
        "equations_rows": rows_eq,
        "equation_mismatches": mismatches,
        "directions_checked": len(per_u),
        "per_u": per_u,
        "T_sha256": aw.pairs_sha(Ys),
        "x_sorted": [[s, [a[0], a[1]]] for s, a in sorted(X)],
        "y_sorted_pairs": [[t[0], t[1]] for t in sorted(Ys)],
    }


def solve_own_case(args):
    """Own CP-SAT/hiGHS solve for one histogram key; top-level for Windows spawn."""
    idx, m = args
    B = sorted(m)
    t0 = time.time()
    # ---------------- own OR-Tools CP-SAT ----------------
    from ortools.sat.python import cp_model
    model = cp_model.CpModel()
    x = {(s, a): model.NewBoolVar(f"x_{s}_{a[0]}_{a[1]}") for s in B for a in VALID[s]}
    for s in B:
        model.Add(sum(x[s, a] for a in VALID[s]) == 7 * m[s])
    y = {(t[0], t[1]): model.NewBoolVar(f"y_{t[0]}_{t[1]}") for t in FN}
    model.Add(sum(y.values()) == A_TARGET)
    for t in FN:
        for u in MU8:
            terms = []
            for s in B:
                a = aw.fsub(t, aw.fmul(aw.scalar(s), u))
                if a in VALID[s]:
                    terms.append(x[s, a])
            model.Add(sum(terms) == y[t])
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 1
    solver.parameters.max_time_in_seconds = 60.0
    t_cp = time.time()
    st = solver.Solve(model)
    cp = {
        "status": solver.StatusName(st),
        "wall_time": time.time() - t_cp,
        "solver_wall_time": solver.WallTime(),
        "conflicts": solver.NumConflicts(),
        "branches": solver.NumBranches(),
        "nvars": len(x) + len(y),
        "nrows": len(B) + 1 + len(FN) * len(MU8),
    }
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        X = [(s, a) for (s, a) in x if solver.Value(x[s, a])]
        Y = [t for t in y if solver.Value(y[t])]
        cp["feasible"] = True
        cp["own_validation"] = validate_solution(m, X, Y)

    # ---------------- own SciPy/HiGHS MILP ----------------
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import coo_matrix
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
        for u in MU8:
            for s in B:
                a = aw.fsub(t, aw.fmul(aw.scalar(s), u))
                if a in VALID[s]:
                    rows.append(r); cols.append(xi[s, a]); vals.append(1.0)
            rows.append(r); cols.append(yi[t]); vals.append(-1.0)
            lb.append(0.0); ub.append(0.0); r += 1
    A = coo_matrix((vals, (rows, cols)), shape=(r, n)).tocsr()
    t_hs = time.time()
    res = milp(c=np.zeros(n), integrality=np.ones(n), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, np.array(lb, float), np.array(ub, float)),
               options={"time_limit": 60.0, "mip_rel_gap": 0.0, "presolve": True})
    hs = {
        "status": int(res.status),
        "message": str(res.message),
        "wall_time": time.time() - t_hs,
        "nvars": int(n),
        "nrows": int(A.shape[0]),
    }
    if res.x is not None:
        xv = np.asarray(res.x, float)
        xr = np.rint(xv).astype(int)
        hs["max_integrality_deviation"] = float(np.max(np.abs(xv - xr))) if len(xv) else 0.0
        if int(res.status) == 0:
            Xh = [xs[i] for i in range(len(xs)) if xr[i] == 1]
            Yh = [ys[i] for i in range(len(ys)) if xr[len(xs) + i] == 1]
            hs["own_validation"] = validate_solution(m, Xh, Yh)
    return {
        "idx": idx,
        "k": len(m),
        "B": B,
        "m": {str(s): m[s] for s in B},
        "key": mkey(m),
        "cpsat": cp,
        "highs_milp": hs,
        "own_wall": time.time() - t0,
    }


def audit_worker_structure(cert):
    """Audit worker records and independently recompute the summary."""
    rows = cert["results"]
    assert len(rows) == 462
    assert [r["idx"] for r in rows] == list(range(462))
    seen = set()
    for r in rows:
        k = r["k"]; B = r["B"]; mdict = r["m"]
        m = {int(s): int(v) for s, v in mdict.items()}
        key = mkey(m)
        assert key not in seen
        seen.add(key)
        assert k == len(m) == len(B) and B == sorted(m)
        assert all(1 <= s <= 6 and v > 0 for s, v in m.items()) and sum(m.values()) == 6
        assert sum(7 * v for v in m.values()) == 42
        assert r["profile_desc"] == sorted(m.values(), reverse=True)
        assert r["feasible_cpsat"] == (r["cpsat"]["status"] in ("OPTIMAL", "FEASIBLE"))
        assert r["feasible_highs"] == (r["highs_milp"]["status"] == 0)
        if r["cpsat"]["status"] not in ("OPTIMAL", "FEASIBLE"):
            assert "x" not in r["cpsat"] or r["cpsat"]["status"] == "INFEASIBLE"
        if r["highs_milp"]["status"] != 0:
            assert r["highs_milp"]["status"] == 2
    assert seen == WORKER_KEYS

    # Independent recomputation from raw rows.
    cp_counts = dict(Counter(r["cpsat"]["status"] for r in rows))
    hs_counts = dict(Counter(str(r["highs_milp"]["status"]) for r in rows))
    feasible_rows = [r for r in rows if r["feasible_cpsat"] or r["feasible_highs"]]
    feasible_keys = [mkey({int(s): int(v) for s, v in r["m"].items()}) for r in feasible_rows]
    all_ones_key = mkey({s: 1 for s in range(1, 7)})
    assert cp_counts == {"INFEASIBLE": 461, "OPTIMAL": 1}
    assert hs_counts == {"2": 461, "0": 1}
    assert feasible_keys == [all_ones_key]
    assert len(feasible_rows) == 1
    fr = feasible_rows[0]
    assert fr["idx"] == 461 and fr["k"] == 6 and fr["B"] == [1, 2, 3, 4, 5, 6]
    assert fr["m"] == {str(s): 1 for s in range(1, 7)}
    assert fr["cpsat"]["status"] == "OPTIMAL" and fr["highs_milp"]["status"] == 0
    assert fr["cpsat"]["model_validation"]["ok"] is True
    assert fr["highs_milp"]["model_validation"]["ok"] is True
    disagreements = [r["idx"] for r in rows if r["feasible_cpsat"] != r["feasible_highs"]]
    nonstandard = [r["idx"] for r in rows if r["cpsat"]["status"] not in ("OPTIMAL", "FEASIBLE", "INFEASIBLE")
                   or r["highs_milp"]["status"] not in (0, 2)]
    # Each infeasible status is emitted without a model validation object.
    validation_failures = []
    for r in rows:
        if r["feasible_cpsat"] and r["cpsat"].get("model_validation", {}).get("ok") is not True:
            validation_failures.append([r["idx"], "cpsat"])
        if r["feasible_highs"] and r["highs_milp"].get("model_validation", {}).get("ok") is not True:
            validation_failures.append([r["idx"], "highs"])
    assert disagreements == [] and nonstandard == [] and validation_failures == []
    by_k = {}
    for k in sorted(COUNT_BY_K):
        rs = [r for r in rows if r["k"] == k]
        by_k[str(k)] = {
            "n": len(rs),
            "cpsat": dict(Counter(r["cpsat"]["status"] for r in rs)),
            "highs_milp": {str(s): c for s, c in sorted(Counter(r["highs_milp"]["status"] for r in rs).items())},
            "feasible_indices": [r["idx"] for r in rs if r["feasible_cpsat"] or r["feasible_highs"]],
        }
    summary = cert["summary"]
    checks = {
        "a": summary["a"] == 42,
        "histograms_solved": summary["histograms_solved"] == 462,
        "histograms_total": summary["histograms_total"] == 462,
        "counts_by_k": summary["counts_by_k"] == {str(k): v for k, v in COUNT_BY_K.items()},
        "cpsat_status_counts": summary["cpsat_status_counts"] == cp_counts,
        "highs_status_counts": summary["highs_status_counts"] == hs_counts,
        "feasible_count": summary["feasible_count"] == len(feasible_rows),
        "feasible_indices": summary["feasible_indices"] == [fr["idx"]],
        "infeasible_both_count": summary["infeasible_both_count"] == 461,
        "disagreements_feasibility": summary["disagreements_feasibility"] == disagreements,
        "nonstandard_status_indices": summary["nonstandard_status_indices"] == nonstandard,
        "validation_failure": summary["validation_failure"] == validation_failures,
        "all_returned_solutions_valid": summary["all_returned_solutions_valid"] is True,
        "by_k": summary["by_k"] == by_k,
        "cpsat_max_wall_time": summary["cpsat_max_wall_time"] == max(r["cpsat"]["wall_time"] for r in rows),
        "highs_max_wall_time": summary["highs_max_wall_time"] == max(r["highs_milp"]["wall_time"] for r in rows),
        "feasible_summary_single": len(summary["feasible_histograms"]) == 1,
    }
    fs = summary["feasible_histograms"][0]
    checks["feasible_summary_fields"] = (
        fs["idx"] == 461 and fs["k"] == 6 and fs["B"] == [1, 2, 3, 4, 5, 6]
        and fs["m"] == {str(s): 1 for s in range(1, 7)}
        and fs["profile_desc"] == [1, 1, 1, 1, 1, 1]
        and fs["cpsat_status"] == "OPTIMAL" and fs["highs_status"] == 0
        and fs["cpsat_validation_ok"] is True and fs["highs_validation_ok"] is True
    )
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    # Check feasible raw witness equals raw probe witness, already independently mapped.
    probe = json.loads((WORKER_DIR / "raw_k6_witness_probe.json").read_text())
    probe_match = {
        "cpsat_x_equal": fr["cpsat"]["x"] == probe["cpsat"]["x"],
        "cpsat_y_equal": fr["cpsat"]["y"] == probe["cpsat"]["y"],
        "highs_x_equal": fr["highs_milp"]["x"] == probe["highs"]["x"],
        "highs_y_equal": fr["highs_milp"]["y"] == probe["highs"]["y"],
        "cpsat_branches_equal": fr["cpsat"]["branches"] == probe["cpsat"]["branches"],
        "cpsat_conflicts_equal": fr["cpsat"]["conflicts"] == probe["cpsat"]["conflicts"],
    }
    return {
        "rows": len(rows),
        "independent_enumeration_matches_worker_key_set": True,
        "count_by_k_independent": {str(k): v for k, v in COUNT_BY_K.items()},
        "raw_status_counts_cpsat": cp_counts,
        "raw_status_counts_highs": hs_counts,
        "feasible_keys": [[list(fk[1]), list(fk[2])] for fk in feasible_keys],
        "only_feasible_is_k6_all_one": True,
        "summary_recomputed_checks": checks,
        "all_summary_checks_pass": all(checks.values()),
        "feasible_record_witness_equals_raw_probe": probe_match,
        "positive_controls_present": len(cert.get("positive_controls", [])),
        "positive_controls_note": "worker positive controls are scratch metadata; not used as evidence here. Own rerun below covers all 462 primary full-8-direction cases.",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--max-cases", type=int, default=None)
    args = ap.parse_args()
    t_start = time.time()
    cert_bytes = CERT_PATH.read_bytes()
    cert = json.loads(cert_bytes.decode("utf-8"))
    result = {
        "audit_schema": "independent-a42-full-scan-audit-v1",
        "auditor": "audit-a42-31",
        "worker_certificate": {
            "path": CERT_PATH.relative_to(ROOT).as_posix(),
            "bytes": len(cert_bytes),
            "sha256": hashlib.sha256(cert_bytes).hexdigest(),
        },
        "model_equivalence_remeasured": {
            "note": "The same mathematical 0-1 model audited in audit_witness.py: x[s,a] in {0,1} on a in VALID[s], y[t] in {0,1} t in F49*, class sums 7*m_s, sum y=42, equations (E) for all 384 (t,u). Here own enumeration permits arbitrary positive m_s summing to 6, so class sums are 7*m_s, not forced to 7.",
        },
    }
    result["worker_structure_and_summary"] = audit_worker_structure(cert)
    print("Worker certificate sha256:", result["worker_certificate"]["sha256"], "bytes", len(cert_bytes))
    print("Worker structural audit:", {k: v for k, v in result["worker_structure_and_summary"].items() if k not in ("summary_recomputed_checks", "positive_controls_present", "positive_controls_note")})
    print("Worker feasible witness == raw probe:", result["worker_structure_and_summary"]["feasible_record_witness_equals_raw_probe"])

    # ---------------- own independent rerun ----------------
    tasks = [(idx, m) for idx, m in enumerate(HISTS)]
    if args.max_cases is not None:
        tasks = tasks[:args.max_cases]
    own_rows = [None] * len(tasks)
    if args.workers <= 1:
        for j, task in enumerate(tasks):
            own_rows[j] = solve_own_case(task)
            if (j + 1) % 25 == 0 or j + 1 == len(tasks):
                print(f"own progress {j+1}/{len(tasks)} elapsed {time.time()-t_start:.1f}s", flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            fut_to_pos = {ex.submit(solve_own_case, task): j for j, task in enumerate(tasks)}
            done = 0
            for fut in as_completed(fut_to_pos):
                j = fut_to_pos[fut]
                own_rows[j] = fut.result()
                done += 1
                r = own_rows[j]
                if r["cpsat"]["status"] not in ("INFEASIBLE",) or r["highs_milp"]["status"] not in (2,):
                    print("OWN FEASIBLE/NONSTANDARD", r["idx"], r["m"], "CP", r["cpsat"]["status"], "HiGHS", r["highs_milp"]["status"], flush=True)
                if done % 25 == 0 or done == len(tasks):
                    print(f"own progress {done}/{len(tasks)} elapsed {time.time()-t_start:.1f}s", flush=True)
    own_rows.sort(key=lambda r: r["idx"])
    own_cp_counts = dict(Counter(r["cpsat"]["status"] for r in own_rows))
    own_hs_counts = dict(Counter(str(r["highs_milp"]["status"]) for r in own_rows))
    own_feasible = [r for r in own_rows if r["cpsat"]["status"] in ("OPTIMAL", "FEASIBLE") or r["highs_milp"]["status"] == 0]
    # Compare each histogram status with worker row of same key.
    worker_by_key = {}
    for r in cert["results"]:
        m = {int(s): int(v) for s, v in r["m"].items()}
        worker_by_key[mkey(m)] = r
    disagreed = []
    for r in own_rows:
        w = worker_by_key[r["key"]]
        cp_match = (r["cpsat"]["status"] == w["cpsat"]["status"])
        hs_match = (r["highs_milp"]["status"] == w["highs_milp"]["status"])
        if not (cp_match and hs_match):
            disagreed.append({"idx": r["idx"], "m": r["m"], "own_cp": r["cpsat"]["status"], "worker_cp": w["cpsat"]["status"],
                              "own_hs": r["highs_milp"]["status"], "worker_hs": w["highs_milp"]["status"]})
    result["own_rerun"] = {
        "solver_versions": {
            "ortools": __import__("ortools").__version__,
            "scipy": __import__("scipy").__version__,
            "numpy": __import__("numpy").__version__,
        },
        "cases_run": len(own_rows),
        "counts_by_k": {str(k): sum(1 for r in own_rows if r["k"] == k) for k in sorted(COUNT_BY_K)},
        "cpsat_status_counts": own_cp_counts,
        "highs_status_counts": own_hs_counts,
        "feasible_indices": [r["idx"] for r in own_feasible],
        "feasible_histograms": [{"idx": r["idx"], "k": r["k"], "B": r["B"], "m": r["m"], "cpsat": r["cpsat"]["status"], "highs": r["highs_milp"]["status"]} for r in own_feasible],
        "status_disagreements_with_worker": disagreed,
        "all_statuses_match_worker": len(disagreed) == 0,
        "infeasible_both_count": sum(r["cpsat"]["status"] == "INFEASIBLE" and r["highs_milp"]["status"] == 2 for r in own_rows),
        "nonstandard_count": sum(r["cpsat"]["status"] not in ("OPTIMAL", "FEASIBLE", "INFEASIBLE") or r["highs_milp"]["status"] not in (0, 2) for r in own_rows),
        "all_returned_solutions_independently_valid": all(
            r["cpsat"].get("own_validation", {}).get("ok") is True if r["cpsat"]["status"] in ("OPTIMAL", "FEASIBLE") else True
            for r in own_rows
        ) and all(
            r["highs_milp"].get("own_validation", {}).get("ok") is True if r["highs_milp"]["status"] == 0 else True
            for r in own_rows
        ),
        "own_total_wall_seconds": time.time() - t_start,
        "own_rows": own_rows,
    }
    # Enforce expected unique-hist outcome for our own rerun.
    assert len(own_rows) == 462
    assert own_cp_counts == {"INFEASIBLE": 461, "OPTIMAL": 1}, own_cp_counts
    assert own_hs_counts == {"2": 461, "0": 1}, own_hs_counts
    assert [r["idx"] for r in own_feasible] == [461]
    assert own_feasible[0]["m"] == {str(s): 1 for s in range(1, 7)}
    assert own_feasible[0]["cpsat"]["own_validation"]["ok"] is True
    assert own_feasible[0]["highs_milp"]["own_validation"]["ok"] is True
    assert len(disagreed) == 0
    result["verdict"] = {
        "status": "CONFIRMED",
        "summary": "Worker full-scan summary independently confirmed. All 462 positive histograms (sum m_s=6) were independently enumerated and rerun in own CP-SAT and own SciPy/HiGHS: 461 both infeasible, exactly one feasible histogram k=6 all m_s=1 (m=(1,1,1,1,1,1)). No disagreements or nonstandard statuses; feasible solutions validated for all 8 directions. At a=42, up to the model equivalence, the all-one histogram is the unique feasible positive histogram.",
        "valid": True,
    }
    own_path = AUDIT_DIR / "own_full_scan_results.json"
    own_path.write_text(json.dumps(result, indent=1))
    print("Own counts CP:", own_cp_counts, "HiGHS:", own_hs_counts)
    print("Own feasible:", [(r["idx"], r["m"]) for r in own_feasible])
    print("Status disagreements:", disagreed)
    for r in own_feasible:
        print("Own feasible validation CP:", {k: v for k, v in r["cpsat"]["own_validation"].items() if k not in ("x_sorted", "y_sorted_pairs", "per_u")})
        print("Own feasible x sha:", hashlib.sha256(json.dumps(r["cpsat"]["own_validation"]["x_sorted"]).encode()).hexdigest(), "y sha:", r["cpsat"]["own_validation"]["T_sha256"])
        print("Own feasible validation HiGHS:", {k: v for k, v in r["highs_milp"]["own_validation"].items() if k not in ("x_sorted", "y_sorted_pairs", "per_u")})
        print("Own feasible highs x sha:", hashlib.sha256(json.dumps(r["highs_milp"]["own_validation"]["x_sorted"]).encode()).hexdigest(), "y sha:", r["highs_milp"]["own_validation"]["T_sha256"])
    print("VERDICT:", result["verdict"]["status"], "-", result["verdict"]["summary"])
    print("wrote", own_path, "wall", round(time.time() - t_start, 3), "s")


if __name__ == "__main__":
    main()
