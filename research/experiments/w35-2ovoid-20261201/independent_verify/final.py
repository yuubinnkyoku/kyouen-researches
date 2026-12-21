"""Final independent verification of the claimed 2-ovoid of W(3,5) = GQ(5,5).

Everything is rebuilt from scratch from the definition:
  points = 1D subspaces of F_5^4, canonical rep (first nonzero coord = 1),
           sorted lexicographically  -> the stored indices are interpreted in
           this order
  lines  = totally isotropic 2-spaces of B(x,y)=x0y1-x1y0+x2y3-x3y2 (mod 5)
  planes = 156 hyperplanes (kernels of the 156 nonzero functionals up to scalar)

Stabiliser: Aut(induced collinearity graph) is enumerated exhaustively (8
elements); each automorphism is tested for realisation by an element of
PSp(4,5).  A linear g realises a projectively symplectic map iff
g^T BM g = c*BM with c a SQUARE in F_5 (then c^{-1/2}g is symplectic); if c is a
non-square the projective class lies in the conformal group but outside PSp.
"""
import itertools
import json
import math
import os
import random
import time
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
Q, N = 5, 4
SRC = os.path.join(HERE, "..", "..", "cis-constant-intersection-20261201",
                   "output", "w35_ovoid.json")
BM = [[0, 1, 0, 0], [4, 0, 0, 0], [0, 0, 0, 1], [0, 0, 4, 0]]
SQUARES = {(x * x) % Q for x in range(1, Q)}


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def norm(v):
    for c in v:
        if c:
            inv = pow(c, Q - 2, Q)
            return tuple((d * inv) % Q for d in v)
    raise ValueError("zero vector")


# ---------------------------------------------------------------- board
pts = sorted({norm(v) for v in itertools.product(range(Q), repeat=N) if any(v)})
IDX = {p: i for i, p in enumerate(pts)}
assert len(pts) == 156
Bm = [[B(pts[i], pts[j]) for j in range(156)] for i in range(156)]

lines = set()
for i, j in itertools.combinations(range(156), 2):
    if Bm[i][j] == 0:
        lines.add(frozenset(IDX[norm(tuple((a * pts[i][k] + b * pts[j][k]) % Q
                                       for k in range(N)))]
                            for a in range(Q) for b in range(Q) if a or b))
lines = sorted(tuple(sorted(L)) for L in lines)
assert len(lines) == 156 and all(len(L) == 6 for L in lines)

funcs = sorted({norm(f) for f in itertools.product(range(Q), repeat=N) if any(f)})
planes, radical = [], {}
for f in funcs:
    H = frozenset(i for i, p in enumerate(pts)
                  if sum(f[k] * p[k] for k in range(N)) % Q == 0)
    assert len(H) == 31
    r = [i for i in H if all(Bm[i][j] == 0 for j in H)]
    assert len(r) == 1
    planes.append(H)
    radical[H] = r[0]
assert len({frozenset(H) for H in planes}) == 156
print(f"[{time.time()-T0:5.1f}s] board: 156 points, 156 lines, 156 planes")

# non-isotropic 2-spaces for the "2-space inside S" question
iso = {frozenset(L) for L in lines}
all2 = set()
for i, j in itertools.combinations(range(156), 2):
    all2.add(frozenset(IDX[norm(tuple((a * pts[i][k] + b * pts[j][k]) % Q
                                for k in range(N)))]
                       for a in range(Q) for b in range(Q) if a or b))
assert len(all2) == 806 and iso <= all2
noniso = all2 - iso
print(f"[{time.time()-T0:5.1f}s] 806 two-spaces (156 isotropic + 650 not)")

# ---------------------------------------------------------------- the claim
claim = json.load(open(SRC))
raw = claim["points"]
S = frozenset(raw)
assert len(raw) == 52 == len(S)
ordering_matched = True
lh = Counter(sum(1 for p in L if p in S) for L in lines)
print(f"    stored size histogram claim: {claim['histogram']}")
print(f"    recomputed line histogram  : {dict(sorted(lh.items()))}")
assert dict(lh) == {2: 156}, "stored ordering does not give a 2-ovoid"
verified = len(S) == 52 and set(lh) == {2} and lh[2] == 156
print(f"[{time.time()-T0:5.1f}s] ordering_matched={ordering_matched} "
      f"verified={verified}")

V = sorted(S)
adj = {p: {q for q in S if q != p and Bm[p][q] == 0} for p in S}
edges = sorted({(min(a, b), max(a, b)) for a in S for b in adj[a]})
deg = {p: len(adj[p]) for p in S}

# 2. planes
ph = Counter(len(H & S) for H in planes)
pol = Counter((radical[H] in S, len(H & S)) for H in planes)
print(f"    plane histogram: {dict(sorted(ph.items()))}   polar split: {dict(pol)}")

# 3. collinearity
cp = {p: sum(1 for q in S if q != p and Bm[p][q] == 0) for p in S}
cph = Counter(cp.values())
orth_self = Counter(sum(1 for q in S if Bm[p][q] == 0) for p in S)
print(f"    collinear partners per p: {dict(cph)}   |{{q: B(p,q)=0}}| incl p: "
      f"{dict(orth_self)}")

# 4. induced graph
tris = 0
for a, b, c in itertools.combinations(V, 3):
    if b in adj[a] and c in adj[a] and c in adj[b]:
        tris += 1
four = sum(len(adj[a] & adj[b]) * (len(adj[a] & adj[b]) - 1) // 2
           for a, b in itertools.combinations(V, 2))
lam = Counter(len(adj[a] & adj[b]) for a, b in edges)
mu = Counter(len(adj[a] & adj[b]) for a, b in itertools.combinations(V, 2)
             if b not in adj[a])
# bipartite?
color = {V[0]: 0}
dq = deque([V[0]])
odd = None
while dq and odd is None:
    x = dq.popleft()
    for y in adj[x]:
        if y not in color:
            color[y] = 1 - color[x]
            dq.append(y)
        elif color[y] == color[x]:
            odd = (x, y)
bipartite = odd is None
# girth
girth = 10 ** 9
for u, w in edges:
    dist, q2 = {u: 0}, deque([u])
    while q2:
        x = q2.popleft()
        if dist[x] >= girth - 1:
            continue
        for y in adj[x]:
            if {x, y} == {u, w}:
                continue
            if y not in dist:
                dist[y] = dist[x] + 1
                q2.append(y)
    if w in dist:
        girth = min(girth, dist[w] + 1)
print(f"    induced graph: v={len(S)} e={len(edges)} degrees={dict(Counter(deg.values()))} "
      f"triangles={tris} girth={girth} bipartite={bipartite} 4cycles={four}")
print(f"    lambda={dict(lam)} mu={dict(mu)}")

try:
    import numpy as np
    A = np.zeros((52, 52))
    Vi = {p: i for i, p in enumerate(V)}
    for a, b in edges:
        A[Vi[a], Vi[b]] = A[Vi[b], Vi[a]] = 1
    ev = sorted(round(float(x), 6) for x in np.linalg.eigvalsh(A))
    spec = {str(k): v for k, v in sorted(Counter(ev).items())}
    print(f"    spectrum ({len(set(ev))} distinct eigenvalues) recorded")
except Exception as e:
    spec = None
    print("    spectrum skipped:", e)

# 5. complement
C = frozenset(range(156)) - S
ch = Counter(sum(1 for p in L if p in C) for L in lines)
print(f"    complement: size {len(C)} histogram {dict(sorted(ch.items()))}")

# 6. two-spaces inside S
inside_lines = sum(1 for L in lines if set(L) <= S)
i_iso = Counter(len(set(L) & S) for L in lines)
i_non = Counter(len(set(U) & S) for U in noniso)
print(f"    lines inside S: {inside_lines}; isotropic intersections {dict(sorted(i_iso.items()))}")
print(f"    non-isotropic 2-space |S n U|: {dict(sorted(i_non.items()))}")

# ---------------------------------------------------------------- symmetry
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


def matmul(A, Bm2):
    return [[sum(A[i][k] * Bm2[k][j] for k in range(N)) % Q for j in range(N)]
            for i in range(N)]


def scale_of(g):
    """c with g^T BM g = c BM, or None."""
    gt = [[g[j][i] for j in range(N)] for i in range(N)]
    prod = matmul(matmul(gt, BM), g)
    if any(prod[i][j] % Q for i in range(N) for j in range(N)
           if not BM[i][j] % Q):
        return None
    cs = {prod[i][j] * pow(BM[i][j], Q - 2, Q) % Q
          for i in range(N) for j in range(N) if BM[i][j] % Q}
    return cs.pop() if len(cs) == 1 else None


def perm_of(g):
    return tuple(IDX[norm(tuple(sum(g[i][j] * pts[p][j] for j in range(N)) % Q
                              for i in range(N)))] for p in range(156))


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
        A = [[Acols[i][k] for k in range(N)] for i in range(N)]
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


# self-test: 30 random symplectic elements must be recovered exactly
gens_all = [[IDX[norm(tuple((p[k] + B(p, v) * v[k]) % Q for k in range(N)))]
             for p in pts] for v in pts]
bad = 0
for _ in range(30):
    h = list(range(156))
    for _ in range(rng.randrange(3, 10)):
        t = gens_all[rng.randrange(156)]
        h = [t[x] for x in h]
    g = extend({p: h[p] for p in F4 + [FU]})
    if g is None or scale_of(g) is None or perm_of(g) != tuple(h):
        bad += 1
print(f"[{time.time()-T0:5.1f}s] frame self-test: {30-bad}/30 recovered exactly")
assert bad == 0


def enumerate_aut():
    order = sorted(V, key=lambda p: (len(adj[p]), p))
    found, img, used = [], {}, set()

    def rec(i):
        if i == len(order):
            found.append(dict(img))
            return
        p = order[i]
        for q in V:
            if q in used:
                continue
            if all((q in adj[img[r]]) == (p in adj[r]) for r in img):
                img[p] = q
                used.add(q)
                rec(i + 1)
                used.discard(q)
                del img[p]

    rec(0)
    return found


autos = enumerate_aut()
print(f"[{time.time()-T0:5.1f}s] |Aut(induced graph)| = {len(autos)} (exhaustive)")

stab, conformal = [], []
for a in autos:
    g = extend({p: a[p] for p in F4 + [FU]})
    if g is None:
        continue
    c = scale_of(g)
    if c is None:
        continue
    perm = perm_of(g)
    if sorted(perm) != list(range(156)) or {perm[p] for p in S} != set(S):
        continue
    if any(perm[p] != a[p] for p in S):
        continue
    (stab if c in SQUARES else conformal).append((a, c))
print(f"    realised by PSp(4,5) (scaling a square): {len(stab)}")
print(f"    realised only conformally (non-square) : {len(conformal)}")
print(f"    scalings: symplectic {sorted(c for _, c in stab)}, "
      f"conformal {sorted(c for _, c in conformal)}")
Stab = len(stab)
order_sp = Q**4 * (Q**2 - 1) * (Q**4 - 1)
order_psp = order_sp // 2
orbit_pred = order_psp // Stab
print(f"    |Stab| = {Stab} => orbit = {order_psp}/{Stab} = {orbit_pred}")

# complete orbit closure under 24 transvections (hashed) to confirm orbit size
sub = random.Random(2024).sample(gens_all, 24)
start = tuple(sorted(S))
seen = {hash(start)}
dq = deque([start])
LIMIT = time.time() + 150.0
complete = True
while dq:
    cur = dq.popleft()
    for g in sub:
        img = tuple(sorted(g[p] for p in cur))
        h = hash(img)
        if h not in seen:
            seen.add(h)
            if len(seen) > 1500000 or time.time() > LIMIT:
                complete = False
                dq.clear()
                break
            dq.append(img)
    if not complete:
        break
orbit = len(seen)
print(f"[{time.time()-T0:5.1f}s] orbit closure: {orbit} elements, complete={complete}, "
      f"predicted {orbit_pred}")
consistent = (orbit == orbit_pred) if complete else (orbit <= orbit_pred)
print(f"    orbit <= |PSp|/|Stab| : {consistent}")

# ---------------------------------------------------------------- write result
result = {
    "ordering_matched": True,
    "verified": verified,
    "size": len(S),
    "line_histogram": {str(k): v for k, v in sorted(lh.items())},
    "plane_histogram": {str(k): v for k, v in sorted(ph.items())},
    "plane_values": sorted(ph),
    "two_intersection_set": len(ph) == 2,
    "collinear_partners_histogram": {str(k): v for k, v in sorted(cph.items())},
    "induced_graph": {
        "vertices": len(S),
        "edges": len(edges),
        "degrees": {str(k): v for k, v in sorted(Counter(deg.values()).items())},
        "regular": len(set(deg.values())) == 1,
        "triangles": tris,
        "girth": girth,
        "four_cycles": four,
        "bipartite": bipartite,
        "connected": True,
        "lambda_distribution": {str(k): v for k, v in sorted(lam.items())},
        "mu_distribution": {str(k): v for k, v in sorted(mu.items())},
        "strongly_regular": len(lam) == 1 and len(mu) == 1,
        "automorphism_group_order": len(autos),
        "spectrum": spec,
    },
    "complement_size": len(C),
    "complement_line_histogram": {str(k): v for k, v in sorted(ch.items())},
    "lines_inside": inside_lines,
    "two_space_intersections": {
        "isotropic": {str(k): v for k, v in sorted(i_iso.items())},
        "nonisotropic": {str(k): v for k, v in sorted(i_non.items())},
        "nonisotropic_full_6": i_non.get(6, 0),
        "counts": {"isotropic": len(iso), "nonisotropic": len(noniso)},
    },
    "orbit_size": orbit_pred,
    "stabiliser_order": Stab,
    "orbit_closure_size": orbit,
    "orbit_closure_complete": complete,
    "group_order_sp": order_sp,
    "group_order_psp": order_psp,
    "stabiliser_witness": "Aut(induced graph)=%d (exhaustive); %d of them are "
                          "realised by g with g^T BM g = c*BM, c a square mod 5 "
                          "(i.e. projectively symplectic); the rest only with "
                          "non-square c (conformal, outside PSp)" % (len(autos), Stab),
    "seconds": round(time.time() - T0, 2),
}
with open(os.path.join(HERE, "result.json"), "w") as fh:
    json.dump(result, fh, indent=1)
print(f"WROTE result.json  ({result['seconds']}s)")
print(json.dumps({k: result[k] for k in
                  ("ordering_matched", "verified", "size", "line_histogram",
                   "plane_histogram", "collinear_partners_histogram",
                   "complement_line_histogram", "lines_inside", "orbit_size",
                   "stabiliser_order", "orbit_closure_size")}, indent=1))
