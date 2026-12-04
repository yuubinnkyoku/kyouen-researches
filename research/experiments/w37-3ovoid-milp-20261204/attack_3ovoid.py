#!/usr/bin/env python
"""Time-boxed computational attack on the W(3,7) 3-ovoid existence question.

Question: is there a 0/1 vector x on the 400 points with sum_{p in L} x_p = 3 for
all 400 lines and sum_p x_p = 150?  (The size row is implied: each point is on 8
lines, so 8*150 = 3*400.)

Stages
------
geometry    build the board, structural checks, independent line cross-check
two_ovoid   validate the line list against 4 known 2-ovoids (each line meets
            exactly 2 of their points)
lp          the real linear relaxation (no integrality), for calibration
control     positive control: the same MILP machinery on the known-feasible
            2-ovoid system (line sums = 2, total = 100)
milp        the real attempt: 400 binaries, 400 line equalities, size, x_p0 = 1

Every stage is written into result.json immediately, so a crash or a kill keeps
whatever already finished.

Usage:
    python attack_3ovoid.py --all --milp-time 420 --control-time 60
    python attack_3ovoid.py --stage milp --milp-time 420
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import platform
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w37_geom as G  # noqa: E402

RESULT_PATH = os.path.join(HERE, "result.json")
TWO_OVOID_PATH = os.path.abspath(os.path.join(
    HERE, "..", "w37-k53-20261202", "independent_m3_partitions", "partition_2ovoids.json"))
P0 = 0  # canonical point (1,0,0,0); Sp(4,7) is transitive, so x_{P0}=1 is WLOG

STAGE_KEYS = {"geometry": "geometry", "two_ovoid": "two_ovoid_check",
              "lp": "lp_relaxation", "control": "control_2ovoid_milp",
              "milp": "milp_3ovoid"}


# --------------------------------------------------------------------------- #
def load_result() -> dict:
    if os.path.exists(RESULT_PATH):
        with open(RESULT_PATH, encoding="utf-8") as fh:
            return json.load(fh)
    return {
        "meta": {
            "question": "3-ovoid in W(3,7): x in {0,1}^400, line sums = 3, total = 150",
            "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "scipy": __import__("scipy").__version__,
            "symmetry_breaking": "x_{p0} = 1, p0 = (1,0,0,0); WLOG since Sp(4,7) is point-transitive",
        },
        "stages": {},
    }


def save_result(res: dict) -> None:
    tmp = RESULT_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
        fh.write("\n")
    os.replace(tmp, RESULT_PATH)


@contextlib.contextmanager
def fd_stdout_to(path: str):
    """Capture writes that bypass Python's sys.stdout (HiGHS writes at fd level)."""
    sys.stdout.flush()
    old = os.dup(1)
    fh = open(path, "w", encoding="utf-8", errors="replace")
    os.dup2(fh.fileno(), 1)
    try:
        yield
    finally:
        sys.stdout.flush()
        os.dup2(old, 1)
        os.close(old)
        fh.close()


# --------------------------------------------------------------------------- #
def model(g: G.Geometry, k: int = 3, total: int = 150, fix_p0: bool = True):
    A_rows = [g.dense_incidence()]
    rhs = [np.full(g.n_lines, k, dtype=np.int64)]
    A_rows.append(np.ones((1, g.n_points), dtype=np.int64))
    rhs.append(np.array([total], dtype=np.int64))
    if fix_p0:
        e = np.zeros((1, g.n_points), dtype=np.int64)
        e[0, P0] = 1
        A_rows.append(e)
        rhs.append(np.array([1], dtype=np.int64))
    A_eq = np.vstack(A_rows)
    b_eq = np.concatenate(rhs)
    return csr_matrix(A_eq), b_eq


def verify_solution(g: G.Geometry, x, k: int = 3, total: int = 150,
                    fix_p0: bool = True) -> dict:
    """Exact integer verification, independent of the solver's feasibility claim."""
    xv = np.asarray(x, dtype=float)
    xi = np.rint(xv).astype(np.int64)
    sums = g.dense_incidence() @ xi
    hist: dict[str, int] = {}
    for s in sums.tolist():
        hist[str(int(s))] = hist.get(str(int(s)), 0) + 1
    out = {
        "is_integral": bool(np.all(np.abs(xv - xi) < 1e-9)),
        "is_0_1": bool(np.all((xi == 0) | (xi == 1))),
        "size": int(xi.sum()),
        "size_ok": bool(xi.sum() == total),
        "line_sum_histogram": hist,
        "all_line_sums_equal_k": bool(np.all(sums == k)),
        "num_lines_wrong": int(np.sum(sums != k)),
        "fixed_point_p0_is_1": bool(xi[P0] == 1) if fix_p0 else None,
        "max_abs_dev_from_3_8": float(np.max(np.abs(xv - 3.0 / 8.0))),
    }
    out["verified"] = bool(out["is_0_1"] and out["size_ok"]
                          and out["all_line_sums_equal_k"]
                          and (out["fixed_point_p0_is_1"] in (True, None)))
    return out


# --------------------------------------------------------------------------- #
def stage_geometry(res: dict, cross_check: bool = True) -> dict:
    t0 = time.time()
    g = G.build(7, verify=True, cross_check=False)
    t_build = time.time() - t0
    t1 = time.time()
    cross = None
    if cross_check:
        G._cross_check_all_2spaces(g)  # type: ignore[attr-defined]
        cross = {
            "all_2spaces_enumerated": g.all_2spaces_count,          # type: ignore[attr-defined]
            "gaussian_binomial_4_2_7": G.sanity_report(g)[
                "all_2spaces_expected_[4 choose 2]_q"],
            "totally_isotropic_2spaces": g.isotropic_2spaces_count,  # type: ignore[attr-defined]
            "line_list_identical_to_pair_construction": True,
        }
    t_cross = time.time() - t1
    out = {
        "sanity": G.sanity_report(g),
        "cross_check": cross,
        "seconds_build_and_verify": round(t_build, 2),
        "seconds_cross_check": round(t_cross, 2),
        "checks_passed": [
            "400 points = (q^2+1)(q+1)",
            "400 lines, every line exactly 8 points",
            "every point on exactly 8 lines",
            "3200 incidences",
            "11200 collinear pairs, each on a unique line",
            "lines are maximal totally isotropic (L^perp = L)",
            "form alternating and nondegenerate",
            "all 2850 two-dimensional subspaces enumerated, exactly 400 totally isotropic",
            "second construction reproduces the identical line set",
        ],
    }
    res["stages"]["geometry"] = out
    return out


def stage_two_ovoid(res: dict) -> dict:
    g = G.build(7, verify=True, cross_check=False)
    with open(TWO_OVOID_PATH, encoding="utf-8") as fh:
        obj = json.load(fh)
    parts = {}
    for name, part in obj["parts"].items():
        x = np.zeros(g.n_points, dtype=np.int64)
        x[part] = 1
        v = verify_solution(g, x, k=2, total=100, fix_p0=False)
        v["duplicates_in_file"] = len(part) - len(set(part))
        v["points"] = len(part)
        parts[name] = v
    union = set()
    for part in obj["parts"].values():
        union |= set(part)
    out = {
        "source": os.path.relpath(TWO_OVOID_PATH, HERE).replace("\\", "/"),
        "note_in_file": obj.get("note"),
        "parts": parts,
        "all_parts_are_2_ovoids": all(p["verified"] for p in parts.values()),
        "parts_are_disjoint_and_cover_400": (
            len(union) == 400
            and sum(len(p) for p in obj["parts"].values()) == 400),
        "conclusion": ("line list and point indexing validated: 4 known 2-ovoids each "
                       "meet every one of the 400 lines in exactly 2 points"),
    }
    res["stages"]["two_ovoid_check"] = out
    return out


def stage_lp(res: dict) -> dict:
    g = G.build(7, verify=True, cross_check=False)
    A, b = model(g, fix_p0=False)
    t0 = time.time()
    r = linprog(c=np.zeros(g.n_points), A_eq=A, b_eq=b,
                bounds=[(0, 1)] * g.n_points, method="highs")
    dt = time.time() - t0
    out = {"status": int(r.status), "message": r.message, "success": bool(r.success),
           "seconds": round(dt, 3)}
    if r.success:
        out.update({
            "max_abs_dev_from_3_8": float(np.max(np.abs(r.x - 0.375))),
            "min": float(r.x.min()), "max": float(r.x.max()),
            "returned_point_note": ("the objective is 0, so HiGHS returns an arbitrary "
                                    "vertex; it is not the uniform point"),
        })
    res["stages"]["lp_relaxation"] = out
    return out


def run_milp(g: G.Geometry, k: int, total: int, time_limit: float, fix_p0: bool,
             tag: str) -> dict:
    A, b = model(g, k=k, total=total, fix_p0=fix_p0)
    cons = LinearConstraint(A, lb=b, ub=b)
    log_path = os.path.join(HERE, f"milp_{tag}.log")
    t0 = time.time()
    info: dict = {}
    r = None
    try:
        with fd_stdout_to(log_path):
            r = milp(c=np.zeros(g.n_points), constraints=cons,
                     integrality=np.ones(g.n_points),
                     bounds=Bounds(np.zeros(g.n_points), np.ones(g.n_points)),
                     options={"time_limit": float(time_limit), "disp": True})
        info["raised"] = None
    except Exception as exc:
        info["raised"] = f"{type(exc).__name__}: {exc}"
    elapsed = time.time() - t0

    status_names = {0: "OPTIMAL", 1: "TIME_OR_ITERATION_LIMIT", 2: "INFEASIBLE",
                    3: "UNBOUNDED", 4: "OTHER"}
    info.update({"tag": tag, "k": k, "total": total, "fix_p0": fix_p0,
                 "n_vars": int(g.n_points), "n_rows": int(A.shape[0]),
                 "time_limit_s": float(time_limit), "seconds": round(elapsed, 2),
                 "solver": "scipy.optimize.milp -> HiGHS",
                 "solver_log": os.path.basename(log_path)})
    if r is not None:
        info.update({
            "status": int(r.status),
            "status_name": status_names.get(int(r.status), "?"),
            "message": r.message,
            "success": bool(r.success),
            "objective": float(r.fun) if r.fun is not None else None,
            "mip_node_count": None if getattr(r, "mip_node_count", None) is None
            else int(r.mip_node_count),
            "mip_gap": None if getattr(r, "mip_gap", None) is None else float(r.mip_gap),
            "mip_dual_bound": None if getattr(r, "mip_dual_bound", None) is None
            else float(r.mip_dual_bound),
        })
        if r.x is not None:
            info["solution_check"] = verify_solution(g, r.x, k=k, total=total,
                                                     fix_p0=fix_p0)
            info["x"] = [int(v) for v in np.rint(np.asarray(r.x)).tolist()]
        else:
            info["solution_check"] = None
    return info


def interpret_milp(out: dict) -> str:
    st = out.get("status")
    sc = out.get("solution_check")
    if st == 2:
        return ("INFEASIBLE per HiGHS: no 0/1 point satisfies the line and size "
                "equalities (x_p0 = 1 is WLOG). This would be a NEGATIVE answer, but it "
                "rests on one MIP solver's word with no independently checkable "
                "certificate and was NOT reproduced by a second solver.")
    if st == 0:
        if sc and sc.get("verified"):
            return ("OPTIMAL with an exactly verified 0/1 solution: a 3-ovoid EXISTS "
                    "(checked against the constraint matrix directly).")
        return ("OPTIMAL but the point FAILED exact verification: solver/model "
                "failure, not a result.")
    if st == 1:
        return ("TIME LIMIT reached: UNKNOWN. This is NOT evidence of infeasibility "
                "and says nothing about existence.")
    return "No usable verdict; recorded only."


def stage_control(res: dict, time_limit: float) -> dict:
    g = G.build(7, verify=True, cross_check=False)
    out = run_milp(g, k=2, total=100, time_limit=time_limit, fix_p0=True,
                   tag="control_2ovoid")
    out["purpose"] = ("plumbing control on a system known to be feasible (2-ovoids "
                      "exist); a verified solution here validates matrix construction, "
                      "solver wiring and the verifier")
    out["control_passed"] = bool(out.get("solution_check")
                                 and out["solution_check"]["verified"])
    if out["control_passed"]:
        ctl = np.array(out["x"], dtype=np.int64)
        with open(TWO_OVOID_PATH, encoding="utf-8") as fh:
            parts = json.load(fh)["parts"]
        same = {k: bool(np.array_equal(
                    ctl, np.isin(np.arange(g.n_points), v).astype(np.int64)))
                for k, v in parts.items()}
        out["matches_any_file_2ovoid"] = same
        out["is_new_object"] = not any(same.values())
    res["stages"]["control_2ovoid_milp"] = out
    return out


def stage_milp(res: dict, time_limit: float) -> dict:
    g = G.build(7, verify=True, cross_check=False)
    out = run_milp(g, k=3, total=150, time_limit=time_limit, fix_p0=True,
                   tag="main_3ovoid")
    out["interpretation"] = interpret_milp(out)
    res["stages"]["milp_3ovoid"] = out
    return out


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", action="append", default=None,
                    choices=list(STAGE_KEYS))
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--milp-time", type=float, default=420.0)
    ap.add_argument("--control-time", type=float, default=60.0)
    ap.add_argument("--no-cross-check", action="store_true")
    args = ap.parse_args()

    stages = args.stage or (["geometry", "two_ovoid", "lp", "control", "milp"]
                            if args.all else ["geometry"])
    res = load_result()
    for st in stages:
        t0 = time.time()
        if st == "geometry":
            out = stage_geometry(res, cross_check=not args.no_cross_check)
        elif st == "two_ovoid":
            out = stage_two_ovoid(res)
        elif st == "lp":
            out = stage_lp(res)
        elif st == "control":
            out = stage_control(res, args.control_time)
        else:
            out = stage_milp(res, args.milp_time)
        elapsed = time.time() - t0
        res["stages"][STAGE_KEYS[st]]["stage_seconds"] = round(elapsed, 2)
        save_result(res)
        brief = {k: v for k, v in out.items()
                 if k in ("status", "status_name", "message", "seconds", "verified",
                          "all_parts_are_2_ovoids", "control_passed", "is_new_object",
                          "all_line_sums_equal_k", "size", "mip_node_count",
                          "interpretation")}
        print(f"[{st}] {elapsed:.1f}s {json.dumps(brief, default=str)}", flush=True)

    res["updated"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    save_result(res)
    print(f"wrote {RESULT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
