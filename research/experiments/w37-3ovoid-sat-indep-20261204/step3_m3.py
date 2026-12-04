"""Item 3: m = 3 for W(3,7), 10-minute wall-clock box.

Same Minicard encoding as item 1: at_most(L,3) + at_most(comp(L),5) per line,
optionally plus the implied |S| = 150 (8|S| = 400*3).

Command:
  uv run --no-project --with python-sat python step3_m3.py
"""
import argparse
import json
import sys
import time

import satlib as S
import w37_geom as G

M = 3
BUDGET = 600.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=BUDGET)
    ap.add_argument("--global-card", dest="gcard", action="store_true", default=True)
    ap.add_argument("--no-global", dest="gcard", action="store_false")
    ap.add_argument("--tag", default="")
    args = ap.parse_args()

    t0 = time.perf_counter()
    rep, (pts, _pidx, lines) = G.validate(verbose=False)
    print("geometry:", json.dumps(rep), flush=True)

    solver = S.new_encoder()
    S.add_exactly_on_each_line(solver, lines, M)
    if args.gcard:
        n = len(pts)
        solver.add_atmost([i + 1 for i in range(n)], 50 * M)
        solver.add_atmost([-(i + 1) for i in range(n)], n - 50 * M)
    print(f"vars={solver.nof_vars()} clauses={solver.nof_clauses()} global_card={args.gcard}", flush=True)

    ts = time.perf_counter()
    with S.Watchdog(solver, args.budget) as wd:
        res = solver.solve()
    wall = time.perf_counter() - ts
    st = S.stats(solver)

    out = {
        "m": M,
        "encoding": "Minicard native: at_most(L,3) + at_most(comp(L),5)" + ("; implied |S|=150" if args.gcard else ""),
        "global_card_used": args.gcard,
        "budget_s": args.budget,
        "wall_time_s": round(wall, 3),
        "interrupted": wd.fired,
        "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN_TIMEOUT"),
        **st,
        "total_wall_with_setup_s": round(time.perf_counter() - t0, 3),
    }
    if res:
        sol = S.model_set(solver, len(pts))
        out["witness_size"] = len(sol)
        out["witness_point_indices"] = sorted(sol)
        out["witness_verification"] = S.verify_ovoid(sol, lines, M)
    solver.delete()
    S.dump(f"out_step3{args.tag}.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "witness_point_indices"}, indent=2), flush=True)


if __name__ == "__main__":
    main()
