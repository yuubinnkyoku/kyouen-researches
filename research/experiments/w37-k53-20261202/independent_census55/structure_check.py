"""Structural verification of the double-pencil geometry of W(3,7) on the board.

Checks (see task 1):
  * |perp(x) ^ perp(y)| = 8 = L = xy for all 11200 collinear pairs;
  * |D| = |perp(x) u perp(y)| = 106, |U| = |W| = 49;
  * the U-W collinearity graph is 7 disjoint K_{7,7} (bipartite, 7-regular, 49 edges
    per component, components of type (7,7));
  * the parts are the plane-lines-through-the-apex minus the apex: verified twice,
    (a) combinatorially for ALL pairs, via the polar identity
        span(y,u) = perp(w1) ^ perp(w2) for any two w1,w2 in perp(y) ^ perp(u)
        (valid because perp(y)^perp(u) = span(y,u)^perp is an 8-point cap for y ~! u),
    (b) with explicit F_7 coordinates for a few pairs (all 57 plane lines of perp(x));
  * L \\ {x,y} is forced: every board line M != L through z in L\\{x,y} meets D only at z;
  * every S(T) (1 <= |T| <= 6) has 55 points and meets all 400 lines (few sample pairs,
    all 126 T; the exhaustive check of all 1,411,200 sets is in census55.py).

Writes structure_check.json.
"""
import json
import time

from w37_model import Model, attach_line_of_pair, collinear_pairs, components_of, set_for_T

SAMPLE_PAIRS = 3
t0 = time.time()
m = attach_line_of_pair(Model())
pairs = collinear_pairs(m)
V, B = m.v, m.b
res = {
    "board": {
        "path": "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt",
        "v": V, "b": B,
        "points_per_line": sorted({len(L) for L in m.lines}),
        "lines_per_point": sorted({len(s) for s in m.lines_of}),
        "collinear_pairs": len(pairs),
        "board_txt_matches_rebuild": m.board_matches_rebuild,
        "aperiodic_degrees": sorted({len(a) for a in m.adj}),
        "perp_sizes": sorted({len(s) for s in m.perp}),
        "bform_zero_iff_collinear": None,
    },
    "pair_checks": {}, "sample_pairs": [], "timing_s": {},
}

# B(x,y)=0  <=>  collinear, for all pairs (uses coordinates, independent of the board)
from w37_model import bform
bad = 0
for p in range(V):
    for q in range(p + 1, V):
        zero = bform(m.points_coords[p], m.points_coords[q]) == 0
        if zero != (q in m.adj[p]):
            bad += 1
res["board"]["bform_zero_iff_collinear"] = (bad == 0)
res["board"]["bform_mismatches"] = bad

# ---- all-pair aggregate -------------------------------------------------------
agg = dict(d_pencil_size=set(), inter_size=set(), U_size=set(), W_size=set(),
           n_components=set(), comp_type=set(), edges_per_node=set(),
           bipartite_ok=True, polar_line_ok=True, n_polar_line_fail=0,
           parts_cover_U=True, parts_cover_W=True)
t1 = time.time()
for (x, y) in pairs:
    li = m.line_of_pair(x, y)
    L = set(m.lines[li])
    px, py = m.perp[x], m.perp[y]
    inter = px & py
    D = px | py
    U = px - L
    W = py - L
    agg["inter_size"].add(len(inter))
    agg["d_pencil_size"].add(len(D))
    agg["U_size"].add(len(U))
    agg["W_size"].add(len(W))
    ok_inter = (inter == frozenset(L))
    comps = components_of(U, W, m.adj)
    agg["n_components"].add(len(comps))
    for Ut, Wt in comps:
        agg["comp_type"].add((len(Ut), len(Wt)))
        if len(Ut) != 7 or len(Wt) != 7:
            agg["bipartite_ok"] = False
        e = sum(len(m.adj[u] & Wt) for u in Ut)
        agg["edges_per_node"].add(e)
        if e != 49:
            agg["bipartite_ok"] = False
        # (a) combinatorial plane-line check for the U side
        u0 = sorted(Ut)[0]
        if u0 in py:  # U is disjoint from perp(y): y ~! u0 must hold
            agg["bipartite_ok"] = False
        got = m.polar_line_of_two_noncollinear(y, u0)
        if frozenset(got) != frozenset(Ut | {y}):
            agg["polar_line_ok"] = False
            agg["n_polar_line_fail"] += 1
        # W side: x ~! w0, plane line of perp(y) through x
        w0 = sorted(Wt)[0]
        gotw = m.polar_line_of_two_noncollinear(x, w0)
        if frozenset(gotw) != frozenset(Wt | {x}):
            agg["polar_line_ok"] = False
            agg["n_polar_line_fail"] += 1
    if not ok_inter:
        agg["inter_size"].add(("not L",))
res["pair_checks"] = {
    "num_pairs": len(pairs),
    "perp_inter_perp_values": sorted(agg["inter_size"], key=str),
    "double_pencil_sizes": sorted(agg["d_pencil_size"]),
    "U_sizes": sorted(agg["U_size"]),
    "W_sizes": sorted(agg["W_size"]),
    "components_per_pair": sorted(agg["n_components"]),
    "component_types": sorted(agg["comp_type"]),
    "edges_per_pair_in_component": sorted(agg["edges_per_node"]),
    "bipartite_K77_components": agg["bipartite_ok"],
    "parts_equal_plane_lines_minus_apex_combinatorial": agg["polar_line_ok"],
    "polar_line_failures": agg["n_polar_line_fail"],
    "note": "combinatorial check: for u in U_t, perp(w1)^perp(w2) with w1,w2 in perp(y)^perp(u) = U_t u {y}",
}
res["timing_s"]["all_pairs"] = round(time.time() - t1, 1)

# ---- detailed sample pairs ---------------------------------------------------
for (x, y) in pairs[:SAMPLE_PAIRS]:
    li = m.line_of_pair(x, y)
    L = set(m.lines[li])
    px, py = m.perp[x], m.perp[y]
    U, W = px - L, py - L
    comps = components_of(U, W, m.adj)
    pl = m.plane_lines(x)
    # plane lines through y: one is L (the apex line xy), the other 7 are the U_t + {y}
    through_y = [A for A in pl if y in A and A != frozenset(L)]
    parts = {frozenset(Ut | {y}) for Ut, _ in comps}
    # forced points on L \ {x,y}
    forced_ok = True
    forced_detail = []
    for z in sorted(L - {x, y}):
        D = px | py
        others = [M for M in m.lines_of[z] if M != li]
        meets = []
        for M in others:
            inter = set(m.lines[M]) & D
            meets.append(inter == {z})
        if not all(meets) or len(others) != 7:
            forced_ok = False
        forced_detail.append({"z": z, "lines_besides_L": len(others),
                              "all_meet_D_only_in_z": all(meets)})
    # all 126 S(T): size + blocking
    sizes, blocking, hist = set(), True, {}
    for T in range(1 << 7):
        if bin(T).count("1") in (0, 7):
            continue
        S = set_for_T(x, y, m, comps, {t for t in range(7) if (T >> t) & 1})
        sizes.add(len(S))
        hit = [sum(1 for p in S if (1 << p) & lm) for lm in m.line_masks]
        h = tuple(sorted((k, hit.count(k)) for k in set(hit)))
        hist[h] = hist.get(h, 0) + 1
        if min(hit) == 0:
            blocking = False
    res["sample_pairs"].append({
        "x": x, "y": y, "line_xy": sorted(L),
        "perp_x": len(px), "perp_y": len(py), "inter": sorted(px & py),
        "D_size": len(px | py), "U_size": len(U), "W_size": len(W),
        "plane_lines_of_perp_x": len(pl),
        "plane_lines_in_perp_x_that_are_board_lines": sum(
            1 for A in pl if any(set(A) == set(M) for M in (m.lines[i] for i in m.lines_of[x]))),
        "plane_lines_through_y": len(through_y),
        "plane_lines_through_y_equal_components_plus_y": parts == {frozenset(A) for A in through_y},
        "plane_line_sizes": sorted({len(A) for A in pl}),
        "component_sizes": sorted((len(a), len(b)) for a, b in comps),
        "components_are_K77": all(
            all(len(m.adj[u] & Wt) == 7 for u in Ut) and all(len(m.adj[w] & Ut) == 7 for w in Wt)
            for Ut, Wt in comps),
        "L_minus_xy_forced": forced_ok, "forced_detail": forced_detail,
        "S_T_sizes": sorted(sizes), "all_126_block": blocking,
        "S_T_line_histograms": {" ".join("%d:%d" % kv for kv in k): v for k, v in sorted(hist.items())},
    })

# ---- x/y symmetry note: S_{y,x}(T) = S_{x,y}(T^c) ----------------------------
# (ordered pairs would give the same family; the census therefore uses unordered pairs)
x, y = pairs[0]
li = m.line_of_pair(x, y)
L = set(m.lines[li])
comps_xy = components_of(m.perp[x] - L, m.perp[y] - L, m.adj)
comps_yx = components_of(m.perp[y] - L, m.perp[x] - L, m.adj)
# re-index comps_yx by the matching on W to compare part labels
fam_xy = {set_for_T(x, y, m, comps_xy, {t for t in range(7) if (T >> t) & 1}) for T in range(1, 127)}
fam_yx = {set_for_T(y, x, m, comps_yx, {t for t in range(7) if (T >> t) & 1}) for T in range(1, 127)}
sym_ok = fam_xy == fam_yx
res["orientation_check"] = {
    "pair": [x, y],
    "family_from_ordered_pair_yx_equals_family_from_xy": sym_ok,
    "family_sizes": [len(fam_xy), len(fam_yx)],
    "note": "component labels agree on both sides (W_t is the matching partner of U_t), "
            "so swapping x,y leaves every S(T) unchanged; ordered pairs would not add sets",
}
res["timing_s"]["total"] = round(time.time() - t0, 1)
out = __file__.replace("structure_check.py", "structure_check.json")
json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "sample_pairs"}, indent=1))
print("sample pair 0 keys:", {k: v for k, v in res["sample_pairs"][0].items() if k != "forced_detail"})
print("wrote", out)
