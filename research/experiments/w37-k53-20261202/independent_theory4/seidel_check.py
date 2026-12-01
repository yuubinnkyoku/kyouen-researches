"""seidel_check.py -- the two-graph / Seidel / equiangular-lines formulation gives nothing.

For an m-ovoid S of W(3,q) with v = 1_S - (m/(q+1))1 in E_{-(q+1)}(Adj):
  * Seidel matrix Sigma = J - I - 2 Adj has spectrum
        (n-1-2q(q+1))^1, (1-2q)^{q(q+1)^2/2}, (2q+1)^{q(q^2+1)/2}
  * v is a (2q+1)-eigenvector of Sigma  (two-level, so a "two-graph" candidate)
  * switching w.r.t. S: D = I - 2P_S, Sigma^S = D Sigma D is SIMILAR to Sigma
    (D is orthogonal), and D v is again two-level with Sigma^S (D v) = (2q+1)(D v).
  So the Seidel/two-graph description is m-blind: same eigenvalue, same similarity
  class, same two-level shape.  No equiangular-line constraint appears.

Verified numerically for q = 3,5,7 on explicit m-ovoids (2-ovoid at q=3 and q=7,
3-ovoid at q=5).
"""
from __future__ import annotations

import json

import numpy as np

import twolevel as T


def seidel(q, m, x):
    pts, lines, A = T.board(q)
    n = A.shape[1]
    Adj = (A.T @ A - (q + 1) * np.eye(n, dtype=np.int64)).astype(float)
    J = np.ones((n, n))
    Sig = J - np.eye(n) - 2 * Adj
    ev = np.round(np.linalg.eigvalsh(Sig), 6)
    uniq, mult = np.unique(ev, return_counts=True)
    x = np.asarray(x, dtype=float)
    v = x - m / (q + 1)
    P = np.diag(x)                        # projection onto S (x is 0/1)
    D = np.eye(n) - 2 * P
    SigS = D @ Sig @ D
    Dv = D @ v
    res1 = np.abs(Sig @ v - (2 * q + 1) * v).max()
    res2 = np.abs(SigS @ Dv - (2 * q + 1) * Dv).max()
    ev2 = np.round(np.linalg.eigvalsh(SigS), 6)
    return dict(q=q, m=m, seidel_spectrum={str(e): int(c) for e, c in zip(uniq, mult)},
                expected={"n-1-2q(q+1)": int(n - 1 - 2 * q * (q + 1)),
                          "1-2q": 1 - 2 * q, "2q+1": 2 * q + 1},
                v_is_2q1_eigvec=float(res1),
                switched_v_is_2q1_eigvec=float(res2),
                switching_preserves_spectrum=bool(np.allclose(np.sort(ev), np.sort(ev2))),
                Dv_levels=sorted(set(np.round(Dv, 9).tolist())))


if __name__ == "__main__":
    pts, lines, A = T.board(3)
    x2 = json.load(open("m2_q3.json"))       # 0/1 vector of length 40 (written by `find`)
    assert len(x2) == 40, len(x2)
    x5 = json.load(open("m3_q5.json"))       # 0/1 vector of length 156
    assert len(x5) == 156, len(x5)
    x7 = [0] * 400
    for p in [int(t) for t in open(r"..\independent_m3_partitions\p1.txt").read().split()]:
        x7[p] = 1                            # p1.txt holds the 100 point *ids*
    out = [seidel(3, 2, x2), seidel(5, 3, x5), seidel(7, 2, x7)]
    for r in out:
        print(json.dumps(r, indent=1))
    json.dump(out, open("seidel_report.json", "w"), indent=1)
