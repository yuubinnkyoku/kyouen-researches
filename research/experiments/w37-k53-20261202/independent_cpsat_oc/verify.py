"""Independent verification of a claimed m-ovoid of W(3,q).

Usage:  python verify.py --q 7 --m 3 --points FILE.json
FILE.json is either {"points": [...]} or a bare list of point indices.

Everything (points, ordering, lines) is rebuilt from the coordinates by an
independent code path, so an error in the board cache cannot hide a wrong claim.
Checks: distinctness, in range, size = m(q^2+1), and |S cap L| = m on *all*
q^3+q^2+q+1 lines.
"""
import argparse
import itertools
import json
from pathlib import Path


def canon(v, Q):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def B(x, y, Q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def rebuild(q):
    P = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(P)}
    n = len(P)
    lidx = set()
    for i in range(n):
        for j in range(i + 1, n):
            if B(P[i], P[j], q) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * P[i][k] + b * P[j][k]) % q for k in range(4))
                    span.add(idx[canon(w, q)])
            if len(span) == q + 1:
                lidx.add(tuple(sorted(span)))
    return P, sorted(lidx)


def verify(q, m, pts_idx, verbose=True):
    P, lines = rebuild(q)
    n = len(P)
    S = set(pts_idx)
    rep = {
        "q": q, "m": m, "n_points": len(pts_idx), "n_distinct": len(S),
        "distinct": len(S) == len(pts_idx),
        "expected_size": m * (q * q + 1),
        "size_ok": len(S) == m * (q * q + 1),
        "in_range": all(0 <= u < n for u in S),
        "n_points_board": n, "n_lines": len(lines),
    }
    hist = {}
    bad = []
    for L in lines:
        k = len(S.intersection(L))
        hist[k] = hist.get(k, 0) + 1
        if k != m:
            bad.append([list(L), k])
    rep["line_sums"] = dict(sorted(hist.items()))
    rep["n_bad_lines"] = len(bad)
    rep["bad_examples"] = bad[:5]
    rep["IS_m_ovoid"] = bool(len(bad) == 0 and rep["size_ok"] and rep["distinct"]
                             and rep["in_range"])
    if verbose:
        print(json.dumps({k: v for k, v in rep.items() if k != "bad_examples"}))
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--points", required=True)
    a = ap.parse_args()
    d = json.loads(Path(a.points).read_text())
    pts = d["points"] if isinstance(d, dict) else d
    verify(a.q, a.m, pts)
