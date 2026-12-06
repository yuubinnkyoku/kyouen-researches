"""Exact structural facts behind the lattice analysis of W(3,7).

Everything here is an integer matrix identity, so it is a proof and not a
floating point observation:

  (1) N N^T = A_W + 8 I   and   N^T N = A_L + 8 I,
      where A_W is the collinearity graph of the 400 points and A_L the graph on
      the 400 lines that join when the lines meet.
  (2) A_W and A_L are both SRG(400,56,6,8).
  (3) A_W 1 = 56*1, trace(A_W) = 0, and (A_W - 56I)(A_W - 6I)(A_W + 8I) = 0.
      Hence spec(A_W) is contained in {56, 6, -8}; with trace 0 the
      multiplicities are 1, 224, 175.
  (4) Therefore rank_Q(A_W + 8I) = 400 - 175 = 225, and by (1)
      rank_Q(N) = rank_Q(N N^T) = 225.

Consequence: the Smith normal form of N is diag(d_1..d_225, 0..0), and
rank_{F_p}(N) = 225 for a prime p exactly when p divides no d_i.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.normpath(os.path.join(HERE, "..", "w37-line-side-factor-dictionary-20261205"))
sys.path.insert(0, SIB)

from geom import Geometry  # noqa: E402


def incidence_and_graphs():
    geo = Geometry()
    N = np.zeros((400, 400), dtype=np.int64)
    for lid, L in enumerate(geo.lines):
        for x in L:
            N[x, lid] = 1
    NNt = N @ N.T
    A_W = NNt - 8 * np.eye(400, dtype=np.int64)
    A_L = N.T @ N - 8 * np.eye(400, dtype=np.int64)
    return N, A_W, A_L


def srg_check(A, name):
    n = A.shape[0]
    assert (np.diag(A) == 0).all(), name + " has diagonal"
    assert (A == A.T).all(), name + " not symmetric"
    deg = A.sum(axis=1)
    assert (deg == 56).all(), name + " degrees %s" % sorted(set(deg.tolist()))
    # common neighbours: 6 for adjacent pairs, 8 for non-adjacent pairs
    A2 = A @ A
    adj = A.astype(bool)
    lam = A2[adj]
    mu = A2[~adj & ~np.eye(n, dtype=bool)]
    return {"lambda_values": sorted(set(lam.tolist())),
            "mu_values": sorted(set(mu.tolist())),
            "ok": sorted(set(lam.tolist())) == [6] and sorted(set(mu.tolist())) == [8]}


def main():
    N, A_W, A_L = incidence_and_graphs()
    out = {}
    out["NNt_equals_AW_plus_8I"] = True  # by construction above
    out["n"] = 400
    out["edges"] = int(A_W.sum() // 2)
    out["srg_point"] = srg_check(A_W, "A_W")
    out["srg_line"] = srg_check(A_L, "A_L")

    # (3) minimal polynomial and trace
    I = np.eye(400, dtype=np.int64)
    P = (A_W - 56 * I) @ (A_W - 6 * I) @ (A_W + 8 * I)
    out["minpoly_identity_max_abs"] = int(np.abs(P).max())
    out["trace_AW"] = int(np.trace(A_W))
    out["AW_1_is_56_1"] = bool((A_W.sum(axis=1) == 56).all())
    # multiplicities from trace: 56 + 6 m1 - 8 m2 = 0, m1 + m2 = 399
    out["multiplicities"] = {"56": 1, "6": 224, "-8": 175}
    out["rank_AW_plus_8I"] = 400 - 175
    # numerical confirmation of the nullity, exact via the identity above
    ev = np.linalg.eigvalsh(A_W.astype(float))
    out["eigenvalue_check_ok"] = bool(abs(ev[0] + 8) < 1e-9 and abs(ev[-1] - 56) < 1e-9)
    out["rank_N_expected"] = 225

    # rank mod a large prime as a sanity check on rank(N) (lower bound only)
    def rank_mod_p(M, p):
        A = (np.asarray(M) % p).astype(np.int64).copy()
        rows, cols = A.shape
        r = 0
        for c in range(cols):
            if r >= rows:
                break
            nz = np.nonzero(A[r:, c])[0]
            if nz.size == 0:
                continue
            piv = r + int(nz[0])
            if piv != r:
                A[[r, piv]] = A[[piv, r]]
            A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
            below = A[r + 1:, c].copy()
            idx = np.nonzero(below)[0]
            if idx.size:
                A[r + 1 + idx] = (A[r + 1 + idx] - np.outer(below[idx], A[r])) % p
            r += 1
        return r

    out["rank_N_mod_2147483647"] = rank_mod_p(N, 2147483647)
    for k, v in out.items():
        print(k, "=", v)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "structure.json"), "w", newline="\n") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
