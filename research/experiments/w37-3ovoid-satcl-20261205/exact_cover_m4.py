"""Exact cover with multiplicity (XCC) reformulation of the m=4 extension.

Instead of 300 line variables with 800 cardinality rows, view each free line as
a row that covers 16 columns: the 8 points it passes through and the 8 planes
it lies in.  A solution must cover every point column exactly (m-2) times and
every plane column exactly (m-2) times.  This is exact cover with demands
(m-2) per column, solved by Algorithm X with a min-remaining-rows heuristic
and a wall-clock limit.

    python exact_cover_m4.py --fix output/dual_q7_m2.json --m 3 --time 60
    python exact_cover_m4.py --fix output/dual_q7_m2.json --m 4 --time 180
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
    fi = {L: j for j, L in enumerate(free)}
    demand = m - 2
    # columns: point columns 0..n-1, plane columns n..2n-1, each demand `demand`
    ncols = 2 * n
    demands = [demand] * ncols
    # rows: each free line covers its 8 points and 8 planes
    rows = []
    for L in free:
        cols = []
        for p in geo["iso_lines"][L]:
            cols.append(p)                 # point column
        pl = plane_lines(geo)
        for pi, pls in enumerate(pl):
            if L in pls:
                cols.append(n + pi)        # plane column
        assert len(cols) == 2 * (q + 1), (L, len(cols))
        rows.append(cols)
    # index: for each column, list of row indices that cover it
    col_rows = [[] for _ in range(ncols)]
    for ri, cols in enumerate(rows):
        for c in cols:
            col_rows[c].append(ri)
    return free, demands, rows, col_rows, n, nl


def search(free, demands, rows, col_rows, time_limit):
    t0 = time.time()
    ncols = len(demands)
    nrows = len(rows)
    # state: rem_demand[c], row_used[ri], and for each row its columns
    rem = list(demands)
    used = [False] * nrows
    chosen = []
    nodes = [0]

    # precompute for speed
    row_cols = rows

    def pick_column():
        # column with remaining demand >0 and fewest usable rows
        best = -1
        bestn = 10**9
        for c in range(ncols):
            if rem[c] <= 0:
                continue
            cnt = 0
            for ri in col_rows[c]:
                if not used[ri]:
                    cnt += 1
            if cnt == 0:
                return c, []   # dead end marker
            if cnt < bestn:
                bestn = cnt
                best = c
                if cnt == 1:
                    break
        if best < 0:
            return None, None
        cands = []
        for ri in col_rows[best]:
            if used[ri]:
                continue
            # selecting ri must not over-cover any column
            ok = True
            for c in row_cols[ri]:
                if rem[c] <= 0:
                    ok = False
                    break
            if ok:
                cands.append(ri)
        return best, cands

    result = {"status": "limit", "nodes": 0, "chosen": None}

    # bitset version: avail is an int bitmask of usable rows
    avail = (1 << nrows) - 1
    rem = list(demands)
    chosen = []
    nodes = [0]

    # rowmask[r] unused; col_rowmask[c] = bitmask of rows covering column c
    col_rowmask = [0] * ncols
    for ri, cols in enumerate(row_cols):
        bit = 1 << ri
        for c in cols:
            col_rowmask[c] |= bit

    # usable rows for a column: rows in col_rowmask[c] & avail whose all columns have rem>0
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
        # pick column with fewest usable rows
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
            return "dead"
        if not best_cands:
            return "dead"
        for ri in best_cands:
            if time.time() - t0 >= time_limit:
                return "limit"
            # apply
            avail &= ~(1 << ri)
            chosen.append(ri)
            for cc in row_cols[ri]:
                rem[cc] -= 1
            nodes[0] += 1
            r = backtrack()
            if r in ("sat", "limit"):
                return r
            # undo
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
    free, demands, rows, col_rows, n, nl = build_instance(a.q, a.m, fixed)

    # verify demands identity: each free line covers q+1 points and q+1 planes
    res = search(free, demands, rows, col_rows, a.time)

    # map chosen rows back to line indices
    chosen_lines = [free[ri] for ri in (res.get("chosen") or [])]
    if chosen_lines:
        # verify profile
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
           "method": "exact-cover-multiplicity (XCC), Algorithm X",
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
