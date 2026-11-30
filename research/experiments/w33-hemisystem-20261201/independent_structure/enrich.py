"""
Enrichment / extra structure for the W(3,3) hemisystems.

Re-uses the board and the exhaustive solution list computed in hemisystem.py
(importing that module recomputes everything in ~2 seconds and rewrites
result.json identically).  Adds:
  * element-order structure of the stabiliser  -> identification as A5
  * setwise stabiliser of {S, S^c}, its order and order profile
  * the induced collinearity graph on S: edges, triangles, girth, diameter,
    exact characteristic polynomial and spectrum, local action on the neighbours
  * how many hemisystems contain a given collinear / non-collinear pair
  * how many of the 90 non-isotropic 2-spaces inside S pass through each point
Writes structure_extra.json.  Nothing outside this directory is touched.
"""

import itertools
import json
import math
from collections import Counter, deque

import hemisystem as H

log = H.log
pts, lines, adj, N, NL = H.pts, H.lines, H.adj, H.N, H.NL
hemi, rep, G, gens, ident = H.hemi, H.rep, H.G, H.gens, H.ident

def bits(m):
    out = []
    while m:
        low = m & -m
        out.append(low.bit_length() - 1)
        m ^= low
    return out

def perm_order(g):
    seen = [False] * N
    o = 1
    for i in range(N):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = g[j]
                l += 1
            o = o * l // math.gcd(o, l)
    return o

Srep = set(bits(rep))
comp = ((1 << N) - 1) ^ rep

# ---------------------------------------------------------- stabiliser structure
stab_els = [g for g in G if all((g[p] in Srep) == (p in Srep) for p in range(N))]
swap_els = [g for g in G if all((g[p] in Srep) == (p not in Srep) for p in range(N))]
setwise = stab_els + swap_els
log("stab(S) order:", len(stab_els), " swap(S,S^c) order:", len(swap_els),
    " setwise stab of {S,S^c}:", len(setwise))
assert len(setwise) == len(stab_els) + len(swap_els)

orders_stab = Counter(perm_order(g) for g in stab_els)
orders_setwise = Counter(perm_order(g) for g in setwise)
log("stab(S) element orders:", dict(sorted(orders_stab.items())))
log("setwise({S,S^c}) element orders:", dict(sorted(orders_setwise.items())))

# orbits of stab(S) on S, and of the point stabiliser on the 4 S-neighbours of p0
seen_o = set()
stab_orbits = []
for q in sorted(Srep):
    if q in seen_o:
        continue
    orb = {g[q] for g in stab_els}
    seen_o |= orb
    stab_orbits.append(sorted(orb))
log("stab(S) orbits on S:", [len(o) for o in stab_orbits])

# point stabiliser inside stab(S)
p0 = min(Srep)
pt_stab = [g for g in stab_els if g[p0] == p0]
local_orbits = []
seen = set()
for q in sorted(Srep):
    if q in seen:
        continue
    orb = {g[q] for g in pt_stab}
    # closure
    changed = True
    while changed:
        changed = False
        for g in pt_stab:
            for r in list(orb):
                if g[r] not in orb:
                    orb.add(g[r])
                    changed = True
    seen |= orb
    local_orbits.append(sorted(orb))
log("point stabiliser in stab(S):", len(pt_stab),
    " orbits on S:", [len(o) for o in local_orbits])

# orbits of stab(S) on the 4 graph-neighbours of p0 inside S
nb = sorted(adj[p0] & Srep)
norb = set()
seen2 = set()
for q in nb:
    if q in seen2:
        continue
    orb = {g[q] for g in pt_stab}
    seen2 |= orb
    norb.add(tuple(sorted(orb)))
log("action of point stabiliser on the 4 S-neighbours of p0:", sorted(norb))

# ------------------------------------------------- inducing graph on S, exactly
Vs = sorted(Srep)
idxv = {p: i for i, p in enumerate(Vs)}
n = len(Vs)
Asub = [[0] * n for _ in range(n)]
for i, p in enumerate(Vs):
    for j, q in enumerate(Vs):
        if i != j and q in adj[p]:
            Asub[i][j] = 1
edges = sum(sum(r) for r in Asub) // 2
tri = 0
for i in range(n):
    for j in range(i + 1, n):
        if Asub[i][j]:
            tri += sum(1 for k in range(n) if Asub[i][k] and Asub[j][k]) // 1
tri //= 3
# common-neighbour distribution over edges / non-edges
cn_edge = Counter()
cn_nonedge = Counter()
for i in range(n):
    for j in range(i + 1, n):
        c = sum(1 for k in range(n) if Asub[i][k] and Asub[j][k])
        (cn_edge if Asub[i][j] else cn_nonedge)[c] += 1

import sympy
Mx = sympy.Matrix(Asub)
cp = Mx.charpoly()
cp_fact = sympy.factor(cp.as_expr())
eig = sorted(Mx.eigenvals().items(), key=lambda kv: sympy.re(sympy.N(kv[0])))
spectrum = [[str(k), int(v)] for k, v in eig]
log("induced graph: v=%d e=%d triangles=%d" % (n, edges, tri))
log("char poly:", cp_fact)
log("spectrum:", spectrum)
log("common neighbours on edges:", dict(cn_edge), " on non-edges:", dict(cn_nonedge))

# girth / diameter of the induced graph
def bfs(s):
    d = {s: 0}
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for v in adj[u] & Srep:
            if v not in d:
                d[v] = d[u] + 1
                dq.append(v)
    return d
diam = 0
for s in Vs:
    d = bfs(s)
    diam = max(diam, max(d.values()))
    assert len(d) == n, "induced graph is disconnected!"
four_cycles = sum(cnt * (c * (c - 1)) // 2
                  for c, cnt in list(cn_edge.items()) + list(cn_nonedge.items()))
girth = 3 if tri else (4 if four_cycles else 99)
log("induced graph: connected=True diameter=%d triangles=%d 4-cycles=%d girth=%s"
    % (diam, tri, four_cycles, girth))

# ------------------------------------------- pair statistics (consistency checks)
cnt_collinear = 0
cnt_nonisoc = 0
pair_coll = Counter()
pair_non = Counter()
for h in hemi:
    Sh = set(bits(h))
    for a, b in itertools.combinations(sorted(Sh), 2):
        if b in adj[a]:
            pair_coll[(a, b)] += 1
        else:
            pair_non[(a, b)] += 1
n_coll = len(set(pair_coll))
n_non = len(set(pair_non))
assert n_coll == 240 and n_non == 540, (n_coll, n_non)
assert len(set(pair_coll.values())) == 1
assert len(set(pair_non.values())) == 1
log("hemisystems through a collinear pair:", set(pair_coll.values()),
    " through a non-collinear pair:", set(pair_non.values()))

# ------------------------------------- non-isotropic 2-spaces through points of S
noniso2 = []
for L in H.__dict__.get("noniso2", []):
    noniso2.append(set(L))
if not noniso2:
    all2 = set()
    for i in range(N):
        for j in range(i + 1, N):
            all2.add(H.span2(i, j))
    noniso2 = [set(L) for L in all2 if L not in set(lines)]
inside = [L for L in noniso2 if L <= Srep]
per_point = Counter()
for L in inside:
    for p in L:
        per_point[p] += 1
log("non-isotropic 2-spaces inside S:", len(inside),
    " incidence per point of S:", dict(per_point))
log("concurrency of the 10 inside S (how many S-points shared between pairs):",
    Counter(len(a & b) for a, b in itertools.combinations(inside, 2)))

extra = {
    "stabiliser": {
        "order_in_PSp43_acting_on_40_points": len(stab_els),
        "order_in_Sp43": 2 * len(stab_els),
        "element_order_profile": dict(sorted(orders_stab.items())),
        "isomorphic_to_A5": dict(sorted(orders_stab.items())) ==
                            {1: 1, 2: 15, 3: 20, 5: 24},
        "orbits_on_S": [len(o) for o in stab_orbits],
        "transitive_on_S": len(stab_orbits) == 1,
        "point_stabiliser_order": len(pt_stab),
        "point_stabiliser_orbits_on_S": [len(o) for o in local_orbits],
        "point_stabiliser_orbits_on_4_neighbours": sorted(norb),
        "num_g_swapping_S_with_complement": len(swap_els),
        "setwise_stabiliser_of_pair_order": len(setwise),
        "setwise_stabiliser_order_profile": dict(sorted(orders_setwise.items())),
    },
    "induced_collinearity_graph_on_S": {
        "vertices": n, "edges": edges, "regular_degree": 4,
        "triangles": tri,
        "common_neighbours_on_edges": dict(sorted(cn_edge.items())),
        "common_neighbours_on_nonedges": dict(sorted(cn_nonedge.items())),
        "connected": True, "diameter": diam, "girth": girth,
        "four_cycles": four_cycles,
        "characteristic_polynomial": str(cp_fact),
        "spectrum": spectrum,
    },
    "pair_counts": {
        "hemisystems_through_a_collinear_pair": sorted(set(pair_coll.values())),
        "hemisystems_through_a_noncollinear_pair": sorted(set(pair_non.values())),
        "num_collinear_pairs": n_coll, "num_noncollinear_pairs": n_non,
    },
    "nonisotropic_2spaces": {
        "total": len(noniso2),
        "inside_S": len(inside),
        "per_point_incidence": dict(per_point),
        "pairwise_intersection_sizes": dict(Counter(
            len(a & b) for a, b in itertools.combinations(inside, 2))),
        "sets_inside_S": [sorted(L) for L in inside],
    },
}
with open("structure_extra.json", "w", encoding="utf-8") as f:
    json.dump(extra, f, indent=1)
log("wrote structure_extra.json")
log("EXTRA SUMMARY:", json.dumps({
    "stab_order_PSp": len(stab_els), "stab_order_Sp43": 2 * len(stab_els),
    "stab_is_A5": extra["stabiliser"]["isomorphic_to_A5"],
    "swap_elems": len(swap_els), "setwise_order": len(setwise),
    "induced_graph": {"e": edges, "tri": tri, "diam": diam,
                      "spectrum": spectrum},
    "noniso_inside": len(inside),
}))
