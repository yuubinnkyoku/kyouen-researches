#!/usr/bin/env python3
r"""OR-Tools CP-SAT attack on BLP Question 9.1 at q=7:

    does W(3,7) have a 3-ovoid (150 points, exactly 3 on each of the 400 lines)?

Model (direct point formulation -- one Boolean per point, no spread reduction):

    x_p in {0,1}                                      (n = q^3+q^2+q+1 variables)
    for every line L:  sum_{p in L} x_p == m          (n native cardinality rows)
    optional symmetry break: x_{p0} == 1              (Sp(4,q) is transitive on points)
    optional symmetry break: x_{p1} == 1              (stabiliser of the point p0 and the
                                                       line L0 through it induces SL(2,q) on
                                                       L0, which is 2-transitive on the q+1
                                                       points of L0; p1 in L0 \ {p0})
    optional redundant rows (implied, exact for --mode exact):
        sum_{r in p^perp} x_r + q * x_p == m (q+1)    for every point p

Why the symmetry breaks are sound.  An m-ovoid is non-empty for m >= 1, and Sp(4,q) acts
transitively on the points of W(3,q), so some g in Sp(4,q) moves a given m-ovoid O to
g(O) which contains the fixed point p0.  For the second break: g(O) meets the fixed line
L0 in exactly m points, m >= 2 of which ... precisely, g(O) ∩ L0 = {p0} ∪ A with
|A| = m-1 >= 1; the stabiliser of (p0, L0) acts on L0 as SL(2,q) = PSL(2,q), which is
2-transitive on the q+1 points of L0, so it maps some element of A to the fixed p1.
Both reductions preserve SAT/UNSAT.  (They are NOT used for m=1, where only one break
is meaningful.)

Modes
    --mode exact : feasibility of exactly m points on every line (the m-ovoid question)
    --mode max   : maximise |S| subject to <= m points on every line (the K(m) question)

The script writes a JSON record (status, timings, solver statistics, witness) and, on
request, the serialised CpModel proto (the model file) plus a text description.
"""
import argparse
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

sys.path.insert(0, str(Path(__file__).resolve().parent))
from w3q_board import load_board  # noqa: E402


def build(q, npoints, lines, m, mode, sym, p1, perp, total_row, hint=None, hint_frac=None,
          workers=8, seed=0, time_limit=None, log=False, fj=None, ls_only=0, polarity=None):
    """Build and solve.  Returns (solver, status_name, model, x, record)."""
    t0 = time.time()
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x_{p}") for p in range(npoints)]

    # --- the 400 native cardinality rows -------------------------------------------
    for L in lines:
        if mode == "exact":
            model.Add(sum(x[p] for p in L) == m)
        else:
            model.Add(sum(x[p] for p in L) <= m)

    # --- symmetry breaking ---------------------------------------------------------
    if sym >= 1:
        model.Add(x[0] == 1)
    if sym >= 2 and p1 is not None:
        model.Add(x[p1] == 1)

    # --- implied rows ---------------------------------------------------------------
    if perp is not None:
        for p, per in enumerate(perp):
            if mode == "exact":
                model.Add(sum(x[r] for r in per) + q * x[p] == m * (q + 1))
            else:
                model.Add(sum(x[r] for r in per) + q * x[p] <= m * (q + 1))
    if total_row and mode == "exact":
        model.Add(sum(x) == m * (q * q + 1))

    # --- optional warm start --------------------------------------------------------
    if hint is not None:
        for p in range(npoints):
            model.AddHint(x[p], 1 if p in hint else 0)

    obj = None
    if mode == "max":
        obj = sum(x)
        model.Maximize(obj)

    build_s = time.time() - t0
    err = model.Validate()
    if err:
        raise SystemExit(f"model.Validate() failed: {err}")

    solver = cp_model.CpSolver()
    p = solver.parameters
    p.num_search_workers = workers
    p.random_seed = seed
    p.log_search_progress = log
    p.log_to_stdout = log
    if time_limit is not None:
        p.max_time_in_seconds = time_limit
    if hint_frac is not None:
        p.solution_pool_size = 1
    if fj is not None:
        p.use_feasibility_jump = bool(fj)
    if ls_only:
        p.use_ls_only = True
    if polarity:
        p.initial_polarity = polarity

    t1 = time.time()
    status = solver.Solve(model)
    solve_s = time.time() - t1

    name = solver.StatusName(status)
    rec = {
        "status": name,
        "is_sat": status == cp_model.OPTIMAL or status == cp_model.FEASIBLE,
        "is_infeasible": status == cp_model.INFEASIBLE,
        "is_unknown": status == cp_model.UNKNOWN,
        "wall_solve_s": round(solve_s, 2),
        "wall_build_s": round(build_s, 2),
        "m": m,
        "mode": mode,
        "q": q,
        "sym": sym,
        "p1": p1,
        "perp_rows": perp is not None,
        "total_row": bool(total_row),
        "workers": workers,
        "seed": seed,
        "time_limit_s": time_limit,
        "model": {"num_booleans": len(x), "num_lines": len(lines)},
        "stats": {
            "num_booleans": solver.NumBooleans(),
            "num_conflicts": solver.NumConflicts(),
            "num_branches": solver.NumBranches(),
            "num_binary_propagations": solver.num_binary_propagations,
            "num_integer_propagations": solver.num_integer_propagations,
            "deterministic_time": round(solver.deterministic_time, 3),
            "wall_time": round(solver.WallTime(), 2),
            "user_time": round(solver.UserTime(), 2),
        },
    }
    if obj is not None and rec["is_sat"]:
        rec["objective"] = solver.ObjectiveValue()
        rec["best_bound"] = solver.BestObjectiveBound()
    if rec["is_sat"]:
        rec["solution_points"] = [p for p in range(npoints) if solver.Value(x[p]) == 1]
        rec["solution_size"] = len(rec["solution_points"])
    return solver, status, model, x, rec


def perp_sets(npoints, lines):
    """p^perp = union of the lines through p (computed from the board only)."""
    through = [[] for _ in range(npoints)]
    for L in lines:
        for p in L:
            through[p].append(L)
    return [sorted({r for L in through[p] for r in L}) for p in range(npoints)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--mode", choices=["exact", "max"], default="exact")
    ap.add_argument("--sym", type=int, default=1, help="0 / 1 (p0) / 2 (p0 and p1)")
    ap.add_argument("--p1", type=int, default=None,
                    help="second fixed point; default = second point of the first line")
    ap.add_argument("--perp", type=int, default=1, help="add implied perp rows")
    ap.add_argument("--total-row", type=int, default=1)
    ap.add_argument("--hint", default=None, help="json file with a point list to hint")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--time", type=float, default=None)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model-out", default=None)
    ap.add_argument("--log", type=int, default=0)
    ap.add_argument("--fj", type=int, default=None, help="use_feasibility_jump (0/1)")
    ap.add_argument("--ls-only", type=int, default=0, help="use_ls_only (local search only)")
    ap.add_argument("--polarity", default=None,
                    help="initial_polarity: true/false/random")
    ap.add_argument("--dump-only", type=int, default=0,
                    help="build the model, write the model file, do not solve")
    args = ap.parse_args()

    npoints, lines = load_board(args.board)
    q = len(lines[0]) - 1
    if args.dump_only:
        args.time = 0.01  # build + serialise the model only; no search
        args.workers = 1
    lines_through = [[] for _ in range(npoints)]
    for L in lines:
        for p in L:
            lines_through[p].append(L)
    p1 = args.p1
    if p1 is None:
        # second point of the line through point 0 with the smallest line index
        L0 = min(lines_through[0], key=lambda L: L)
        p1 = L0[1]
    perp = perp_sets(npoints, lines) if args.perp else None

    hint = None
    if args.hint:
        hint = set(json.load(open(args.hint))["solution_points"])

    print(f"[{args.tag}] q={q} points={npoints} lines={len(lines)} m={args.m} mode={args.mode} "
          f"sym={args.sym} p1={p1} perp={bool(args.perp)} workers={args.workers} "
          f"time={args.time}", flush=True)

    solver, status, model, x, rec = build(
        q, npoints, lines, args.m, args.mode, args.sym, p1, perp, args.total_row,
        hint=hint, workers=args.workers, seed=args.seed, time_limit=args.time, log=bool(args.log),
        fj=args.fj, ls_only=args.ls_only, polarity=args.polarity)
    rec.update({"tag": args.tag, "board": args.board, "p0": 0, "p1": p1})
    rec["implied_rows"] = (npoints if args.perp else 0) + (1 if args.total_row and args.mode == "exact" else 0)

    # independent verification of a witness against the board file only
    if rec["is_sat"] and args.mode == "exact":
        S = set(rec["solution_points"])
        hist = {}
        for L in lines:
            c = len(S & set(L))
            hist[c] = hist.get(c, 0) + 1
        rec["cross_histogram"] = {str(k): v for k, v in sorted(hist.items())}
        rec["verified_exact"] = (all(c == args.m for c in hist) and
                                 len(S) == args.m * (q * q + 1))
        print(f"[{args.tag}] witness |S|={len(S)} hist={rec['cross_histogram']} "
              f"verified={rec['verified_exact']}", flush=True)
    if rec["is_sat"] and args.mode == "max":
        S = set(rec["solution_points"])
        hist = {}
        for L in lines:
            c = len(S & set(L))
            hist[c] = hist.get(c, 0) + 1
        rec["cross_histogram"] = {str(k): v for k, v in sorted(hist.items())}
        rec["verified_safe"] = all(c <= args.m for c in hist)
        print(f"[{args.tag}] witness |S|={len(S)} hist={rec['cross_histogram']} "
              f"safe={rec['verified_safe']}", flush=True)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w") as f:
        json.dump(rec, f, indent=1)
    print(f"[{args.tag}] status={rec['status']} solve={rec['wall_solve_s']}s "
          f"conflicts={rec['stats']['num_conflicts']} branches={rec['stats']['num_branches']} "
          f"dtime={rec['stats']['deterministic_time']}", flush=True)

    if args.model_out:
        mo = Path(args.model_out)
        mo.parent.mkdir(parents=True, exist_ok=True)
        proto = model.Proto()
        try:
            mo.write_bytes(proto.SerializeToString())
            blob = f"binary_proto {mo} {mo.stat().st_size} bytes"
        except AttributeError:
            # OR-Tools 9.15 pybind proto has no SerializeToString; dump text format
            mo = mo.with_suffix(".txtproto")
            text = str(proto)
            mo.write_text(text)
            blob = f"text_proto {mo} {mo.stat().st_size} bytes"
        txt = mo.with_suffix(mo.suffix + ".txt")
        with open(txt, "w") as f:
            f.write(f"tag {args.tag}\nboard {args.board}\nq {q}\npoints {npoints}\n"
                    f"lines {len(lines)}\nm {args.m}\nmode {args.mode}\nsym {args.sym}\n"
                    f"p0 0\np1 {p1}\nperp_rows {bool(args.perp)}\ntotal_row "
                    f"{bool(args.total_row and args.mode == 'exact')}\n"
                    f"num_booleans {len(x)}\n{blob}\n")
        print(f"[{args.tag}] model written to {mo}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
