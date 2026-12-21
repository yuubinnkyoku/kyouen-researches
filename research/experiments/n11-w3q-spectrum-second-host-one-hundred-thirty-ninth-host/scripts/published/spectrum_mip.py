"""Exact (m, side) cells for the m-ovoid / m-cover spectrum of W(3,q).

Geometry
--------
W(3,q) is the polar space of the alternating form
    <x,y> = x1*y2 - x2*y1 + x3*y4 - x4*y3
on F_q^4.  Points are the 1-spaces, lines the totally isotropic 2-spaces; the
number of points and of lines is n = (q^2+1)(q+1), with q+1 points per line and
q+1 lines per point: the generalized quadrangle GQ(q,q).

Both sides are the same integer problem
    N x = m * 1,   x in {0,1}^n
read on different margins:

* point side -- x indexed by points, rows = lines: every line carries exactly m
  points (an m-ovoid).  At q = 7, m = 3 is Q9.1.
* line side -- x indexed by lines, rows = points: every point carries exactly m
  lines (an m-cover).  By the W/Q duality an m-cover of W(3,q) is an m-ovoid of
  Q(4,q) (K1692 verifies that dictionary in both directions with real objects:
  the FMX 3-ovoid of Q(4,7) and the 3-cover of W(3,7)), so the line side at q is
  the q-row of BLP Table 1, which tabulates m-ovoids of Q(4,q).

Verdicts
--------
* `optimal` -- a witness is returned and re-verified from coordinates here, so
  every feasibility verdict is self-contained and independent of the solver.
* `timeout` -- carries no information about existence.
* `infeasible` -- HiGHS' exhausted branch-and-bound, in floating point.  A
  computational result, not a proof; at q = 3 the smallest cases are small enough
  to be cross-checked by the independent exhaustive search in `dfs_census.py`.

Symmetry breaking
-----------------
tau_a(x) = x + <x,a>a preserves <,> for every a (mixed terms cancel because
<a,y> = -<y,a>, and <a,a> = 0), so each is an automorphism of W(3,q); with a
ranging over all projective directions they are all the symplectic transvections
and generate Sp(4,q).  `transvection_orbits` confirms transitivity numerically on
both sides, which is what makes "object 0 of the unknown side is chosen" a WLOG.
"""

import argparse
import itertools
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

Q = 7  # replaced by --q


def canon(v, q):
    """Canonical representative of the 1-space of v (first nonzero coordinate 1)."""
    for x in v:
        if x % q:
            inv = pow(int(x), q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError("zero vector")


def bilin(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build(q):
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    n = (q * q + 1) * (q + 1)
    assert len(pts) == n, (len(pts), n)
    idx = {p: i for i, p in enumerate(pts)}

    found = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if bilin(p, r, q):
                continue
            on = set()
            for a, b in itertools.product(range(q), repeat=2):
                if a or b:
                    on.add(idx[canon(tuple((a * p[k] + b * r[k]) % q for k in range(4)), q)])
            assert len(on) == q + 1, len(on)
            found.add(frozenset(on))
    lines = sorted(found, key=sorted)
    assert len(lines) == n, (len(lines), n)

    N = np.zeros((n, n), dtype=np.int8)  # rows = lines, cols = points
    for li, s in enumerate(lines):
        for p in s:
            N[li, p] = 1

    # GQ(q,q): q+1 points per line and lines per point; two points on at most one
    # common line; two lines meeting in at most one point.
    assert N.sum(1).tolist() == [q + 1] * n
    assert N.sum(0).tolist() == [q + 1] * n
    NN = N.astype(np.int32) @ N.astype(np.int32).T
    assert set(np.diag(NN).tolist()) == {q + 1}
    off = NN[~np.eye(n, dtype=bool)]
    assert set(off.tolist()) <= {0, 1}
    assert int((off == 1).sum()) == n * (q + 1) * q
    return pts, lines, N


def transvection_orbits(pts, lines, q):
    """Orbit sizes of the transvection group on points and on lines of W(3,q)."""
    dirs = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    assert len(dirs) == (q ** 4 - 1) // (q - 1)
    pos = {p: i for i, p in enumerate(pts)}

    perms = []
    for a in dirs:
        perm = []
        for x in pts:
            c = bilin(x, a, q)
            perm.append(pos[canon(tuple((x[k] + c * a[k]) % q for k in range(4)), q)])
        perms.append(perm)

    seen, front = {0}, [0]
    while front:
        nxt = []
        for x in front:
            for perm in perms:
                y = perm[x]
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
    p_orbit = len(seen)

    l0 = frozenset(lines[0])
    seen, front = {l0}, [l0]
    while front:
        nxt = []
        for s in front:
            for perm in perms:
                y = frozenset(perm[i] for i in s)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        front = nxt
    return p_orbit, len(seen)


def feasible(A, m, seconds, fix_first=False):
    """Solve A x = m*1 (plus x[0] = 1 when fix_first) with x binary."""
    rows = A.shape[0]
    lo = np.full(rows, float(m))
    hi = np.full(rows, float(m))
    A = A.astype(float)
    if fix_first:
        A = np.vstack([A, np.eye(1, A.shape[1], 0)])
        lo = np.append(lo, 1.0)
        hi = np.append(hi, 1.0)
    res = milp(c=np.zeros(A.shape[1]),
               constraints=[LinearConstraint(csr_matrix(A), lo, hi)],
               integrality=np.ones(A.shape[1]),
               bounds=Bounds(0, 1),
               options={"time_limit": float(seconds), "presolve": True})
    status = int(res.status)
    name = {0: "optimal", 1: "timeout", 2: "infeasible",
            3: "unbounded", 4: "other"}.get(status, str(status))
    wit = None
    if res.x is not None and status in (0, 1):
        x = np.round(np.asarray(res.x)).astype(int)
        target = np.concatenate([np.full(rows, m), [1.0] if fix_first else []])
        if np.array_equal(A @ x, target):
            wit = [int(i) for i in np.nonzero(x)[0]]
    return name, str(res.message), wit


def histogram(other_sets, chosen):
    h = {}
    for s in other_sets:
        k = len(s & chosen)
        h[str(k)] = h.get(str(k), 0) + 1
    return dict(sorted(h.items(), key=lambda kv: int(kv[0])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--time-limit", type=float, default=120.0)
    ap.add_argument("--sides", default="point,line")
    ap.add_argument("--ms", default="1,2,3,4,5,6,7")
    ap.add_argument("--symmetry-break", action="store_true", default=False)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    q = args.q
    t0 = time.time()
    pts, lines, N = build(q)
    n = N.shape[0]
    print(f"built W(3,{q}): {n} points, {n} lines, GQ({q},{q}) verified"
          f"  [{time.time()-t0:.1f}s]", flush=True)

    point_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
    line_sets = [set(np.nonzero(N[l])[0].tolist()) for l in range(n)]
    assert all(len(s) == q + 1 for s in point_sets + line_sets)

    p_orbit, l_orbit = transvection_orbits(pts, lines, q)
    print(f"transvection orbits: points {p_orbit}/{n}, lines {l_orbit}/{n}", flush=True)

    if args.selftest:
        print(json.dumps({"q": q, "n": n, "point_orbit": p_orbit, "line_orbit": l_orbit}))
        return

    results = {}
    for side in args.sides.split(","):
        trans = (p_orbit if side == "point" else l_orbit) == n
        A = N if side == "point" else N.T          # rows = the constrained side
        other = line_sets if side == "point" else point_sets
        for m in [int(x) for x in args.ms.split(",")]:
            if not 0 <= m <= q + 1:
                continue
            fix = bool(args.symmetry_break and trans)
            t1 = time.time()
            name, msg, wit = feasible(A, m, args.time_limit, fix_first=fix)
            dt = time.time() - t1
            rec = {"side": side, "m": m, "status": name, "message": msg,
                   "seconds": round(dt, 1), "fixed_first": fix}
            if wit is not None:
                chosen = set(wit)
                h = histogram(other, chosen)
                rec.update(witness_size=len(wit), histogram=h,
                           witness_ok=h == {str(m): n})
                rec["witness"] = wit
            results[f"{side}_m{m}"] = rec
            print(f"{side:5s} m={m}: {name:10s} {dt:7.1f}s "
                  f"size={rec.get('witness_size')} ok={rec.get('witness_ok')}", flush=True)

    payload = {
        "q": q, "n": n,
        "form": "<x,y> = x1*y2 - x2*y1 + x3*y4 - x4*y3",
        "transvection_point_orbit": p_orbit,
        "transvection_line_orbit": l_orbit,
        "time_limit_s": args.time_limit,
        "symmetry_break": bool(args.symmetry_break),
        "results": results,
        "elapsed_s": round(time.time() - t0, 1),
    }
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(payload, indent=1))
    print(json.dumps({k: v["status"] for k, v in results.items()}))
    return payload


if __name__ == "__main__":
    main()
