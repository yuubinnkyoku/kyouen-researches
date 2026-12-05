"""Try to find a 2-cover of W(3,7) inside a 4-cover.

At q = 7 the direct search "choose 100 of 400 lines with every point on exactly 2"
is a 400-variable exact-2 problem.  But if a 2-cover Y sits inside a 4-cover C,
then at every point there are only 4 candidate lines instead of 8, and Y is
determined by an "exactly 2 of 4" system on the 200 lines of C.  So:

  1. find 4-covers C of W(3,7) with the MIP (they certainly exist: the Singer
     census of K1708 has 12 of them);
  2. for each, solve "every point lies on exactly 2 of the chosen lines of C";
  3. verify any witness from coordinates against all 400 lines.

A hit here is a 2-cover of W(3,7), hence by the W/Q duality a 2-ovoid of Q(4,7),
which is one of the two published holes in BLP Table 1 at q = 7.  A miss is not
evidence: the 2-cover need not lie in a 4-cover at all.
"""

import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

import spectrum_mip as S

OUT = Path(__file__).parent / "output"


def solve_rows(A, rhs, seconds, integrality=None):
    """Minimise 0 s.t. A x = rhs, 0 <= x <= 1."""
    A = A.astype(float)
    res = milp(c=np.zeros(A.shape[1]),
               constraints=[LinearConstraint(csr_matrix(A), rhs.astype(float),
                                             rhs.astype(float))],
               integrality=(np.ones(A.shape[1]) if integrality is None else integrality),
               bounds=Bounds(0, 1),
               options={"time_limit": float(seconds), "presolve": True})
    status = int(res.status)
    x = None
    if res.x is not None and status in (0, 1):
        cand = np.round(np.asarray(res.x)).astype(int)
        if np.array_equal(A @ cand, rhs):
            x = cand
    return status, x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--m", type=int, default=4, help="cover size to search inside")
    ap.add_argument("--tries", type=int, default=6)
    ap.add_argument("--cover-limit", type=float, default=150.0)
    ap.add_argument("--split-limit", type=float, default=150.0)
    ap.add_argument("--out", default=str(OUT / "split_cover_q7.json"))
    args = ap.parse_args()

    q = args.q
    pts, lines, N = S.build(q)
    n = N.shape[0]
    point_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
    print(f"W(3,{q}): {n} points, {n} lines", flush=True)

    Nl = N.T.astype(np.int8)                    # rows = points, cols = lines
    found = []
    excluded = np.zeros((0, n))

    for attempt in range(args.tries):
        # find one more m-cover of the line side, excluding the ones already seen
        A = Nl if excluded.shape[0] == 0 else np.vstack([Nl, excluded])
        rhs = np.concatenate([np.full(n, args.m), np.full(excluded.shape[0], 0)])
        t0 = time.time()
        st, cover_x = solve_rows(A, rhs, args.cover_limit)
        dt = time.time() - t0
        if cover_x is None:
            print(f"attempt {attempt}: no {args.m}-cover ({st}) after {dt:.1f}s", flush=True)
            break
        cover = set(int(i) for i in np.nonzero(cover_x)[0])
        h = {}
        for s in point_sets:
            k = len(s & cover)
            h[str(k)] = h.get(str(k), 0) + 1
        assert h == {str(args.m): n}, (h, args.m)
        print(f"attempt {attempt}: {args.m}-cover of {len(cover)} lines in {dt:.1f}s",
              flush=True)
        excluded = np.vstack([excluded, cover_x])

        # now split: pick 2 of the m covering lines at every point
        cols = sorted(cover)
        colpos = {l: i for i, l in enumerate(cols)}
        rows = []
        for p in range(n):
            row = np.zeros(len(cols), dtype=np.int8)
            hits = [colpos[l] for l in point_sets[p] if l in colpos]
            assert len(hits) == args.m, (p, len(hits))
            row[hits] = 1
            rows.append(row)
        B = np.array(rows, dtype=np.int8)
        t0 = time.time()
        st2, y = solve_rows(B, np.full(n, 2), args.split_limit)
        dt2 = time.time() - t0
        if y is None:
            print(f"  split: none ({st2}) after {dt2:.1f}s", flush=True)
            found.append({"cover_size": len(cover), "split": None, "status": st2})
            continue

        chosen = set(cols[i] for i in np.nonzero(y)[0])
        hist = {}
        for s in point_sets:
            k = len(s & chosen)
            hist[str(k)] = hist.get(str(k), 0) + 1
        ok = hist == {"2": n}
        print(f"  split: GOT {len(chosen)} lines, histogram {hist}, ok={ok} in {dt2:.1f}s",
              flush=True)
        found.append({
            "cover_size": len(cover),
            "split_size": len(chosen),
            "histogram": hist,
            "ok": ok,
            "lines": [[list(pts[p]) for p in sorted(lines[l])] for l in sorted(chosen)],
        })
        if ok:
            break

    payload = {"q": q, "inside_m": args.m, "attempts": found}
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(payload, indent=1))
    print("wrote", args.out)


if __name__ == "__main__":
    main()
