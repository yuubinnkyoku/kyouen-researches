"""Polynomial-method experiment for BLP Q9.1 (3-ovoid of W(3,q)).

Tests the *Hadamard-power hierarchy* (pointwise moments):
   H_d(q,m):  exists x in R^{points} with  A x^{oj} = m*1  for j = 1..d
where x^{oj} is the Hadamard (entrywise) power and A is the point-line incidence matrix.

Proved facts checked here:
  * H_{q+1} <=> x is a 0/1 m-ovoid            (Newton's identities, see PROOF12.md)
  * H_2 is blind: a 2-valued ghost exists from ANY k-ovoid with 0<k<q+1
  * for 2-valued x, H_3 forces x in {0,1}
"""
import json
import sys
import numpy as np
from scipy.optimize import least_squares
from w3q import build, indicator, find_movoid, form_matrix

q = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rng = np.random.default_rng(20261202 + q)
pts, lines, A, B = build(q)
nL, n = A.shape
print(f"=== q={q}: {n} points, {nL} lines, line size {len(lines[0])} ===")
out = {"q": q, "n_points": n, "n_lines": nL, "line_size": len(lines[0])}
mstar = 3
K = mstar * (q * q + 1)

# ---------------------------------------------------------------- 1. affine chart
M = form_matrix(q)
V = np.array(pts, dtype=np.int64)


def orth(p):
    """indices of points q-orthogonal to point p (including p itself)."""
    v = (V @ M) @ V[p] % q
    return np.flatnonzero(v == 0)


def line_through_set(S):
    """all isotropic lines through a set of points"""
    return [li for li, L in enumerate(lines) if any(p in S for p in L)]


p0 = 0
Hset = set(orth(p0).tolist())        # plane with pole p0
aff = [i for i in range(n) if i not in Hset]
inH = [li for li, L in enumerate(lines) if set(L) <= Hset]
outH = [li for li, L in enumerate(lines) if L[0] not in Hset]
# every line is either inside H or meets H in exactly one point
mixed = [li for li, L in enumerate(lines)
         if (L[0] in Hset) != (L[1] in Hset) and len(set(L) & Hset) == 1]
print(f"plane H=p0^perp: |H|={len(Hset)}, iso lines inside H={len(inH)} (q+1={q+1}), "
      f"outside={len(outH)} (q^2(q+1)={q*q*(q+1)}), mixed-with-1-point={len(mixed)}")
out["chart"] = {"H_size": len(Hset), "lines_in_H": len(inH), "lines_outside": len(outH),
                "lines_meeting_H_in_1": len(mixed),
                "pole_in_all_in_H_lines": bool(all(p0 in lines[li] for li in inH))}
# directions: for p in H\{p0}, count isotropic lines through p inside H vs outside
deg_in = {p: 0 for p in Hset}
deg_out = {p: 0 for p in aff}
for li, L in enumerate(lines):
    for p in L:
        if p in Hset:
            deg_in[p] += 1
        else:
            deg_out[p] += 1
stats = {"pole_deg_total": deg_in[p0],
         "other_deg_total": sorted({deg_in[p] + deg_out.get(p, 0) for p in Hset if p != p0}),
         "other_in_H_deg_in": sorted({deg_in[p] for p in Hset if p != p0}),
         "affine_deg_out": sorted({deg_out[p] for p in aff}),
         "affine_deg_in": sorted({deg_in.get(p, 0) for p in aff})}
print("  degrees:", stats)
out["chart"]["degrees"] = stats
out["chart"]["pole_deg_in"] = deg_in[p0]
# partial parallel classes: each direction d in H\{p0} gives q disjoint lines covering q^2 points
d = sorted(Hset - {p0})[0]
cls = [li for li, L in enumerate(lines) if d in L and L[0] not in Hset]
cov = [set(lines[li]) & set(aff) for li in cls]
print(f"  direction d={d} (in H, != pole): {len(cls)} lines, sizes {sorted(len(c) for c in cov)}, "
      f"disjoint={len(set().union(*cov)) == sum(len(c) for c in cov)}, cover={len(set().union(*cov))} of {len(aff)} affine pts")
out["chart"]["sample_direction"] = {"d": int(d), "n_lines": len(cls),
                                    "disjoint": len(set().union(*cov)) == sum(len(c) for c in cov),
                                    "cover": len(set().union(*cov)), "n_affine": len(aff)}

# ---------------------------------------------------------------- 2. real m-ovoids
found = {}
for m in range(1, q + 1):
    S = indicator(A, q, m, rng, tries=30, max_flips=40000)
    found[m] = S
    print(f"  m-ovoid m={m}: {'FOUND' if S is not None else 'not found'}")
out["movoids_found"] = {m: (None if S is None else int(S.sum())) for m, S in found.items()}

# 2b. plane-intersection law  |S cap H| = m(q+1) - q*[pole in S]
law = {}
for m, S in found.items():
    if S is None:
        continue
    for pole in [0, 1, 2, 3]:
        Hs = set(orth(pole).tolist())
        h = int(S[list(Hs)].sum())
        pred = m * (q + 1) - q * (1 if S[pole] else 0)
        law[f"m={m},pole={pole}"] = [h, int(pred), h == pred]
print("  plane law |S cap H| = m(q+1) - q[pole in S]: all ok =",
      all(v[2] for v in law.values()))
out["plane_law_ok"] = all(v[2] for v in law.values())
out["plane_law_samples"] = {k: v[:2] for k, v in list(law.items())[:8]}

# ---------------------------------------------------------------- 3. Hadamard hierarchy
three = 3.0 * np.ones(nL)


def resid(x, d):
    return np.concatenate([A @ (x ** j) - three for j in range(1, d + 1)])


def jac(x, d):
    return np.vstack([A * (j * x ** (j - 1))[None, :] for j in range(1, d + 1)])


def solve_H(d, starts, max_nfev=4000):
    best = (np.inf, None)
    for s in starts:
        try:
            r = least_squares(resid, s, jac=lambda x: jac(x, d), args=(d,),
                              method="lm", max_nfev=max_nfev, xtol=1e-13, ftol=1e-13)
        except Exception as e:  # noqa
            continue
        f = float(np.linalg.norm(resid(r.x, d)))
        if f < best[0]:
            best = (f, r.x)
    return best


S3 = found.get(3)
if S3 is None:
    S3 = indicator(A, q, 3, rng, tries=60, max_flips=200000)
starts = [rng.random(n) for _ in range(6)]
if S3 is not None:
    starts.insert(0, S3.astype(float))
    starts.insert(1, 0.99 * S3 + 0.005)
# also the ghost start (2-valued from a 4-ovoid), if available
if found.get(4) is not None:
    a, b = 0.859, -0.109
    starts.insert(2, np.where(found[4], (3 + np.sqrt(15)) / 8, (3 - np.sqrt(15)) / 8))

hier = {}
for d in [1, 2, 3]:
    f, x = solve_H(d, starts)
    hier[d] = f
    print(f"  H_{d}: best residual ||.|| = {f:.3e}   (0 => relaxation feasible)")
out["hierarchy_residual"] = {str(k): v for k, v in hier.items()}

# 3b. where does the q=5 solution sit; verify H_{q+1} on it
if S3 is not None:
    exact = {"Ax-3": float(np.abs(A @ S3.astype(float) - three).max())}
    for j in [2, 3, 4, q + 1]:
        exact[f"A x^{j}-3"] = float(np.abs(A @ (S3.astype(float) ** j) - three).max())
    print("  real 3-ovoid: max |A x^j - 3| =", exact)
    out["real_3ovoid_check"] = exact

# ---------------------------------------------------------------- 4. quadratic ghosts
ghost = {}
for m, S in found.items():
    if S is None:
        continue
    mu = mstar / (q + 1)
    A2 = 15.0 * (q + 1) / ((q + 1) ** 2 * m) if False else (mstar ** 2) * (q + 1 - m) / ((q + 1) ** 2 * m)
    aa = mu + np.sqrt(A2)
    bb = mu - m * np.sqrt(A2) / (q + 1 - m)
    x = np.where(S, aa, bb)
    r = [float(np.abs(A @ (x ** j) - three).max()) for j in (1, 2, 3)]
    ghost[m] = {"a": float(aa), "b": float(bb),
                "res1": r[0], "res2": r[1], "res3": r[2]}
    print(f"  2-valued ghost from m={m}-ovoid: a={aa:.6f} b={bb:.6f} "
          f"|Ax-3|={r[0]:.2e} |Ax^2-3|={r[1]:.2e} |Ax^3-3|={r[2]:.2e}")
out["quadratic_ghosts"] = ghost

# ---------------------------------------------------------------- 5. exact 2-valued rigidity
# for 2-valued x with rho points at a and (q+1-rho) at b: p1=p2=p3=3 forces {a,b}={0,1}
import sympy as sp
a, b, rho = sp.symbols("a b rho")
eqs = [rho * a + (q + 1 - rho) * b - 3,
       rho * a ** 2 + (q + 1 - rho) * b ** 2 - 3,
       rho * a ** 3 + (q + 1 - rho) * b ** 3 - 3]
g = sp.groebner(eqs, a, b, rho, order="lex")
print("  Groebner basis of {p1=p2=p3=3} (2-valued):", [sp.factor(sp.together(s)) for s in g.exprs])
out["two_valued_groebner"] = [str(sp.factor(s)) for s in g.exprs]

with open(f"poly12_q{q}.json", "w") as fh:
    json.dump(out, fh, indent=1, default=float)
print("wrote", f"poly12_q{q}.json")
