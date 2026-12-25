#!/usr/bin/env python3
"""Independent MILP no-good-cut enumeration of g-invariant m=4 line covers.

HiGHS via scipy.optimize.milp on the quotient model built by quotient.py:
equations sum w_k x_k = rhs, x_k binary in the line-orbit variables. After
each feasible solution S, add the no-good cut

    sum_{k in S} x_k <= |S| - 1      (equivalently sum_{k not in S} x_k >= 1).

Iterate until HiGHS reports infeasible (then every quotient solution has been
seen, assuming every solve was completed as optimal) or the time budget /
per-solve time limit is hit (then the result is only a lower bound).
All returned vectors are re-checked against the integer equations, expanded to
200-line sets, verified, deduplicated and written incrementally.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, vstack

import census_lib as L

OUT = L.HERE / "output"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True)
    ap.add_argument("--time-budget", type=float, default=300.0)
    ap.add_argument("--solve-time-limit", type=float, default=120.0)
    ap.add_argument("--max-iterations", type=int, default=100000)
    ap.add_argument("--out", default=None)
    ap.add_argument("--sol-out", default=None)
    ap.add_argument("--resume-from", default=None,
                    help="previous MILP enum JSON; reuse its optimal solutions as cuts")
    args = ap.parse_args()
    outpath = Path(args.out) if args.out else OUT / ("%s_milp_enum.json" % args.cell)
    solpath = Path(args.sol_out) if args.sol_out else OUT / ("%s_milp_solutions.txt" % args.cell)
    t0 = time.time()
    mod, info, variables = L.model_for(args.cell)
    n = mod.nvars
    rows, cols, data = [], [], []
    lb, ub = [], []
    for i, (rhs, terms) in enumerate(mod.cons):
        for v, w in terms:
            rows.append(i)
            cols.append(v)
            data.append(float(w))
        lb.append(float(rhs))
        ub.append(float(rhs))
    baseA = coo_matrix((data, (rows, cols)), shape=(len(mod.cons), n)).tocsr()
    base_lb = np.array(lb)
    base_ub = np.array(ub)
    cuts = []          # each (cols, upper_bound)
    chosen_history = []
    seen_masks = set()
    records = []
    base_iterations = 0
    solpath.write_text("")
    if args.resume_from:
        prev = json.loads(Path(args.resume_from).read_text())
        prev_opt = [r for r in prev["records"] if r.get("status") == "optimal"]
        for r in prev_opt:
            mask = int(r["mask_hex"], 16)
            lines = L.mask_to_lines(mask)
            chosen = []
            for k, orb in enumerate(variables):
                inside = all((mask >> li) & 1 for li in orb)
                if inside:
                    assert all((mask >> li) & 1 for li in orb)
                    chosen.append(k)
                else:
                    assert not any((mask >> li) & 1 for li in orb), "partial orbit in resumed mask"
            assert len(lines) == 200 and len(chosen) > 0
            assert mask not in seen_masks
            seen_masks.add(mask)
            cuts.append((sorted(chosen), len(chosen) - 1))
            chosen_history.append(sorted(chosen))
            records.append(r)
            with solpath.open("a") as f:
                f.write("%0100x\t%s\n" % (mask, r["sha256"]))
        base_iterations = len(prev_opt)
        print("[%s] resumed %d optimal solutions from %s"
              % (args.cell, base_iterations, args.resume_from), flush=True)
    final_status = "time_budget_exhausted"
    complete = False
    t_solve_total = 0.0
    iteration = base_iterations
    # Write initial metadata
    def write_result():
        obj = dict(
            cell=args.cell, method="HiGHS MILP no-good cuts (scipy.optimize.milp)",
            nvars=n, ncons_base=len(mod.cons),
            time_budget_s=args.time_budget,
            solve_time_limit_s=args.solve_time_limit,
            iterations=iteration,
            solutions_found=sum(1 for r in records if r.get("status") == "optimal"),
            unique_line_sets=len(seen_masks),
            complete_exhaustion=complete, final_status=final_status,
            solve_wall_total_s=round(t_solve_total, 3),
            wall_total_s=round(time.time() - t0, 3),
            records=records)
        tmp = outpath.with_suffix(outpath.suffix + ".tmp")
        tmp.write_text(json.dumps(obj, indent=1) + "\n")
        tmp.replace(outpath)
    write_result()
    while iteration < args.max_iterations:
        remaining = args.time_budget - (time.time() - t0)
        if remaining <= 0.2:
            final_status = "time_budget_exhausted"
            break
        tl = min(args.solve_time_limit, remaining)
        if cuts:
            cut_rows = []
            cut_cols = []
            cut_data = []
            cut_ub = []
            for ci, (cs, cu) in enumerate(cuts):
                for v in cs:
                    cut_rows.append(ci)
                    cut_cols.append(v)
                    cut_data.append(1.0)
                cut_ub.append(float(cu))
            C = coo_matrix((cut_data, (cut_rows, cut_cols)), shape=(len(cuts), n)).tocsr()
            A = vstack([baseA, C], format="csr")
            lower = np.concatenate([base_lb, np.full(len(cuts), -np.inf)])
            upper = np.concatenate([base_ub, np.array(cut_ub)])
        else:
            A = baseA
            lower = base_lb
            upper = base_ub
        iteration += 1
        ts = time.time()
        res = milp(c=np.zeros(n), integrality=np.ones(n), bounds=Bounds(0, 1),
                   constraints=LinearConstraint(A, lower, upper),
                   options={"presolve": True, "time_limit": float(tl)})
        dt = time.time() - ts
        t_solve_total += dt
        rec = dict(iteration=iteration, status_code=int(res.status),
                   status={0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded",
                           4: "other"}.get(int(res.status), str(res.status)),
                   seconds=round(dt, 4), n_cuts_before=len(cuts),
                   time_limit_used=round(tl, 3))
        for attr in ("mip_node_count", "mip_dual_bound", "mip_gap"):
            if hasattr(res, attr) and getattr(res, attr) is not None:
                val = getattr(res, attr)
                rec[attr] = int(val) if attr == "mip_node_count" else float(val)
        if res.status == 0 and res.x is not None:
            x = np.asarray(res.x)
            # integrality check
            maxfrac = float(np.max(np.minimum(np.abs(x - np.round(x)), 1.0)))
            rec["max_integrality_violation"] = maxfrac
            chosen = sorted(int(k) for k in range(n) if x[k] > 0.5)
            vals = [1 if k in set(chosen) else 0 for k in range(n)]
            exact_ok = all(sum(w * vals[v] for v, w in terms) == rhs
                           for rhs, terms in mod.cons)
            rec["exact_equations_ok"] = bool(exact_ok)
            rec["nvars_one"] = len(chosen)
            if not exact_ok:
                final_status = "error_bad_solution"
                records.append(rec)
                break
            mask = 0
            for k in chosen:
                for li in variables[k]:
                    mask |= 1 << li
            lines = L.mask_to_lines(mask)
            checks, _ = L.verify_m4_lines(lines, L.geometry()[1], 200)
            rec["lines_size"] = len(lines)
            rec["loads_ok"] = bool(checks["all_ok"])
            rec["mask_hex"] = "%0100x" % mask
            rec["sha256"] = L.lines_sha256(lines)
            rec["duplicate_of_earlier"] = mask in seen_masks
            if mask in seen_masks:
                final_status = "error_duplicate_with_cuts"
                records.append(rec)
                break
            seen_masks.add(mask)
            chosen_history.append(chosen)
            with solpath.open("a") as f:
                f.write("%0100x\t%s\n" % (mask, rec["sha256"]))
            rec["cumulative_unique"] = len(seen_masks)
            records.append(rec)
            # no-good cut: sum_{k in chosen} x_k <= |chosen|-1
            cuts.append((chosen, len(chosen) - 1))
            if iteration % 10 == 0 or iteration <= 3:
                print("[%s] iter=%d optimal sols=%d solve=%.3fs total=%.1fs cuts=%d"
                      % (args.cell, iteration, len(records), dt, time.time() - t0,
                         len(cuts)), flush=True)
            write_result()
            continue
        elif res.status == 2:
            final_status = "infeasible_with_all_no_good_cuts"
            complete = True
            records.append(rec)
            print("[%s] iter=%d INFEASIBLE after %d solutions, solve=%.3fs total=%.1fs"
                  % (args.cell, iteration, len(records) - 1, dt, time.time() - t0),
                  flush=True)
            write_result()
            break
        elif res.status == 1:
            final_status = "solve_time_limit"
            records.append(rec)
            print("[%s] iter=%d LIMIT after %d solutions, solve=%.3fs total=%.1fs"
                  % (args.cell, iteration, len(records) - 1, dt, time.time() - t0),
                  flush=True)
            write_result()
            break
        else:
            final_status = "solver_error_status_%d" % int(res.status)
            records.append(rec)
            print("[%s] iter=%d ERROR status=%s" % (args.cell, iteration, rec["status"]),
                  flush=True)
            write_result()
            break
    write_result()
    print("[%s] MILP_ENUM_DONE status=%s complete=%s solutions=%d iterations=%d "
          "wall=%.2fs -> %s" % (args.cell, final_status, complete, len(seen_masks),
                                iteration, time.time() - t0, outpath), flush=True)


if __name__ == "__main__":
    main()
