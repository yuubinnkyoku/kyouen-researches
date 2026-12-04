"""Item 1: Minicard native-cardinality encoding of "exactly m points of S on
every line of W(3,7)", solved for m = 1 (expected UNSAT) and m = 2 (expected SAT).

Command:
  uv run --no-project --with python-sat python step1_m1_m2.py
"""
import json
import sys
import time

import satlib as S
import w37_geom as G

TIME_LIMIT = {"1": 300.0, "2": 300.0}  # generous boxes; both are expected quick


def run(m, geom, time_limit):
    pts, _pidx, lines = geom
    solver = S.new_encoder()
    S.add_exactly_on_each_line(solver, lines, m, verbose=True)

    t0 = time.perf_counter()
    with S.Watchdog(solver, time_limit) as wd:
        res = solver.solve()
    wall = time.perf_counter() - t0
    st = S.stats(solver)

    out = {
        "m": m,
        "solver": "Minicard (PySAT native cardinality, add_atmost)",
        "encoding": "per line: at_most(lits, m) + at_most(negated lits, q+1-m)",
        "num_vars": solver.nof_vars(),
        "num_clauses_after_encode": solver.nof_clauses(),
        "time_limit_s": time_limit,
        "wall_time_s": round(wall, 3),
        "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN"),
        "interrupted": wd.fired,
        "solver_self_time_s": round(solver.time(), 3),
        "accum_stats": st,
    }

    if res:
        sol = S.model_set(solver, len(pts))
        out["witness_point_indices"] = sorted(sol)
        out["witness_verification"] = S.verify_ovoid(sol, lines, m)

    solver.delete()
    return out


def main():
    which = sys.argv[1:] or ["1", "2"]
    t0 = time.perf_counter()
    geom_report, geom = G.validate(verbose=True)
    out = {"geometry": geom_report, "geometry_formula": G.FORMULA, "runs": []}
    for m in which:
        print(f"\n=== m = {m} ===", flush=True)
        out["runs"].append(run(int(m), geom, TIME_LIMIT[m]))
        print(json.dumps(out["runs"][-1], indent=2), flush=True)
    out["total_wall_s"] = round(time.perf_counter() - t0, 3)
    S.dump("out_step1.json", out)
    print("\nwrote out_step1.json")


if __name__ == "__main__":
    main()
