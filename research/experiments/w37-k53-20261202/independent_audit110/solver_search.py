"""Claim 2, part 2: can a solver find a NON-0/1 solution of H_4 with A x = 3*1?

The identity forces 0 = sum_p x_p^2 (x_p-1)^2 whenever H_4 holds, so every H_4
solution with A x = 3*1 must be 0/1.  Designed search: minimise the (explicitly
non-negative) SOS functional over the affine space {A x = 3*1} by projected
gradient descent from many random starts, and also run a plain Newton/least
squares on the 4-moment system.  Report whether anything non-0/1 is found.
"""
import json
import numpy as np
from scipy.linalg import null_space
from wk import W3

out = {}
for q in (5, 7):
    G = W3(q)
    A = G.A.astype(float)
    n = G.n
    b = 3.0 * np.ones(A.shape[0])
    x0, *_ = np.linalg.lstsq(A, b, rcond=None)
    print(f"\n== q={q}: ||A x0 - 3||inf = {np.max(np.abs(A @ x0 - b)):.2e}")
    N = null_space(A)
    print(f"   affine solution space: particular + kernel, dim = {N.shape[1]}")
    rng = np.random.default_rng(0)

    def f(x):
        return float(np.sum(x ** 2 * (x - 1) ** 2))

    def grad(x):
        return 2 * x * (x - 1) * (2 * x - 1)

    best = (np.inf, None)
    nonbinary = 0
    trials = 40
    for t in range(trials):
        y = rng.normal(0, 0.6, N.shape[1])
        m = np.zeros_like(y)
        v = np.zeros_like(y)
        lr = 0.05
        for it in range(1500):
            x = x0 + N @ y
            g = N.T @ grad(x)
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            y = y - lr * (m / (1 - 0.9 ** (it + 1))) / (np.sqrt(v / (1 - 0.999 ** (it + 1))) + 1e-12)
            if np.max(np.abs(g)) < 1e-12:
                break
        x = x0 + N @ y
        fx = f(x)
        dev = float(np.max(np.abs(A @ x - b)))
        if fx < best[0]:
            best = (fx, x)
        # a minimiser is "non-binary" if some coordinate is far from {0,1}
        db = float(np.min(np.abs(np.stack([x, x - 1])), axis=0).max())
        if fx < 1e-10 and db > 1e-6:
            nonbinary += 1
        if t < 3 or (fx < 1e-12):
            print(f"   trial {t:2d}: f = {fx:.3e}  max|Ax-3| = {dev:.1e}  "
                  f"dist to {{0,1}} = {db:.2e}  |support| = {int((x>0.5).sum())}")
    fx, x = best
    print(f"   BEST over {trials} starts: min sum x^2(x-1)^2 = {fx:.3e}")
    if x is not None:
        print(f"      at that point: max|Ax-3| = {np.max(np.abs(A @ x - b)):.2e}, "
              f"max dist to {{0,1}} = {np.min(np.abs(np.stack([x, x-1])), axis=0).max():.2e}, "
              f"ones = {int((x > 0.5).sum())} / expected {3*(q*q+1)}")
        print(f"      all four moments: " + ", ".join(
            f"j={j}: {np.max(np.abs(A @ (x**j) - b)):.1e}" for j in (1,2,3,4)))
    print(f"   starts converging to a NON-binary zero of the SOS functional: {nonbinary}")
    out[f'q{q}'] = {'min_sos': float(fx), 'nonbinary_zeros': int(nonbinary),
                    'dim_affine': int(N.shape[1]),
                    'rank_A': int(np.linalg.matrix_rank(A))}

with open('solver_search.json', 'w') as fh:
    json.dump(out, fh, indent=1)
print("\nwrote solver_search.json")
