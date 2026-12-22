"""Exact cover with multiplicity (XCC) reformulation of the m=4 extension.

Each free line is a row covering 16 columns (8 points + 8 planes); each column
has demand m-2.  Solved by Algorithm X with unit propagation (forced moves
when a column has exactly as many usable rows as its remaining demand), a
min-remaining-rows heuristic, and a wall clock.

    python exact_cover_m4.py --fix output/dual_q7_m2.json --m 3 --time 60
    python exact_cover_m4.py --fix output/dual_q7_m2.json --m 4 --time 300
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))

import wplane
from extend_cnf import plane_lines


def build_instance(q, m, fixed):
    geo = wplane.build(q)
    n = geo["n"]
    nl = len(geo["iso_lines"])
    fixed = set(fixed)
    free = [i for i in range(nl) if i not in fixed]
    demand = m - 2
    ncols = 2 * n
    demands = [demand] * ncols
    rows = []
    pl = plane_lines(geo)
    for L in free:
        cols = []
        for p in geo["iso_lines"][L]:
            cols.append(p)
        for pi, pls in enumerate(pl):
            if L in pls:
                cols.append(n + pi)
        assert len(cols) == 2 * (q + 1), (L, len(cols))
        rows.append(cols)
    col_rowmask = [0] * ncols
    for ri, cols in enumerate(rows):
        bit = 1 << ri
        for c in cols:
            col_rowmask[c] |= bit
    return free, demands, rows, col_rowmask, n, nl


def search(free, demands, rows, col_rowmask, time_limit):
    t0 = time.time()
    ncols = len(demands)
    nrows = len(rows)
    avail = (1 << nrows) - 1
    rem = list(demands)
    chosen = []
    nodes = [0]
    result = {"status": "limit", "nodes": 0, "chosen": None}

    row_cols = rows

    def usable_rows(c):
        mask = col_rowmask[c] & avail
        out = []
        m = mask
        while m:
            ri = (m & -m).bit_length() - 1
            m &= m - 1
            ok = True
            for cc in row_cols[ri]:
                if rem[cc] <= 0:
                    ok = False
                    break
            if ok:
                out.append(ri)
        return out

    sys.setrecursionlimit(100000)

    def backtrack():
        nonlocal avail
        if time.time() - t0 >= time_limit:
            return "limit"
        if all(r == 0 for r in rem):
            result["status"] = "sat"
            result["chosen"] = list(chosen)
            return "sat"

        # unit propagation: forced moves
        applied = []
        while True:
            if time.time() - t0 >= time_limit:
                # undo
                for ri in reversed(applied):
                    avail |= (1 << ri)
                    chosen.pop()
                    for cc in row_cols[ri]:
                        rem[cc] += 1
                return "limit"
            dead = False
            forced_rows = None
            for c in range(ncols):
                if rem[c] <= 0:
                    continue
                cands = usable_rows(c)
                if len(cands) == 0:
                    dead = True
                    break
                if len(cands) == rem[c] and rem[c] > 0:
                    forced_rows = cands
                    break
            if dead:
                for ri in reversed(applied):
                    avail |= (1 << ri)
                    chosen.pop()
                    for cc in row_cols[ri]:
                        rem[cc] += 1
                return "dead"
            if forced_rows is None:
                break
            for ri in forced_rows:
                if (avail & (1 << ri)) == 0:
                    continue
                ok = True
                for cc in row_cols[ri]:
                    if rem[cc] <= 0:
                        ok = False
                        break
                if not ok:
                    dead = True
                    break
                avail &= ~(1 << ri)
                chosen.append(ri)
                applied.append(ri)
                for cc in row_cols[ri]:
                    rem[cc] -= 1
                nodes[0] += 1
            if dead:
                for ri in reversed(applied):
                    avail |= (1 << ri)
                    chosen.pop()
                    for cc in row_cols[ri]:
                        rem[cc] += 1
                return "dead"

        if all(r == 0 for r in rem):
            result["status"] = "sat"
            result["chosen"] = list(chosen)
            return "sat"

        # pick branching column
        best_col = -1
        best_cands = None
        best_n = 10**9
        for c in range(ncols):
            if rem[c] <= 0:
                continue
            cands = usable_rows(c)
            if len(cands) < best_n:
                best_n = len(cands)
                best_col = c
                best_cands = cands
                if best_n <= 1:
                    break
        if best_col < 0:
            # undo propagation
            for ri in reversed(applied):
                avail |= (1 << ri)
                chosen.pop()
                for cc in row_cols[ri]:
                    rem[cc] += 1
            return "dead"
        if not best_cands:
            for ri in reversed(applied):
                avail |= (1 << ri)
                chosen.pop()
                for cc in row_cols[ri]:
                    rem[cc] += 1
            return "dead"

        for ri in best_cands:
            if time.time() - t0 >= time_limit:
                # undo propagation
                for rj in reversed(applied):
                    avail |= (1 << rj)
                    chosen.pop()
                    for cc in row_cols[rj]:
                        rem[cc] += 1
                return "limit"
            # apply branch row
            avail &= ~(1 << ri)
            chosen.append(ri)
            for cc in row_cols[ri]:
                rem[cc] -= 1
            nodes[0] += 1
            r = backtrack()
            if r in ("sat", "limit"):
                return r
            # undo branch row
            avail |= (1 << ri)
            chosen.pop()
            for cc in row_cols[ri]:
                rem[cc] += 1

        # undo propagation
        for ri in reversed(applied):
            avail |= (1 << ri)
            chosen.pop()
            for cc in row_cols[ri]:
                rem[cc] += 1
        return "dead"

    r = backtrack()
    result["nodes"] = nodes[0]
    result["wall_s"] = round(time.time() - t0, 2)
    if r == "limit":
        result["status"] = "limit"
    elif r == "dead":
        result["status"] = "unsat"
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--fix", default="")
    ap.add_argument("--m", type=int, default=4)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    fixrec = json.load(open(a.fix))
    fixed = fixrec["solution"]
    if not a.q:
        a.q = fixrec["q"]
    free, demands, rows, col_rowmask, n, nl = build_instance(a.q, a.m, fixed)

    res = search(free, demands, rows, col_rowmask, a.time)

    chosen_lines = [free[ri] for ri in (res.get("chosen") or [])]
    if chosen_lines:
        Y = set(fixed) | set(chosen_lines)
        geo = wplane.build(a.q)
        prof = {}
        for p in range(geo["n"]):
            k = sum(1 for li in geo["lines_through"][p] if li in Y)
            prof[k] = prof.get(k, 0) + 1
        res["size"] = len(Y)
        res["profile"] = {str(k): c for k, c in sorted(prof.items())}
        res["includes_fixed"] = set(fixed) <= Y

    rec = {"q": a.q, "m": a.m, "fix": a.fix, "fixed_size": len(fixed),
           "method": "exact-cover-multiplicity (XCC) with unit propagation, Algorithm X",
           "free_lines": len(free), "point_columns": n, "plane_columns": n,
           "demand_per_column": a.m - 2,
           "rows": len(rows), "columns_per_row": 2 * (a.q + 1),
           "time_limit_s": a.time}
    rec.update(res)
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps({k: rec[k] for k in rec if k not in ("chosen",)}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
