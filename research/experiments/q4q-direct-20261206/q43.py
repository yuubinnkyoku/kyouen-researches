"""Q(4,q) built directly from the parabolic quadric -- not via duality.

Every m-ovoid count in this repo so far was obtained on the *line side* of W(3,q)
(K1687, K1717, K1731, K1732).  That is legitimate only through the classical
duality W(3,q)^D ~ Q(4,q) for odd q, which had never been checked on an
independently constructed Q.  This script builds Q from the quadric alone:

  Q(x) = x0*x1 + x2*x3 + x4^2 over F_q,  B(x,y) = Q(x+y) - Q(x) - Q(y),
  points = singular 1-spaces, lines = totally singular 2-spaces
  (span(p,r) with B(p,r) = 0 -- then Q(ap+br) = 0 identically).

Consequences checked here, all without reference to W:

  * |points| = |lines| = (q+1)(q^2+1) and the GQ(q,q) axioms;
  * the exact m-ovoid counts of Q(4,q) for m = 1..q;
  * the *transpose* of the same incidence matrix is the dual GQ, so reading the
    matrix the other way gives the m-ovoid counts of W(3,q).  For odd q that dual
    is W(3,q) by the classical duality, so the two readings of one 40x40 matrix
    must give different answers -- 36/324/36 versus 0/432/0 at q = 3.

The last point is the one that matters methodologically: it converts "we know
Q(4,q) through W(3,q)" from an imported theorem into a computation on one matrix.
"""

import argparse
import json
import itertools
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
REPO = HERE.parent.parent.parent
sys.path.insert(0, str(REPO / "research/experiments/w3q-both-sides-spectrum-20261206"))

import enumerate_exact as E  # noqa: E402
import spectrum_mip as S  # noqa: E402

OUT = HERE / "output"


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError("zero vector")


def qform(x, q):
    return (x[0] * x[1] + x[2] * x[3] + x[4] * x[4]) % q


def polar(x, y, q):
    """B(x,y) = Q(x+y) - Q(x) - Q(y), so that Q(ax+by) = a^2Q(x)+b^2Q(y)+abB."""
    s = tuple((a + b) % q for a, b in zip(x, y))
    return (qform(s, q) - qform(x, q) - qform(y, q)) % q


def build_quadric(q):
    """The polar space Q(4,q): returns (points, lines, N) with rows = lines."""
    assert q % 2 == 1 and q >= 3, "this model needs odd q (division by 2 in B)"
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=5)
                  if any(v) and qform(v, q) == 0})
    n = (q + 1) * (q * q + 1)
    assert len(pts) == n, (len(pts), n)
    idx = {p: i for i, p in enumerate(pts)}

    found = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if polar(p, r, q):
                continue
            on = set()
            for a, b in itertools.product(range(q), repeat=2):
                if a or b:
                    on.add(idx[canon(tuple((a * p[k] + b * r[k]) % q
                                          for k in range(5)), q)])
            assert len(on) == q + 1, len(on)
            found.add(frozenset(on))
    lines = sorted(found, key=sorted)
    assert len(lines) == n, (len(lines), n)

    N = np.zeros((n, n), dtype=np.int8)  # rows = lines, cols = points
    for li, s in enumerate(lines):
        for p in s:
            N[li, p] = 1

    # GQ(q,q): q+1 points on a line, q+1 lines through a point, and two points
    # share at most one line (equivalently two lines meet in at most one point).
    assert N.sum(1).tolist() == [q + 1] * n, "line size"
    assert N.sum(0).tolist() == [q + 1] * n, "point degree"
    NN = N.astype(np.int32) @ N.astype(np.int32).T
    assert set(np.diag(NN).tolist()) == {q + 1}
    off = NN[~np.eye(n, dtype=bool)]
    assert set(off.tolist()) <= {0, 1}, "two lines meet twice"
    assert int((off == 1).sum()) == n * (q + 1) * q, int((off == 1).sum())

    # GQ axiom (point-line form): a point off a line is collinear with exactly one
    # point of that line.  (The point-point form is "t+1 common neighbours", i.e.
    # the SRG parameter mu = q+1 -- checked in srg_check below, not here.)
    A = N.T.astype(np.int32) @ N.astype(np.int32)  # point collinearity, counts
    A = np.where(A > 0, 1, 0)
    np.fill_diagonal(A, 0)
    for p in range(n):
        for li, s in enumerate(lines):
            if p in s:
                continue
            assert A[p, list(s)].sum() == 1, (p, li, int(A[p, list(s)].sum()))
    # two points on at most one common line, and two lines through at most one
    # common point
    P2 = N.astype(np.int32).T @ N.astype(np.int32)
    assert set(P2[~np.eye(n, dtype=bool)].tolist()) <= {0, 1}
    return pts, lines, N


def collinearity_graph(N):
    """0/1 collinearity graph of a GQ incidence matrix (rows = lines, cols = points)."""
    A = N.T.astype(np.int32) @ N.astype(np.int32)
    A = np.where(A > 0, 1, 0)
    np.fill_diagonal(A, 0)
    return A


def srg_check(A, k, lam, mu):
    """Verify the strong-regularity parameters, then return the eigenvalues."""
    n = A.shape[0]
    assert A.sum(1).tolist() == [k] * n, "not k-regular"
    assert (np.diag(A) == 0).all(), "loops"
    A2 = A.astype(np.int32) @ A.astype(np.int32)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            want = lam if A[i, j] else mu
            assert A2[i, j] == want, (i, j, int(A2[i, j]), want)
    ev = np.linalg.eigvalsh(A.astype(float))
    return sorted((round(float(x), 6) for x in ev), reverse=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=3)
    ap.add_argument("--cap", type=int, default=3 * 10 ** 6)
    ap.add_argument("--skip-dual", action="store_true")
    ap.add_argument("--ms", default="", help="comma list of m, default 1..q")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    q = args.q

    pts, lines, N = build_quadric(q)
    n = len(pts)
    print(f"Q(4,{q}) direct from the quadric: {n} points, {len(lines)} lines", flush=True)

    wpts, wlines, NW = S.build(q)  # W(3,q) for comparison, rows = lines
    assert NW.shape == N.shape

    # Both GQs have collinearity graph SRG((q+1)(q^2+1), (q+1)q, q-1, q+1) at q=3:
    # SRG(40,12,2,4).  So the spectra MUST agree and carry no information; the
    # ovoid counts below are what separates the two geometries.
    spec_q = srg_check(collinearity_graph(N), (q + 1) * q, q - 1, q + 1)
    spec_dual = srg_check(collinearity_graph(N.T), (q + 1) * q, q - 1, q + 1)
    spec_w = srg_check(collinearity_graph(NW), (q + 1) * q, q - 1, q + 1)
    print("Q(4,q) collinearity graph is SRG:", True)
    print("spectra all equal (Q / dual / W):",
          spec_q == spec_dual == spec_w, spec_q, flush=True)

    payload = {
        "q": q,
        "geometry": "Q(4,q) built from the parabolic quadric (not via duality)",
        "n_points": n,
        "n_lines": len(lines),
        "spectra_all_equal": spec_q == spec_dual == spec_w,
        "spectrum": spec_q,
        "sides": {},
    }

    # Reading 1: the direct Q(4,q) -- objects = points, constraints = lines.
    # Reading 2: the transpose, i.e. the dual GQ, which must be W(3,q).
    ms = [int(x) for x in args.ms.split(",") if x.strip()] or list(range(1, q + 1))
    readings = [("Q_direct", N)] if args.skip_dual else         [("Q_direct", N), ("dual_of_Q", N.T.copy())]
    for tag, mat in readings:
        for m in ms:
            found, total, capped, nodes = E.enumerate_side(q, mat, m, "point", args.cap)
            # independent re-verification against the constraints of this reading
            consts = [set(np.nonzero(mat[r])[0].tolist()) for r in range(n)]
            for sol in found[:500]:
                for s in consts:
                    assert len(s & sol) == m, (tag, m, len(s & sol))
            print(f"{tag:10s} m={m}: count={total} capped={capped} nodes={nodes}",
                  flush=True)
            payload["sides"][f"{tag}_m{m}"] = {
                "count": total, "capped": capped, "nodes": nodes,
                "examples": [sorted(s) for s in sorted(found, key=sorted)[:3]],
            }

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(payload, indent=1))
    print(json.dumps({k: v["count"] for k, v in payload["sides"].items()}))


if __name__ == "__main__":
    main()
