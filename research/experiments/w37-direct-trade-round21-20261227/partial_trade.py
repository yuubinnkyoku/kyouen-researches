#!/usr/bin/env python3
"""Direct CP-SAT for partial-spread trades (k_p in {0,1}) in W(3,7).

Round21 scratch adaptation.  A partial-spread trade is a pair of disjoint
line sets P,N with |P|=|N|=a and equal point loads k_p=inc_P(p)=inc_N(p)<=1.
Equivalently, each side is a partial spread and both cover the SAME set S of
8a points.  The only symmetry normalization used is P_0=1, N_0=0 (WLOG by line
transitivity and swapping P,N).

Core model: P_l,N_l,c_p Bool; sum_l P_l=sum_l N_l=a; P_l+N_l<=1;
for every point p, sum_{l ni p} P_l == c_p == sum_{l ni p} N_l.
The optional implied constraints (default ON) are all logical consequences:
  * sum_{p in l} c_p >= 8 P_l, >= 8 N_l  (selected line is fully covered);
  * sum_{m adj l} P_m <= 8, sum_{m adj l} N_m <= 8 (meet l at <=1 point each);
  * sum_{m adj l} N_m >= 8 P_l and sum_{m adj l} P_m >= 8 N_l (8 N-lines
    cover the 8 points of a selected P-line);
  * sum_{m adj l} P_m <= 56(1-P_l), and same for N (partial spread).
Any FEASIBLE/OPTIMAL solution is independently verified with common.verify;
a valid partial trade with a<24 is reported as FOUND in separate files.
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
from ortools.sat.python import cp_model

MODEL = "direct_partial_trade_round21_v1"


def hexmask(ls):
    v = 0
    for l in ls:
        v |= 1 << l
    return f"{v:0100x}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=20)
    ap.add_argument("--seconds", type=float, default=600.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=2026122720)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--no-extra", action="store_true")
    ap.add_argument("--hint", default="")
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()
    a = args.a
    pts, lines, through, _ = common.get_geom()
    nbrs = []
    for l in range(400):
        ns = set()
        for p in lines[l]:
            ns.update(through[p])
        ns.discard(l)
        assert len(ns) == 56
        nbrs.append(sorted(ns))
    m = cp_model.CpModel()
    P = [m.NewBoolVar(f"P{l}") for l in range(400)]
    N = [m.NewBoolVar(f"N{l}") for l in range(400)]
    c = [m.NewBoolVar(f"c{p}") for p in range(400)]
    m.Add(sum(P) == a)
    m.Add(sum(N) == a)
    for l in range(400):
        m.Add(P[l] + N[l] <= 1)
    m.Add(P[0] == 1)
    m.Add(N[0] == 0)
    for p in range(400):
        m.Add(sum(P[l] for l in through[p]) == c[p])
        m.Add(sum(N[l] for l in through[p]) == c[p])
    if not args.no_extra:
        m.Add(sum(c) == 8 * a)
        for l in range(400):
            line = lines[l]
            # selected line fully covered
            m.Add(sum(c[p] for p in line) >= 8 * P[l])
            m.Add(sum(c[p] for p in line) >= 8 * N[l])
            # adjacent same-side lines are skew; selected opposite line has 8
            # distinct opposite neighbours covering all its points.
            m.Add(sum(P[m2] for m2 in nbrs[l]) <= 8)
            m.Add(sum(N[m2] for m2 in nbrs[l]) <= 8)
            m.Add(sum(N[m2] for m2 in nbrs[l]) >= 8 * P[l])
            m.Add(sum(P[m2] for m2 in nbrs[l]) >= 8 * N[l])
            m.Add(sum(P[m2] for m2 in nbrs[l]) <= 56 * (1 - P[l]))
            m.Add(sum(N[m2] for m2 in nbrs[l]) <= 56 * (1 - N[l]))
    hint_info = None
    if args.hint:
        h = json.loads(Path(args.hint).read_text())
        A = set(map(int, h.get("A", h.get("P"))))
        R = set(map(int, h.get("R", h.get("N"))))
        cov = [0] * 400
        for l in A:
            for p in lines[l]:
                cov[p] += 1
        for l in range(400):
            m.AddHint(P[l], 1 if l in A else 0)
            m.AddHint(N[l], 1 if l in R else 0)
        for p in range(400):
            m.AddHint(c[p], 1 if cov[p] else 0)
        hint_info = dict(path=args.hint, sizes=[len(A), len(R)])
    nvars = len(m.Proto().variables)
    ncons = len(m.Proto().constraints)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    logf = None
    out = Path(args.out)
    if args.log:
        out.parent.mkdir(parents=True, exist_ok=True)
        logf = open(str(out) + ".search.log", "w")
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: (logf.write(s + "\n"), logf.flush())
    t = time.time()
    st = solver.Solve(m)
    wall_process = time.time() - t
    rec = {
        "model": MODEL,
        "a": a,
        "partial": True,
        "status": solver.StatusName(st),
        "wall": round(solver.WallTime(), 3),
        "process_wall": round(wall_process, 3),
        "conflicts": solver.NumConflicts(),
        "branches": solver.NumBranches(),
        "workers": args.workers,
        "timeout": args.seconds,
        "seed": args.seed,
        "extra_implied_constraints": not args.no_extra,
        "nvars": nvars,
        "ncons": ncons,
        "hint": hint_info,
        "tag": args.tag,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    has_solution = st in (cp_model.FEASIBLE, cp_model.OPTIMAL)
    if args.debug and has_solution:
        rec["debug_solution"] = {
            "P": [l for l in range(400) if solver.Value(P[l])],
            "N": [l for l in range(400) if solver.Value(N[l])],
            "c": [p for p in range(400) if solver.Value(c[p])],
        }
    out.parent.mkdir(parents=True, exist_ok=True)
    if has_solution:
        A = [l for l in range(400) if solver.Value(P[l])]
        R = [l for l in range(400) if solver.Value(N[l])]
        ok = common.verify(A, R, lines, through)
        rec.update(A=A, R=R, hex_A=hexmask(A), hex_R=hexmask(R),
                   verify={k: v for k, v in ok.items() if k not in ("A", "R")})
        good = bool(ok["ok"] and ok["a"] == a and ok["partial_spread"]
                    and sorted(ok["incidence_hist"]) == ["0", "1"])
        rec["certificate_valid"] = good
        rec["FOUND"] = bool(good and a < 24)
        print(("FOUND PARTIAL TRADE!!! " if good and a < 24 else "FEASIBLE ")
              + json.dumps({k: rec.get(k) for k in
                            ("a", "status", "wall", "conflicts", "FOUND",
                             "hex_A", "hex_R")}, ensure_ascii=False), flush=True)
        if good and a < 24:
            (out.with_name(out.stem + "_FOUND.json")).write_text(json.dumps(rec, indent=1) + "\n")
            (HERE / "output" / f"FOUND_partial_a{a}_{args.tag}.json").write_text(json.dumps(rec, indent=1) + "\n")
    out.write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print("RESULT", json.dumps({k: rec.get(k) for k in
          ("model", "a", "status", "wall", "process_wall", "conflicts", "branches",
           "workers", "timeout", "seed", "nvars", "ncons", "tag")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
