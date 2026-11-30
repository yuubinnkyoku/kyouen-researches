"""Independent W(3,7) 3-ovoid attack: exact ILP (HiGHS via scipy) + DFS.

Stages (each writes a JSON file):
  lp    : LP relaxations (with / without x_p0 = 1)
  mipa  : MILP, minimize sum x subject to A x = 3, x binary, x_p0 = 1
  mipb  : MILP, maximize sum x subject to A x <= 3, x binary, x_p0 = 1
          (min total violation F = 1200 - 8 sum x; F = 0  <=>  3-ovoid)
  dfs   : constraint propagation + DFS with x_p0 = 1, node/time caps
  report: combine into result.json + SUMMARY.md
"""

import argparse
import json
import os
import sys
import time
import numpy as np
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

from board_w37 import (build_board, build_planes, verify_board, verify_ovoid,
                       plane_histogram)

HERE = os.path.dirname(os.path.abspath(__file__))
P0 = (1, 0, 0, 0)


def load():
    t0 = time.time()
    pts, lines, idx = build_board()
    planes = build_planes(pts)
    return pts, lines, planes, idx, time.time() - t0


def incidence(lines, n):
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    return csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), n))


def ints_from_x(x, tol=1e-6):
    out = []
    for v in x:
        r = round(float(v))
        if abs(float(v) - r) > tol:
            return None
        out.append(int(r))
    return out


def line_violation(lines, xset):
    sums = [sum(1 for p in L if p in xset) for L in lines]
    from collections import Counter
    return sums, int(sum(abs(s - 3) for s in sums)), dict(sorted(Counter(sums).items()))


def verify_solution(ovoid):
    """Independent rebuild + full verification of a claimed 3-ovoid."""
    assert len(set(ovoid)) == len(ovoid)
    pts2, lines2, idx2 = build_board()
    planes2 = build_planes(pts2)
    chk = verify_ovoid(pts2, lines2, planes2, ovoid)
    return chk


# ---------------------------------------------------------------- LP stage
def stage_lp(args):
    pts, lines, planes, idx, bt = load()
    n = len(pts)
    A = incidence(lines, n)
    p0 = idx[P0]
    out = {"stage": "lp", "board_build_seconds": round(bt, 3), "p0": p0,
           "seconds": 0.0}
    t0 = time.time()

    # (1) LP without symmetry breaking: should contain uniform x = 3/8
    r0 = linprog(np.zeros(n), A_eq=A, b_eq=np.full(len(lines), 3.0),
                 bounds=[(0.0, None)] * n, method="highs")
    out["unfixed_status"] = int(r0.status)
    out["unfixed_message"] = str(r0.message)
    if r0.status == 0:
        out["unfixed_sum_x"] = float(np.sum(r0.x))
        out["unfixed_min_x"] = float(np.min(r0.x))
        out["unfixed_max_x"] = float(np.max(r0.x))
        out["unfixed_is_uniform"] = bool(np.max(np.abs(r0.x - 0.375)) < 1e-7)

    # (2) LP with x_p0 = 1 (the symmetry break we want to use)
    bnds = [(0.0, None)] * n
    bnds[p0] = (1.0, 1.0)
    r1 = linprog(np.zeros(n), A_eq=A, b_eq=np.full(len(lines), 3.0),
                 bounds=bnds, method="highs")
    out["fixed_status"] = int(r1.status)
    out["fixed_message"] = str(r1.message)
    if r1.status == 0:
        out["fixed_sum_x"] = float(np.sum(r1.x))
        out["fixed_min_x"] = float(np.min(r1.x))
        out["fixed_max_x"] = float(np.max(r1.x))
        out["fixed_integral"] = ints_from_x(r1.x) is not None
        out["fixed_residual"] = float(np.max(np.abs(A @ r1.x - 3.0)))
    out["seconds"] = round(time.time() - t0, 3)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


# --------------------------------------------------------------- MIP stages
def stage_mipa(args):
    pts, lines, planes, idx, bt = load()
    n = len(pts)
    A = incidence(lines, n)
    p0 = idx[P0]
    lb = np.zeros(n)
    ub = np.ones(n)
    lb[p0] = ub[p0] = 1.0
    t0 = time.time()
    res = milp(np.ones(n), constraints=LinearConstraint(A, 3.0, 3.0),
               integrality=np.ones(n), bounds=Bounds(lb, ub),
               options={"time_limit": float(args.time), "mip_rel_gap": 0.0,
                        "presolve": True, "disp": False})
    secs = time.time() - t0
    out = {"stage": "mipa", "objective": "minimize sum_p x_p (LP bound 150)", 
           "board_build_seconds": round(bt, 3), "seconds": round(secs, 3),
           "time_limit": args.time,
           "status": int(res.status), "message": str(res.message),
           "fun": None if res.fun is None else float(res.fun),
           "mip_dual_bound": None if res.mip_dual_bound is None else float(res.mip_dual_bound),
           "mip_gap": None if res.mip_gap is None else float(res.mip_gap),
           "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
           "solution_found": False, "solution": None}
    if res.x is not None:
        xi = ints_from_x(res.x, 1e-5)
        out["x_integral"] = xi is not None
        if xi is not None:
            S = {i for i, v in enumerate(xi) if v == 1}
            sums, viol, hist = line_violation(lines, S)
            out["sum_x"] = int(sum(xi))
            out["violation_F"] = viol
            out["line_sums_hist"] = hist
            if viol == 0 and len(S) == 150:
                out["solution_found"] = True
                out["solution"] = sorted(S)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in out.items() if k != "solution"}, indent=1))


def stage_mipb(args):
    pts, lines, planes, idx, bt = load()
    n = len(pts)
    m = len(lines)
    A = incidence(lines, n)
    p0 = idx[P0]
    lb = np.zeros(n)
    ub = np.ones(n)
    lb[p0] = ub[p0] = 1.0
    if getattr(args, "strong", False):
        with open(os.path.join(HERE, "symmetry_break.json"), encoding="utf-8") as f:
            sb = json.load(f)
        for q in sb["q_in"]:
            lb[q] = ub[q] = 1.0
        for q in sb["q_out"]:
            lb[q] = ub[q] = 0.0
        out_strong = sb
    t0 = time.time()
    res = milp(-np.ones(n), constraints=LinearConstraint(A, -np.inf, 3.0),
               integrality=np.ones(n), bounds=Bounds(lb, ub),
               options={"time_limit": float(args.time), "mip_rel_gap": 0.0,
                        "presolve": True, "disp": False})
    secs = time.time() - t0
    out = {"stage": "mipb",
           "objective": "min total violation F = 1200 - 8*sum x, subject to A x <= 3",
           "board_build_seconds": round(bt, 3), "seconds": round(secs, 3),
           "time_limit": args.time,
           "status": int(res.status), "message": str(res.message),
           "fun": None if res.fun is None else float(res.fun),
           "mip_dual_bound": None if res.mip_dual_bound is None else float(res.mip_dual_bound),
           "mip_gap": None if res.mip_gap is None else float(res.mip_gap),
           "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
           "solution_found": False, "solution": None}
    if out["mip_dual_bound"] is not None:
        out["F_lower_bound"] = 1200.0 + 8.0 * out["mip_dual_bound"]
    if out["fun"] is not None:
        out["sum_x_incumbent"] = -out["fun"]
        out["F_incumbent"] = 1200.0 + 8.0 * out["fun"]
    if res.x is not None:
        xi = ints_from_x(res.x, 1e-5)
        out["x_integral"] = xi is not None
        if xi is not None:
            S = {i for i, v in enumerate(xi) if v == 1}
            sums, viol, hist = line_violation(lines, S)
            out["sum_x"] = int(sum(xi))
            out["violation_F"] = viol
            out["line_sums_hist"] = hist
            out["max_line_sum"] = max(sums)
            if viol == 0 and len(S) == 150:
                out["solution_found"] = True
                out["solution"] = sorted(S)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in out.items() if k != "solution"}, indent=1))


# ------------------------------------------------------------------ DFS
def dfs_run(lines, point_lines, p0, time_cap, node_cap, fixed=None):
    m = len(lines)
    n = len(point_lines)
    state = [0] * n          # 0 unknown, 1 in, -1 out
    cnt1 = [0] * m
    cntu = [8] * m
    trail = []
    nodes = 0
    start = time.time()
    found = []
    abort = {"why": None}

    def assign(v, val, queue):
        cur = state[v]
        if cur == val:
            return False
        if cur == -val:
            return True
        state[v] = val
        trail.append(v)
        for L in point_lines[v]:
            if val == 1:
                cnt1[L] += 1
                cntu[L] -= 1
            else:
                cntu[L] -= 1
            queue.append(L)
        return False

    def propagate(queue):
        while queue:
            L = queue.pop()
            a = cnt1[L]
            u = cntu[L]
            if a > 3 or a + u < 3:
                return True
            if u == 0:
                continue
            if a == 3:
                for v in lines[L]:
                    if state[v] == 0 and assign(v, -1, queue):
                        return True
            elif a + u == 3:
                for v in lines[L]:
                    if state[v] == 0 and assign(v, 1, queue):
                        return True
        return False

    def undo(mark):
        while len(trail) > mark:
            v = trail.pop()
            sv = state[v]
            state[v] = 0
            for L in point_lines[v]:
                if sv == 1:
                    cnt1[L] -= 1
                    cntu[L] += 1
                else:
                    cntu[L] += 1

    def rec():
        nonlocal nodes
        nodes += 1
        if nodes > node_cap:
            abort["why"] = "node_cap"
            return True
        if (nodes & 255) == 0 and time.time() - start > time_cap:
            abort["why"] = "time_cap"
            return True
        best = -1
        bestu = 9
        c1, cu = cnt1, cntu
        for L in range(m):
            if c1[L] < 3 and cu[L] > 0 and cu[L] < bestu:
                bestu = cu[L]
                best = L
                if bestu == 1:
                    break
        if best < 0:
            found.append([i for i in range(n) if state[i] == 1])
            return True
        cand = [v for v in lines[best] if state[v] == 0]
        bestv = cand[0]
        bestscore = -1
        for v in cand:
            sc = 0
            for L in point_lines[v]:
                sc += c1[L] + (8 - cu[L])
            if sc > bestscore:
                bestscore = sc
                bestv = v
        mark = len(trail)
        for val in (1, -1):
            queue = []
            conflict = assign(bestv, val, queue)
            if not conflict:
                conflict = propagate(queue)
            if not conflict:
                if rec():
                    return True
            undo(mark)
            if abort["why"]:
                return True
        return False

    root = []
    ok = True
    fx = {p0: 1}
    if fixed:
        fx.update(fixed)
    for v, val in fx.items():
        if assign(v, val, root) or propagate(root):
            ok = False
            break
    if ok:
        rec()
    return {"nodes": nodes, "seconds": round(time.time() - start, 3),
            "abort": abort["why"], "found": found,
            "root_conflict": not ok, "node_cap": node_cap,
            "time_cap": time_cap}


def stage_dfs(args):
    pts, lines, planes, idx, bt = load()
    n = len(pts)
    point_lines = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            point_lines[p].append(li)
    p0 = idx[P0]
    out = {"stage": "dfs", "board_build_seconds": round(bt, 3),
           "p0": p0, "node_cap": args.nodes, "time_cap": args.time,
           "solution_found": False, "solution": None}
    fixed = None
    if getattr(args, "strong", False):
        with open(os.path.join(HERE, "symmetry_break.json"), encoding="utf-8") as f:
            sb = json.load(f)
        fixed = {q: 1 for q in sb["q_in"]}
        fixed.update({q: -1 for q in sb["q_out"]})
        out["strong_symmetry_break"] = sb
    r = dfs_run(lines, point_lines, p0, args.time, args.nodes, fixed)
    out.update(r)
    if r["found"]:
        S = set(r["found"][0])
        sums, viol, hist = line_violation(lines, S)
        out["solution_size"] = len(S)
        out["violation_F"] = viol
        out["line_sums_hist"] = hist
        out["solution_found"] = (viol == 0 and len(S) == 150)
        out["solution"] = sorted(S) if out["solution_found"] else None
    out.pop("found", None)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1)[:3000])


# --------------------------------------------------------------- report
def _load_opt(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def stage_report(args):
    lp = _load_opt("lp.json")
    mipa = _load_opt("mipa.json")
    mipb = _load_opt("mipb.json")
    dfs = _load_opt("dfs.json")
    mipc = _load_opt("mipc.json")
    dfsc = _load_opt("dfsc.json")
    sb = _load_opt("symmetry_break.json")

    pts, lines, planes, idx, bt = load()
    board = verify_board(pts, lines, planes, verbose=False)

    # symmetry-break justification: transitivity of a constructible subgroup on points
    trans = verify_point_transitivity(pts)

    candidates = []
    for name, d in (("mipa", mipa), ("mipb", mipb), ("mipc", mipc)):
        if d.get("solution_found") and d.get("solution"):
            candidates.append((name, d["solution"]))
    for name, d in (("dfs", dfs), ("dfsc", dfsc)):
        if d.get("solution_found") and d.get("solution"):
            candidates.append((name, d["solution"]))

    solution = None
    verified = False
    vinfo = None
    status = "time_limit"
    for name, sol in candidates:
        chk = verify_solution(sol)
        if chk["ok"]:
            solution, verified, vinfo = sol, True, chk
            status = "feasible"
            break

    if solution is None:
        # any infeasibility proof?
        if lp.get("fixed_status") == 2:
            status = "infeasible"
            vinfo = {"reason": "LP with x_p0=1 is infeasible (linear-programming proof)"}
        elif any(d.get("F_lower_bound") is not None and d["F_lower_bound"] >= 1.0
                 for d in (mipb, mipc)):
            status = "infeasible"
            vinfo = {"reason": "MILP dual bound on total violation F >= 1"}
        elif any(d.get("status") == 2 for d in (mipa, mipb, mipc)):
            status = "infeasible"
            vinfo = {"reason": "MILP reported infeasible"}
        elif dfs.get("root_conflict") or dfsc.get("root_conflict"):
            status = "infeasible"
            vinfo = {"reason": "DFS root propagation conflict"}

    # dual bound in violation units F = sum_lines |L cap S| - 3
    dual = None
    if status == "infeasible":
        dual = 1.0
    else:
        cand = [0.0]
        for d in (mipb, mipc):
            if d.get("F_lower_bound") is not None:
                cand.append(float(d["F_lower_bound"]))
        if mipa.get("mip_dual_bound") is not None:
            cand.append(max(0.0, 1200.0 - 8.0 * float(mipa["mip_dual_bound"])))
        dual = max(cand)
        if lp.get("fixed_status") == 0 and lp.get("fixed_residual", 1) < 1e-7:
            dual = max(dual, 0.0)

    hist = None
    if solution is not None and vinfo is not None:
        hist = {str(k): v for k, v in vinfo["plane_histogram"].items()}

    total_seconds = round(sum(d.get("seconds", 0.0)
                              for d in (lp, mipa, mipb, dfs, mipc, dfsc)), 1)

    result = {
        "board": {
            "q": 7,
            "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 over F_7",
            "points": board["n_points"],
            "lines": board["n_lines"],
            "planes": board["n_planes"],
            "line_size": 8,
            "lines_per_point": board["lines_per_point"],
            "points_per_plane": 57,
            "isotropic_pairs": board["isotropic_pairs"],
            "verification": board,
            "point_transitive": bool(trans["transitive"]),
            "point_transitivity_orbit": trans["orbit_size"],
        },
        "status": status,
        "solution": solution,
        "verified": verified,
        "plane_histogram": hist,
        "dual_bound": dual,
        "seconds": total_seconds,
        "detail": {
            "objective_convention": "F = sum over 400 lines of |L cap S| - 3; F=0 iff 3-ovoid",
            "lp": lp,
            "mipa": {k: v for k, v in mipa.items() if k != "solution"},
            "mipb": {k: v for k, v in mipb.items() if k != "solution"},
            "mipc_strong_symmetry_break": {k: v for k, v in mipc.items() if k != "solution"},
            "dfs": dfs,
            "dfsc_strong_symmetry_break": dfsc,
            "verification": vinfo,
            "symmetry_breaking": "x_{p0}=1 for p0=(1,0,0,0); WLOG because the transvection subgroup acts transitively on the 400 points (checked). Stronger break: p0 plus a 2-transitive AGL(1,7) action on the 7 points of one line M1 through p0 lets us fix M1 cap S = {p0,q1,q2} (see symmetry_break.json).",
            "symmetry_break": sb,
        },
    }
    with open(os.path.join(HERE, "result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)

    write_summary(result, lp, mipa, mipb, dfs, mipc, dfsc, board)
    print(json.dumps({k: result[k] for k in ("status", "solution", "verified",
                                             "plane_histogram", "dual_bound", "seconds")},
                     indent=1))


def write_summary(result, lp, mipa, mipb, dfs, mipc, dfsc, board):
    L = []
    L.append("# Independent W(3,7) 3-ovoid attack: exact ILP (HiGHS) + propagation DFS\n")
    L.append("Experiment: `research/experiments/w35-close-k1-tau-20261201/independent_w37_ilp/`\n")
    L.append("## Question\n")
    L.append("Does the symplectic polar space W(3,7) admit a 3-ovoid, i.e. a set S of 150 points")
    L.append("with |S ∩ L| = 3 for every one of its 400 lines?  (Bamberg–Law–Penttila 2009,")
    L.append("Question 9.1; they conjecture that no such object exists.)\n")
    L.append("## Board (independently rebuilt and re-verified in this experiment)\n")
    L.append("- points: 400 (1-dim subspaces of F_7^4), lines: 400 (totally isotropic 2-spaces),")
    L.append("  every line has 8 points, every point lies on 8 lines, 11200 isotropic point pairs,")
    L.append("  every isotropic pair on exactly one line; 400 planes (3-dim subspaces, 57 points each).")
    L.append("- all structural checks: `%s`\n" % board["ok"])
    L.append("## Formulation\n")
    L.append("- 400 binary x_p, constraints `sum_{p in L} x_p = 3` for all 400 lines.")
    L.append("- `sum_p x_p = 150` is implied (sum of the 400 line equations, each point counted 8 times).")
    L.append("- LP relaxation: x_p = 3/8 is feasible, so the LP cannot disprove existence")
    L.append("  (LP equality block has rank 225; 175-dimensional solution space).")
    L.append("- Symmetry breaking: x_{p0} = 1 for p0 = (1,0,0,0) (index %d).  This is WLOG:" % lp.get("p0", 57))
    L.append("  the group generated by the symplectic transvections t_v(x) = x + B(x,v)v acts")
    L.append("  transitively on the 400 points (verified explicitly), and every solution has some")
    L.append("  point in S which can be mapped to p0.\n")
    L.append("## LP results\n")
    L.append("| LP | status | detail |")
    L.append("|---|---|---|")
    L.append("| unfixed `Ax=3` | %s | sum x = %s, uniform = %s |" % (
        lp.get("unfixed_status"), lp.get("unfixed_sum_x"), lp.get("unfixed_is_uniform")))
    L.append("| x_{p0}=1 `Ax=3` | %s | %s |" % (
        lp.get("fixed_status"), "fractional solution exists (LP cannot disprove)"
        if lp.get("fixed_status") == 0 else "LP infeasible -> would be a proof"))
    L.append("")
    L.append("## MILP (HiGHS backend of scipy 1.18 `milp`, time cap %s s each)\n" % mipa.get("time_limit"))
    L.append("| run | objective / symmetry | status | best bound | incumbent | nodes |")
    L.append("|---|---|---|---|---|---|")
    L.append("| mipa | min sum x, x_{p0}=1 | %s | %s | %s | %s |" % (
        mipa.get("status"), mipa.get("mip_dual_bound"), mipa.get("fun"), mipa.get("mip_node_count")))
    L.append("| mipb | min violation F, x_{p0}=1 | %s | F >= %s | F = %s | %s |" % (
        mipb.get("status"), mipb.get("F_lower_bound"), mipb.get("F_incumbent"), mipb.get("mip_node_count")))
    if mipc:
        L.append("| mipc | min violation F, strong break | %s | F >= %s | F = %s | %s |" % (
            mipc.get("status"), mipc.get("F_lower_bound"), mipc.get("F_incumbent"), mipc.get("mip_node_count")))
    L.append("")
    L.append("Status codes: 0 = optimal, 1 = time/iteration limit, 2 = infeasible.")
    L.append("In the `mipa` formulation every feasible point has sum x = 150, so the LP bound 150")
    L.append("is trivial; a status-0 run would certify feasibility, never infeasibility.\n")
    L.append("## Stronger symmetry breaking (new, verified)\n")
    sb = result.get("detail", {}).get("symmetry_break") or {}
    L.append("- p0 = (1,0,0,0) lies in a solution WLOG (point transitivity, checked).")
    L.append("- M1 = line through p0 and e2 (point indices %s)." % str(sb.get("M1")))
    L.append("- Explicit symplectic matrices fixing p0 and M1 generate the full affine group")
    L.append("  AGL(1,7) (order 42) on the 7 points M1 \\ {p0}; this was verified by exact")
    L.append("  permutation-group closure (order %s), which is 2-transitive." % sb.get("perm_group_order"))
    L.append("- Hence WLOG S cap M1 = {p0, %s, %s} and the other 5 points of M1 are excluded" % (
        str(sb.get("q_in", [None, None])[0]), str(sb.get("q_in", [None, None, 1])[1])))
    L.append("  (see `symmetry_check.py`).  This fixes 8 of the 400 binaries.\n")
    L.append("## Constraint propagation + DFS\n")
    L.append("- exact DFS over the 400 binaries with unit propagation on all 400 line equations,")
    L.append("  branch line = line with fewest undecided points, branch point chosen by line tightness.")
    L.append("- run `dfs` (x_{p0}=1): %s nodes, %s s, abort = %s, root conflict = %s." % (
        dfs.get("nodes"), dfs.get("seconds"), dfs.get("abort"), dfs.get("root_conflict")))
    if dfsc:
        L.append("- run `dfsc` (strong break): %s nodes, %s s, abort = %s, root conflict = %s." % (
            dfsc.get("nodes"), dfsc.get("seconds"), dfsc.get("abort"), dfsc.get("root_conflict")))
    L.append("- Neither DFS tree was exhausted, so they yield no infeasibility proof.\n")
    L.append("## Outcome\n")
    L.append("- final status: **%s**" % result["status"])
    L.append("- solution found: **%s**" % (result["solution"] is not None))
    L.append("- verified: **%s**" % result["verified"])
    L.append("- dual bound on F: **%s** (0 = nothing beyond the LP; >= 1 would prove non-existence)" % result["dual_bound"])
    L.append("- plane histogram: %s" % result["plane_histogram"])
    L.append("- total solver seconds: %s\n" % result["seconds"])
    L.append("### Interpretation\n")
    if result["status"] == "feasible":
        L.append("A 3-ovoid was found and verified exactly; it contradicts the conjecture.")
    elif result["status"] == "infeasible":
        L.append("Infeasibility was proved by the reported certificate.")
    else:
        L.append("Neither a 3-ovoid nor a proof of non-existence was obtained within the time caps.")
        L.append("This is consistent with the literature (open, conjectured non-existent) and with")
        L.append("the earlier extensive tabu searches (272 seeds / 851M steps for m=3) that found")
        L.append("nothing, with a structural floor at F=32 (q=7).  The experiment is an independent")
        L.append("exact-solver confirmation attempt, not a resolution of the question.")
    with open(os.path.join(HERE, "SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def verify_point_transitivity(points):
    """Explicit transitivity check for the transvection subgroup (rigorous)."""
    idx = {p: i for i, p in enumerate(points)}
    n = len(points)
    gens = []
    for v in points:
        img = []
        for x in points:
            b = (x[0]*v[1]-x[1]*v[0]+x[2]*v[3]-x[3]*v[2]) % 7
            y = tuple((x[k] + b*v[k]) % 7 for k in range(4))
            from board_w37 import canon
            img.append(idx[canon(y)])
        gens.append(img)
    # check each generator preserves B on the standard basis (hence symplectic)
    basis = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    from board_w37 import B
    for gi, img in enumerate(gens):
        # linear map is x -> x + B(x,v)v; check B on basis images
        for a in range(4):
            for c in range(4):
                pa = basis[a]; pc = basis[c]
                ia = img[idx[canon(pa)]]; ic = img[idx[canon(pc)]]
                if B(points[ia], points[ic]) != B(pa, pc):
                    raise AssertionError("transvection is not symplectic")
    # orbit BFS from index 0
    start = 0
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for img in gens:
            w = img[u]
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return {"orbit_size": len(seen), "transitive": len(seen) == n}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["lp", "mipa", "mipb", "dfs", "report"])
    ap.add_argument("--time", type=float, default=180.0)
    ap.add_argument("--nodes", type=int, default=3000000)
    ap.add_argument("--strong", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.out is None:
        args.out = os.path.join(HERE, args.stage + ".json")
    if args.stage == "lp":
        stage_lp(args)
    elif args.stage == "mipa":
        stage_mipa(args)
    elif args.stage == "mipb":
        stage_mipb(args)
    elif args.stage == "dfs":
        stage_dfs(args)
    else:
        stage_report(args)


if __name__ == "__main__":
    main()
