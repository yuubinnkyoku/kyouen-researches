"""Q9.1 with the polar-pair theorem added as redundant constraints.

The plain line system is already exact, so anything added here that is *implied*
by it leaves the answer unchanged and can only affect search effort.  Two such
families are used, each verified against a real witness in output/ before use:

  P (polar pairs, K1579)   for every non-isotropic line L:
                               |S cap L| + |S cap L^perp| = 2m
                           there are q^2(q^2+1)/2 = 1225 such pairs at q=7, each a
                           16-point set, so this is "exactly 2m of 16".

  Q (planes)               for a point p the q+1 lines through p are disjoint
                           outside p, hence |S cap p^perp| = (q+1)m - q[p in S],
                           i.e. 17 or 24 at (q,m) = (7,3).  Only the
                           consequence 17 <= |S cap p^perp| <= 24 is encoded
                           unconditionally.

Both are consequences of the line conditions; neither can make an unsatisfiable
instance satisfiable.
"""

from __future__ import annotations

import argparse
import json
import time
from typing import Dict, List

from pysat.solvers import Minicard

import polar
from geom_path import FORMS, Geometry


def solve(
    q: int,
    m: int,
    sym: bool = True,
    use_polar: bool = True,
    use_planes: bool = False,
    polar_variant: str = "both",
) -> Dict[str, object]:
    g = Geometry(q, FORMS["01+23"])
    points, lines = g.points, g.lines
    n = len(points)
    out: Dict[str, object] = {
        "q": q, "m": m, "engine": "minicard", "symmetry_broken": sym,
        "polar_pairs": use_polar, "plane_bounds": use_planes,
        "n_points": n, "n_lines": len(lines),
    }
    t0 = time.time()
    with Minicard(bootstrap_with=None, use_timer=True) as s:
        for L in lines:
            lits = [i + 1 for i in L]
            s.add_atmost(lits, m)
            s.add_atmost([-v for v in lits], q + 1 - m)

        if use_polar:
            env = polar.build(q)
            pairs = polar.polar_pairs(env)
            out["n_polar_pairs"] = len(pairs)
            for L, M in pairs:
                lits = [i + 1 for i in sorted(set(L) | set(M))]
                assert len(lits) == 2 * (q + 1)
                s.add_atmost(lits, 2 * m)
                s.add_atmost([-v for v in lits], 2 * (q + 1) - 2 * m)

        if use_planes:
            # p^perp for each point p, as a point set: the union of the q+1 lines
            # through p.
            planes = []
            for p in range(n):
                plane = set()
                for li in g.point_lines[p]:
                    plane.update(lines[li])
                assert len(plane) == q * q + q + 1
                planes.append(sorted(plane))
            hi = (q + 1) * m
            lo = (q + 1) * m - q
            for plane in planes:
                s.add_atmost([r + 1 for r in plane], hi)
                s.add_atmost([-(r + 1) for r in plane], len(plane) - lo)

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
            out["load_hist"] = {int(v): loads.count(v) for v in sorted(set(loads))}
            out["is_m_ovoid"] = all(v == m for v in loads)
            out["witness"] = S
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--no-sym", action="store_true")
    ap.add_argument("--no-polar", action="store_true")
    ap.add_argument("--planes", action="store_true")
    ap.add_argument("--keep-witness", action="store_true")
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    res = solve(a.q, a.m, sym=not a.no_sym, use_polar=not a.no_polar, use_planes=a.planes)
    if not a.keep_witness:
        res.pop("witness", None)
    print(json.dumps(res, indent=1, sort_keys=True))
    if a.json_out:
        with open(a.json_out, "w") as fh:
            json.dump(res, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
