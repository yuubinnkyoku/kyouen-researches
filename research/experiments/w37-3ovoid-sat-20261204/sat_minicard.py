"""Q9.1 on a cardinality-native CDCL engine (Minicard).

The totalizer/sequential CNF encodings make "exactly m of q+1" expensive to
reason about: both the q=7 m=1 and m=2 instances stall even though m=2 is known
to be satisfiable.  Minicard takes the cardinality constraint itself as a native
object, so no encoding is needed at all.

    |S cap L| = m   <=>   sum_{p in L} x_p <= m   AND   sum_{p in L} (1-x_p) <= q+1-m

Both halves are at-most constraints, which Minicard supports directly.
"""

from __future__ import annotations

import argparse
import json
import time
from typing import Dict, List

from pysat.solvers import Minicard

from geom_path import FORMS, Geometry


def solve(q: int, m: int, sym: bool = True, extra_perp: bool = False) -> Dict[str, object]:
    g = Geometry(q, FORMS["01+23"])
    points, lines = g.points, g.lines
    n = len(points)
    out: Dict[str, object] = {
        "q": q, "m": m, "engine": "minicard", "symmetry_broken": sym,
        "perp_constraints": extra_perp, "n_points": n, "n_lines": len(lines),
    }
    t0 = time.time()
    with Minicard(bootstrap_with=None, use_timer=True) as s:
        for L in lines:
            lits = [i + 1 for i in L]
            s.add_atmost(lits, m)
            s.add_atmost([-v for v in lits], q + 1 - m)
        if extra_perp:
            # For every point p the q+1 lines through p are disjoint outside p,
            # so |S cap p^perp| = (q+1)m - q*[p in S].  Since p^perp is a plane of
            # q^2+q+1 points and its q+1 "internal" lines are pairwise disjoint
            # outside p, the load on the plane is forced by x_p.  Encode the
            # unconditional consequence only:
            #   sum_{r in p^perp} x_r  <=  (q+1)m   and  >= (q+1)m - q
            for p in range(n):
                plane = g.planes[p] if hasattr(g, "planes") else None
                if plane is None:
                    raise SystemExit("Geometry has no .planes attribute")
                s.add_atmost([r + 1 for r in plane], (q + 1) * m)
                s.add_atmost([-(r + 1) for r in plane],
                             len(plane) - ((q + 1) * m - q))
        if sym:
            s.add_clause([1])
        ok = s.solve()
        out["status"] = "SAT" if ok else "UNSAT"
        out["wall_seconds"] = round(time.time() - t0, 2)
        st = s.accum_stats()
        out["stats"] = {k: st.get(k) for k in ("conflicts", "decisions", "propagations", "restarts")}
        if ok:
            S = sorted(v - 1 for v in s.get_model() if 0 < v <= n)
            Sset = set(S)
            loads = [sum(1 for p in L if p in Sset) for L in lines]
            out["solution_size"] = len(S)
            out["is_m_ovoid"] = all(v == m for v in loads)
            out["line_loads"] = sorted({v: loads.count(v) for v in set(loads)}.items()) if False else None
            out["load_hist"] = {int(v): loads.count(v) for v in set(loads)}
            out["witness"] = S
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--no-sym", action="store_true")
    ap.add_argument("--perp", action="store_true")
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--keep-witness", action="store_true")
    a = ap.parse_args()
    res = solve(a.q, a.m, sym=not a.no_sym, extra_perp=a.perp)
    if not a.keep_witness:
        res.pop("witness", None)
    print(json.dumps(res, indent=1, sort_keys=True))
    if a.json_out:
        with open(a.json_out, "w") as fh:
            json.dump(res, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
