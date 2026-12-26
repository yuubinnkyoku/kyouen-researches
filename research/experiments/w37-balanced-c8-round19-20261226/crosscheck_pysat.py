#!/usr/bin/env python3
"""Independent cross-check of the C8 balanced-slice INFEASIBLE results using
PySAT CNF encoding with CardEnc cardinality constraints (no CP-SAT code)."""
import itertools, json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
import symlib
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

geo = symlib.Geo()
el = json.loads((OUT / "element_and_calibration.json").read_text())

def build_for_element(eidx):
    if eidx == 0:
        lorbs = el["line_orbits_all"]
    else:
        t = np.array(el["elements_found"][eidx]["M"], dtype=int)
        lorbs = symlib.orbit_partition(symlib.apply_matrix(geo, t)[0])
    long_orbs = [o for o in lorbs if len(o) == 8]
    short = sorted(l for o in lorbs if len(o) < 8 for l in o)
    assert len(long_orbs) == 49 and len(short) == 8
    long_lines = sorted(l for o in long_orbs for l in o)
    pos = {l: i for i, l in enumerate(long_lines)}  # var index 0..391 -> var pos+1
    orb_vars = [[pos[l] + 1 for l in o] for o in long_orbs]
    inc = [[] for _ in range(400)]
    for l in long_lines:
        for p in geo.lines[l]:
            inc[p].append(pos[l] + 1)
    return long_orbs, short, long_lines, orb_vars, inc

def solve_choice(eidx, choice, solver_name="cadical195", card_enc=EncType.totalizer):
    long_orbs, short, long_lines, orb_vars, inc = build_for_element(eidx)
    load = [0] * 400
    for l in choice:
        for p in geo.lines[l]:
            load[p] += 1
    cnf = []
    top = 392
    for vs in orb_vars:
        enc = CardEnc.equals(lits=vs, bound=2, top_id=top, encoding=card_enc)
        cnf += enc.clauses
        top = max(top, enc.nv)
    for p in range(400):
        r = 2 - load[p]
        vs = inc[p]
        if r < 0 or r > len(vs):
            return "TRIVIAL_INFEASIBLE", time.time(), 0, 0
        if r == 0:
            cnf += [[-v] for v in vs]
        elif r == len(vs):
            cnf += [[v] for v in vs]
        else:
            enc = CardEnc.equals(lits=vs, bound=r, top_id=top, encoding=card_enc)
            cnf += enc.clauses
            top = max(top, enc.nv)
    t0 = time.time()
    with Solver(name=solver_name, bootstrap_with=cnf) as s:
        sat = s.solve()
    return ("SAT" if sat else "UNSAT"), round(time.time() - t0, 3), len(cnf), top

if __name__ == "__main__":
    eidx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    card = EncType.totalizer
    if len(sys.argv) > 2 and sys.argv[2] == "seqcounter":
        card = EncType.seqcounter
    solver_name = sys.argv[3] if len(sys.argv) > 3 else "cadical195"
    lorbs = el["line_orbits_all"] if eidx == 0 else symlib.orbit_partition(symlib.apply_matrix(geo, np.array(el["elements_found"][eidx]["M"], dtype=int))[0])
    short = sorted(l for o in lorbs if len(o) < 8 for l in o)
    choices = list(itertools.combinations(short, 2))
    out = []
    t0 = time.time()
    for i, ch in enumerate(choices):
        st, tt, nc, nv = solve_choice(eidx, ch, solver_name, card)
        out.append(dict(choice_index=i, choice=list(ch), status=st, elapsed=tt, nclauses=nc, nvars=nv))
        print(i, ch, st, tt, "clauses", nc, "vars", nv, flush=True)
    elapsed = round(time.time() - t0, 2)
    print("TOTAL element", eidx, "solver", solver_name, "enc", int(card), dict(Counter(r["status"] for r in out)), "elapsed", elapsed, flush=True)
    (OUT / f"crosscheck_pysat_e{eidx}_{solver_name}_{int(card)}.json").write_text(json.dumps(dict(element_index=eidx, solver=solver_name, encoding=int(card), elapsed=elapsed, results=out), indent=1) + "\n")
