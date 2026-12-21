"""Q9.1 as an exact SAT instance: is there a 3-ovoid of W(3,7)?

A set S is an m-ovoid of W(3,q) exactly when |S cap L| = m for *every* line L.
That is a conjunction of cardinality constraints, one per line, over the 0/1
indicator of S -- no relaxation, no auxiliary structure.  This module encodes it
as CNF and hands it to a real CDCL solver (CaDiCaL via PySAT), which is the one
engine the earlier hand-rolled DPLL work never used.

Sound symmetry breaking: Sp(4,q) acts transitively on the points of W(3,q) and
preserves the line set, so if an m-ovoid exists then one contains point 0.
Setting x_0 = 1 is therefore lossless.  Nothing else is assumed.
"""

from __future__ import annotations

import argparse
import json
import time
from typing import Dict, List

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

from geom_path import FORMS, Geometry


ENCODINGS = {
    "seqcounter": EncType.seqcounter,
    "totalizer": EncType.totalizer,
    "mtotalizer": EncType.mtotalizer,
    "kmtotalizer": EncType.kmtotalizer,
    "cardnetwrk": EncType.cardnetwrk,
    "ladder": EncType.ladder,
    "sortnetwrk": EncType.sortnetwrk,
    "native": EncType.native,
}


def build(q: int, m: int, encoding: str = "totalizer", sym: bool = True):
    """Return (clauses, nv, points, lines) for the m-ovoid system of W(3,q)."""
    g = Geometry(q, FORMS["01+23"])
    points, lines = g.points, g.lines
    pool = IDPool(start_from=1)
    x = [pool.id(("p", i)) for i in range(len(points))]

    clauses: List[List[int]] = []
    top = pool.top
    for L in lines:
        lits = [x[i] for i in L]
        cnf = CardEnc.equals(lits=lits, bound=m, top_id=top, encoding=ENCODINGS[encoding])
        clauses.extend(cnf.clauses)
        top = max(top, cnf.nv)
    if sym:
        clauses.append([x[0]])
    return clauses, top, points, lines


def solve(q, m, solver="cadical195", encoding="totalizer", sym=True) -> Dict[str, object]:
    clauses, nv, points, lines = build(q, m, encoding=encoding, sym=sym)
    out: Dict[str, object] = {
        "q": q, "m": m, "solver": solver, "encoding": encoding,
        "symmetry_broken": sym, "vars": nv, "clauses": len(clauses),
        "n_points": len(points), "n_lines": len(lines),
    }
    t0 = time.time()
    with Solver(name=solver, bootstrap_with=clauses, use_timer=True) as s:
        ok = s.solve()
        out["status"] = "SAT" if ok else "UNSAT"
        out["wall_seconds"] = round(time.time() - t0, 2)
        st = s.accum_stats()
        out["stats"] = {k: st.get(k) for k in ("conflicts", "decisions", "propagations", "restarts")}
        if ok:
            model = s.get_model()
            S = sorted(v - 1 for v in model if 0 < v <= len(points))
            Sset = set(S)
            loads = [sum(1 for p in L if p in Sset) for L in lines]
            out["solution_size"] = len(S)
            out["line_loads_min"] = min(loads)
            out["line_loads_max"] = max(loads)
            out["is_m_ovoid"] = all(v == m for v in loads)
            out["witness"] = S
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--encoding", default="totalizer", choices=sorted(ENCODINGS))
    ap.add_argument("--no-sym", action="store_true")
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    res = solve(a.q, a.m, solver=a.solver, encoding=a.encoding, sym=not a.no_sym)
    res.pop("witness", None)
    print(json.dumps(res, indent=1, sort_keys=True))
    if a.json_out:
        with open(a.json_out, "w") as fh:
            json.dump(res, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
