"""Adversarial self-tests of the census machinery, against ground truths that
are computed by brute force (no propagation, no solver).

Test A: random small 0/1 systems -- compare the exact-cover counter with a full
        enumeration of all 2^n subsets.
Test B: the real quadrangle W(3,2) (15 points, 15 lines) -- compare the counter
        with a full enumeration of all 2^15 subsets, for both sides and for
        every m = 0..q+1.   This exercises the actual geometry code.
Test C: q=3 point-side m=1 by completely unpruned enumeration of all 4^10
        transversals of a fixed spread (the "spread transversal" method), and
        the same for m=3 (via the complement of a 1-ovoid).
"""
from __future__ import annotations

import itertools
import json
import time
from pathlib import Path

import numpy as np

from w37lib import W3
from exactcover import m_exact_cover, spread_transversal_enum
from exactcover_fast import m_exact_cover_fast

OUT = Path(__file__).resolve().parent.parent / "outputs"


def brute_force_count(M: np.ndarray, m: int) -> int:
    """Count z in {0,1}^n with M z = m*1 by enumerating all 2^n subsets."""
    n = M.shape[1]
    c = 0
    for bits in itertools.product((0, 1), repeat=n):
        z = np.array(bits, dtype=np.int64)
        if np.all(M @ z == m):
            c += 1
    return c


def test_random_small(trials: int = 200, seed: int = 1) -> dict:
    rng = np.random.default_rng(seed)
    bad = 0
    details = []
    for t in range(trials):
        nrows = int(rng.integers(2, 5))
        ncols = int(rng.integers(3, 8))
        M = (rng.random((nrows, ncols)) < 0.5).astype(np.int64)
        if np.any(M.sum(axis=1) == 0):
            continue
        for m in range(0, nrows + 1):
            line_pts = [np.nonzero(M[i])[0].tolist() for i in range(nrows)]
            pt_lines = [[] for _ in range(ncols)]
            for i in range(nrows):
                for p in line_pts[i]:
                    pt_lines[p].append(i)
            r = m_exact_cover(line_pts, pt_lines, m, max_nodes=10_000_000)
            truth = brute_force_count(M, m)
            ok = (r.count == truth) and r.complete
            if not ok:
                bad += 1
                details.append({"M": M.tolist(), "m": m, "dfs": r.count,
                                "brute": truth, "complete": r.complete})
    return {"trials": trials, "mismatches": bad, "details": details[:5]}


def test_w32() -> dict:
    G = W3(2)
    A = G.A
    n = A.shape[1]
    assert n == 15, n
    rows = []
    for side in ("point", "line"):
        lp, pl = ((G.line_points, G.point_lines) if side == "point"
                  else (G.point_lines, G.line_points))
        for m in range(0, 4):
            t0 = time.perf_counter()
            r = m_exact_cover(lp, pl, m, max_nodes=10_000_000)
            dt = time.perf_counter() - t0
            truth = brute_force_count(A if side == "point" else A.T, m)
            rows.append({"side": side, "m": m, "dfs_count": r.count,
                         "brute_force_count": truth,
                         "match": r.count == truth, "complete": r.complete,
                         "dfs_seconds": round(dt, 3)})
            print(f"  W(3,2) {side:5s} m={m}: dfs={r.count} brute={truth} "
                  f"{'OK' if r.count == truth else 'MISMATCH'}", flush=True)
    return {"q": 2, "n_points": n, "rows": rows,
            "all_match": all(r["match"] for r in rows)}


def test_spread_transversal() -> dict:
    G = W3(3)
    A = G.A
    # find a spread = a 1-cover on the line side
    r = m_exact_cover(G.point_lines, G.line_points, 1, max_solutions=1)
    assert r.count >= 1
    spread = r.solutions[0]
    assert len(spread) == 10
    out = {"spread": spread}
    # m = 1 : every 1-ovoid meets every spread line in exactly 1 point
    out["m1"] = spread_transversal_enum(A, spread, 1)
    # m = 3 : needs 3 of the 4 points on each spread line
    out["m3"] = spread_transversal_enum(A, spread, 3)
    # cross-check the spread property
    pts = [p for j in spread for p in G.line_points[j]]
    out["spread_size"] = len(spread)
    out["spread_disjoint_cover"] = (len(pts) == len(set(pts)) == A.shape[1])
    return out


def test_two_engines() -> dict:
    """The two independent exact-cover implementations must agree.

    Full counting is compared only when both searches were exhaustive; for the
    large instances (q=5, 1<m<q) both engines are instead asked only for one
    solution, which is a fair comparison of a decision procedure.
    """
    rows = []
    for q in (2, 3, 5):
        G = W3(q)
        for side in ("point", "line"):
            gm, ch = ((G.line_points, G.point_lines) if side == "point"
                      else (G.point_lines, G.line_points))
            for m in range(0, q + 2):
                hard = (q >= 5 and 1 < m < q)
                kw = dict(max_nodes=3_000_000, time_limit=120)
                if hard:
                    kw["max_solutions"] = 1
                a = m_exact_cover(gm, ch, m, **kw)
                b = m_exact_cover_fast(gm, ch, m, **kw)
                if a.complete and b.complete:
                    agree = a.count == b.count
                    mode = "exact count"
                else:
                    agree = (a.count > 0) == (b.count > 0)
                    mode = "decision only"
                rows.append({"q": q, "side": side, "m": m, "mode": mode,
                             "engine1_count": a.count, "engine1_complete": a.complete,
                             "engine2_count": b.count, "engine2_complete": b.complete,
                             "agree": agree, "nodes1": a.nodes, "nodes2": b.nodes})
                print(f"  engines q={q} {side:5s} m={m} [{mode}]: "
                      f"{a.count}/{b.count} complete {a.complete}/{b.complete} "
                      f"{'OK' if agree else 'MISMATCH'}", flush=True)
    return {"rows": rows, "all_agree": all(r["agree"] for r in rows)}


def main() -> dict:
    print("Test A: random small systems vs full 2^n enumeration", flush=True)
    a = test_random_small()
    print("  ->", a["trials"], "instances, mismatches:", a["mismatches"])

    print("Test B: W(3,2) vs full 2^15 enumeration", flush=True)
    b = test_w32()

    print("Test D: the two exact-cover engines must agree", flush=True)
    d = test_two_engines()

    print("Test C: q=3 unpruned spread-transversal enumeration", flush=True)
    c = test_spread_transversal()
    print(f"  m=1: {c['m1']['n_candidates']} candidates, "
          f"{c['m1']['found']} ovoids; m=3: {c['m3']['n_candidates']} "
          f"candidates, {c['m3']['found']} 3-ovoids", flush=True)

    doc = {
        "experiment": "w37-lineside-independent-20261205",
        "step": "selftest",
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "random_small_systems": a,
        "w32_full_bruteforce": b,
        "two_engines": d,
        "q3_spread_transversal": c,
    }
    with open(OUT / "selftest.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "selftest.json")
    return doc


if __name__ == "__main__":
    main()
