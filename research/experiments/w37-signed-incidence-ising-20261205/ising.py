"""Signed-incidence (Ising) reformulation of m-ovoids, and a Gibbs search on it.

Exact equivalence
-----------------
Let A be the point-line incidence matrix of W(3,q) ((q+1)(q^2+1) points and the
same number of lines, each line on q+1 points, each point on q+1 lines), and put
y = 2x - 1 for a 0/1 vector x.  Then

    A x = m*1   <=>   A y = (2m - q - 1)*1

because A*1 = (q+1)*1.  So

    x is an m-ovoid of the points  <=>  y in {+-1}^V and  A^T y ... no:
    x is an m-ovoid of the points  <=>  y in {+-1}^V and  A y = c*1,  c = 2m-q-1
    x is an m-cover  (m-ovoid of the dual)
                                   <=>  y in {+-1}^V and  A^T y = c*1.

At the hemisystem value m = (q+1)/2 both constants vanish, so an m-ovoid is
*exactly* a +-1 vector in the kernel of the incidence matrix.  That is the
classical reason hemisystems are special, but written in the form used here it
also turns every m-ovoid question into a spin-glass feasibility problem:

    E(y) = sum_blocks ( sum_{i in block} y_i - c )^2 ,   minimise over {+-1}^n,

and E(y) = 0 iff the object exists.  For a single spin flip of y_j,

    Delta E_j = 4*deg_j - 4*y_j*W_j ,  W = B^T d ,  d = B y - c*1,

so a whole Gibbs sweep costs two sparse mat-vecs: one for d and one for W.
Everything below is plain floating point for speed, but any candidate is
re-verified in exact integer arithmetic before it is reported.

Usage
-----
    python ising.py <q> <m> <side> [seeds] [sweeps]

side is "point" (m-ovoid of the points) or "line" (m-cover = m-ovoid of Q(4,q)).
"""

import itertools
import json
import os
import sys
import time

import numpy as np
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
Q9DIR = os.path.join(HERE, "..", "q9-knuth-union-20261205")
sys.path.insert(0, os.path.abspath(Q9DIR))

import geom  # noqa: E402  (repo toolkit, already independently validated)


# ------------------------------------------------------------------ building


def std_form(F, q):
    """A non-degenerate alternating form on F_q^4 (any one gives the same W(3,q)).

    NOTE: field elements are packed base p, so -1 is F.neg_t[1] and NOT q-1
    when q is not prime (q=9 packs GF(9) as base-3 pairs).  Getting this wrong
    silently produces a degenerate form and a wrong line count.
    """
    m1 = F.neg_t[1]
    return [[0, 0, 0, 1], [0, 0, 1, 0], [0, m1, 0, 0], [m1, 0, 0, 0]]


def build(q):
    """Points, lines (as index lists) and the verified axioms of W(3,q)."""
    F = geom.field(q)
    A = std_form(F, q)
    add, mul, neg = F.add_t, F.mul_t, F.neg_t

    def det(M):
        k = len(M)
        if k == 1:
            return M[0][0]
        acc = 0
        for c in range(k):
            minor = [[M[r][cc] for cc in range(k) if cc != c] for r in range(1, k)]
            term = mul[M[0][c]][det(minor)]
            acc = add[acc][neg[term] if c % 2 else term]
        return acc

    d = det(A)
    assert d != 0, ("degenerate form", q, d)
    W = geom.build_W(q, A)
    pts, lines = W["pts"], W["lines"]
    n = len(pts)
    assert n == (q + 1) * (q * q + 1), (q, n)
    assert len(lines) == n, (len(lines), n)
    lines = [sorted(L) for L in lines]
    for L in lines:
        assert len(L) == q + 1
    per_point = [0] * n
    for L in lines:
        for p in L:
            per_point[p] += 1
    assert set(per_point) == {q + 1}
    return pts, lines, n


def incidence_blocks(q, lines, n, side):
    """Rows = blocks of the constraint system `sum_{i in block} y_i = c`.

    side == "point": blocks are the lines, spins are points  (y on points).
    side == "line" : blocks are the points, spins are lines (y on lines).
    Both give an n x n 0/1 matrix with q+1 ones per row and per column.
    """
    if side == "point":
        blocks = [list(L) for L in lines]
    else:
        blocks = [[] for _ in range(n)]
        for li, L in enumerate(lines):
            for p in L:
                blocks[p].append(li)
    B = np.zeros((len(blocks), n), dtype=np.float64)
    for i, blk in enumerate(blocks):
        for j in blk:
            B[i, j] = 1.0
    assert B.shape == (n, n)
    return B, blocks


# ---------------------------------------------------------------- annealing


def _energy(B, c, y):
    d = B @ y - c
    return float(d @ d)


def greedy(B, c, y):
    """Single-spin best-improvement descent to a local minimum of E."""
    colsum = B.sum(axis=0)
    e = _energy(B, c, y)
    y = y.copy()
    for _ in range(100 * len(y)):
        d = B @ y - c
        W = B.T @ d
        delta = 4.0 * (colsum - y * W)
        j = int(np.argmin(delta))
        if delta[j] >= -1e-9:
            break
        y[j] = -y[j]
        e += delta[j]
    return y, _energy(B, c, y)


def anneal(B, c, replicas=512, steps=8000, seed=0, Y0=None, T0=8.0, T1=0.4,
           reset_every=40):
    """Replica-parallel Gibbs annealing on the signed incidence system.

    `replicas` independent {+-1}^n configurations are advanced together, so each
    step is two dense mat-vecs and the whole population is updated at once.
    Every `reset_every` steps the worst half of the population is re-seeded from
    the incumbent: with a frustrated system, intensification matters much more
    than a single long cooling schedule.
    """
    rng = np.random.default_rng(seed)
    n = B.shape[1]
    colsum = np.asarray(B.sum(axis=0)).reshape(n, 1)   # blocks per spin
    Bs = csr_matrix(B)
    BsT = csr_matrix(B.T)
    if Y0 is None:
        Y = rng.choice(np.array([-1.0, 1.0]), size=(n, replicas))
    else:
        Y = np.repeat(Y0.reshape(n, 1), replicas, axis=1)
        if replicas > 1:                      # keep one exact copy of the seed
            kick = rng.random((n, replicas)) < 0.35
            Y = np.where(kick, -Y, Y)
            Y[:, 0] = Y0
    best_y, best_e = Y[:, 0].copy(), _energy(B, c, Y[:, 0])
    for t in range(steps):
        beta = (1.0 / T0) * ((1.0 / T1) / (1.0 / T0)) ** (t / max(1, steps - 1))
        D = Bs @ Y - c
        Wv = BsT @ D
        Delta = 4.0 * (colsum - Y * Wv)        # per-spin, per-replica
        e = np.einsum("ij,ij->j", D, D)
        j = int(np.argmin(e))
        if e[j] < best_e:
            best_e, best_y = float(e[j]), Y[:, j].copy()
            if best_e == 0.0:
                return best_y, 0.0
        i = 0                                  # cheap early exit on a dead step
        if not np.isfinite(Delta).all():
            raise FloatingPointError("non-finite delta")
        prob = 1.0 / (1.0 + np.exp(np.clip(beta * Delta, -60.0, 60.0)))
        flip = rng.random((n, replicas)) < prob
        Y = np.where(flip, -Y, Y)
        if t % reset_every == reset_every - 1:
            D = Bs @ Y - c
            e = np.einsum("ij,ij->j", D, D)
            keep = best_y.reshape(n, 1)
            bad = e > (0.5 * best_e if best_e > 0 else 0.0)
            if bad.any():
                Y[:, bad] = np.repeat(keep, int(bad.sum()), axis=1)
                kick = rng.random((n, int(bad.sum()))) < 0.2
                Y[:, bad] = np.where(kick, -Y[:, bad], Y[:, bad])
                Y[:, 0] = best_y
    y, e = best_y, best_e
    y, e = greedy(B, c, y)
    if e < best_e:
        best_e, best_y = e, y
    return best_y, best_e


# --------------------------------------------------------------- exact check


def exact_check(B, blocks, c, y):
    """Re-verify sum_{i in block} y_i == c in integer arithmetic."""
    yi = [int(v) for v in y]
    assert set(yi) <= {-1, 1}
    bad = []
    for i, blk in enumerate(blocks):
        s = sum(yi[j] for j in blk)
        if s != c:
            bad.append((i, s))
    return bad


def decode(y):
    return [i for i, v in enumerate(y) if v > 0]


def verify_object(q, m, side, chosen, lines, n):
    """Check the definition directly: every block meets the object in exactly m."""
    if side == "point":
        deg = [0] * len(lines)
        for p in chosen:
            for li, L in enumerate(lines):
                if p in L:
                    deg[li] += 1
        hist = {}
        for v in deg:
            hist[v] = hist.get(v, 0) + 1
        return hist == {m: len(lines)}, hist, len(chosen)
    deg = [0] * n
    for li in chosen:
        for p in lines[li]:
            deg[p] += 1
    hist = {}
    for v in deg:
        hist[v] = hist.get(v, 0) + 1
    return hist == {m: n}, hist, len(chosen)


# --------------------------------------------------------------------- main


def run(q, m, side, seeds=(0,), sweeps=8000):
    t0 = time.time()
    pts, lines, n = build(q)
    B, blocks = incidence_blocks(q, lines, n, side)
    c = 2 * m - (q + 1)
    rec = {
        "q": q,
        "m": m,
        "side": side,
        "hemisystem_value": (q + 1) / 2,
        "c": c,
        "n_spins": n,
        "n_blocks": len(blocks),
        "sweeps": sweeps,
        "target_size": m * (q * q + 1),
        "attempts": [],
    }
    found = None
    for sd in seeds:
        y, e = anneal(B, c, steps=sweeps, seed=sd)
        bad = exact_check(B, blocks, c, y)
        rec["attempts"].append(
            {
                "seed": sd,
                "energy": round(e, 6),
                "exact_violations": len(bad),
                "worst_deficit": max([abs(s - c) for _, s in bad], default=0),
            }
        )
        if not bad:
            found = y
            break
    if found is not None:
        chosen = decode(found)
        ok, hist, size = verify_object(q, m, side, chosen, lines, n)
        rec["solution"] = {
            "size": size,
            "size_expected": m * (q * q + 1),
            "histogram": {str(k): v for k, v in sorted(hist.items())},
            "verified": bool(ok),
            "chosen": chosen,
        }
        rec["found"] = bool(ok)
    else:
        rec["found"] = False
        rec["best_energy_seen"] = min(a["energy"] for a in rec["attempts"])
    rec["wall_s"] = round(time.time() - t0, 2)
    return rec


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    q, m, side = int(argv[1]), int(argv[2]), argv[3]
    seeds = tuple(range(int(argv[4]))) if len(argv) > 4 else (0,)
    sweeps = int(argv[5]) if len(argv) > 5 else 4000
    rec = run(q, m, side, seeds=seeds, sweeps=sweeps)
    os.makedirs(OUT, exist_ok=True)
    tag = f"ising_q{q}_m{m}_{side}"
    with open(os.path.join(OUT, tag + ".json"), "w") as fh:
        json.dump(rec, fh, indent=1)
    short = {k: v for k, v in rec.items() if k != "solution"}
    if "solution" in rec:
        short["solution"] = {k: v for k, v in rec["solution"].items() if k != "chosen"}
    print(json.dumps(short, indent=1))
    return 0 if rec["found"] else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
