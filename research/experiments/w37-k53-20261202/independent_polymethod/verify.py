"""Focused verification for PROOF12.md (polynomial method, Hadamard-power hierarchy).

Checks, for q = 3,5,7:
  (1) affine-chart counts around a plane H = p^perp and its pole p;
  (2) 2-valued "quadratic ghosts" built from ANY k-ovoid: A x = 3, A x^2 = 3, and
      A x^3 != 3 (report), so H_2 is feasible but H_3 fails for these fakes;
  (3) a genuine 3-ovoid (when one is found) satisfies A x^j = 3 for all j;
  (4) least-squares feasibility of H_d for d = 1,2,3 (best over multistart).
"""
import json
import sys
import numpy as np
from scipy.optimize import least_squares
from w3q import build, find_movoid

q = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rng = np.random.default_rng(20261202 + 13 * q)
pts, lines, A, B = build(q)
nL, n = A.shape
Lsz = len(lines[0])
res = {"q": q, "n_points": n, "n_lines": nL, "line_size": Lsz}
print(f"### q={q}  |P|={n}  |L|={nL}  line size={Lsz}", flush=True)

# ---- (1) chart ----
M = np.zeros((4, 4), dtype=np.int64)
M[0, 2], M[2, 0], M[1, 3], M[3, 1] = 1, q - 1, 1, q - 1
V = np.array(pts, dtype=np.int64)
Vm = V @ M % q
p0 = 0
H = np.flatnonzero((Vm @ V[p0]) % q == 0)
Hs = set(H.tolist())
inside = [li for li, L in enumerate(lines) if set(L) <= Hs]
one_pt = [li for li, L in enumerate(lines) if len(set(L) & Hs) == 1]
affine = [i for i in range(n) if i not in Hs]
# incidence of affine points with lines meeting H in one point
deg = np.zeros(n, dtype=int)
for li in one_pt:
    for p in lines[li]:
        if p not in Hs:
            deg[p] += 1
chart = {"H_size": len(H), "lines_inside_H": len(inside), "q_plus_1": q + 1,
         "lines_meeting_H_in_one_pt": len(one_pt), "q2_q_plus_1": q * q * (q + 1),
         "affine_size": len(affine), "affine_degree_set": sorted(set(deg[affine].tolist())),
         "pole_on_all_inside": all(p0 in lines[li] for li in inside),
         "inside_lines_are_pencil_at_pole":
             len({tuple(sorted({p0} | {p})) for li in inside for p in lines[li] if p != p0}) == len(inside)}
print("  chart:", chart, flush=True)
res["chart"] = chart

# ---- (2)+(3) m-ovoids, ghosts, genuine 3-ovoid ----
three = 3.0 * np.ones(nL)
ghosts, mov = {}, {}
for m in sorted({2, 3, 4, 6} if q == 7 else {1, 2, 3, 4} if q == 5 else {1, 2}):
    S = None
    for _ in range(8):
        S, F = find_movoid(A, q, m, rng, max_flips=60000)
        if F == 0:
            break
        S = None
    if S is None:
        print(f"  m={m}: not found", flush=True)
        continue
    mov[m] = int(S.sum())
    mu = 3.0 / (q + 1)
    s2 = 3.0 * (q - 2) * (q + 1 - m) / ((q + 1) ** 2 * m)
    a, b = mu + np.sqrt(s2), mu - m * np.sqrt(s2) / (q + 1 - m)
    x = np.where(S, a, b)
    rs = [float(np.abs(A @ (x ** j) - three).max()) for j in (1, 2, 3)]
    ghosts[m] = {"a": round(a, 9), "b": round(b, 9), "res_j1": rs[0], "res_j2": rs[1], "res_j3": rs[2]}
    print(f"  m={m}-ovoid found; 2-valued ghost a={a:.6f} b={b:.6f}: "
          f"|Ax-3|={rs[0]:.1e} |Ax^2-3|={rs[1]:.1e} |Ax^3-3|={rs[2]:.4f}", flush=True)
    if m == 3:
        gen = {f"j{j}": float(np.abs(A @ (S.astype(float) ** j) - three).max())
               for j in [1, 2, 3, 4, q]}
        print(f"    genuine 3-ovoid max|A x^j - 3|: {gen}", flush=True)
        res["genuine_3ovoid"] = gen
res["movoids"] = mov
res["ghosts"] = ghosts

# ---- (4) H_d feasibility ----
def resid(x, d):
    return np.concatenate([A @ (x ** j) - three for j in range(1, d + 1)])


def jac(x, d):
    return np.vstack([A * (j * x ** (j - 1))[None, :] for j in range(1, d + 1)])


starts = [rng.random(n) for _ in range(4)] + [np.full(n, 3.0 / (q + 1)) + 0.05 * rng.standard_normal(n)]
if 0 in ghosts:
    pass
hier = {}
for d in (1, 2, 3):
    best = np.inf
    for s in starts:
        try:
            r = least_squares(resid, s, jac=lambda x, d: jac(x, d), args=(d,), method="lm",
                              max_nfev=3000, xtol=1e-12, ftol=1e-12)
            best = min(best, float(np.linalg.norm(resid(r.x, d))))
        except Exception:
            pass
    hier[d] = best
    print(f"  H_{d}: min ||residual|| = {best:.4e}", flush=True)
res["H_d_residual"] = {str(k): v for k, v in hier.items()}

with open(f"verify_q{q}.json", "w") as fh:
    json.dump(res, fh, indent=1, default=float)
print("done", flush=True)
