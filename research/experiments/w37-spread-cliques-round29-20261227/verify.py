#!/usr/bin/env python3
"""Round29 independent verification and result packaging (scratch only).

Recomputes the exact F49 model/wplane mapping, checks the three edge
criterion formulations, decodes the exhaustive C++ exact-cover output,
validates every 50-line spread on tracked geometry, compares with tracked1176,
and reruns the exact-cover enumeration with an independent Python bitset
Algorithm X. Writes results.json and cliques_lines.json.
"""
from __future__ import annotations
import collections, hashlib, itertools, json, struct, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane

P = 7
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def sub(x, y): return ((x[0] - y[0]) % P, (x[1] - y[1]) % P)
def mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)
def scale(k, x): return ((k * x[0]) % P, (k * x[1]) % P)
def pw(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
ZERO = (0, 0); ONE = (1, 0); W = (0, 1)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted(x for x in FN if pw(x, 8) == ONE)
assert len(MU8) == 8 and neg(ONE) in MU8
assert all(pw(x, 7) == (x[0], (-x[1]) % P) for x in F)

def T(x, y): return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)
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

geo = wplane.build(7)
pts = geo["pts"]; idx_pt = {p: i for i, p in enumerate(pts)}
lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
assert len(pts) == 400 and len(lines) == 400 and len(set(lines)) == 400
lines_by_idx = {tuple(sorted(L)): i for i, L in enumerate(geo["iso_lines"])}
geom_sha = hashlib.sha256("\n".join(",".join(map(str, L)) for L in lines).encode()).hexdigest()

def line_index_from_gens(gens):
    idxs = tuple(sorted(idx_pt[p] for p in projectify_points(gens)))
    return lines_by_idx[idxs]

t_param = {}; S0 = []
for t in F:
    xs = [ONE, W]; ys = [mul(t, x) for x in xs]
    li = line_index_from_gens([T(x, y) for x, y in zip(xs, ys)])
    S0.append(li); t_param[t] = li
L_inf = line_index_from_gens([(0, 0, 1, 0), (0, 0, 0, 1)])
S0.append(L_inf)
S0 = sorted(S0); L0 = t_param[ZERO]
assert len(set(S0)) == 50 and len({p for li in S0 for p in lines[li]}) == 400

def phi(a, b, x): return add(mul(a, x), scale(b, pw(x, 7)))

# --- cross-check tracked round28 certificate ---
cert = json.loads((ROOT / "research/experiments/w37-extendable-moments-round28-20261227/certificate.json").read_text())
assert geom_sha == cert["geometry_sha256_lines"]
assert sorted([list(x) for x in MU8]) == cert["field"]["mu8"]
assert S0 == cert["S0"]["indices"] and L0 == cert["S0"]["L0"] and L_inf == cert["S0"]["Linf"]
assert cert["S0"]["pack_index"] == 8
assert {str(list(k)): v for k, v in t_param.items()} == cert["S0"]["line_t_to_index"]
print("round28 certificate cross-check OK; geometry sha", geom_sha)

# --- recompute 343 maps independently and compare model.json ---
model = json.loads((HERE / "model.json").read_text())
V = model["vertices"]; adj = model["edges_ints"]
assert len(V) == 294
maps = []
for ai in F:
    for b in range(P):
        im1 = phi(ai, b, ONE); imw = phi(ai, b, W)
        det = (im1[0] * imw[1] - im1[1] * imw[0]) % P
        sing = det == 0
        assert sing == any(phi(ai, b, x) == ZERO for x in FN)
        if b == 0:
            assert sing == (ai == ZERO)
        else:
            bm = {scale(b, u) for u in MU8}
            assert sing == (ai in bm)
            assert sing == (ai != ZERO and neg(mul(ai, (pow(b, -1, P), 0))) in MU8)
        maps.append({"a": ai, "b": b, "det": det, "sing": sing, "line": line_index_from_gens([T(ONE, im1), T(W, imw)])})
nonsing = sorted([m for m in maps if not m["sing"]], key=lambda m: (m["b"], m["a"]))
assert len(maps) == 343 and len(nonsing) == 294
assert [(tuple(v["a"]), v["b"], v["det"], v["line"]) for v in V] == [(m["a"], m["b"], m["det"], m["line"]) for m in nonsing]
print("343 maps recomputed; 294 vertices match model.json")

mu8_scaled = {d: {scale(d, u) for u in MU8} for d in range(1, P)}
line_sets = [set(L) for L in lines]
bad = 0; edge_bits = [0] * 294
for i in range(294):
    mi = nonsing[i]; Li = line_sets[mi["line"]]
    for j in range(i + 1, 294):
        mj = nonsing[j]
        da = sub(mi["a"], mj["a"]); db = (mi["b"] - mj["b"]) % P
        alg = (da != ZERO) if db == 0 else (da not in mu8_scaled[db])
        im1 = phi(da, db, ONE); imw = phi(da, db, W)
        direct = (im1[0] * imw[1] - im1[1] * imw[0]) % P != 0
        geom = not (Li & line_sets[mj["line"]])
        if not (alg == direct == geom): bad += 1
        if direct:
            edge_bits[i] |= 1 << j
            edge_bits[j] |= 1 << i
assert bad == 0 and edge_bits == adj
assert sum(x.bit_count() for x in adj) // 2 == 37023
assert all((adj[i] >> j & 1) == (adj[j] >> i & 1) for i in range(294) for j in range(i + 1, 294))
print("all 43,071 pairs: algebra == det(diff) == geometric skew OK; stored graph matches")

# --- decode C++ exhaustive enumeration ---
raw = (HERE / "cliques_all.bin").read_bytes()
assert len(raw) == 21 * 96, len(raw)
sols_cpp = [tuple(sorted(struct.unpack_from("<48H", raw, k * 96))) for k in range(21)]
assert len(set(sols_cpp)) == 21

pack_path = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
pack = json.loads(pack_path.read_text())
spreads = [set(s) for s in pack["spreads"]]
assert len(spreads) == 1176 and all(len(s) == 50 for s in spreads) and len(set(map(tuple, map(sorted, spreads)))) == 1176
spread_key = {tuple(sorted(s)): i for i, s in enumerate(spreads)}
tracked_both = [i for i, s in enumerate(spreads) if {L0, L_inf} <= s]
assert tracked_both == list(range(21))
cluster_hist = collections.Counter(len(s & set(S0)) for s in spreads)
assert dict(cluster_hist) == {8: 875, 1: 300, 50: 1}
assert pack["disjoint_pair_count"] == 0 and len(pack["disjoint_pairs"]) == 0
assert pack["pairwise_intersection_size_histogram"] == {"8": 514500, "1": 176400}
assert pack["enumeration_complete"] is True

clique_records = []; new_records = []; pack_indices = []
all_points = set(range(400))
for k, vs in enumerate(sols_cpp):
    assert len(set(vs)) == 48
    for x, y in itertools.combinations(vs, 2):
        assert adj[x] >> y & 1
    rest = [nonsing[v]["line"] for v in vs]
    assert len(set(rest)) == 48 and L0 not in rest and L_inf not in rest
    S = sorted([L0, L_inf] + rest)
    assert len(set(S)) == 50
    # explicit full spread validation on tracked geometry
    cov = collections.Counter()
    for a, b in itertools.combinations(S, 2):
        assert not (line_sets[a] & line_sets[b]), (k, a, b)
    for li in S:
        assert len(line_sets[li]) == 8
        for p in line_sets[li]: cov[p] += 1
    assert set(cov) == all_points and set(cov.values()) == {1}
    assert sum(len(line_sets[li]) for li in S) == 400
    key = tuple(S)
    assert key in spread_key, ("untracked spread", k, S)
    pi = spread_key[key]; pack_indices.append(pi)
    bh = collections.Counter(nonsing[v]["b"] for v in vs)
    rec = {"clique_index": k, "tracked_pack_index": pi, "vertex_indices": list(vs),
           "b_distribution": [bh.get(b, 0) for b in range(P)],
           "s0_lines_in_spread_including_axes": len(set(S) & set(S0)),
           "line_indices": S,
           "a_b_vertices": [{"a": list(nonsing[v]["a"]), "b": nonsing[v]["b"], "line": nonsing[v]["line"]} for v in vs]}
    clique_records.append(rec)
    if pi not in tracked_both: new_records.append(rec)
assert sorted(pack_indices) == list(range(21)) and len(set(pack_indices)) == 21
print("all 21 C++ cliques -> valid 50-line spreads cover 400 points once; pack indices", sorted(pack_indices))

# --- independent Python Algorithm X exact-cover rerun ---
lm = json.loads((HERE / "lines_model.json").read_text())
row_lines = lm["row_lines"]
assert len(row_lines) == 294 and len(lm["columns"]) == 384
assert all(len(r) == 8 and len(set(r)) == 8 for r in row_lines)
assert set(c for r in row_lines for c in r) == set(range(384))
col_rows = [0] * 384
for r, cs in enumerate(row_lines):
    for c in cs: col_rows[c] |= 1 << r
# validate lines model equals complement H of stored graph
for i in range(294):
    for j in range(i + 1, 294):
        shared = bool(set(row_lines[i]) & set(row_lines[j]))
        assert shared == (not (adj[i] >> j & 1))

py_sols = []; calls = [0]; dead = [0]; t0 = time.time()
def rec(active, covered, depth, chosen):
    calls[0] += 1
    if depth == 48:
        if covered == (1 << 384) - 1: py_sols.append(tuple(sorted(chosen)))
        else: dead[0] += 1
        return
    rem = ((1 << 384) - 1) ^ covered
    bestc = -1; bestcnt = 999
    while rem:
        low = rem & -rem; c = low.bit_length() - 1; rem -= low
        cnt = (col_rows[c] & active).bit_count()
        if cnt == 0:
            dead[0] += 1; return
        if cnt < bestcnt:
            bestcnt = cnt; bestc = c
            if cnt == 1: break
    cand = col_rows[bestc] & active
    while cand:
        low = cand & -cand; r = low.bit_length() - 1; cand -= low
        na = active; nc = covered
        for cc in row_lines[r]:
            na &= ~col_rows[cc]; nc |= 1 << cc
        chosen.append(r); rec(na, nc, depth + 1, chosen); chosen.pop()
rec((1 << 294) - 1, 0, 0, [])
py_sec = time.time() - t0
assert len(py_sols) == 21 and len(set(py_sols)) == 21 and set(py_sols) == set(sols_cpp)
print("independent Python exact cover: sols", len(py_sols), "nodes", calls[0], "deadEnds", dead[0], "sec", round(py_sec, 3), "matches C++ set")

# --- double count consistency with complete tracked census ---
skew_pairs_per_line = 400 - 1 - 8 * 7
assert skew_pairs_per_line == 343
skew_pairs = 400 * skew_pairs_per_line // 2
assert skew_pairs == 68600
spreads_total_implied = skew_pairs * len(sols_cpp) // (50 * 49 // 2)
assert spreads_total_implied == 1176
print("skew pairs", skew_pairs, "* local count", len(sols_cpp), "/ C(50,2) =", spreads_total_implied, "== tracked total1176")

# hashes of inputs/outputs
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
res = {
    "task": "task-136 round29 fixed-axis self-adjoint 48-clique census",
    "verdict": {"fixed_axis_cliques_total": 21, "standard_S0_cliques": 1, "nonstandard_cliques": 20,
                "tracked_spreads_containing_L0_Linf": 21, "all_21_tracked_pack_indices": sorted(pack_indices),
                "new_spreads_in_fixed_axis_slice": 0, "new_exotic_spreads_in_fixed_axis_slice": 0,
                "exhaustive": True, "enumeration_method": "exact cover / Algorithm X on 8-direction affine-line partitions, cross-checked by independent Python bitset implementation"},
    "criterion": {"maps_total": 343, "nonsingular_maps": 294, "singular_maps": 49,
                  "nonsing_b_histogram": {"0": 48, "1": 41, "2": 41, "3": 41, "4": 41, "5": 41, "6": 41},
                  "singular_rule": "b=0: singular iff a=0; b!=0: singular iff a in b*mu8 iff a!=0 and -a/b in mu8",
                  "mu8": [list(x) for x in MU8],
                  "triples_checked": 294 * 293 // 2, "triples_mismatch": bad,
                  "edge_rule": "vertices distinct nonsingular (a,b); Delta_b=0 -> edge iff Delta_a!=0; Delta_b!=0 -> edge iff Delta_a notin Delta_b*mu8",
                  "all_three_criteria_equal": True},
    "graph": {"vertices": 294, "edges": sum(a.bit_count() for a in adj) // 2,
              "degree_histogram": {str(d): sum(1 for x in adj if x.bit_count() == d) for d in sorted({x.bit_count() for x in adj})},
              "complement_H_edges": 6048, "complement_H_description": "7-partite b-layers (48,41^6); edge iff share one of 8*48=384 noncentral affine D-lines; each H edge lies on 8 direction line partitions"},
    "exact_cover": {"columns": 384, "rows": 294, "row_degree": 8, "column_degree_histogram": dict(sorted(collections.Counter(len(lm["col_rows"][str(c)]) for c in range(384)).items())),
                    "cpp_nodes": 25957, "cpp_deadEnds": 1627, "cpp_solutions": 21, "cpp_capped": False, "cpp_timedout": False, "cpp_seconds_reported": 0.011,
                    "python_nodes": calls[0], "python_deadEnds": dead[0], "python_solutions": len(py_sols), "python_seconds": round(py_sec, 3)},
    "tracked": {"pack_path": str(pack_path.relative_to(ROOT)), "pack_sha256": sha(pack_path), "count": 1176,
                "s0_pack_index": 8, "spreads_containing_both_axes": tracked_both,
                "pairwise_intersection_histogram": pack["pairwise_intersection_size_histogram"],
                "disjoint_pair_count": pack["disjoint_pair_count"], "enumeration_complete": pack["enumeration_complete"],
                "s0_intersection_histogram_including_axes": {str(k): v for k, v in sorted(cluster_hist.items())}},
    "round28_certificate_cross_check": {"geometry_sha256_lines": geom_sha, "S0_L0": L0, "S0_Linf": L_inf, "matches": True},
    "double_count_consistency": {"lines": 400, "lines_meeting_fixed_line": 57, "lines_skew_to_fixed_line": 343,
                                  "unordered_skew_line_pairs": skew_pairs, "spreads_per_skew_pair_local_count": 21,
                                  "skew_pairs_per_spread": 1225, "implied_total_spreads": spreads_total_implied, "tracked_exhaustive_total": 1176},
    "cliques": clique_records,
    "new_spreads": new_records,
}
(HERE / "results.json").write_text(json.dumps(res, indent=1, sort_keys=True))
(HERE / "cliques_lines.json").write_text(json.dumps([{"tracked_pack_index": r["tracked_pack_index"], "lines": r["line_indices"]} for r in clique_records], sort_keys=True))
print("wrote results.json cliques_lines.json")
