"""Benchmark admissible Minicard configurations for the m=2 feasibility solve.

All variants keep the required core encoding (per line: at_most(lits,m) +
at_most(negated,q+1-m)); some add the logically IMPLIED global constraint
|S| = 50*m (double counting: 8|S| = 400*m) and/or phase hints.  None of these
changes the model set.
"""
import json
import sys
import time

import satlib as S
import w37_geom as G


def build(lines, m, global_card=False, phase=None):
    solver = S.new_encoder()
    S.add_exactly_on_each_line(solver, lines, m)
    if global_card:
        solver.add_atmost([i + 1 for i in range(400)], 50 * m)
        solver.add_atmost([-(i + 1) for i in range(400)], 400 - 50 * m)
    if phase is not None:
        solver.set_phases([phase * (i + 1) for i in range(400)])
    return solver


def run(name, lines, m, limit, **kw):
    solver = build(lines, m, **kw)
    t0 = time.perf_counter()
    with S.Watchdog(solver, limit) as wd:
        res = solver.solve()
    wall = time.perf_counter() - t0
    st = S.stats(solver)
    row = {
        "name": name,
        "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN"),
        "wall_s": round(wall, 3),
        "interrupted": wd.fired,
        **st,
    }
    if res:
        sol = S.model_set(solver, 400)
        row["size"] = len(sol)
        row["verified"] = S.verify_ovoid(sol, lines, m)["all_lines_exactly_m"]
    solver.delete()
    print(json.dumps(row), flush=True)
    return row


def main():
    _rep, (pts, _pidx, lines) = G.validate(verbose=False)
    limit = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    rows = []
    rows.append(run("plain", lines, 2, limit))
    rows.append(run("global_card", lines, 2, limit, global_card=True))
    rows.append(run("global_card+phase_false", lines, 2, limit, global_card=True, phase=-1))
    rows.append(run("global_card+phase_true", lines, 2, limit, global_card=True, phase=1))
    S.dump("out_bench_m2.json", rows)


if __name__ == "__main__":
    main()
