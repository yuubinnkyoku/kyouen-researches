"""Numerical probe: multi-start Levenberg-Marquardt on the reduced systems.

With x = 3/8 + k, k in ker A (dim 175), the hierarchy reads
    H_d  <=>  A(k^{oj}) = c_j * 1   (j = 2..d),  c_2 = 15/8, c_3 = 15/32,
             c_4 = 285/512, ...
(these are the exact push-forwards of A x^{oj} = 3*1; A k = 0 is built in).

Calibration (as demanded by PROOF12 §4): the H_2 system is PROVABLY feasible
(4-ovoid ghost) and the H_3 system is PROVABLY feasible (PROOF13 §2), so a
correct solver must return residual ~1e-13 on those from *some* start; a run
that fails to do so proves nothing about infeasibility.

usage: python lm_probe.py d seconds nstarts
"""
import sys
import time

import numpy as np
from scipy.optimize import least_squares

import model

C = {2: 15.0 / 8, 3: 15.0 / 32, 4: 285.0 / 512}


def make_resid(A, K, d, v):
    def f(t):
        k = K @ t
        out = []
        kp = k.copy()
        for j in range(2, d + 1):
            kp = kp * k
            out.append(A @ kp - C[j] * np.ones(v))
        return np.concatenate(out)

    def jac(t):
        k = K @ t
        rows = []
        kp = k.copy()          # k^{oj-1}
        for j in range(2, d + 1):
            # d/dt of A (k^{oj}) = A diag(j k^{oj-1}) K
            rows.append(A @ (np.outer(j * kp, np.ones(1)) * K) if False else
                        A @ (j * kp[:, None] * K))
            kp = kp * k
        return np.vstack(rows)

    return f, jac


def main():
    d, secs, nstarts = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    n, lines = None, None
    import os
    HERE = os.path.dirname(os.path.abspath(__file__))
    SRC = os.path.join(os.path.dirname(HERE), "independent_m3_partitions")
    toks = open(os.path.join(SRC, "board_w37.txt"), encoding="utf-8").read().split()
    nv, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    lines = [vals[i * 8:(i + 1) * 8] for i in range(nl)]
    A = np.zeros((nl, nv))
    for li, L in enumerate(lines):
        A[li, L] = 1.0
    K, r = model.nullspace(A)
    print(f"board {nv}x{nl}, rank {r}, dim ker {K.shape[1]}, d={d}")
    f, jac = make_resid(A, K, d, nv)
    rng = np.random.default_rng(12345)
    best = []
    t0 = time.time()
    it = 0
    while time.time() - t0 < secs:
        it += 1
        if it == 1:
            # start from the (2,2,4) ghost: k = lam - 3/8 on each part
            parts, cur = [], None
            for line in open(os.path.join(SRC, "partition_2ovoids.txt"), encoding="utf-8"):
                line = line.strip()
                if line.startswith("#"):
                    if cur is not None:
                        parts.append(cur)
                    cur = []
                elif line:
                    cur.extend(int(t) for t in line.split())
            parts.append(cur)
            lam = np.array([-0.2126986388903273, 1.1348028554604472,
                            0.28894789171494006, 0.28894789171494006]) - 3.0 / 8
            k0 = np.zeros(nv)
            for i, pp in enumerate(parts):
                k0[pp] = lam[i]
            t = K.T @ k0
        else:
            t = rng.normal(size=K.shape[1]) * 0.3
        try:
            sol = least_squares(f, t, jac=jac, method="lm", max_nfev=400 * (K.shape[1] + 1),
                                ftol=1e-15, xtol=1e-15, gtol=1e-15)
        except Exception as e:  # noqa
            continue
        res = float(np.linalg.norm(f(sol.x)))
        best.append(res)
        if res < 1e-10:
            print(f"  start {it}: residual {res:.3e}  *** SOLVED ***")
            np.save(f"lm_d{d}_solution.npy", K @ sol.x)
            break
        if it % 10 == 0:
            print(f"  start {it}: best so far {min(best):.6e} (last {res:.6e})", flush=True)
    print(f"d={d}: {it} starts, best residual {min(best) if best else float('nan'):.6e} "
          f"in {time.time()-t0:.0f}s")
    with open(f"lm_d{d}.txt", "w", encoding="utf-8") as fh:
        fh.write(f"d={d} starts={it} best={min(best) if best else float('nan')}\n")


if __name__ == "__main__":
    main()
