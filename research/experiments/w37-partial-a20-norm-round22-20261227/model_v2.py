#!/usr/bin/env python3
"""Round22 partial-spread trade CP-SAT with rigorous flag normalization.

Normalization (verified in symmetry.py):
  P0 = line 0;  N[line1] = 1; P[line1] = 0; N[line0] = 0.
Because line0 and line1 meet at point p0, the other lines through p0 are forced
out on both sides.

Model: P_l,N_l,c_p Bool (1200 vars).
  sum P = sum N = a; P_l+N_l<=1; sum=20 each.
  sum_{l ni p} P_l == c_p == sum_{l ni p} N_l  for all p.
Extra (all consequences; on by default):
  sum_p c_p = 8a
  line l: sum_{p in l} c_p >= 8 P_l and >= 8 N_l
  line l: sum_{m adj l} P_m + 8 P_l == sum_{p in l} c_p  (same N)
  line l: sum_{m adj l} P_m <= 8, <=56(1-P_l) (same N)
Optional additional N fixes --extra-n-lines r1,r2,... (each must meet line0 at a
distinct point; N contains each, P avoids each and all other lines through its
point of line0).  Only valid for decision when the stabilizer chain transitivity
has been verified (symmetry_stage2).  For controls, pass lines extracted from a
conjugated hint.
"""
from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
from ortools.sat.python import cp_model

MODEL = "direct_partial_trade_round22_v2"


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
    ap.add_argument("--seed", type=int, default=2026122722)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--variant", default="full", choices=["full", "channel", "minimal"])
    ap.add_argument("--extra-n-lines", default="")
    ap.add_argument("--no-flag-fix", action="store_true")
    ap.add_argument("--hint", default="")
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--debug", action="store_true")
    ap.add_argument("--max-memory", type=float, default=0.0)
    args = ap.parse_args()
    a = args.a
    pts, lines, through, _ = common.get_geom()
    p0 = sorted(set(lines[0]) & set(lines[1]))
    assert len(p0) == 1, ("line0,line1 not adjacent", p0)
    p0 = p0[0]
    extra_n = [int(x) for x in args.extra_n_lines.split(",") if x.strip()]
    for r in extra_n:
        inter = set(lines[r]) & set(lines[0])
        assert len(inter) == 1 and r != 0 and r != 1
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
    fixes = {}
    if not args.no_flag_fix:
        m.Add(P[0] == 1)
        m.Add(N[0] == 0)
        m.Add(N[1] == 1)
        m.Add(P[1] == 0)
        for l in through[p0]:
            if l != 0:
                m.Add(P[l] == 0)
            if l != 1:
                m.Add(N[l] == 0)
        fixes.update(P0=1, N0=0, N1=1, P1=0, p0=p0,
                     P_zero_through_p0=[l for l in through[p0] if l != 0],
                     N_zero_through_p0=[l for l in through[p0] if l != 1])
        # explicit crossing structure: each point of line0 has exactly one N line
        for p in lines[0]:
            m.Add(sum(N[l] for l in through[p]) == 1)
            m.Add(sum(P[l] for l in through[p]) == 1)
        for r in extra_n:
            pr = sorted(set(lines[r]) & set(lines[0]))[0]
            m.Add(N[r] == 1)
            m.Add(P[r] == 0)
            for l in through[pr]:
                if l != r:
                    m.Add(N[l] == 0)
                if l != 0:
                    m.Add(P[l] == 0)
        if extra_n:
            fixes["extra_N"] = extra_n
    else:
        m.Add(P[0] == 1)
        m.Add(N[0] == 0)
    # channel / pairwise-skew + equal coverage
    for p in range(400):
        m.Add(sum(P[l] for l in through[p]) == c[p])
        m.Add(sum(N[l] for l in through[p]) == c[p])
    if args.variant in ("full", "channel"):
        m.Add(sum(c) == 8 * a)
        for l in range(400):
            line = lines[l]
            m.Add(sum(c[p] for p in line) >= 8 * P[l])
            m.Add(sum(c[p] for p in line) >= 8 * N[l])
        if args.variant == "full":
            for l in range(400):
                sc = sum(c[p] for p in lines[l])
                m.Add(sum(P[m2] for m2 in nbrs[l]) + 8 * P[l] == sc)
                m.Add(sum(N[m2] for m2 in nbrs[l]) + 8 * N[l] == sc)
                m.Add(sum(P[m2] for m2 in nbrs[l]) <= 8)
                m.Add(sum(N[m2] for m2 in nbrs[l]) <= 8)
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
    if args.max_memory:
        solver.parameters.max_memory_in_mb = int(args.max_memory)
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
        "model": MODEL, "a": a, "partial": True,
        "status": solver.StatusName(st),
        "wall": round(solver.WallTime(), 3),
        "process_wall": round(wall_process, 3),
        "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(),
        "workers": args.workers, "timeout": args.seconds, "seed": args.seed,
        "variant": args.variant, "nvars": nvars, "ncons": ncons,
        "fixes": fixes, "no_flag_fix": args.no_flag_fix,
        "hint": hint_info, "tag": args.tag,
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
        # check normalization respected
        if not args.no_flag_fix:
            good = good and (0 in A) and (0 not in R) and (1 in R) and (1 not in A)
            for r in extra_n:
                good = good and (r in R) and (r not in A)
        rec["certificate_valid"] = good
        rec["FOUND"] = bool(good and a < 24)
        print(("FOUND PARTIAL TRADE!!! " if rec["FOUND"] else "FEASIBLE ")
              + json.dumps({k: rec.get(k) for k in
                            ("a", "status", "wall", "conflicts", "FOUND", "hex_A", "hex_R")},
                           ensure_ascii=False), flush=True)
        if rec["FOUND"]:
            (out.with_name(out.stem + "_FOUND.json")).write_text(json.dumps(rec, indent=1) + "\n")
            (HERE / "output" / f"FOUND_partial_a{a}_{args.tag}.json").write_text(json.dumps(rec, indent=1) + "\n")
    out.write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print("RESULT", json.dumps({k: rec.get(k) for k in
          ("model", "a", "variant", "status", "wall", "process_wall", "conflicts",
           "branches", "workers", "timeout", "seed", "nvars", "ncons", "tag")},
          ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
