#!/usr/bin/env python3
"""Round27 / task-125: direct HiGHS MILP for the fixed-Y0 residual.

Model (pure feasibility):
    x_l in {0,1}, l = 0..299 free lines (local free ids from geom.Geom)
    sum_{l : p in L_l} x_l = 2   for every point p = 0..399
Objective: zero (feasibility); optional deterministic auxiliary objectives
for robustness/experiments are selected explicitly on the command line.

Solver: scipy.optimize.milp -> embedded HiGHS (version queried at runtime).
All outputs new, under scratch/y0-highs-round27.
"""
import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import csc_array
from scipy.optimize._highspy import _core as highs_core

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NL, NFREE, NY0  # noqa: E402

ROOT = HERE.parents[1]
R26 = ROOT / "research/experiments/w37-y0-orbital-round26-20261227"


def highs_version():
    h = highs_core._Highs()
    return {
        "major": int(highs_core.HIGHS_VERSION_MAJOR),
        "minor": int(highs_core.HIGHS_VERSION_MINOR),
        "patch": int(highs_core.HIGHS_VERSION_PATCH),
        "version_string": h.version(),
        "githash": h.githash(),
    }


def build(g):
    """Return sparse 400x300 point-line incidence A and verify all structure."""
    rows, cols, data = [], [], []
    for p in range(NP):
        inc = g.inc[p]
        assert len(inc) == 6 and len(set(inc)) == 6
        for l in inc:
            assert 0 <= l < NFREE
            rows.append(p)
            cols.append(l)
            data.append(1.0)
    A = csc_array((np.asarray(data, dtype=np.float64),
                   (np.asarray(rows, dtype=np.int32),
                    np.asarray(cols, dtype=np.int32))),
                  shape=(NP, NFREE), dtype=np.float64)
    A.sum_duplicates()
    A.sort_indices()
    nnz = int(A.nnz)
    assert nnz == NP * 6 == 2400, nnz
    assert np.array_equal(A.indptr, np.arange(NFREE + 1) * 8)
    assert np.all(A.data == 1.0)
    # column degree = number of points on each free line = 8
    coldeg = np.diff(A.indptr)
    assert np.all(coldeg == 8), coldeg
    assert np.array_equal(np.asarray(A.sum(axis=0)).ravel(), np.full(NFREE, 8.0))
    assert np.array_equal(np.asarray(A.sum(axis=1)).ravel(), np.full(NP, 6.0))
    # no duplicate index inside any column (sum_duplicates has merged)
    # cross-check against tracked round26 exported input_free300.txt
    txt = (R26 / "input_free300.txt").read_text().splitlines()
    assert txt[0].split() == ["300", "400"]
    lines26 = [tuple(map(int, txt[1 + i].split())) for i in range(NFREE)]
    assert lines26 == [tuple(L) for L in g.lines], "round26 input_free300 lines mismatch"
    inc26 = [[] for _ in range(NP)]
    for l, L in enumerate(lines26):
        assert len(L) == 8 and len(set(L)) == 8
        for p in L:
            inc26[p].append(l)
    assert [tuple(a) for a in inc26] == [tuple(a) for a in g.inc], "round26 input_free300 incidence mismatch"
    assert all(len(a) == 6 for a in inc26)
    # A x = 2 (rows)  <=> sum over selected free lines on p
    return A


def rank_info(A):
    dense = A.toarray()
    sv = np.linalg.svd(dense, compute_uv=False)
    tol_default = float(max(dense.shape) * np.finfo(float).eps * sv[0])
    return {
        "shape": [int(NP), int(NFREE)],
        "nnz": int(A.nnz),
        "row_degree": 6,
        "col_degree": 8,
        "rank_svd": int(np.linalg.matrix_rank(dense)),
        "rank_tol_default": tol_default,
        "nullity": int(NFREE - int(np.linalg.matrix_rank(dense))),
        "singular_max": float(sv[0]),
        "singular_min": float(sv[-1]),
        "smallest_nonzero_sv_above_1e-8": float(sv[sv > 1e-8].min()),
        "largest_sv_below_1e-8": float(sv[sv <= 1e-8].max()) if np.any(sv <= 1e-8) else None,
    }


def validate_binary(g, x, tol=1e-6):
    """Independently validate an MILP candidate vector against raw geometry."""
    x = np.asarray(x, dtype=float)
    assert x.size == NFREE, x.size
    r = np.rint(x)
    max_frac = float(np.max(np.abs(x - r)))
    is_binary = bool(max_frac <= tol and np.all((r == 0) | (r == 1)))
    chosen = [i for i in range(NFREE) if r[i] == 1]
    xb = r.astype(int)
    loads = [0] * NP
    for i in chosen:
        for p in g.lines[i]:
            loads[p] += 1
    loads = np.asarray(loads, dtype=int)
    orig_chosen = sorted(g.free_to_orig[i] for i in chosen)
    y0set = set(g.y0)
    hexmask = g.mask_hex(chosen) if len(chosen) == 100 else None
    return {
        "vector_len": int(x.size),
        "max_abs_x_minus_round": max_frac,
        "is_binary": is_binary,
        "chosen_count": len(chosen),
        "chosen_local": chosen,
        "chosen_orig": orig_chosen,
        "hex_400bit_big_endian": hexmask,
        "Y0_orig_ids": list(g.y0),
        "Y0_intersection_chosen_orig": sorted(y0set & set(orig_chosen)),
        "disjoint_from_Y0": len(y0set & set(orig_chosen)) == 0,
        "point_loads_min": int(loads.min()),
        "point_loads_max": int(loads.max()),
        "point_loads_hist": {str(k): int(v) for k, v in zip(*np.unique(loads, return_counts=True))},
        "all_loads_exactly_2": bool(np.all(loads == 2)),
        "E_energy": int(np.sum((loads - 2) ** 2)),
        "I_pairs": int(np.sum(loads * (loads - 1) // 2)),
        "valid_E0_2cover": bool(is_binary and len(chosen) == 100 and np.all(loads == 2)
                                and len(y0set & set(orig_chosen)) == 0),
    }


def lp_relaxation(g, A, obj="zero"):
    n = NFREE
    if obj == "zero":
        c = np.zeros(n)
    elif obj == "ones":
        c = np.ones(n)
    else:
        c, _ = make_objective(obj)
    t0 = time.perf_counter()
    res = linprog(c, A_eq=A, b_eq=np.full(NP, 2.0), bounds=(0.0, 1.0),
                  method="highs")
    wall = time.perf_counter() - t0
    out = {
        "model": "LP relaxation: same A, b=2, 0<=x<=1, c=%s" % obj,
        "c": obj,
        "success": bool(res.success),
        "status": int(res.status),
        "message": str(res.message),
        "fun": float(res.fun) if res.fun is not None else None,
        "wall_seconds": wall,
        "nit": int(res.nit) if getattr(res, "nit", None) is not None else None,
    }
    if res.x is not None:
        x = np.asarray(res.x, float)
        loads = A @ x
        out.update({
            "x_min": float(x.min()),
            "x_max": float(x.max()),
            "x_mean": float(x.mean()),
            "x_sum": float(x.sum()),
            "max_dev_from_one_third": float(np.max(np.abs(x - 1.0 / 3.0))),
            "max_load_residual": float(np.max(np.abs(loads - 2.0))),
            "num_x_below_0.01": int(np.sum(x < 0.01)),
            "num_x_above_0.99": int(np.sum(x > 0.99)),
            "num_fractional_0.01_0.99": int(np.sum((x >= 0.01) & (x <= 0.99))),
            "integral": bool(np.max(np.abs(x - np.rint(x))) <= 1e-8),
            "all_x_exactly_one_third_within_1e-9": bool(np.max(np.abs(x - 1.0 / 3.0)) <= 1e-9),
        })
    return out


def make_objective(name):
    """Deterministic bounded auxiliary objectives (all integer feasible x have sum x=100)."""
    n = NFREE
    if name == "zero":
        return np.zeros(n), "all-zero objective (pure feasibility)"
    if name == "ones":
        return np.ones(n), "minimize sum x_l (constant 100 on every feasible integer point; LP optimum also 100)"
    if name == "weights1":
        # small deterministic integer pseudo-random weights 1..100, fixed literal seed
        rng = np.random.default_rng(20261227)
        w = rng.integers(1, 101, size=n).astype(float)
        return w, "minimize deterministic integer weights 1..100, numpy default_rng(20261227)"
    if name == "lexbits":
        # emphasize earlier local free line ids: decreasing powers would be badly scaled; use linear
        return (n - np.arange(n)).astype(float), "minimize sum (300-l) x_l (deterministic order bias)"
    raise ValueError(name)


def run_milp(g, A, args):
    c, obj_desc = make_objective(args.objective)
    n = NFREE
    integrality = np.ones(n, dtype=np.uint8)
    lb = np.zeros(n)
    ub = np.ones(n)
    bnd = Bounds(lb, ub)
    cons = LinearConstraint(A, np.full(NP, 2.0), np.full(NP, 2.0))
    opts = {
        "disp": bool(args.disp),
        "time_limit": float(args.time_limit),
        "mip_rel_gap": float(args.mip_rel_gap),
        "presolve": bool(args.presolve),
    }
    # optional extra HiGHS options passed verbatim by scipy.optimize.milp
    extra = {}
    if args.threads is not None:
        extra["threads"] = int(args.threads)
    if args.random_seed is not None:
        extra["random_seed"] = int(args.random_seed)
    if args.symmetry is not None:
        extra["mip_detect_symmetry"] = bool(args.symmetry)
    if args.heur_effort is not None:
        extra["mip_heuristic_effort"] = float(args.heur_effort)
    if args.mip_abs_gap is not None:
        extra["mip_abs_gap"] = float(args.mip_abs_gap)
    for kv in (args.highs_opt or []):
        k, _, v = kv.partition("=")
        if v.lower() == "true":
            val = True
        elif v.lower() == "false":
            val = False
        else:
            try:
                val = int(v)
            except ValueError:
                try:
                    val = float(v)
                except ValueError:
                    val = v
        extra[k] = val
    opts.update(extra)

    record = {
        "task": "task-125",
        "round": 27,
        "engine": "scipy.optimize.milp -> embedded HiGHS",
        "scipy_version": scipy.__version__,
        "numpy_version": np.__version__,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "highs": highs_version(),
        "model": {
            "description": "x_l in {0,1}, l=0..299 free lines; for each p=0..399 sum_{l: p in L_l} x_l = 2",
            "num_vars": n,
            "num_binary_vars": n,
            "num_rows": NP,
            "nnz": int(A.nnz),
            "row_degree": 6,
            "col_degree": 8,
            "bounds": {"x_lb": 0.0, "x_ub": 1.0},
            "constraint_bounds": {"lb": 2.0, "ub": 2.0},
            "integrality": "all 1 (integer, binary via bounds)",
            "constraint_type": "scipy.optimize.LinearConstraint sparse csc_array",
            "extra_rows": 0,
            "note_implied_cardinality": "sum over all 400 rows gives 8*sum_l x_l=800 => sum_l x_l=100; not added as an extra row",
        },
        "objective": {"name": args.objective, "description": obj_desc,
                      "c_min": float(c.min()), "c_max": float(c.max()),
                      "c_sum": float(c.sum())},
        "options": opts,
        "tag": args.tag,
    }

    t0 = time.perf_counter()
    try:
        res = milp(c=c, integrality=integrality, bounds=bnd,
                   constraints=cons, options=opts)
    except Exception as exc:  # record any scipy-side failure honestly
        record.update({"exception": repr(exc), "wall_seconds": time.perf_counter() - t0})
        return record
    wall = time.perf_counter() - t0
    record["wall_seconds"] = wall

    # scipy milp documented attributes
    record["scipy_result"] = {
        "status": int(res.status) if res.status is not None else None,
        "status_meaning": {0: "optimal (milp.success True)", 1: "iteration/time/node limit reached",
                           2: "problem infeasible", 3: "unbounded", 4: "other"}.get(int(res.status) if res.status is not None else -1),
        "success": bool(res.success) if res.success is not None else None,
        "message": str(res.message) if res.message is not None else None,
        "fun": float(res.fun) if res.fun is not None else None,
        "mip_node_count": int(res.mip_node_count) if res.mip_node_count is not None else None,
        "mip_gap": float(res.mip_gap) if res.mip_gap is not None else None,
        "mip_dual_bound": float(res.mip_dual_bound) if res.mip_dual_bound is not None else None,
        "has_x": res.x is not None,
    }
    if res.x is not None:
        x = np.asarray(res.x, float)
        record["raw_x"] = [float(v) for v in x]
        record["objective_recomputed"] = float(c @ x)
        record["residual_max_abs_Ax_minus_2"] = float(np.max(np.abs(A @ x - 2.0)))
        val = validate_binary(g, x)
        record["validation"] = val
    else:
        record["raw_x"] = None
    return record


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["summary", "lp", "milp"], default="milp")
    ap.add_argument("--objective", default="zero")
    ap.add_argument("--time", dest="time_limit", type=float, default=600.0)
    ap.add_argument("--mip-rel-gap", dest="mip_rel_gap", type=float, default=0.0)
    ap.add_argument("--mip-abs-gap", dest="mip_abs_gap", type=float, default=None)
    ap.add_argument("--presolve", action=argparse.BooleanOptionalAction, default=True)
    ap.add_argument("--disp", action=argparse.BooleanOptionalAction, default=False)
    ap.add_argument("--threads", type=int, default=None)
    ap.add_argument("--random-seed", dest="random_seed", type=int, default=None)
    ap.add_argument("--symmetry", action=argparse.BooleanOptionalAction, default=None)
    ap.add_argument("--heur-effort", dest="heur_effort", type=float, default=None)
    ap.add_argument("--highs-opt", action="append", default=None,
                    help="extra HiGHS option KEY=VALUE passed verbatim by scipy.optimize.milp")
    ap.add_argument("--tag", default="run")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    g = Geom()
    A = build(g)
    if args.mode == "summary":
        rec = {"rank": rank_info(A), "highs": highs_version(),
               "scipy_version": scipy.__version__, "numpy_version": np.__version__}
        print(json.dumps(rec, indent=1))
    elif args.mode == "lp":
        rec = lp_relaxation(g, A, args.objective)
        print(json.dumps(rec, indent=1))
        if args.out:
            Path(args.out).write_text(json.dumps(rec, indent=1))
    else:
        rec = run_milp(g, A, args)
        text = json.dumps(rec, indent=1)
        out = Path(args.out) if args.out else HERE / f"{args.tag}.json"
        out.write_text(text)
        # concise stdout summary (always flush); full record in file
        sr = rec.get("scipy_result", {})
        print("MILP_DONE tag=%s wall=%.3f status=%s success=%s fun=%s nodes=%s gap=%s dual=%s msg=%s" % (
            args.tag, rec.get("wall_seconds", -1), sr.get("status"), sr.get("success"),
            sr.get("fun"), sr.get("mip_node_count"), sr.get("mip_gap"),
            sr.get("mip_dual_bound"), sr.get("message")), flush=True)
        if "validation" in rec:
            v = rec["validation"]
            print("VALIDATION valid_E0_2cover=%s is_binary=%s chosen=%s max_round_err=%.3g loads_min=%s loads_max=%s hist=%s disjointY0=%s E=%s" % (
                v["valid_E0_2cover"], v["is_binary"], v["chosen_count"], v["max_abs_x_minus_round"],
                v["point_loads_min"], v["point_loads_max"], v["point_loads_hist"],
                v["disjoint_from_Y0"], v["E_energy"]), flush=True)


if __name__ == "__main__":
    main()
