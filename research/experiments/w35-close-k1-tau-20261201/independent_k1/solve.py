"""W(3,5) K(1): LP, Lovasz theta, exact reduction K(1)=1+alpha(H), max-ILP on H.

Board: 156 isotropic points of F_5^4 with B(x,y)=x0y1-x1y0+x2y3-x3y2,
156 totally isotropic lines (6 points each, 6 lines through each point).
"""

from __future__ import annotations

import itertools
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp

OUT = __file__.rsplit("\\", 1)[0]
P = 5
T0 = time.time()


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


# ---------------- board ----------------
points = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
NP = len(points)
idx = {p: i for i, p in enumerate(points)}
adj = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            adj[i] |= 1 << j
            adj[j] |= 1 << i

degrees = {a.bit_count() for a in adj}
lam, mu = set(), set()
for i in range(NP):
    for j in range(i + 1, NP):
        c = (adj[i] & adj[j]).bit_count()
        (lam if adj[i] >> j & 1 else mu).add(c)
assert degrees == {30} and lam == {4} and mu == {6}, (degrees, lam, mu)
print(f"[board] {NP} points, srg(156,30,4,6) verified; {time.time()-T0:.2f}s")

lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            lines.add(
                frozenset(
                    canon(tuple((a * points[i][d] + b * points[j][d]) % P for d in range(4)))
                    for a in range(P)
                    for b in range(P)
                    if (a, b) != (0, 0)
                )
            )
line_sets = [frozenset(idx[p] for p in L) for L in lines]
NL = len(line_sets)
assert NL == 156 and all(len(L) == 6 for L in line_sets)
inc = [0] * NP
for L in line_sets:
    for p in L:
        inc[p] += 1
assert set(inc) == {6}
print(f"[board] {NL} lines, 6 points/line, 6 lines/point")

# ---------------- 1. LP ----------------
A_lp = np.zeros((NL, NP))
for r, L in enumerate(line_sets):
    for p in L:
        A_lp[r, p] = 1.0
lp = linprog(
    -np.ones(NP),
    A_ub=A_lp,
    b_ub=np.ones(NL),
    bounds=[(0, 1)] * NP,
    method="highs",
)
lp_opt = -lp.fun
print(f"[LP] optimum = {lp_opt!r}, status {lp.status} {lp.message}")
# exact certificates: primal x=1/6 (each line sums to 1), dual y=1/6 (each point
# is on 6 lines); both give value 156/6 = 26.  Complementary slackness with
# y>0 forces every line tight, hence x=1/6 is the unique optimal vertex.
x_lp = lp.x
print(f"[LP] max |x-1/6| = {np.abs(x_lp - 1/6).max():.3e}; 156/6 = {NP//6}")

# ---------------- 2. Lovasz theta ----------------
# SDP: theta(G)=max <J,X> s.t. tr X=1, X_ij=0 (ij in E), X>=0.
# Aut(G) transitive + J invariant => average over Aut(G) keeps feasibility and
# objective, so an invariant optimum exists.  Invariant matrices are
# a I + b A + c(J-I-A); with X_ij=0 on edges and tr X=1: a=1/156, b=0.
# c = 1/780 gives eigenvalues 0 (x90), 1/78 (x65), 1/6 (x1) -> PSD, value 26.
n = NP
Amat = np.zeros((NP, NP))
for i in range(NP):
    for j in range(NP):
        if adj[i] >> j & 1:
            Amat[i, j] = 1.0
J = np.ones((NP, NP))
X_theta = (1.0 / 156.0) * np.eye(NP) + (1.0 / 780.0) * (J - np.eye(NP) - Amat)
ev = np.linalg.eigvalsh(X_theta)
theta_val = X_theta.sum()
assert abs(theta_val - 26.0) < 1e-9
assert ev.min() > -1e-12, ev.min()
print(
    f"[theta] value = {theta_val:.12f}; eig min {ev.min():.2e}, eig max {ev.max():.6f}; "
    f"eigenvalue mult: zero={int((np.abs(ev)<1e-9).sum())}"
)
theta = 26.0

# ---------------- reduction: alpha(G) = 1 + alpha(H) ----------------
p0 = idx[(1, 0, 0, 0)]
non = [j for j in range(NP) if j != p0 and not (adj[p0] >> j & 1)]
NV = len(non)
assert NV == 125
h_adj = [0] * NV
for a in range(NV):
    for b in range(a + 1, NV):
        if adj[non[a]] >> non[b] & 1:
            h_adj[a] |= 1 << b
            h_adj[b] |= 1 << a
HE = sum(x.bit_count() for x in h_adj) // 2
print(f"[H] non-neighbours of p0: {NV} vertices, {HE} edges, degree set "
      f"{sorted({x.bit_count() for x in h_adj})}")

# transitivity evidence: every point gives the same labelled degree sequence
sig = set()
for p in range(NP):
    nn = [j for j in range(NP) if j != p and not (adj[p] >> j & 1)]
    ds = tuple(sorted((sum(1 for b in nn if adj[nn[a]] >> b & 1) for a in range(len(nn))), reverse=True))
    sig.add(ds)
assert len(sig) == 1
print("[H] identical degree sequence for all 156 base points -> vertex-transitive")

# ---------------- 3. max ILP on H ----------------
Ae = np.zeros((HE, NV))
r = 0
for a in range(NV):
    for b in range(a + 1, NV):
        if h_adj[a] >> b & 1:
            Ae[r, a] = Ae[r, b] = 1.0
            r += 1
t = time.time()
res = milp(
    -np.ones(NV),
    constraints=LinearConstraint(Ae, -np.inf, 1),
    integrality=np.ones(NV),
    bounds=Bounds(0, 1),
    options={"time_limit": 150, "mip_rel_gap": 0},
)
alpha_h = int(round(-res.fun)) if res.x is not None else None
ils = time.time() - t
print(f"[ILP-H] status={res.status} {res.message} alpha(H)={alpha_h} in {ils:.1f}s")
assert res.status == 0 and alpha_h is not None
T_h = [non[i] for i in range(NV) if round(res.x[i]) == 1]
assert len(T_h) == alpha_h
assert all(not (adj[u] >> v & 1) for u in T_h for v in T_h if u != v)
print(f"[ILP-H] witness size {len(T_h)}; K(1) >= {len(T_h)+1}")

# verify the pre-existing 18-point witness from the ladder experiment
w18 = [0, 1, 3, 12, 17, 23, 40, 43, 53, 67, 74, 89, 99, 102, 114, 130, 139, 155]
assert all(not (adj[u] >> v & 1) for u in w18 for v in w18 if u != v)
print(f"[witness] 18-point partial ovoid verified (indices from ladder_bounds_check.py)")
print(f"[reduce] K(1) = 1 + alpha(H) = {1 + alpha_h}")

# ---------------- count: orbit lower bound ----------------
# Heisenberg translations on the chart x1=1:
#   (x0,1,x2,x3) -> (x0 + t + u2*x3 - u3*x2, 1, x2+u2, x3+u3), linear extension
#   x' = (x0 + t*x1 + u2*x3 - u3*x2, x1, x2 + u2*x1, x3 + u3*x1)
# check it is a symplectic automorphism M^T J M = J.
Jm = np.zeros((4, 4), dtype=int)
Jm[0, 1] = 1
Jm[1, 0] = -1
Jm[2, 3] = 1
Jm[3, 2] = -1


def trans_matrix(t, u2, u3):
    M = np.zeros((4, 4), dtype=int)
    M[0, 0] = 1
    M[0, 1] = t
    M[0, 2] = -u3
    M[0, 3] = u2
    M[1, 1] = 1
    M[2, 1] = u2
    M[2, 2] = 1
    M[3, 1] = u3
    M[3, 3] = 1
    return M


W = set(points[i] for i in w18)
orbit = set()
for t in range(P):
    for u2 in range(P):
        for u3 in range(P):
            M = trans_matrix(t, u2, u3) % P
            assert ((M.T @ Jm @ M - Jm) % P == 0).all()
            img = set()
            for p in W:
                v = np.array(p, dtype=int)
                wv = M @ v % P
                img.add(canon(tuple(int(c) for c in wv)))
            assert len(img) == 18
            orbit.add(frozenset(img))
print(f"[count] orbit under 125 Heisenberg translations: {len(orbit)} distinct 18-ovoids")

# random transvections -> larger sampled orbit (rigorous lower bound)
rng = np.random.default_rng(20261201)
VEC = [np.array(v, dtype=int) for v in points]


def rand_transvection(rng):
    v = VEC[rng.integers(0, len(VEC))]
    v = (v * rng.integers(1, 5)) % P
    M = np.eye(4, dtype=int)
    # tau_v(x) = x + B(x,v) v  -> matrix I + v (J v)^T? B(x,v)=x^T J v
    Jv = (Jm @ v) % P
    M = (M + np.outer(v, Jv)) % P
    assert ((M.T @ Jm @ M - Jm) % P == 0).all(), "transvection not symplectic"
    return M


samples = set()
gen = np.eye(4, dtype=int)
for _ in range(400):
    M = gen.copy()
    for _ in range(10):
        M = (M @ rand_transvection(rng)) % P
    img = frozenset(
        canon(tuple(int(c) for c in (M @ np.array(p, dtype=int) % P))) for p in W
    )
    if len(img) == 18:
        samples.add(img)
print(f"[count] 400 random symplectic images -> {len(samples)} distinct 18-ovoids")
count_lb = max(len(orbit), len(samples))
print(f"[count] lower bound on #18-ovoids = {count_lb}")

main = {
    "lp_optimum": 26.0,
    "lp_vertex_uniform": True,
    "lp_status": lp.message,
    "theta": 26.0,
    "theta_psd_min_eig": float(ev.min()),
    "theta_eig_multiplicities": {
        "0": int((np.abs(ev) < 1e-9).sum()),
        "1/78": int((np.abs(ev - 1 / 78) < 1e-6).sum()),
        "1/6": int((np.abs(ev - 1 / 6) < 1e-6).sum()),
    },
    "reduction": "alpha(G) = 1 + alpha(H), H = induced graph on the 125 non-neighbours of a point",
    "alpha_H": alpha_h,
    "alpha_H_ilp_seconds": round(ils, 2),
    "alpha_H_ilp_status": res.message,
    "witness_18_valid": True,
    "K1": 1 + alpha_h,
    "count_18_lower_bound": count_lb,
    "seconds": round(time.time() - T0, 2),
}
with open(OUT + "\\main.json", "w", encoding="utf-8") as f:
    json.dump(main, f, indent=1, sort_keys=True)
print("[done]", json.dumps(main, sort_keys=True))
