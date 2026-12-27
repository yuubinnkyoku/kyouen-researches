#!/usr/bin/env python3
"""Step 1: geometry, maximality, support spectra, known10080 overlaps, graph invariants."""
import sys, json, time
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from core import *

OUT = HERE / "results"; OUT.mkdir(exist_ok=True)
t0 = time.time()
qpts, lines, through, meet = load_geom()
hint, ver, known = load_inputs()
print("geometry loaded", time.time()-t0, flush=True)

# ---- sides ----
sides = {}
sides["hint_P"] = (hint["P"], "hint")
sides["hint_N"] = (hint["N"], "hint")
for tr in ver:
    sides[f"T{tr['trade']}_P"] = (tr["P_lines"], f"T{tr['trade']}")
    sides[f"T{tr['trade']}_N"] = (tr["N_lines"], f"T{tr['trade']}")

res = {"sides": {}, "known10080": {}, "bipartite": {}, "pairs": {}}
all_supports = {}
for name, (S, src) in sides.items():
    S = list(S); assert len(S) == 25 and len(set(S)) == 25 and all(0 <= l < 400 for l in S)
    # same-side skew
    same_int = [(a,b) for i,a in enumerate(S) for b in S[i+1:] if meet[a][b]]
    loads = np.zeros(400, dtype=int)
    for l in S:
        for p in lines[l]: loads[p] += 1
    supp = sorted(np.nonzero(loads)[0].tolist())
    k = np.array([sum(1 for p in lines[l] if loads[p] > 0) for l in range(400)], dtype=int)
    cand = np.nonzero(k == 0)[0].tolist()
    # for every line outside S, S-counts
    kdist = Counter(k.tolist())
    all_supports[name] = supp
    res["sides"][name] = {
        "source": src, "lines": S, "mask_hex": hex(mask_of(S)),
        "sha_json_list": hashlib.sha256(json.dumps(S).encode()).hexdigest(),
        "size": len(S), "distinct": True,
        "same_side_intersecting_pairs": len(same_int),
        "point_load_hist": dict(sorted(Counter(loads.tolist()).items())),
        "support_size": len(supp), "support_points": supp,
        "candidate_completion_lines_skew_to_all": cand, "candidate_count": len(cand),
        "S_meets_every_line": bool((k >= 1).all()),
        "line_S_count_hist_all400": {str(a): b for a, b in sorted(kdist.items())},
        "line_S_count_hist_outside_side": {str(a): b for a, b in sorted(Counter(k[l] for l in range(400) if l not in set(S)).items())},
    }
    print(name, "maximal" if len(cand) == 0 else f"CAND {len(cand)}", "k_hist", dict(sorted(kdist.items())), flush=True)

# supports equal within trade pairs?
for a, b in [("hint_P", "hint_N"), ("T0_P", "T0_N"), ("T1_P", "T1_N"), ("T2_P", "T2_N")]:
    res["pairs"][a + "_eq_support_" + b] = all_supports[a] == all_supports[b]

# all distinct sides / overlap matrix
names = list(sides)
sets = {n: set(sides[n][0]) for n in names}
res["side_overlap_matrix"] = {a: {b: len(sets[a] & sets[b]) for b in names} for a in names}
res["distinct_side_line_sets"] = len({tuple(sorted(sets[n])) for n in names})
res["distinct_supports"] = len({tuple(all_supports[n]) for n in names})
# support overlaps
res["support_overlap_matrix"] = {a: {b: len(set(all_supports[a]) & set(all_supports[b])) for b in names} for a in names}

# ---- known10080 ----
masks_hex = known["mask_hex"]
assert len(masks_hex) == 10080 and len(set(masks_hex)) == 10080 and known["total"] == 10080
known_masks = []
for h in masks_hex:
    assert len(h) == 100
    m = int(h, 16)
    assert m.bit_length() <= 400
    # verify load2
    loads = np.zeros(400, dtype=int)
    for l in range(400):
        if (m >> l) & 1:
            for p in lines[l]: loads[p] += 1
    assert (loads == 2).all() and m.bit_count() == 100
    known_masks.append(m)
known_set = set(known_masks)
print("known10080 verified", len(known_masks), time.time()-t0, flush=True)
res["known10080"] = {"count": len(known_masks), "all_distinct": True, "all_valid_100lines_load2": True}
ov = {}
for name in names:
    m = mask_of(sides[name][0])
    hist = Counter((m & km).bit_count() for km in known_masks)
    ov[name] = {str(k): v for k, v in sorted(hist.items())}
res["known10080"]["overlap_with_side"] = ov
# union P+N etc
union_specs = {"hint_PuN": sets["hint_P"] | sets["hint_N"], "T0_PuN": sets["T0_P"] | sets["T0_N"], "T1_PuN": sets["T1_P"] | sets["T1_N"], "T2_PuN": sets["T2_P"] | sets["T2_N"]}
res["known10080"]["overlap_with_union"] = {}
for name, U in union_specs.items():
    m = mask_of(U)
    hist = Counter((m & km).bit_count() for km in known_masks)
    res["known10080"]["overlap_with_union"][name] = {str(k): v for k, v in sorted(hist.items())}
    print("union", name, dict(sorted(hist.items())), flush=True)
for name in names:
    print("overlap", name, ov[name], flush=True)

# containment flags
res["known10080"]["containment"] = {}
for name in names:
    m = mask_of(sides[name][0])
    res["known10080"]["containment"][name] = {"covers_containing_all25": sum(1 for km in known_masks if (m & km) == m),
        "covers_avoiding_all25": sum(1 for km in known_masks if (m & km) == 0)}
for name, U in union_specs.items():
    m = mask_of(U)
    res["known10080"]["containment"][name] = {"covers_containing_union50": sum(1 for km in known_masks if (m & km) == m),
        "covers_avoiding_union50": sum(1 for km in known_masks if (m & km) == 0)}
print("containment", res["known10080"]["containment"], flush=True)

# ---- graph invariants for P-N pairs of each trade ----
import networkx as nx
for trname in ["hint", "T0", "T1", "T2"]:
    P = sides[trname + "_P"][0]; N = sides[trname + "_N"][0]
    G = nx.Graph()
    G.add_nodes_from([("P", i) for i in range(25)], side="P")
    G.add_nodes_from([("N", j) for j in range(25)], side="N")
    degP = Counter(); degN = Counter(); edges = 0
    for i, a in enumerate(P):
        for j, b in enumerate(N):
            if meet[a][b]:
                G.add_edge(("P", i), ("N", j)); degP[i] += 1; degN[j] += 1; edges += 1
    # common neighbor hist for same-side pairs
    A = np.zeros((25, 25), dtype=int)
    for i, a in enumerate(P):
        for j, b in enumerate(N):
            A[i, j] = meet[a][b]
    cnP = Counter(int((A[i] & A[j]).sum()) for i in range(25) for j in range(i+1, 25))
    cnN = Counter(int((A[:, i] & A[:, j]).sum()) for i in range(25) for j in range(i+1, 25))
    # 4 cycles = sum C(common,2) over P pairs
    # number of 4-cycles K_{2,2} = sum over P-pairs of C(common_neighbours,2)
    c4 = sum(freq * (c * (c - 1) // 2) for c, freq in cnP.items())
    adj = nx.to_numpy_array(G, nodelist=[("P", i) for i in range(25)] + [("N", j) for j in range(25)])
    eig = np.linalg.eigvalsh(adj)
    eigs = Counter(round(float(x), 6) for x in eig)
    gl = nx.girth(G) if hasattr(nx, "girth") else None
    if gl is None:
        try:
            from networkx.algorithms.cycles import girth as _girth
            gl = _girth(G)
        except Exception:
            gl = None
    res["bipartite"][trname] = {
        "vertices": [25, 25], "edges": edges,
        "degree_hist_P": dict(sorted(Counter(degP.values()).items())),
        "degree_hist_N": dict(sorted(Counter(degN.values()).items())),
        "connected_components": sorted(len(c) for c in nx.connected_components(G)),
        "same_side_P_common_N_neighbor_hist": {str(k): v for k, v in sorted(cnP.items())},
        "same_side_N_common_P_neighbor_hist": {str(k): v for k, v in sorted(cnN.items())},
        "four_cycle_count_from_P_pairs": c4,
        "girth": gl,
        "spectrum_rounded6": {str(k): v for k, v in sorted(eigs.items())},
    }
    print("graph", trname, "edges", edges, "degP", res["bipartite"][trname]["degree_hist_P"], "cnP", res["bipartite"][trname]["same_side_P_common_N_neighbor_hist"], "c4", c4, "girth", gl, flush=True)

# graph automorphism orders (color-preserving): aut_hint.json enumerated by networkx separately (50 autos, 30.75s).
# T0,T1 graphs are color-preserving isomorphic to hint (tracked audit + identical cn hist); T2 aut handled separately.
ap = OUT / "aut_hint.json"
if ap.exists():
    autos = json.load(open(ap))
    res["bipartite"]["hint"]["graph_aut_order"] = len(autos)
    res["bipartite"]["hint"]["graph_aut_enumeration"] = "networkx GraphMatcher color-preserving, complete"
    res["bipartite"]["T1"]["graph_aut_order_via_hint_isomorphism"] = len(autos)
    res["bipartite"]["T0"]["graph_aut_order_via_hint_isomorphism"] = len(autos)
for trname in ["T2"]:
    ap2 = OUT / f"aut_{trname}.json"
    if ap2.exists():
        a2 = json.load(open(ap2)); res["bipartite"][trname]["graph_aut_order"] = len(a2)
        res["bipartite"][trname]["graph_aut_enumeration"] = "networkx GraphMatcher color-preserving, complete"

(OUT / "analysis.json").write_text(json.dumps(res, indent=1))
print("DONE", round(time.time()-t0, 1), flush=True)
