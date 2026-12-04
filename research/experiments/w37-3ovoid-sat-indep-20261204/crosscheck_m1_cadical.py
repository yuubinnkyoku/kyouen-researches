"""Auxiliary cross-checks for the m=1 UNSAT claim (outside the item-1 box):

(1) Minicard, same native encoding, plus the implied |S| = 50;
(2) CaDiCaL 1.9.5 on a pure-CNF sequential-counter encoding built with
    pysat.card.CardEnc (no native cardinality in the solver);
(3) Glucose4 on the same CNF.

All three must report UNSAT.  Each run has its own wall-clock box.

Usage:
  uv run --no-project --with python-sat python crosscheck_m1_cadical.py
"""
import json
import time

from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195, Glucose4, Minicard

import satlib as S
import w37_geom as G

BOX = 300.0


def cnf_for_m1(lines):
    """Pure CNF: at_most(L,1) and at_most(complement(L),7) per line."""
    top = 400
    cls = []
    for L in lines:
        enc = CardEnc.atmost(lits=[p + 1 for p in L], bound=1, top_id=top, encoding=EncType.seqcounter)
        cls.extend(enc.clauses)
        top = max(top, enc.nv)
        enc2 = CardEnc.atmost(lits=[-(p + 1) for p in L], bound=7, top_id=top, encoding=EncType.seqcounter)
        cls.extend(enc2.clauses)
        top = max(top, enc2.nv)
    return cls, top


def run_minicard(lines, gcard):
    solver = Minicard()
    S.add_exactly_on_each_line(solver, lines, 1)
    if gcard:
        solver.add_atmost([i + 1 for i in range(400)], 50)
        solver.add_atmost([-(i + 1) for i in range(400)], 350)
    t0 = time.perf_counter()
    with S.Watchdog(solver, BOX) as wd:
        res = solver.solve()
    wall = time.perf_counter() - t0
    st = S.stats(solver)
    solver.delete()
    return {
        "solver": "Minicard" + (" +implied|S|=50" if gcard else ""),
        "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN"),
        "wall_s": round(wall, 2),
        "interrupted": wd.fired,
        **st,
    }


def run_cnf(lines, cls, nv, name):
    solver = Cadical195(bootstrap_with=cls) if name == "Cadical195" else Glucose4(bootstrap_with=cls)
    t0 = time.perf_counter()
    with S.Watchdog(solver, BOX) as wd:
        res = solver.solve()
    wall = time.perf_counter() - t0
    try:
        st = {k: int(v) for k, v in solver.accum_stats().items() if k in ("conflicts", "decisions", "propagations")}
    except Exception as exc:  # pragma: no cover
        st = {"stats_error": str(exc)}
    solver.delete()
    return {
        "solver": name + " + sequential-counter CNF",
        "nvars": nv,
        "nclauses": len(cls),
        "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN"),
        "wall_s": round(wall, 2),
        "interrupted": wd.fired,
        **st,
    }


def main():
    rep, (pts, _pidx, lines) = G.validate(verbose=False)
    rows = []
    rows.append(run_minicard(lines, False))
    print(json.dumps(rows[-1]), flush=True)
    rows.append(run_minicard(lines, True))
    print(json.dumps(rows[-1]), flush=True)
    cls, nv = cnf_for_m1(lines)
    print("pure CNF:", nv, "vars,", len(cls), "clauses", flush=True)
    rows.append(run_cnf(lines, cls, nv, "Cadical195"))
    print(json.dumps(rows[-1]), flush=True)
    rows.append(run_cnf(lines, cls, nv, "Glucose4"))
    print(json.dumps(rows[-1]), flush=True)
    json.dump(rows, open("out_crosscheck_m1.json", "w"), indent=2)


if __name__ == "__main__":
    main()
