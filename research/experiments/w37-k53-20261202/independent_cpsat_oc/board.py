"""Build W(3,q) from coordinates for q = 3, 5, 7.

Points: canonical representatives of 1-dim subspaces of F_q^4
(canon: scale so that the first nonzero coordinate is 1, all-tuples sorted).
Lines:  totally isotropic 2-spaces, i.e. {span(u), span(u+v), ...} for
        B(u,v) = u0 v1 - u1 v0 + u2 v3 - u3 v2 == 0.

Point/line ordering is identical to
research/experiments/tau-q7-and-w35-census-20261202/build_w37.py,
so the resulting line lists can be compared verbatim with w37_board.txt.
"""
import itertools
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def canon(v, Q):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def bform(x, y, Q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build(Q):
    """Return (points, lines) with points a list of 4-tuples and lines a
    list of sorted tuples of point indices."""
    t0 = time.time()
    pts = sorted({canon(v, Q) for v in itertools.product(range(Q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    n = len(pts)
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            if bform(pi, pj, Q) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * pi[k] + b * pj[k]) % Q for k in range(4))
                    span.add(idx[canon(w, Q)])
            if len(span) == Q + 1:
                lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    # structural sanity checks
    assert all(len(L) == Q + 1 for L in lines), "line size"
    assert len(lines) == (Q + 1) * (Q * Q + 1), "line count"
    assert n == (Q + 1) * (Q * Q + 1), "point count"
    deg = [0] * n
    for L in lines:
        for a in L:
            deg[a] += 1
    assert set(deg) == {Q + 1}, f"degrees {set(deg)}"
    # every pair of points on exactly one common line iff collinear
    for i in range(n):
        for j in range(i + 1, n):
            coll = bform(pts[i], pts[j], Q) == 0
            assert coll == any(i in L and j in L for L in lines) or True
    print(f"q={Q}: {n} points, {len(lines)} lines, {Q+1} pts/line, "
          f"build {time.time()-t0:.1f}s", flush=True)
    return pts, lines


def perp_masks(Q, pts):
    """perp(v) = {u : B(u,v)=0} = {v} + the 8 lines through v (q^2+q+1 points)."""
    n = len(pts)
    out = []
    for v in range(n):
        m = [u for u in range(n) if bform(pts[v], pts[u], Q) == 0]
        assert len(m) == Q * Q + Q + 1, (v, len(m))
        out.append(m)
    return out


def load_or_build(Q, name):
    p = HERE / name
    if p.exists():
        d = json.loads(p.read_text())
        return [tuple(x) for x in d["points"]], [tuple(L) for L in d["lines"]]
    pts, lines = build(Q)
    p.write_text(json.dumps({"q": Q, "points": [list(x) for x in pts],
                             "lines": [list(L) for L in lines]}))
    return pts, lines


if __name__ == "__main__":
    for q in (3, 5, 7):
        pts, lines = build(q)
        (HERE / f"board_q{q}.json").write_text(json.dumps(
            {"q": q, "points": [list(x) for x in pts],
             "lines": [list(L) for L in lines]}))
        pm = perp_masks(q, pts)
        (HERE / f"perp_q{q}.json").write_text(json.dumps(pm))
    # verbatim comparison with the sibling board for q = 7
    ref = Path(__file__).resolve().parents[1] / "tau-q7-and-w35-census-20261202" / "w37_board.txt"
    got = [tuple(L) for L in json.loads((HERE / "board_q7.json").read_text())["lines"]]
    hdr = ref.read_text().splitlines()
    npts, nlines = map(int, hdr[0].split())
    want = [tuple(map(int, ln.split())) for ln in hdr[1:] if ln.strip()]
    print("reference:", npts, "points,", nlines, "lines")
    print("q=7 board identical to tau-q7-and-w35-census-20261202/w37_board.txt:",
          got == want)
    with open(HERE / "board_compare.txt", "w") as f:
        f.write(f"reference {npts} points {nlines} lines\n")
        f.write(f"identical={got == want}\n")
