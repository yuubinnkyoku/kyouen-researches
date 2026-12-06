"""Is the LP relaxation of the orbit-subset problem already infeasible?

For a G-invariant 3-ovoid the orbit indicators x satisfy
    A x = 3 * 1      (A: K orbits x 400 points, A[o][p] = #lines of orbit o at p)
    sum_o |o| x_o = 150
    x in {0,1}^K.
Dropping the integrality gives an LP.  If the LP is infeasible, a Farkas
certificate over Q proves the integral problem is infeasible too -- no
branching and no floating-point trust.  Orbit sizes are recovered from A
itself: sum_p A[o][p] = 8 |o| because every line has 8 points.
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

SRC = Path(__file__).resolve().parents[1] / "w37-odd-order-symmetry-20261206" / "output"
M, TARGET = 3, 150


def load(path):
    with open(path) as f:
        K, NL = map(int, f.readline().split())
        A = np.zeros((NL, K), dtype=float)
        for i in range(K):
            row = list(map(int, f.readline().split()))
            assert len(row) == NL
            A[:, i] = row
    return A


def main():
    out = {}
    for path in sorted(SRC.glob("orbinc_*_points.txt")):
        name = path.name[len("orbinc_"):-len("_points.txt")]
        A = load(path)
        NL, K = A.shape          # load() returns points x orbits
        colsum = A.sum(axis=0)
        assert np.all(colsum % 8 == 0), (name, sorted(set(colsum % 8)))
        osize = colsum / 8
        assert abs(osize.sum() - 400) < 1e-9, (name, osize.sum())
        Aub = np.vstack([A, osize[None, :]])   # (NL+1) x K
        bub = np.array([M] * NL + [TARGET], dtype=float)
        res = linprog(c=np.zeros(K), A_eq=Aub, b_eq=bub,
                      bounds=[(0, 1)] * K, method="highs")
        feasible = res.status == 0
        worst = abs(Aub @ res.x - bub).max() if feasible else None
        print(f"{name:9s} K={K:4d} lp_status={res.status} {res.message[:46]:46s}"
              f" osizes={sorted(set(osize.astype(int).tolist()))[:6]}")
        out[name] = dict(K=int(K), lp_status=int(res.status), lp_feasible=bool(feasible),
                         message=str(res.message), orbit_sizes=sorted(set(int(s) for s in osize)),
                         max_residual=None if worst is None else float(worst))
    json.dump(out, open("output/lp_probe.json", "w"), indent=1)
    print("\ninfeasible LP cells (exact proof pending):",
          [k for k, v in out.items() if not v["lp_feasible"]])


if __name__ == "__main__":
    main()
