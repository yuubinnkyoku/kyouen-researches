"""Stage 1: sample cyclic subgroups H=<g> of Sp(4,7) acting on the 400 lines of
W(3,7); solve the H-orbit 0/1 MILP (size 100, minimize L1 defect).  Writes
incrementally to output/scan_*.json and raw per-run JSONL.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix, hstack, vstack

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

OUT = HERE / "output"


def solve_orbit_milp(sizes, A, time_limit=5.0):
    """Minimize L1 defect sum_p |load_p-2| subject to sum sizes*x = 100.

    sizes: (m,) ints; A: (m,400) point-contribution of each orbit.
    Returns dict with solver status, objective, x subset, independently
    computed defect and loads.
    """
    m = len(sizes)
    assert A.shape == (m, common.P)
    n = m + common.P
    c = np.r_[np.zeros(m), np.ones(common.P)]
    integrality = np.r_[np.ones(m), np.zeros(common.P)]
    lb = np.zeros(n)
    ub = np.r_[np.ones(m), np.full(common.P, 6.0)]
    rows = []
    # total size == 100
    rows.append(csr_matrix(np.r_[sizes.astype(float), np.zeros(common.P)][None, :]))
    AT = A.T.astype(float)  # 400 x m
    I = np.eye(common.P)
    # load_p - d_p <= 2
    rows.append(hstack([csr_matrix(AT), csr_matrix(-I)]))
    # -load_p - d_p <= -2
    rows.append(hstack([csr_matrix(-AT), csr_matrix(-I)]))
    M = vstack(rows, format="csc")
    rlb = np.r_[100.0, np.full(2 * common.P, -np.inf)]
    rub = np.r_[100.0, np.full(common.P, 2.0), np.full(common.P, -2.0)]
    res = milp(c, integrality=integrality, bounds=Bounds(lb, ub),
               constraints=LinearConstraint(M, rlb, rub),
               options={"time_limit": float(time_limit), "mip_rel_gap": 0.0,
                        "presolve": True, "disp": False})
    out = {"status": int(res.status), "message": str(res.message),
           "fun": None if res.fun is None else float(res.fun),
           "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
           "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap)}
    if res.x is not None:
        x = res.x[:m]
        sel = [i for i in range(m) if x[i] > 0.5]
        # check integrality tolerance
        out["max_int_viol"] = float(np.max(np.abs(x - np.round(x)))) if m else 0.0
        out["selected_orbits"] = sel
        out["selected_sizes"] = [int(sizes[i]) for i in sel]
        out["total_size"] = int(sum(int(sizes[i]) for i in sel))
        loads = A[sel].sum(axis=0) if sel else np.zeros(common.P, dtype=int)
        out["loads"] = [int(v) for v in loads]
        out["defect_independent"] = int(np.abs(loads - 2).sum())
        out["excess_independent"] = int(np.maximum(loads - 2, 0).sum())
        out["load_profile"] = {str(k): int(v) for k, v in sorted(Counter(int(v) for v in loads).items())}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=120)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--time-limit", type=float, default=5.0)
    ap.add_argument("--tag", default="scan1")
    ap.add_argument("--walk-mode", default="mixed")
    ap.add_argument("--no-milp-if-no100", action="store_true", default=True)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    lines, through, perms, adj = common.load_tools()
    rng = np.random.default_rng(args.seed)
    t_start = time.time()
    rawpath = OUT / f"{args.tag}_raw.jsonl"
    if rawpath.exists():
        rawpath.unlink()

    def gen_plan():
        # deterministic small generators first
        plan = []
        for k in range(6):
            plan.append(("single_transvection", 1, None, 1))
        for k in range(10):
            plan.append(("pair_two_transvections", 2, None, 2))
        for k in range(args.samples):
            if args.walk_mode == "mixed":
                # short products reveal non-mixed classes; long ones approach Haar
                steps = int(rng.choice([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12, 14, 16, 18, 20]))
            elif args.walk_mode == "long":
                steps = int(rng.integers(10, 17))
            else:
                steps = int(args.walk_mode)
            plan.append(("random_product", steps, None, steps))
        return plan

    plan = gen_plan()
    seen_partitions = {}
    records = []
    summary = {"tag": args.tag, "seed": args.seed, "samples_requested": len(plan),
               "milp_time_limit": args.time_limit, "raw_file": rawpath.name}
    # helper to write snapshot
    def write_summary():
        common.save_json(OUT / f"{args.tag}_summary.json", summary)

    for idx, (kind, steps, _, steps_arg) in enumerate(plan):
        rec = {"idx": idx, "kind": kind, "steps": steps_arg}
        # deterministic RNG substream per sample for reproducibility
        g, trans_idx = common.random_g(perms, rng, steps)
        if kind == "single_transvection":
            rec["transvection_idx"] = trans_idx[0]
        else:
            rec["transvection_idxs"] = trans_idx
        g = np.asarray(g, dtype=np.int16)
        order, cycles = common.order_and_cycles(g)
        sig = tuple(sorted((len(c) for c in cycles), reverse=True))
        rec.update({"order": int(order), "n_orbits": len(cycles),
                    "orbit_sizes_desc": list(sig),
                    "orbit_size_hist": {str(k): int(v) for k, v in sorted(Counter(sig).items())},
                    "n_fixed_lines": int(sum(1 for c in cycles if len(c) == 1))})
        part_key = tuple(sorted(tuple(sorted(c)) for c in cycles))
        rec["duplicate_partition_of_idx"] = seen_partitions.get(part_key)
        seen_partitions.setdefault(part_key, idx)
        # save raw g mapping? compact enough (400 int16 hex/base64) for replay
        import base64
        rec["g_int16_b64"] = base64.b64encode(g.astype("<i2").tobytes()).decode()
        sizes = np.asarray([len(c) for c in cycles], dtype=np.int16)
        reachable_subset = common.size100_reachable([int(s) for s in sizes], 100)
        rec["size100_orbit_subset"] = reachable_subset is not None
        t0 = time.time()
        if reachable_subset is None:
            rec["solve_status"] = "skipped_no_size100_subset"
        elif (rec["duplicate_partition_of_idx"] is not None
              and records[rec["duplicate_partition_of_idx"]].get("solve_status") in ("optimal", "infeasible")):
            rec["solve_status"] = "skipped_duplicate_orbit_partition"
            rec["duplicate_of"] = rec["duplicate_partition_of_idx"]
        else:
            _, A = common.orbit_matrix(cycles, lines)
            mres = solve_orbit_milp(sizes, A, time_limit=args.time_limit)
            rec["milp"] = {k: v for k, v in mres.items() if k != "loads"}
            rec["solve_status"] = ("optimal" if mres["status"] == 0 else
                                   "time_limit" if mres["status"] == 1 else
                                   "infeasible" if mres["status"] == 2 else "other")
            rec["milp_seconds"] = round(time.time() - t0, 4)
            if "selected_orbits" in mres and mres.get("total_size") == 100:
                S = []
                for oi in mres["selected_orbits"]:
                    S.extend(cycles[oi])
                S = sorted(S)
                cls = common.classify_cover(S, lines, adj)
                rec["solution_lines"] = S
                rec["solution_check"] = {k: v for k, v in cls.items()}
                rec["reported_defect"] = mres.get("defect_independent")
                rec["reported_fun"] = mres.get("fun")
                if cls["all_loads_2"] and cls["profile_label"] not in ("H_A", "H_B", "Y0_type"):
                    rec["NEW_PROFILE_FLAG"] = True
                if cls["disjoint_Y0"]:
                    rec["DISJOINT_Y0_FLAG"] = True
                    common.save_json(OUT / f"CANDIDATE_{args.tag}_{idx}.json", rec)
        # also independently check the subset-sum witness isn't needed
        records.append(rec)
        with open(rawpath, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        # progress summary
        done = records
        summary["done"] = len(done)
        summary["elapsed_s"] = round(time.time() - t_start, 3)
        summary["orders_seen"] = {str(k): int(v) for k, v in sorted(Counter(r["order"] for r in done).items())}
        summary["solve_status_counts"] = {str(k): int(v) for k, v in sorted(Counter(r["solve_status"] for r in done).items())}
        summary["defect_hist_optimal"] = {str(k): int(v) for k, v in sorted(Counter(
            r["reported_defect"] for r in done if r.get("solve_status") == "optimal" and "reported_defect" in r).items())}
        if (idx + 1) % 5 == 0 or idx == len(plan) - 1:
            write_summary()
            print(f"[{idx+1}/{len(plan)}] {kind} steps={steps_arg} order={order} orbits={len(cycles)} status={rec['solve_status']} "
                  f"defect={rec.get('reported_defect')} label={(rec.get('solution_check') or {}).get('profile_label')} "
                  f"ovY0={(rec.get('solution_check') or {}).get('overlap_Y0')} elapsed={summary['elapsed_s']}s", flush=True)
    summary["done"] = len(records)
    summary["elapsed_s"] = round(time.time() - t_start, 3)
    summary["orders_seen"] = {str(k): int(v) for k, v in sorted(Counter(r["order"] for r in records).items())}
    summary["solve_status_counts"] = {str(k): int(v) for k, v in sorted(Counter(r["solve_status"] for r in records).items())}
    summary["defect_hist_optimal"] = {str(k): int(v) for k, v in sorted(Counter(
        r["reported_defect"] for r in records if r.get("solve_status") == "optimal" and "reported_defect" in r).items())}
    summary["new_profile_count"] = sum(1 for r in records if r.get("NEW_PROFILE_FLAG"))
    summary["disjoint_Y0_count"] = sum(1 for r in records if r.get("DISJOINT_Y0_FLAG"))
    write_summary()
    print("DONE", json.dumps({k: summary[k] for k in ("done", "elapsed_s", "orders_seen", "solve_status_counts", "defect_hist_optimal", "new_profile_count", "disjoint_Y0_count")}), flush=True)


if __name__ == "__main__":
    main()
