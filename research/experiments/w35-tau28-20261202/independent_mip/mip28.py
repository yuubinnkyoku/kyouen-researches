"""Exact MIP (HiGHS through scipy.optimize.milp) for a 28-point blocking set in W(3,5).

Board: ../w35-close-k1-tau-20261201/independent_tau/board.txt  (156 156, then 156 lines of 6).
Nothing is imported from the sibling run except the board file itself.

Model, binary x_p (p = 0..155):
  (1) covering    sum_{p in L} x_p >= 1                      for all 156 lines
  (2) cardinality sum_p x_p = K
  (3) spread cut  sum_{p in L} x_p <= K - 25                 for all 156 lines
        PROOF.  Let S be a spread (26 pairwise disjoint lines covering all 156 points).
        A blocking K-set meets every line, so sum_{L in S} |C cap L| = K and each term >= 1,
        hence sum_{L in S} (|C cap L| - 1) = K - 26 and therefore |C cap L| <= K - 25 for
        L in S.  Every line of W(3,5) lies in some spread (verified in check_structure.py:
        the automorphism group is transitive on lines and a spread exists), so the bound
        holds for every line.  For K = 28 this is |C cap L| <= 3, i.e. no 4 collinear points.
        The 26 constraints of the constructed spread are included in (3) (they are among the
        156 lines), so they are not added twice.
  (4) pairs (optional)  y_{L,{p,q}} = [p,q in C] for the 2340 collinear pairs:
        y >= x_p + x_q - 1,  y <= x_p,  y <= x_q,   sum y = E = #collinear pairs of C,
        with  E_lo <= sum y <= E_hi.
        E_lo = 6K - 156 = X (always: C(k,2) >= k-1).
        E_hi is the identity bound, valid for BLOCKING K-sets:
            sum_x C(e(x),2) = 6*C(K,2) - 15*(156-K) - 36*X + 10*E      (exact, any set)
            sum_x C(e(x),2) = sum_{meeting L,L'} e_L e_L' + 6*(E - X)  (exact, any set)
            blocking => all e_L = k_L - 1 >= 0 => sum_meeting <= sum_{all pairs} e_L e_L'
                      = (X^2 - (2E - X))/2
            => E <= 18 for K = 28 (and E <= 36 for K = 29, E = 0 for K = 26).
        probe_identity.py verifies the exact identities numerically and that the inequality
        needs blocking (a non-blocking 28-set has E = 112).
  (5) profile (optional)  z_{L,j} in {0,1}, j = 1,2,3:
        sum_j z_{L,j} = 1,  sum_j j*z_{L,j} = sum_{p in L} x_p,  sum_L z_{L,3} <= 6.
        This encodes |C cap L| in {1,2,3} and t_3 = #{L : |C cap L| = 3} <= 6.  Under (3),
        E = X + t_3 = 12 + t_3, so t_3 <= 6 is exactly E <= 18.

Controls: K = 29 must be feasible, K = 26 (and K = 27) must be infeasible.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
BOARD = HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau" / "board.txt"
W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]


def read_board(path):
    toks = path.read_text(encoding="utf-8").split()
    npt, nln = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    assert len(vals) == nln * 6, (len(vals), nln)
    lines = [tuple(sorted(vals[i * 6:(i + 1) * 6])) for i in range(nln)]
    assert npt == 156 and nln == 156
    assert len(set(lines)) == 156
    assert all(len(set(L)) == 6 for L in lines)
    return npt, nln, lines


NPT, NLN, LINES = read_board(BOARD)


def spread():
    """Greedy exact cover of the 156 points by 26 pairwise disjoint lines."""
    used, S = set(), []
    for L in LINES:
        if not (set(L) & used):
            S.append(L)
            used |= set(L)
        if len(used) == NPT:
            break
    assert len(S) == 26 and len(used) == NPT, (len(S), len(used))
    assert all(len(set(a) & set(b)) == 0 for a, b in itertools.combinations(S, 2))
    assert sorted(p for L in S for p in L) == list(range(NPT))
    return S


SPREAD = spread()
PAIRS = [(li, p, q) for li, L in enumerate(LINES) for p, q in itertools.combinations(sorted(L), 2)]
assert len(PAIRS) == 2340


def identity_bound(K):
    """E_hi from the pair identity, valid for blocking K-sets."""
    X = 6 * K - 156
    # 6*C(K,2) + 10E - 180K + 21(156-K) = sum_meeting + 6(E - X),  sum_meeting <= (X^2-(2E-X))/2
    # 6C(K,2) + 10E - 180K + 21(156-K) <= (X^2 - 2E + X)/2 + 6E - 6X
    # multiply by 2:  12C + 20E - 360K + 42(156-K) <= X^2 - 2E + X + 12E - 12X
    #                 12C - 360K + 42(156-K) + 10E <= X^2 - 11X
    #                 10E <= X^2 - 11X - 12C(K,2) + 360K - 42(156-K)
    rhs = X * X - 11 * X - 12 * (K * (K - 1) // 2) + 360 * K - 42 * (156 - K)
    assert rhs % 10 == 0, rhs
    return rhs // 10


def build_model(K, pairs=False, profile=False, fix0=None):
    """Return (c, A, lo, hi, nvars, blocks) for the model. All vars are binary."""
    nv = NPT
    rows, cols, vals = [], [], []
    lo, hi = [], []
    nrow = 0

    def add_row(entries, l, h):
        nonlocal nrow
        for j, v in entries:
            rows.append(nrow)
            cols.append(j)
            vals.append(v)
        lo.append(l)
        hi.append(h)
        nrow += 1

    # (1) covering
    for L in LINES:
        add_row([(p, 1.0) for p in L], 1.0, np.inf)
    # (2) cardinality
    add_row([(p, 1.0) for p in range(NPT)], float(K), float(K))
    # (3) spread cut  |C cap L| <= K-25   (K=28 -> no 4 collinear)
    ub = float(K - 25)
    for L in LINES:
        add_row([(p, 1.0) for p in L], -np.inf, ub)
    # optional symmetry breaking: x_fix0 = 1 (group is transitive on points)
    if fix0 is not None:
        add_row([(fix0, 1.0)], 1.0, 1.0)

    blocks = ["cover", "card", "spread<=" + str(int(ub))]
    ylo = yhi = None
    if pairs:
        X = 6 * K - 156
        ylo, yhi = float(X), float(identity_bound(K))
        assert ylo <= yhi
        ybase = nv
        nv += len(PAIRS)
        for k, (li, p, q) in enumerate(PAIRS):
            y = ybase + k
            add_row([(y, 1.0), (p, -1.0), (q, -1.0)], -1.0, np.inf)   # y >= x_p+x_q-1
            add_row([(y, 1.0), (p, -1.0)], -np.inf, 0.0)              # y <= x_p
            add_row([(y, 1.0), (q, -1.0)], -np.inf, 0.0)              # y <= x_q
        add_row([(ybase + k, 1.0) for k in range(len(PAIRS))], ylo, yhi)
        blocks.append("pairs[%d<=E<=%d]" % (ylo, yhi))
    if profile:
        assert K == 28
        zbase = nv
        nv += 3 * NLN
        for li in range(NLN):
            z1, z2, z3 = (zbase + 3 * li + j - 1 for j in (1, 2, 3))
            add_row([(z1, 1.0), (z2, 1.0), (z3, 1.0)], 1.0, 1.0)
            add_row([(z1, 1.0), (z2, 2.0), (z3, 3.0)] + [(p, -1.0) for p in LINES[li]], 0.0, 0.0)
        add_row([(zbase + 3 * li + 2, 1.0) for li in range(NLN)], -np.inf, 6.0)
        blocks.append("profile t3<=6")
    A = coo_matrix((vals, (rows, cols)), shape=(nrow, nv)).tocsr()
    return np.zeros(nv), A, np.array(lo), np.array(hi), nv, blocks


def verify(pointset, K):
    S = set(pointset)
    k = [len(S & set(L)) for L in LINES]
    E = sum(v * (v - 1) // 2 for v in k)
    hist = {}
    for v in k:
        hist[v] = hist.get(v, 0) + 1
    return {
        "size": len(S),
        "size_ok": len(S) == K,
        "blocking": all(v >= 1 for v in k),
        "n_uncovered_lines": sum(1 for v in k if v == 0),
        "max_line_count": max(k),
        "E_collinear_pairs": E,
        "t3": hist.get(3, 0),
        "histogram": {str(a): b for a, b in sorted(hist.items())},
    }


def run(name, K, tl, pairs=False, profile=False, fix0=None):
    c, A, lo, hi, nv, blocks = build_model(K, pairs=pairs, profile=profile, fix0=fix0)
    t0 = time.time()
    res = milp(
        c=c,
        constraints=LinearConstraint(A, lo, hi),
        integrality=np.ones(nv),
        bounds=Bounds(0.0, 1.0),
        options={"time_limit": float(tl), "mip_rel_gap": 0.0, "disp": False},
    )
    secs = time.time() - t0
    out = {
        "name": name, "K": K, "time_limit": tl, "blocks": blocks,
        "nvars": int(nv), "nrows": int(A.shape[0]),
        "status": int(res.status), "message": str(res.message),
        "fun": None if res.fun is None else float(res.fun),
        "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
        "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
        "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap),
        "seconds": round(secs, 3),
        "scipy": scipy.__version__,
    }
    if res.x is not None:
        pts = [int(i) for i in range(NPT) if res.x[i] > 0.5]
        out["point_set"] = pts
        out["verification"] = verify(pts, K)
    # interpretation of HiGHS/scipy status codes
    out["verdict"] = {
        0: "optimal (feasible point found)",
        1: "time limit / iteration limit (no verdict)",
        2: "INFEASIBLE (proof: no such K-set exists)",
        3: "unbounded",
        4: "other error",
    }.get(out["status"], "unknown")
    (HERE / f"mip_{name}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    line = ("%-10s K=%2d  status=%d  %-28s %7.1fs  nodes=%s  dual=%s" % (
        name, K, out["status"], out["message"][:28], secs,
        out["mip_node_count"], out["mip_dual_bound"]))
    if "verification" in out:
        v = out["verification"]
        line += "  |C|=%d blocking=%s E=%d t3=%d hist=%s" % (
            v["size"], v["blocking"], v["E_collinear_pairs"], v["t3"], v["histogram"])
    print(line, flush=True)
    print("   blocks: %s" % (blocks,), flush=True)
    return out


SPECS = {
    "a": dict(K=28, pairs=False, profile=False, fix0=None),
    "b": dict(K=28, pairs=True, profile=False, fix0=None),
    "c": dict(K=28, pairs=True, profile=False, fix0=0),
    "d": dict(K=28, pairs=False, profile=True, fix0=None),
    "ctrl29": dict(K=29, pairs=False, profile=False, fix0=None),
    "ctrl29pairs": dict(K=29, pairs=True, profile=False, fix0=None),
    "ctrl27": dict(K=27, pairs=False, profile=False, fix0=None),
    "ctrl26": dict(K=26, pairs=False, profile=False, fix0=None),
}


def main():
    argv = sys.argv[1:]
    tl = 450.0
    if "--tl" in argv:
        i = argv.index("--tl")
        tl = float(argv[i + 1])
        del argv[i:i + 2]
    names = [n for arg in argv for n in arg.split(",") if n]
    if not names:
        names = list(SPECS)
    print("scipy %s numpy %s; board %s" % (scipy.__version__, np.__version__, BOARD), flush=True)
    print("spread: %d lines, %d points; E_hi(K=26,27,28,29) = %d,%d,%d,%d" % (
        len(SPREAD), len(set().union(*map(set, SPREAD))),
        identity_bound(26), identity_bound(27), identity_bound(28), identity_bound(29)), flush=True)
    for name in names:
        run(name, tl=tl, **SPECS[name])


if __name__ == "__main__":
    main()
