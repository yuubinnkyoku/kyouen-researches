"""Item 2: enumerate ALL 2-ovoids of W(3,7) by repeated Minicard solving with a
blocking clause excluding the solution just found.

Core encoding (required): per line L, at_most(L, 2) + at_most(complement(L), 6).
Optional extra (default ON): the logically IMPLIED global constraint |S| = 100.
  Proof it is implied: counting incidences (p in S, p on L) gives 8|S| = 400*2,
  hence |S| = 100.  It removes no model and speeds Minicard up ~1.7x here.
It can be switched off with --no-global.

Hard wall-deadline: 720 s (12 min) for the whole enumeration.

Command:
  uv run --no-project --with python-sat python step2_enumerate_2ovoids.py
"""
import argparse
import json
import os
import sys
import time

import satlib as S
import w37_geom as G

M = 2
BUDGET = 720.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=BUDGET)
    ap.add_argument("--global-card", dest="gcard", action="store_true", default=True)
    ap.add_argument("--no-global", dest="gcard", action="store_false")
    ap.add_argument("--tag", default="")
    args = ap.parse_args()

    t_start = time.perf_counter()
    deadline = t_start + args.budget

    rep, (pts, _pidx, lines) = G.validate(verbose=False)
    print("geometry:", json.dumps(rep), flush=True)

    solver = S.new_encoder()
    S.add_exactly_on_each_line(solver, lines, M)
    if args.gcard:
        n = len(pts)
        solver.add_atmost([i + 1 for i in range(n)], 50 * M)
        solver.add_atmost([-(i + 1) for i in range(n)], n - 50 * M)
    print(
        f"vars={solver.nof_vars()} clauses={solver.nof_clauses()} global_card={args.gcard}",
        flush=True,
    )

    tag = args.tag
    traj_path = f"traj_step2{tag}.jsonl"
    traj = open(traj_path, "w", encoding="utf-8")
    solutions = []
    seen = set()
    prev_conf = 0
    it = 0
    status_final = None

    while True:
        remaining = deadline - time.perf_counter()
        if remaining <= 1.0:
            status_final = "TIME_BUDGET_EXHAUSTED"
            print(f"[{time.perf_counter()-t_start:8.1f}s] budget exhausted after {it} solves", flush=True)
            break
        it += 1
        t0 = time.perf_counter()
        with S.Watchdog(solver, remaining) as wd:
            res = solver.solve()
        wall = time.perf_counter() - t0
        st = S.stats(solver)
        row = {
            "iteration": it,
            "cum_wall_s": round(time.perf_counter() - t_start, 2),
            "solve_wall_s": round(wall, 3),
            "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN"),
            "interrupted": wd.fired,
            "conflicts": st["conflicts"],
            "conflicts_delta": st["conflicts"] - prev_conf,
            "decisions": st["decisions"],
            "propagations": st["propagations"],
            "num_found": len(solutions),
        }
        prev_conf = st["conflicts"]

        if res is None:
            row["status"] = "UNKNOWN_TIMEOUT_ON_THIS_SOLVE"
            traj.write(json.dumps(row) + "\n")
            traj.flush()
            print(json.dumps(row), flush=True)
            status_final = "TIMEOUT_ON_SOLVE"
            break
        if res is False:
            traj.write(json.dumps(row) + "\n")
            traj.flush()
            print(json.dumps(row), flush=True)
            status_final = "UNSAT_AFTER_BLOCKING_ALL"
            break

        sol = S.model_set(solver, len(pts))
        key = tuple(sorted(sol))
        ver = S.verify_ovoid(sol, lines, M)
        row["size"] = len(sol)
        row["duplicate"] = key in seen
        row["verified_exactly_m_per_line"] = ver["all_lines_exactly_m"]
        row["per_line_histogram"] = ver["per_line_count_histogram"]
        traj.write(json.dumps(row) + "\n")
        traj.flush()
        print(json.dumps(row), flush=True)

        if not ver["all_lines_exactly_m"]:
            raise SystemExit("BUG: model fails independent verification")
        if key in seen:
            raise SystemExit("BUG: duplicate model returned despite blocking clause")
        seen.add(key)
        solutions.append(sorted(sol))

        # blocking clause: exclude exactly this set
        solver.add_clause([-(p + 1) for p in sol])

    # ---------------------------------------------------------------- analysis
    sets = [set(s) for s in solutions]
    pair_intersections = []
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            pair_intersections.append(len(sets[i] & sets[j]))
    union = set().union(*sets) if sets else set()

    out = {
        "m": M,
        "encoding": "Minicard native: at_most(L,2) + at_most(comp(L),6); optional implied |S|=100",
        "global_card_used": args.gcard,
        "budget_s": args.budget,
        "total_wall_s": round(time.perf_counter() - t_start, 2),
        "status_final": status_final,
        "num_distinct_2ovoids": len(solutions),
        "num_solves": it,
        "solutions_point_indices": solutions,
        "pairwise_intersection_sizes": pair_intersections,
        "pairwise_disjoint": all(x == 0 for x in pair_intersections),
        "min_pairwise_intersection": min(pair_intersections) if pair_intersections else None,
        "max_pairwise_intersection": max(pair_intersections) if pair_intersections else None,
        "union_size": len(union),
        "covers_all_400_points": len(union) == 400,
        "is_4_partition": (
            len(solutions) == 4
            and all(x == 0 for x in pair_intersections)
            and len(union) == 400
            and all(len(s) == 100 for s in sets)
        ),
        "per_solution_verification": [S.verify_ovoid(s, lines, M) for s in sets],
    }
    S.dump(f"out_step2{tag}.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "solutions_point_indices"}, indent=2), flush=True)
    print(f"wrote out_step2{tag}.json and {traj_path}")


if __name__ == "__main__":
    main()
