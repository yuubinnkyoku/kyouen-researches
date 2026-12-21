"""Exact 0/1 search for an m-ovoid of W(3,q) using the point-plane system.

Rows
----
(L)  for every isotropic line L :        sum_{p in L} x_p                = m
(P)  for every point p         :  sum_{x in p^perp} x_x + q * x_p  = (q+1)m

(L) is the definition.  (P) is implied by (L) (K1655 Theorem A) but it is a
lifting: 400 dense rows that the plain line formulation does not have.  The
search is exhaustive, so a completed run with |x[0] = 1| is a proof.

Lossless symmetry break: PSp(4,q) is transitive on the points, so some
translate of any m-ovoid contains the fixed point 0; existence is invariant.

    python dfs_plane.py --q 7 --m 3 --time 600 --node-budget 5000000
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import wplane  # noqa: E402


class Budget(Exception):
    pass


def build_rows(geo, m, use_lines=True, use_planes=True, polar_weight=True):
    q = geo["q"]
    n = geo["n"]
    cvars, ccoef, ctgt = [], [], []

    if use_lines:
        for L in geo["iso_lines"]:
            cvars.append(list(L))
            ccoef.append([1] * len(L))
            ctgt.append(m)

    if use_planes:
        for p in range(n):
            vs = list(geo["perp"][p])
            cs = [1] * len(vs)
            if polar_weight:
                for i, v in enumerate(vs):
                    if v == p:
                        cs[i] = 1 + q  # sum + q*x_p
            else:
                vs = [v for v in vs if v != p]  # coefficient-1 variant
            cvars.append(vs)
            ccoef.append(cs)
            ctgt.append((q + 1) * m)
    return cvars, ccoef, ctgt


def solve(q, m, time_limit=0.0, node_budget=0, break2=False,
          use_lines=True, use_planes=True, polar_weight=True, out=None,
          progress=None):
    t0 = time.time()
    geo = wplane.build(q)
    n = geo["n"]
    cvars, ccoef, ctgt = build_rows(geo, m, use_lines, use_planes, polar_weight)
    nc = len(cvars)
    nlines = len(geo["iso_lines"])

    vcons = [[] for _ in range(n)]
    for ci in range(nc):
        for v, co in zip(cvars[ci], ccoef[ci]):
            vcons[v].append((ci, co))

    ccap0 = [sum(cs) for cs in ccoef]

    val = [-1] * n
    casum = [0] * nc
    ccap = list(ccap0)
    cun = [len(vs) for vs in cvars]
    trail = []
    state = {"nodes": 0, "maxdepth": 0, "nassigned": 0, "stop": None}

    def assign(v, x, queue):
        val[v] = x
        trail.append((v, x))
        state["nassigned"] += 1
        for ci, co in vcons[v]:
            casum[ci] += co * x
            ccap[ci] -= co
            cun[ci] -= 1
            queue.append(ci)

    def propagate(queue):
        while queue:
            ci = queue.pop()
            s = casum[ci]
            t = ctgt[ci]
            if s > t or s + ccap[ci] < t:
                return False
            k = cun[ci]
            if k == 0:
                continue
            if s == t:
                for v in cvars[ci]:
                    if val[v] < 0:
                        assign(v, 0, queue)
            elif s + ccap[ci] == t:
                for v in cvars[ci]:
                    if val[v] < 0:
                        assign(v, 1, queue)
        return True

    def undo(mark):
        while len(trail) > mark:
            v, x = trail.pop()
            val[v] = -1
            state["nassigned"] -= 1
            for ci, co in vcons[v]:
                casum[ci] -= co * x
                ccap[ci] += co
                cun[ci] += 1

    def check_budget():
        if node_budget and state["nodes"] > node_budget:
            raise Budget("node-budget")
        if time_limit and (state["nodes"] & 255) == 0:
            if time.time() - t0 > time_limit:
                raise Budget("time-limit")

    def choose():
        """MRV over the line rows; return an unassigned variable."""
        best, bestc = -1, 10 ** 9
        for ci in range(nlines):
            c = cun[ci]
            if c and c < bestc:
                bestc, best = c, ci
                if c == 1:
                    break
        if best < 0:
            return -1
        for v in cvars[best]:
            if val[v] < 0:
                return v
        return -1

    def search():
        state["nodes"] += 1
        check_budget()
        if state["nassigned"] > state["maxdepth"]:
            state["maxdepth"] = state["nassigned"]
        if state["nassigned"] == n:
            return [val[i] for i in range(n)]
        v = choose()
        if v < 0:  # no line has an unassigned variable, yet not all assigned
            for i in range(n):
                if val[i] < 0:
                    v = i
                    break
        for x in (1, 0):
            mark = len(trail)
            queue = []
            assign(v, x, queue)
            ok = propagate(queue)
            if ok:
                sol = search()
                if sol is not None:
                    return sol
            undo(mark)
        return None

    # symmetry break
    queue = []
    assign(0, 1, queue)
    if break2:
        L0 = geo["iso_lines"][geo["lines_through"][0][0]]
        q0 = min(v for v in L0 if v != 0)
        if val[q0] < 0:
            assign(q0, 1, queue)
    ok = propagate(queue)

    sol = None
    status = "complete"
    if ok:
        try:
            sol = search()
        except Budget as exc:
            status = str(exc)

    if sol is not None:
        status = "sat"
    elif status == "complete":
        status = "unsat"

    wall = time.time() - t0
    rec = {
        "q": q, "m": m,
        "status": status,
        "nodes": state["nodes"],
        "max_assigned": state["maxdepth"],
        "wall_s": round(wall, 3),
        "n": n,
        "rows": {"total": nc, "lines": nlines if use_lines else 0,
                 "planes": nc - (nlines if use_lines else 0)},
        "break": [0] + (["q0"] if break2 else []),
        "options": {"lines": use_lines, "planes": use_planes,
                    "polar_weight": polar_weight},
    }
    if sol is not None:
        rec["solution"] = [i for i in range(n) if sol[i] == 1]
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w") as fh:
            json.dump(rec, fh, indent=1)
    if progress:
        progress(rec)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--time", type=float, default=0.0)
    ap.add_argument("--node-budget", type=int, default=0)
    ap.add_argument("--break2", action="store_true")
    ap.add_argument("--no-lines", action="store_true")
    ap.add_argument("--no-planes", action="store_true")
    ap.add_argument("--plain-weight", action="store_true")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    rec = solve(a.q, a.m, a.time, a.node_budget, a.break2,
                not a.no_lines, not a.no_planes, not a.plain_weight, a.out or None,
                progress=lambda r: print(json.dumps(r, indent=1)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
