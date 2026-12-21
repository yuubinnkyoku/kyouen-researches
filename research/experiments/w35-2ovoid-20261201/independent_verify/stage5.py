# SUPERSEDED: this stage used a realisation test that ignored the square-class
# condition on the multiplier c (g^T BM g = c*BM), and thus wrongly reported
# |Stab| = 8 / orbit = 585000.  Authoritative: result.json (|Stab| = 4,
# orbit = 1170000).  Kept only as an audit trail.
"""Stage 5 (focused): exact stabiliser with audited frame code + final assembly.

Aut(induced graph) is enumerated exhaustively once (backtracking with adjacency
pruning; the search order affects speed only, not completeness).  Each of the 8
automorphisms is tested for being induced by a symplectic projectivity.  The
frame-extension code is self-tested on random Sp(4,5) elements first.
"""
import itertools
import json
import math
import os
import random
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
Q, N = 5, 4
BM = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
BM = [[x % Q for x in row] for row in BM]


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def norm(v):
    for c in v:
        if c:
            inv = pow(c, Q - 2, Q)
            return tuple((d * inv) % Q for d in v)
    raise ValueError


pts = sorted({norm(v) for v in itertools.product(range(Q), repeat=N) if any(v)})
IDX = {p: i for i, p in enumerate(pts)}
with open(os.path.join(HERE, "..", "..", "cis-constant-intersection-20261201",
                       "output", "w35_ovoid.json")) as fh:
    S = frozenset(json.load(fh)["points"])
V = sorted(S)
adj = {p: {q for q in S if q != p and B(pts[p], pts[q]) == 0} for p in S}
edges = sorted({(min(a, b), max(a, b)) for a in S for b in adj[a]})
assert len(S) == 52 and len(edges) == 156 and all(len(adj[p]) == 6 for p in S)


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


def solve_mod(mat, rhs):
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


def is_symplectic(g):
    gt = [[g[j][i] for j in range(N)] for i in range(N)]
    prod = matmul(matmul(gt, BM), g)
    cs = {prod[i][j] * pow(BM[i][j], Q - 2, Q) % Q
          for i in range(N) for j in range(N) if BM[i][j] % Q}
    if any(prod[i][j] % Q for i in range(N) for j in range(N)
           if not BM[i][j] % Q):
        return None
    if len(cs) != 1:
        return None
    c = cs.pop()
    return c if c else None


def transvection(v):
    return [IDX[norm(tuple((p[k] + B(p, v) * v[k]) % Q for k in range(N)))]
            for p in pts]


gens = [transvection(v) for v in pts]
rng = random.Random(11)
frame = None
base = []
for p in V:
    if indep([pts[x] for x in base] + [pts[p]]) > len(base):
        base.append(p)
        if len(base) == 4:
            break
for combo in [base] + [rng.sample(V, 4) for _ in range(4000)]:
    if indep([pts[p] for p in combo]) < 4:
        continue
    s = norm(tuple(sum(pts[p][k] for p in combo) % Q for k in range(N)))
    if s in IDX and IDX[s] in S:
        frame = (list(combo), IDX[s])
        break
assert frame is not None
F4, FU = frame
Acols = [list(pts[p]) for p in F4]


def extend(mapa):
    u = [pts[mapa[p]] for p in F4]
    if indep(u) < 4:
        return None
    v4 = pts[mapa[FU]]
    M = [[u[j][i] for j in range(N)] for i in range(N)]
    for mu in range(Q):
        lam = solve_mod(M, [(mu * v4[k]) % Q for k in range(N)])
        if lam is None or any(l % Q == 0 for l in lam):
            continue
        U = [[(lam[j] * u[j][k]) % Q for k in range(N)] for j in range(N)]
        A = [[Acols[i][k] for k in range(N)] for i in range(N)]  # rows = p_i
        g = [[0] * N for _ in range(N)]
        ok = True
        for i in range(N):
            col = solve_mod(A, [U[j][i] for j in range(N)])
            if col is None:
                ok = False
                break
            for r in range(N):
                g[i][r] = col[r]
        if ok:
            return g
    return None


# (A) self-test
fail = 0
for t in range(30):
    g = list(range(156))
    for _ in range(rng.randrange(3, 10)):
        tt = gens[rng.randrange(156)]
        g = [tt[x] for x in g]
    h = extend({p: g[p] for p in F4 + [FU]})
    if h is None or not is_symplectic(h):
        fail += 1
        continue
    if any(IDX[norm(apply(h, p))] != g[IDX[p]] for p in pts):
        fail += 1
print(f"[{time.time()-T0:5.1f}s] frame self-test: {30-fail}/30 random Sp "
      f"elements recovered exactly")
assert fail == 0

# (B) exhaustive Aut(induced graph)
def enumerate_aut(order, cap=300):
    found, img, used = [], {}, set()
    nodes = [0]

    def rec(i):
        nodes[0] += 1
        if i == len(order):
            found.append(dict(img))
            return
        p = order[i]
        for q in V:
            if q in used:
                continue
            ok = True
            for r in img:
                if (q in adj[img[r]]) != (p in adj[r]):
                    ok = False
                    break
            if ok:
                img[p] = q
                used.add(q)
                rec(i + 1)
                used.discard(q)
                del img[p]
                if len(found) > cap:
                    return

    rec(0)
    return found, nodes[0]


autos, nodes = enumerate_aut(sorted(V, key=lambda p: (len(adj[p]), p)))
print(f"[{time.time()-T0:5.1f}s] |Aut(graph)| = {len(autos)} (exhaustive, "
      f"{nodes} nodes)")
assert len(autos) == 8


def realises(a):
    g = extend({p: a[p] for p in F4 + [FU]})
    if g is None or not is_symplectic(g):
        return None
    if {IDX[norm(apply(g, pts[p]))] for p in S} != set(S):
        return None
    # must induce exactly THIS permutation of S, pointwise
    if any(IDX[norm(apply(g, pts[p]))] != a[p] for p in S):
        return None
    return g


real = [(a, realises(a)) for a in autos]
nreal = sum(1 for a, g in real if g is not None)
print(f"    realisable by PSp(4,5): {nreal} of {len(autos)}")
for a, g in real:
    if g is not None:
        print("     realised; cycle type on S:",
              end=" ")
        seen, cyc = set(), []
        for p in sorted(S):
            if p in seen:
                continue
            c, x = 0, p
            while x not in seen:
                seen.add(x)
                x = a[x]
                c += 1
            cyc.append(c)
        print(sorted(cyc, reverse=True))

order_sp = Q**4 * (Q**2 - 1) * (Q**4 - 1)
order_psp = order_sp // 2
Stab = nreal
orbit = order_psp // Stab
bfs_lb = 900001
print(f"    |Stab_PSp(S)| = {Stab} -> orbit = {order_psp}/{Stab} = {orbit}")
print(f"    BFS lower bound {bfs_lb} <= orbit : {bfs_lb <= orbit}")

out = {
    "graph_aut_order": len(autos),
    "stabiliser_order": Stab,
    "orbit_size": orbit,
    "orbit_lower_bound_bfs": bfs_lb,
    "orbit_consistent_with_bfs": bfs_lb <= orbit,
    "order_sp": order_sp,
    "order_psp": order_psp
}
print(json.dumps(out, indent=1))
with open(os.path.join(HERE, "stage5.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print(f"total {time.time()-T0:.1f}s")

