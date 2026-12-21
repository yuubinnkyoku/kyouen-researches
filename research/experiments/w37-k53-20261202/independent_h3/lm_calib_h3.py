"""Calibration for PROOF13 §4.2: random-start LM on the PROVABLY FEASIBLE H_3.

H_3 is feasible (PROOF13 §2.3 gives an exact witness), so a correct optimiser
must be able to reach residual ~1e-13 on it from *some* start.  Here we start
from random points of ker A (no knowledge of the witness) to measure how hard
the feasible system is to find.  The H_4 runs use exactly the same code.
"""
import os
import time

import numpy as np
from scipy.optimize import least_squares

import model

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "independent_m3_partitions")


def board():
    toks = open(os.path.join(SRC, "board_w37.txt"), encoding="utf-8").read().split()
    nv, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    lines = [vals[i * 8:(i + 1) * 8] for i in range(nl)]
    A = np.zeros((nl, nv))
    for li, L in enumerate(lines):
        A[li, L] = 1.0
    return A


def main():
    A = board()
    nv = A.shape[1]
    K, _ = model.nullspace(A)
    d = K.shape[1]

    def f(t):
        k = K @ t
        return np.concatenate([A @ (k * k) - 15 / 8, A @ (k * k * k) - 15 / 32])

    rng = np.random.default_rng(7)
    best = []
    t0 = time.time()
    for it in range(15):
        sol = least_squares(f, rng.normal(size=d) * 0.3, method="lm",
                            max_nfev=200 * (d + 1), ftol=1e-15, xtol=1e-15, gtol=1e-15)
        r = float(np.linalg.norm(f(sol.x)))
        best.append(r)
        print(f"  start {it + 1}: {r:.4e}", flush=True)
    print(f"H_3 random starts={len(best)} best={min(best):.4e} in {time.time()-t0:.0f}s")
    with open(os.path.join(HERE, "lm_d3_random.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"H_3 random starts={len(best)} best={min(best):.6e}\n")


if __name__ == "__main__":
    main()
