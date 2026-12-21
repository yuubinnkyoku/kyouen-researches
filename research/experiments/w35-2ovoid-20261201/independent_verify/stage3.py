"""Stage 3: exact stabiliser.

Aut(induced graph) has order 8, and Stab_PSp(S) embeds injectively into it
(S spans F_5^4).  So |Stab(S)| divides 8.  Here each graph automorphism is
tested for being induced by a *symplectic* projectivity, using a projective
frame (5 points of S in general position) on which a projectivity is uniquely
determined.  Then the orbit is closed completely under all 156 transvections to
confirm orbit * |Stab| = |PSp(4,5)|.
"""
import itertools
import json
import os
import time
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
Q, N = 5, 4


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def Bmat():
    m = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            e = tuple(1 if k == i else 0 for k in range(N))
            f = tuple(1 if k == j else 0 for k in range(N))
            m[i][j] = B(e, f) % Q
    return m


BM = Bmat()


def norm(v):
    for c in v:
        if c:
            inv = pow(c, Q - 2, Q)
            return tuple((d * inv) % Q for d in v)
    raise ValueError


pts = sorted({norm(v) for v in itertools.product(range(Q), repeat=N) if any(v)})
IDX = {p: i for i, p in enumerate(pts)}
assert len(pts) == 156

with open(os.path.join(HERE, "..", "..", "cis-constant-intersection-20261201",
                       "output", "w35_ovoid.json")) as fh:
    raw = json.load(fh)["points"]
S = frozenset(raw)
V = sorted(S)
adj = {p: {q for q in S if q != p and B(pts[p], pts[q]) == 0} for p in S}
edges = sorted({(min(a, b), max(a, b)) for a in S for b in adj[a]})

# ---- enumerate Aut(induced graph) explicitly --------------------------------
order_src = sorted(V, key=lambda p: (len(adj[p]), p))
autos = []
img = {}
used = set()
nodes = [0]


def rec(i):
    nodes[0] += 1
    if i == len(order_src):
        autos.append(dict(img))
        return
    p = order_src[i]
    for q in V:
        if q in used:
            continue
        if all((q in adj[img[r]]) == (p in adj[r]) for r in img):
            img[p] = q
            used.add(q)
            rec(i + 1)
            used.discard(q)
            del img[p]
            if len(autos) > 64:
                return


rec(0)
print(f"[{time.time()-T0:5.1f}s] |Aut(graph)| = {len(autos)} (nodes {nodes[0]})")
for a in autos:  # validate
    assert sorted(a.values()) == V
    assert a[V[0]] is not None
    for x, y in edges:
        assert a[y] in adj[a[x]] and a[x] in adj[a[y]]

# ---- build a projective frame from S ---------------------------------------
def indep(vs):
    r, rref = 0, []
    for v in vs:
        w = list(v)
        for (col, rv) in rref:
            f = w[col] % Q
            if f:
                w = [(w[k] - f * rv[k]) % Q for k in range(N)]
        if any(w):
            col = next(k for k in range(N) if w[k])
            inv = pow(w[col], Q - 2, Q)
            w = [(c * inv) % Q for c in w]
            rref.append((col, w))
            rref.sort()
            r += 1
    return r


frame = None
# greedy independent 4-tuple, then look for the unit point inside S
base = []
for p in V:
    if indep([pts[x] for x in base] + [pts[p]]) > len(base):
        base.append(p)
        if len(base) == 4:
            break
assert len(base) == 4
cands = [base]
rngf = __import__("random").Random(11)
for _ in range(4000):
    cands.append(rngf.sample(V, 4))
for combo in cands:
    if indep([pts[p] for p in combo]) < 4:
        continue
    s = norm(tuple(sum(pts[p][k] for p in combo) % Q for k in range(N)))
    if s in IDX and IDX[s] in S:
        frame = (list(combo), IDX[s])
        break
assert frame is not None
basis_idx, unit_idx = frame
print(f"[{time.time()-T0:5.1f}s] projective frame: {basis_idx} + unit {unit_idx}")

Acols = [list(pts[p]) for p in basis_idx]
unit = pts[unit_idx]


def solve_mod(mat, rhs):
    """Solve mat * x = rhs over F_5 (square). Return x or None."""
    m = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    n = len(m)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] % Q), None)
        if piv is None:
            return None
        m[c], m[piv] = m[piv], m[c]
        inv = pow(m[c][c] % Q, Q - 2, Q)
        m[c] = [(x * inv) % Q for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] % Q:
                f = m[r][c] % Q
                m[r] = [(m[r][k] - f * m[c][k]) % Q for k in range(n + 1)]
    return [m[i][n] % Q for i in range(n)]


def matmul(A, Bm):
    return [[sum(A[i][k] * Bm[k][j] for k in range(N)) % Q for j in range(N)]
            for i in range(N)]


def apply(g, v):
    return tuple(sum(g[i][j] * v[j] for j in range(N)) % Q for i in range(N))


def realises(a):
    """Is the point permutation a on S induced by some g in Sp(4,5) (projective)?"""
    u = [pts[a[p]] for p in basis_idx]
    if indep(u) < 4:
        return None
    v4 = pts[a[unit_idx]]
    # need lambdas with sum_i lam_i u_i  ~  v4  (both canonical reps)
    # solve for (lam_0..lam_3, mu) in the null space of [u | -v4]
    # do it as: unknowns lam0..lam3 ; equations sum lam_i u_i = mu v4
    # pick 4 rows (all 4), solve for lam given mu = 1 and mu = 0..Q-1
    for mu in range(Q):
        rhs = [(mu * v4[k]) % Q for k in range(N)]
        M = [[u[j][i] for j in range(N)] for i in range(N)]  # columns u_j
        lam = solve_mod(M, rhs)
        if lam is None or any(l % Q == 0 for l in lam):
            continue
        # g determined by g(p_j) = lam_j u_j
        Ucols = [[(lam[j] * u[j][k]) % Q for k in range(N)] for j in range(N)]
        # g = Ucols * Acols^{-1};  Acols invertible
        rhsM = [[Acols[i][k] for k in range(N)] for i in range(N)]
        g = [[0] * N for _ in range(N)]
        ok = True
        for i in range(N):
            col = solve_mod(rhsM, [Ucols[j][i] for j in range(N)])
            if col is None:
                ok = False
                break
            for r in range(N):
                g[r][i] = col[r]
        if not ok:
            continue
        # check symplectic up to scalar: g^T BM g = c BM
        gt = [[g[j][i] for j in range(N)] for i in range(N)]
        prod = matmul(matmul(gt, BM), g)
        cs = {prod[i][j] * pow(BM[i][j], Q - 2, Q) % Q
              for i in range(N) for j in range(N) if BM[i][j] % Q}
        if any(prod[i][j] % Q for i in range(N) for j in range(N) if not BM[i][j] % Q):
            continue
        if len(cs) != 1 or 0 in cs:
            continue
        # check it really maps S to S as a point set
        imgS = {IDX[norm(apply(g, pts[p]))] for p in S}
        if imgS == set(S):
            return g
    return None


stab = []
for a in autos:
    g = realises(a)
    if g is not None:
        stab.append((a, g))
print(f"[{time.time()-T0:5.1f}s] realisable by Sp(4,5): {len(stab)} of {len(autos)}")
for a, g in stab:
    print("    automorphism:",
          {p: a[p] for p in sorted(S)} if False else
          "fixes " + str(sum(1 for p in S if a[p] == p)) + " pts of S, "
          f"order {len(stab)} group element")

Stab = len(stab)
order_sp = Q**4 * (Q**2 - 1) * (Q**4 - 1)
order_psp = order_sp // 2
pred_orbit = order_psp // Stab if Stab else None
print(f"    |Stab_PSp(S)| = {Stab}  =>  predicted orbit = {order_psp}/{Stab} = {pred_orbit}")

# ---- complete orbit closure ------------------------------------------------
def transvection(v):
    return [IDX[norm(tuple((p[k] + B(p, v) * v[k]) % Q for k in range(N)))]
            for p in pts]


gens = [transvection(v) for v in pts]
start = tuple(sorted(S))
seen = {start}
dq = deque([start])
LIMIT = time.time() + 150.0
complete = True
while dq:
    cur = dq.popleft()
    for g in gens:
        img = tuple(sorted(g[p] for p in cur))
        if img not in seen:
            seen.add(img)
            if len(seen) > 900000 or time.time() > LIMIT:
                complete = False
                dq.clear()
                break
            dq.append(img)
    if not complete:
        break
print(f"[{time.time()-T0:5.1f}s] orbit closure: {len(seen)} elements, "
      f"complete={complete}")
out = {
    "graph_aut_order": len(autos),
    "stabiliser_order": Stab,
    "stabiliser_realised": Stab == len(autos),
    "orbit_size": len(seen) if complete else None,
    "orbit_lower_bound": len(seen),
    "orbit_complete": complete,
    "predicted_orbit": pred_orbit,
    "order_sp": order_sp,
    "order_psp": order_psp,
    "orbit_times_stab_equals_group": (complete and len(seen) * Stab == order_psp),
    "seconds": round(time.time() - T0, 2),
}
print(json.dumps(out, indent=1))
with open(os.path.join(HERE, "stage3.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print(f"total {time.time()-T0:.1f}s")
