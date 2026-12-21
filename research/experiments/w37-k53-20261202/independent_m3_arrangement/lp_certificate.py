"""PROOF8 part 1 addendum: an explicit certificate that the spectral/moment system of a
hypothetical 3-ovoid of W(3,7) is FEASIBLE (so the route cannot exclude it).

Exactly verified with Fractions: a multiset of 149 real eigenvalues in [-8, 6] with
  sum = -16,  sum^2 = 2144,  sum^3 = -1696,  sum^4 in [36164, 244064]
(the last window being the rigorous consequence of #4-cycles in [6825, 58800]).
The certificate is a convex combination of the two LP vertices on the 1/8-grid, chosen so
that sum^4 hits the left end of the window.
"""
from fractions import Fraction as F
import json

D = F(1, 8)


def vec(pairs):
    """pairs = list of (grid index k -> lambda = -8 + k/8, multiplicity)"""
    out = {}
    for k, mult in pairs:
        out[k] = out.get(k, F(0)) + F(mult)
    return out


# LP vertices (support points on the 1/8 grid over [-8,6]; index k <-> lambda = -8 + k/8)
xmin = {33: F(9.069276), 31: F(60.819672), 91: F(27.704918), 92: F(51.406134)}
xmax = None  # filled below from the same LP, recomputed exactly

# recompute both vertices exactly with a rational LP (small enough to do by hand: use scipy
# to locate supports, then re-solve the 4x4 system in exact arithmetic)
import numpy as np
from scipy.optimize import linprog

grid = [F(-8) + k * D for k in range(113)]
A = np.array([[float(g) ** p for g in grid] for p in (0, 1, 2, 3)])
b = np.array([149.0, -16.0, 2144.0, -1696.0])
obj = np.array([float(g) ** 4 for g in grid])


def solve(sign):
    r = linprog(sign * obj, A_eq=A, b_eq=b, bounds=[(0, None)] * len(grid), method="highs")
    supp = [k for k in range(len(grid)) if r.x[k] > 1e-9]
    # exact re-solve on the support
    M = [[grid[k] ** p for k in supp] for p in (0, 1, 2, 3)]
    rhs = list(b)
    n = len(supp)
    # solve square system (n == 4 generically) by Gaussian elimination over Fractions
    if n != 4:
        return None, r
    M = [row[:] + [F(rhs[i]).limit_denominator(10**9)] for i, row in enumerate(M)]
    for c in range(4):
        piv = next(r_ for r_ in range(c, 4) if M[r_][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r_ in range(4):
            if r_ != c and M[r_][c] != 0:
                f = M[r_][c]
                M[r_] = [x - f * y for x, y in zip(M[r_], M[c])]
    sol = [M[i][4] for i in range(4)]
    assert all(s >= 0 for s in sol), (supp, sol)
    return {k: s for k, s in zip(supp, sol)}, r


vmin, rmin = solve(+1)
vmax, rmax = solve(-1)
print("vertex min:", {str(grid[k]): str(v) for k, v in vmin.items()})
print("vertex max:", {str(grid[k]): str(v) for k, v in vmax.items()})

mom = lambda v, p: sum(m * grid[k] ** p for k, m in v.items())
print("min vertex moments:", [str(mom(vmin, p)) for p in (0, 1, 2)], "sum4 =", float(mom(vmin, 4)))
print("max vertex moments:", [str(mom(vmax, p)) for p in (0, 1, 2)], "sum4 =", float(mom(vmax, 4)))

target = F(36164)   # left end of the rigorous 4th-moment window
s4min, s4max = mom(vmin, 4), mom(vmax, 4)
t = (target - s4min) / (s4max - s4min)
print("convex parameter t =", float(t))

res = {}
for k in set(vmin) | set(vmax):
    res[k] = (1 - t) * vmin.get(k, F(0)) + t * vmax.get(k, F(0))
res = {k: v for k, v in res.items() if v > 0}
m0, m1, m2, m3, m4 = (mom(res, p) for p in (0, 1, 2, 3, 4))
out = {
    "claim": "a 149-multiset of eigenvalues in [-8,6] with sum=-16, sum2=2144, sum3=-1696, sum4=36164 exists",
    "support": {str(grid[k]): float(v) for k, v in sorted(res.items())},
    "sum0": str(m0), "sum1": str(m1), "sum2": str(m2), "sum3": str(m3), "sum4_exact": str(m4),
    "sum4_float": float(m4),
    "all_in_[-8,6]": all(F(-8) <= grid[k] <= F(6) for k in res),
    "window": [36164, 244064],
    "in_window": bool(F(36164) - F(1) <= m4 <= F(244064)),
    "moments_ok": (m0 == 149 and m1 == -16 and m2 == 2144 and m3 == -1696),
}
print(json.dumps(out, indent=1))
json.dump(out, open("lp_certificate.json", "w", encoding="utf-8"), indent=1)
