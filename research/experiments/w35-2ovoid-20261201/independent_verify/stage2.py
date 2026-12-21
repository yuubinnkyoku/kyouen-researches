"""Stage 2: structure of S + exact stabiliser via rigidity of the induced graph.

Key facts used:
 * the induced (collinearity) graph on S is invariant under any g preserving S;
 * S spans F_5^4, so the pointwise stabiliser is trivial  =>  Stab(S) embeds
   faithfully into Aut(induced graph);
 * hence Aut(graph) = 1 forces |Stab(S)| = 1 and |orbit| = |PSp(4,5)|.
1-WL colour refinement that ends discrete proves Aut(graph) = 1 outright.
"""
import itertools
import json
import os
import time
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()

# ---- rebuild the board exactly as in verify.py ------------------------------
Q, N = 5, 4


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
assert len(pts) == 156


def span_of(v, w):
    return frozenset(IDX[norm(tuple((a * v[k] + b * w[k]) % Q for k in range(N)))]
                     for a in range(Q) for b in range(Q) if a or b)


lines = set()
for i, j in itertools.combinations(range(156), 2):
    if B(pts[i], pts[j]) == 0:
        lines.add(span_of(pts[i], pts[j]))
lines = sorted(tuple(sorted(L)) for L in lines)
assert len(lines) == 156

funcs = sorted({norm(f) for f in itertools.product(range(Q), repeat=N) if any(f)})
planes = []
radical_of_plane = {}
for f in funcs:
    H = frozenset(i for i, p in enumerate(pts)
                  if sum(f[k] * p[k] for k in range(N)) % Q == 0)
    planes.append(H)
    # radical of H = set of points orthogonal to all of H = the point <f dual>
    rad = [p for p in pts if all(B(p, q) == 0 for q in (pts[i] for i in H))]
    assert len(rad) == 1, len(rad)
    radical_of_plane[H] = IDX[rad[0]]

with open(os.path.join(HERE, "..", "..", "cis-constant-intersection-20261201",
                       "output", "w35_ovoid.json")) as fh:
    raw = json.load(fh)["points"]
S = frozenset(raw)
assert len(S) == 52
V = sorted(S)
adj = {p: {q for q in S if q != p and B(pts[p], pts[q]) == 0} for p in S}
deg = {p: len(adj[p]) for p in S}
edges = sorted({(min(a, b), max(a, b)) for a in S for b in adj[a]})
print(f"[{time.time()-T0:5.1f}s] S loaded; |S|={len(S)} edges={len(edges)} "
      f"degrees={sorted(set(deg.values()))}")

out = {}

# ---- polarity / plane structure ---------------------------------------------
by_size = Counter(len(H & S) for H in planes)
pol = Counter()
for H in planes:
    r = radical_of_plane[H]
    pol[(r in S, len(H & S))] += 1
print("    plane |S n H| histogram:", dict(sorted(by_size.items())))
print("    polar hyperplanes: (radical in S, |S n H|) ->", dict(pol))
orth = Counter(sum(1 for q in S if B(pts[p], pts[q]) == 0) for p in S)
print("    |{q in S : B(p,q)=0}| over p in S:", dict(sorted(orth.items())))
out["polar_planes"] = {
    "planes_with_7": by_size.get(7),
    "planes_with_12": by_size.get(12),
    "radical_in_S_and_7": pol.get((True, 7)),
    "radical_not_in_S_and_12": pol.get((False, 12)),
    "other_combinations": {str(k): v for k, v in pol.items()
                          if k not in ((True, 7), (False, 12))},
    "note": "the 52 planes meeting S in 7 points are exactly the polars p^perp, p in S",
}
out["orthogonal_in_S_including_self"] = {str(k): v for k, v in sorted(orth.items())}

# span of S
rows = [pts[p] for p in S]
rank = 0
rref = []
for v in rows:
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
        rank += 1
print("    rank of S (dim of span):", rank)
out["span_dimension"] = rank

# ---- graph invariants --------------------------------------------------------
def common(a, b):
    return len(adj[a] & adj[b])


lam = Counter(common(a, b) for a, b in edges)
non = Counter(common(a, b) for a, b in itertools.combinations(V, 2)
              if b not in adj[a])
print("    adjacent common-neighbour dist:", dict(sorted(lam.items())),
      " nonadjacent:", dict(sorted(non.items())))
out["lambda_distribution"] = {str(k): v for k, v in sorted(lam.items())}
out["mu_distribution"] = {str(k): v for k, v in sorted(non.items())}
out["strongly_regular"] = (len(lam) == 1 and len(non) == 1)

# girth and odd cycle
girth = 10 ** 9
for (u, w) in edges:
    dist = {u: 0}
    dq = deque([u])
    while dq:
        x = dq.popleft()
        if dist[x] >= girth - 1:
            continue
        for y in adj[x]:
            if {x, y} == {u, w}:
                continue
            if y not in dist:
                dist[y] = dist[x] + 1
                dq.append(y)
    if w in dist:
        girth = min(girth, dist[w] + 1)
print("    girth:", girth)
out["girth"] = girth

# odd cycle witness (BFS parity)
par = {V[0]: None}
col = {V[0]: 0}
oddcycle = None
dq = deque([V[0]])
while dq and oddcycle is None:
    x = dq.popleft()
    for y in adj[x]:
        if y not in col:
            col[y] = 1 - col[x]
            par[y] = x
            dq.append(y)
        elif col[y] == col[x] and par[x] != y:
            oddcycle = (x, y)
print("    non-bipartite witness (same-colour edge):", oddcycle,
      " colour classes:", sorted(Counter(col.values()).values()))
out["bipartite"] = oddcycle is None
out["colour_classes"] = sorted(Counter(col.values()).values()) if oddcycle else None

# 4-cycles count
four = 0
for a, b in itertools.combinations(V, 2):
    c = common(a, b)
    four += c * (c - 1) // 2
print("    4-cycles:", four)
out["four_cycles"] = four

try:
    import numpy as np
    A = np.zeros((52, 52))
    Vi = {p: i for i, p in enumerate(V)}
    for a, b in edges:
        A[Vi[a], Vi[b]] = A[Vi[b], Vi[a]] = 1
    ev = sorted(round(float(x), 6) for x in np.linalg.eigvalsh(A))
    spec = Counter(ev)
    print("    spectrum:", dict(sorted(spec.items())))
    out["spectrum"] = {str(k): v for k, v in sorted(spec.items())}
except Exception as e:  # pragma: no cover
    print("    spectrum skipped:", e)

# ---- 1-WL refinement (discrete => Aut(graph) = 1) ---------------------------
color = {p: 0 for p in V}
for it in range(60):
    sig = {p: (color[p], tuple(sorted(color[q] for q in adj[p]))) for p in V}
    keys = {s: i for i, s in enumerate(sorted(set(sig.values()), key=repr))}
    new = {p: keys[sig[p]] for p in V}
    if len(set(new.values())) == len(set(color.values())):
        color = new
        break
    color = new
ncls = len(set(color.values()))
print(f"    1-WL: {ncls} colour classes", end=" ")
print(dict(sorted(Counter(color.values()).items())) if ncls < 20 else "")
out["wl_classes"] = ncls
out["aut_trivial_from_1wl"] = ncls == len(V)

# ---- exact automorphism count (backtracking, only if 1-WL not discrete) -----
def aut_count(limit=2_000_000):
    order_src = sorted(V, key=lambda p: (len(adj[p]), p))
    nodes = [0]
    found = 0
    img = {}
    used = set()

    def cand(p):
        return [q for q in V if q not in used
                and len(adj[q]) == len(adj[p])
                and all((q in adj[img[r]]) == (p in adj[r]) for r in img)]

    def rec(i):
        nonlocal found
        nodes[0] += 1
        if nodes[0] > limit:
            return
        if i == len(order_src):
            found += 1
            return
        p = order_src[i]
        for q in cand(p):
            img[p] = q
            used.add(q)
            rec(i + 1)
            used.discard(q)
            del img[p]
            if nodes[0] > limit:
                return

    rec(0)
    return found, nodes[0]


if ncls == len(V):
    aut, nodes = 1, 0
else:
    aut, nodes = aut_count()
print(f"    |Aut(induced graph)| = {aut} (search nodes {nodes})")
out["graph_aut_order"] = aut

order_sp = Q**4 * (Q**2 - 1) * (Q**4 - 1)
order_psp = order_sp // 2
if aut == 1 and rank == 4:
    orbit = order_psp
    stab = 1
    exact = True
else:
    orbit = None
    stab = None
    exact = False
print(f"    => orbit size {orbit}, stabiliser order {stab} (exact={exact})")

out.update({
    "orbit_size": orbit,
    "stabiliser_order": stab,
    "stabiliser_exact": exact,
    "orbit_reasoning": "Aut(induced graph)=1 and S spans F_5^4 => pointwise "
                       "stabiliser trivial => Stab(S)=1 => orbit=|PSp(4,5)|",
    "graph_aut_order": aut,
    "seconds": round(time.time() - T0, 2),
})
with open(os.path.join(HERE, "stage2.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print(f"total {time.time()-T0:.1f}s")
