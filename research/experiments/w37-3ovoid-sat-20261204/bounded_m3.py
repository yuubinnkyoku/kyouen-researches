"""Bounded (7,3) attempt: stop on a conflict budget and report honestly.

Long unbounded runs of this instance were killed by the environment before they
could print anything, which yields no measurement at all.  A conflict budget
terminates the search deterministically and turns "it ran for an hour" into a
statement that can be reproduced: "unknown after N conflicts".
"""

from __future__ import annotations

import json
import sys
import time

from pysat.solvers import Minicard

import polar
from geom_path import FORMS, Geometry


def run(budget: int, m: int = 3, q: int = 7) -> dict:
    g = Geometry(q, FORMS["01+23"])
    lines, n = g.lines, len(g.points)
    env = polar.build(q)
    pairs = polar.polar_pairs(env)
    out = {"q": q, "m": m, "conflict_budget": budget, "n_lines": len(lines),
           "n_polar_pairs": len(pairs)}
    t0 = time.time()
    with Minicard(bootstrap_with=None, use_timer=True) as s:
        for L in lines:
            lits = [i + 1 for i in L]
            s.add_atmost(lits, m)
            s.add_atmost([-v for v in lits], q + 1 - m)
        for L, M in pairs:
            lits = [i + 1 for i in sorted(set(L) | set(M))]
            s.add_atmost(lits, 2 * m)
            s.add_atmost([-v for v in lits], 2 * (q + 1) - 2 * m)
        s.add_clause([1])
        s.conf_budget(budget)
        res = s.solve_limited(expect_interrupt=False)
        st = s.accum_stats()
        out["raw_result"] = "SAT" if res is True else ("UNSAT" if res is False else "UNKNOWN(budget)")
        out["status"] = out["raw_result"]
        out["conflicts"] = st.get("conflicts")
        out["decisions"] = st.get("decisions")
        out["propagations"] = st.get("propagations")
        out["wall_seconds"] = round(time.time() - t0, 2)
        if res is True:
            S = sorted(v - 1 for v in s.get_model() if 0 < v <= n)
            loads = [sum(1 for p in L if p in set(S)) for L in lines]
            out["solution_size"] = len(S)
            out["is_m_ovoid"] = all(v == m for v in loads)
    return out


if __name__ == "__main__":
    budget = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    r = run(budget)
    print(json.dumps(r, indent=1, sort_keys=True))
    with open(f"output/m3_bounded_{budget}.json", "w") as fh:
        json.dump(r, fh, indent=1, sort_keys=True)
