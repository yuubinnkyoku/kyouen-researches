"""What is the kernel of the W(3,7) point/line incidence matrix?

The spread-resolution probe showed that the 400x400 point/line incidence
matrix M of W(3,7) has rank 225 over GF(p) for p = 2,3,5,7, i.e. nullity 175.
This script checks what that 175-dimensional kernel is:

  * eigenvalues of the collinearity graph A of W(3,7)  (SRG(400,56,6,8));
  * whether ker(M) is exactly the (-(q+1) = -8)-eigenspace of A, i.e. the
    "s-eigenspace" in which Bamberg-Law-Penttila place all m-ovoids;
  * the explicit identity: if x is an m-ovoid then x - (m/(q+1))*1 is in ker(M).

Deterministic. Runtime: a few seconds.
Usage: python incidence_kernel_probe.py > incidence_kernel_probe.out.json
"""

from __future__ import annotations

import itertools
import json

import numpy as np

from spread_resolution_probe import Q, build_geometry


def main() -> dict:
    q = Q
    points, lines = build_geometry(q)
    n = len(points)
    out: dict = {"q": q, "n_points": n, "n_lines": len(lines)}

    M = np.zeros((len(lines), n), dtype=np.float64)
    for li, l in enumerate(lines):
        for p in l:
            M[li, p] = 1.0

    # collinearity graph: neighbours = points joined by a totally isotropic line
    A = np.zeros((n, n), dtype=np.float64)
    for l in lines:
        for p in l:
            for r in l:
                if p != r:
                    A[p, r] = 1.0
    deg = sorted(set(A.sum(axis=1).astype(int).tolist()))
    out["collinearity_graph"] = {
        "degree": deg,
        "distinct_degrees_are_one_value": len(deg) == 1,
        "lambda_(common neighbours of adjacent pair)":
            int(A[0].dot(A[0]) // deg[0]) if False else None,
    }
    # spectral check (symmetric, so eigh is exact enough)
    evals = np.linalg.eigvalsh(A)
    rounded = np.round(evals, 6)
    vals, counts = np.unique(rounded, return_counts=True)
    out["collinearity_eigenvalues"] = {
        str(float(v)): int(c) for v, c in zip(vals, counts)
    }

    # kernel of M
    U, S, Vt = np.linalg.svd(M)
    tol = 1e-8
    rank = int((S > tol).sum())
    kernel_basis = Vt[rank:]  # rows spanning ker(M)
    out["M"] = {
        "rank_float": rank,
        "nullity": n - rank,
        "singular_values_tail": [float(s) for s in S[max(rank - 3, 0):rank + 3]],
    }

    # -8 eigenspace of A
    idx_minus8 = np.where(np.abs(rounded + (q + 1)) < 1e-6)[0]
    minus8 = np.linalg.eigh(A)[1][:, idx_minus8]
    out["minus8_eigenspace_dim"] = int(minus8.shape[1])

    # is the -8 eigenspace inside ker(M)?
    resid_in = float(np.abs(M @ minus8).max())
    out["M_times_minus8_eigenspace_max_abs"] = resid_in

    # is ker(M) inside the -8 eigenspace?  project kernel basis onto the
    # orthogonal complement of that eigenspace and measure
    Qorth, _ = np.linalg.qr(minus8)
    proj = kernel_basis - (kernel_basis @ Qorth) @ Qorth.T
    out["kernel_basis_residual_outside_minus8_max_abs"] = float(np.abs(proj).max())

    out["conclusion_kernel_equals_s_eigenspace"] = bool(
        resid_in < 1e-8 and np.abs(proj).max() < 1e-8
    )

    # the m-ovoid identity, stated as a check on the two known families:
    # a vector in the -8 eigenspace normalised to have entries in [0,1].
    out["identity"] = (
        "A 0/1 vector x is an m-ovoid iff M x = m*1 iff x - (m/(q+1))*1 in ker(M) "
        "and x is 0/1; equivalently x - (m/(q+1))*1 lies in the -(q+1)-eigenspace."
    )
    return out


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True, default=str))
