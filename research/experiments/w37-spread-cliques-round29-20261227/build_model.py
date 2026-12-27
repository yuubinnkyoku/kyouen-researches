#!/usr/bin/env python3
"""Round29 scratch: exact F49 self-adjoint map model, 294-vertex nonsingular
difference graph, validation against tracked wplane geometry and tracked 1176
spreads. Read-only on tracked files; writes only to this scratch directory.
"""
from __future__ import annotations
import hashlib, itertools, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

P = 7
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def sub(x, y): return ((x[0] - y[0]) % P, (x[1] - y[1]) % P)
def mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)
def scale(k, x): return ((k * x[0]) % P, (k * x[1]) % P)
def sq(x): return mul(x, x)
def pw(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
ZERO = (0, 0); ONE = (1, 0); W = (0, 1)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted([x for x in FN if pw(x, 8) == ONE])
assert len(MU8) == 8
assert neg(ONE) in MU8
assert all(pw(x, 7) == (x[0], (-x[1]) % P) for x in F)

def T(x, y):
    return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)

def canon(v):
    v = [c % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((a * inv) % P for a in v)
    raise ValueError("zero")

def projectify_points(gens):
    return frozenset(canon([(s * gens[0][k] + t * gens[1][k]) % P for k in range(4)])
                     for s, t in itertools.product(range(P), repeat=2) if s or t)

t0 = time.time()
geo = wplane.build(7)
pts = geo["pts"]; idx_pt = {p: i for i, p in enumerate(pts)}
lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
assert len(pts) == 400 and len(lines) == 400 and len(set(lines)) == 400
lines_by_idx = {tuple(sorted(L)): i for i, L in enumerate(geo["iso_lines"])}
assert lines == [tuple(sorted(L)) for L in geo["iso_lines"]]

def line_index_from_gens(gens):
    pset = projectify_points(gens)
    idxs = tuple(sorted(idx_pt[p] for p in pset))
    return lines_by_idx[idxs]

# S0 and axes, matching tracked round28 certificate model
S0 = []
t_param = {}
for t in F:
    xs = [ONE, W]
    ys = [mul(t, x) for x in xs]
    pts_T = [T(x, y) for x, y in zip(xs, ys)]
    li = line_index_from_gens(pts_T)
    S0.append(li); t_param[t] = li
L_inf = line_index_from_gens([(0, 0, 1, 0), (0, 0, 0, 1)])
S0.append(L_inf)
assert len(set(S0)) == 50
S0 = sorted(S0)
L0 = t_param[ZERO]
assert L0 == line_index_from_gens([T(ONE, ZERO), T(W, ZERO)])
assert len({p for i in S0 for p in lines[i]}) == 400
assert all(len(set(lines[i]) & set(lines[j])) == 0 for i, j in itertools.combinations(S0, 2))
line_sets = [set(L) for L in lines]

def phi(a, b, x):
    return add(mul(a, x), scale(b, pw(x, 7)))

maps = []
for ai in F:
    for b in range(P):
        im1 = phi(ai, b, ONE); imw = phi(ai, b, W)
        det = (im1[0] * imw[1] - im1[1] * imw[0]) % P
        sing = det == 0
        # nonsingularity iff no nonzero kernel vector
        assert sing == any(phi(ai, b, x) == ZERO for x in FN)
        # criterion from round28: b=0 sing iff a=0; b!=0 sing iff a in b*mu8
        if b == 0:
            assert sing == (ai == ZERO)
        else:
            bm = {(b * u[0] % P, b * u[1] % P) for u in MU8}
            assert sing == (ai in bm), (ai, b, det)
            assert sing == (ai != ZERO and neg(mul(ai, (pow(b, -1, P), 0))) in MU8)
        li = line_index_from_gens([T(ONE, im1), T(W, imw)])
        maps.append({"a": ai, "b": b, "det": det, "singular": sing, "line": li})

nonsing = [m for m in maps if not m["singular"]]
sing = [m for m in maps if m["singular"]]
assert len(maps) == 343 and len(nonsing) == 294 and len(sing) == 49
assert len({m["line"] for m in nonsing}) == 294
# nonsingular graphs are exactly tracked lines skew to both axes
skew_both = []
for li, L in enumerate(lines):
    if li in (L0, L_inf): continue
    if not (set(L) & line_sets[L0]) and not (set(L) & line_sets[L_inf]):
        skew_both.append(li)
assert {m["line"] for m in nonsing} == set(skew_both) and len(skew_both) == 294
assert {m["line"] for m in nonsing if m["b"] == 0} == set(S0) - {L0, L_inf}
assert len([m for m in nonsing if m["b"] == 0]) == 48
assert len([m for m in nonsing if m["b"] != 0]) == 246

# vertices = 294 nonsingular maps, indexed in model order (b, a lex? currently a outer, b inner)
# Reorder by b then a for clean layers.
verts = sorted(nonsing, key=lambda m: (m["b"], m["a"]))
N = len(verts)
line_to_vert = {m["line"]: i for i, m in enumerate(verts)}
mu8_scaled = {d: {(d * u[0] % P, d * u[1] % P) for u in MU8} for d in range(1, P)}

def det_diff(mi, mj):
    da = sub(mi["a"], mj["a"]); db = (mi["b"] - mj["b"]) % P
    im1 = phi(da, db, ONE); imw = phi(da, db, W)
    return (im1[0] * imw[1] - im1[1] * imw[0]) % P

t1 = time.time()
adj = [0] * N  # bitset as Python int
edge_count = 0
bad = 0
for i in range(N):
    mi = verts[i]; Li = line_sets[mi["line"]]
    for j in range(i + 1, N):
        mj = verts[j]
        da = sub(mi["a"], mj["a"]); db = (mi["b"] - mj["b"]) % P
        # three independent edge criteria
        algebra = (da != ZERO) if db == 0 else (da not in mu8_scaled[db])
        direct = det_diff(mi, mj) != 0
        geom = not (Li & line_sets[mj["line"]])
        if not (algebra == direct == geom):
            bad += 1
            if bad < 10:
                print("MISMATCH", i, j, mi, mj, algebra, direct, geom)
        if direct:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
            edge_count += 1
assert bad == 0, bad
assert all(not (adj[i] >> i & 1) for i in range(N))
deg = [adj[i].bit_count() for i in range(N)]
print("N", N, "edges", edge_count, "bad", bad, "build sec", round(t1 - t0, 2))

# vertex layer info and checks
layer_sizes = {}
for i, m in enumerate(verts):
    layer_sizes[m["b"]] = layer_sizes.get(m["b"], 0) + 1
assert layer_sizes == {0: 48, **{b: 41 for b in range(1, 7)}}
# check adjacency only depends on difference in ambient additive group; and
# in complement H, edges only between different b-layers, with Delta a in d*mu8.
H_edges = 0
for i in range(N):
    for j in range(i + 1, N):
        if not (adj[i] >> j & 1):
            mi, mj = verts[i], verts[j]
            db = (mi["b"] - mj["b"]) % P
            da = sub(mi["a"], mj["a"])
            assert db != 0 and da in mu8_scaled[db]
            H_edges += 1
assert H_edges == sum(deg) // 2 * 0 + (N * (N - 1) // 2 - edge_count)
print("degree histogram", {d: deg.count(d) for d in sorted(set(deg))}, "H edges", H_edges)
print("degree by b:", {b: sorted(set(deg[i] for i, m in enumerate(verts) if m["b"] == b)) for b in range(P)})

# tracked spreads
pack_path = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
pack = json.loads(pack_path.read_text())
spreads = [set(s) for s in pack["spreads"]]
assert len(spreads) == 1176 and all(len(s) == 50 for s in spreads)
assert set(S0) == spreads[8]
contain_both = [i for i, s in enumerate(spreads) if {L0, L_inf} <= s]
tracked_cliques = {}
for si in contain_both:
    rest = sorted(spreads[si] - {L0, L_inf})
    assert all(li in line_to_vert for li in rest)
    vs = [line_to_vert[li] for li in rest]
    assert len(set(vs)) == 48
    # clique check
    for x, y in itertools.combinations(vs, 2):
        assert adj[x] >> y & 1
    tracked_cliques[si] = vs
assert 8 in tracked_cliques and set(line_to_vert[li] for li in S0 if li not in (L0, L_inf)) == set(tracked_cliques[8])
for si, vs in tracked_cliques.items():
    assert set(verts[v]["line"] for v in vs) == spreads[si] - {L0, L_inf}
print("tracked spreads containing both L0,Linf:", contain_both)
# classify tracked spreads by intersection with axes / S0 maybe
from collections import Counter
print("tracked spreads intersection-size with S0:", Counter(len(s & set(S0)) for s in spreads))
print("tracked spreads containing L0:", sum(L0 in s for s in spreads), "containing Linf:", sum(L_inf in s for s in spreads))
# pairwise intersections
print("tracked pairwise disjoint count:", pack["disjoint_pair_count"], "stored disjoint_pairs", len(pack["disjoint_pairs"]))

out = {
    "model": {"P": P, "field": "F49=F7[w]/(w^2-3)", "mu8": [list(x) for x in MU8],
              "L0": L0, "Linf": L_inf, "S0_indices": S0, "S0_pack_index": 8,
              "S0_line_t_to_index": {str(list(k)): v for k, v in t_param.items()}},
    "vertices": [{"i": i, "a": list(m["a"]), "b": m["b"], "det": m["det"], "line": m["line"]} for i, m in enumerate(verts)],
    "edges_ints": adj,
    "stats": {"N": N, "edges": edge_count, "degree_hist": {str(d): deg.count(d) for d in sorted(set(deg))},
              "layer_sizes": {str(k): v for k, v in layer_sizes.items()},
              "bad_criterion_triples": bad},
    "tracked": {"spreads_containing_both_axes": contain_both,
                "tracked_cliques_vertex_indices": {str(k): v for k, v in tracked_cliques.items()},
                "pack_disjoint_pair_count": pack["disjoint_pair_count"],
                "pack_pair_intersection_hist": pack["pairwise_intersection_size_histogram"],
                "spreads_containing_L0": sum(L0 in s for s in spreads),
                "spreads_containing_Linf": sum(L_inf in s for s in spreads),
                "s0_intersection_hist": {str(k): v for k, v in Counter(len(s & set(S0)) for s in spreads).items()}},
}
(HERE / "model.json").write_text(json.dumps(out, sort_keys=True))
# compact graph input for C++: n m then edges u v
with open(HERE / "graph_edges.txt", "w") as f:
    f.write(f"{N} {edge_count}\n")
    for i in range(N):
        for j in range(i + 1, N):
            if adj[i] >> j & 1:
                f.write(f"{i} {j}\n")
# vertex table for C++ / reporting
with open(HERE / "vertices.txt", "w") as f:
    for i, m in enumerate(verts):
        f.write(f"{i} {m['a'][0]} {m['a'][1]} {m['b']} {m['det']} {m['line']}\n")
print("wrote model.json graph_edges.txt vertices.txt sec", round(time.time() - t0, 2))
