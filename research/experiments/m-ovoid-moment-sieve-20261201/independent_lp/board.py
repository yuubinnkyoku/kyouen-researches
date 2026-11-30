"""Build W(3,7) point/line incidence and verify it.

W(3,7): points = 1-dim subspaces of F_7^4, lines = totally isotropic 2-subspaces,
with symplectic form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7).
"""
import itertools
import json

import numpy as np

Q = 7


def canon(v):
    """Canonical representative of a 1-dim subspace: first nonzero coord = 1."""
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero vector")


def build():
    pts = []
    seen = {}
    for v in itertools.product(range(Q), repeat=4):
        if not any(v):
            continue
        c = canon(v)
        if c not in seen:
            seen[c] = len(pts)
            pts.append(c)
    assert len(pts) == 400, len(pts)

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q

    # every point is isotropic (B is alternating)
    assert all(B(p, p) == 0 for p in pts)

    # lines: spans of {p, r} with B(p,r)=0 and p != r  (both isotropic => span totally isotropic)
    lines = set()
    for i in range(400):
        pi = pts[i]
        for j in range(i + 1, 400):
            if B(pi, pts[j]) == 0:
                pj = pts[j]
                sub = set()
                for a in range(Q):
                    for b in range(Q):
                        if a == 0 and b == 0:
                            continue
                        w = tuple((a * pi[k] + b * pj[k]) % Q for k in range(4))
                        sub.add(seen[canon(w)])
                assert len(sub) == 8, len(sub)
                lines.add(frozenset(sub))
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 400, len(lines)

    N = np.zeros((400, 400), dtype=np.int64)
    for li, L in enumerate(lines):
        for p in L:
            N[p, li] = 1

    # --- verification ---
    checks = {}
    checks["n_points"] = int(N.shape[0])
    checks["n_lines"] = int(N.shape[1])
    checks["row_sums_all_8"] = bool((N.sum(axis=1) == 8).all())   # 8 lines through each point
    checks["col_sums_all_8"] = bool((N.sum(axis=0) == 8).all())   # 8 points on each line
    checks["line_size_8"] = bool(all(len(L) == 8 for L in lines))
    checks["N_symmetric"] = bool((N == N.T).all())
    # polarity-free check: N @ 1 = 8 * 1
    checks["N1_eq_8"] = bool((N @ np.ones(400, dtype=np.int64) == 8).all())

    # collinearity graph = symplectic graph: should be SRG(400,56,6,8)
    A = np.zeros((400, 400), dtype=np.int64)
    for i in range(400):
        for j in range(400):
            if i != j and B(pts[i], pts[j]) == 0:
                A[i, j] = 1
    k = int(A.sum(axis=1)[0])
    checks["graph_k"] = k
    checks["graph_regular"] = bool((A.sum(axis=1) == k).all())
    # A^2 = k I + lambda A + mu (J - I - A)
    A2 = A @ A
    lam, mu = 6, 8
    pred = k * np.eye(400, dtype=np.int64) + lam * A + mu * (np.ones((400, 400), dtype=np.int64) - np.eye(400, dtype=np.int64) - A)
    checks["srg_400_56_6_8"] = bool((A2 == pred).all())
    # N N^T = 8 I + A   (two distinct points share a line iff collinear; 1 common line then)
    checks["NNT_eq_8I_plus_A"] = bool((N @ N.T == 8 * np.eye(400, dtype=np.int64) + A).all())

    # each collinear pair on exactly one line
    pair_counts = {}
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            pair_counts[(a, b)] = pair_counts.get((a, b), 0) + 1
    checks["collinear_pairs_unique"] = bool(all(v == 1 for v in pair_counts.values()))
    checks["n_collinear_pairs"] = len(pair_counts)
    checks["expected_collinear_pairs"] = 400 * 56 // 2

    # isotropic point pairs vs non-isotropic: 343 non-neighbours each
    checks["graph_nondegree"] = int(400 - 1 - k)
    return pts, lines, N, A, checks


if __name__ == "__main__":
    pts, lines, N, A, checks = build()
    checks["all_ok"] = bool(
        checks["n_points"] == 400
        and checks["n_lines"] == 400
        and checks["row_sums_all_8"]
        and checks["col_sums_all_8"]
        and checks["line_size_8"]
        and checks["srg_400_56_6_8"]
        and checks["NNT_eq_8I_plus_A"]
        and checks["collinear_pairs_unique"]
    )
    print(json.dumps(checks, indent=2, sort_keys=True))
