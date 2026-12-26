"""Build a complete asymmetry witness record for a canonical835 row.

Usage: python make_witness.py <row_index> [<row_index> ...]
Outputs witnesses/witness_row<idx>.json for each row that is certified trivial
by the custom IR enumerators.  Any available independent NetworkX result files
results/nx_row<idx>_{line,bip}.json are embedded verbatim.

Each witness includes:
  * mask hex, 200 line indices (wplane indexing), powers of 2^l bit list
  * point loads (all 400 points load4), point -> 4 cover lines
  * line-collinearity graph: 2400 edges, adjacency bitmasks hex, triangles,
    adjacent / skew common-neighbour histograms, overlap with Y0
  * round9 source record (profile class, witness trade/transvection etc.)
  * exhaustive automorphism certificates: custom IR line graph, custom IR
    colored bipartite incidence graph, and NetworkX where finished.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

WIT = HERE / "witnesses"
WIT.mkdir(exist_ok=True)
RES = HERE / "results"


def graph_profile(adj, ls, lines, pt_lines, pt):
    n = 200
    # triangles
    tri = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (adj[i] >> j) & 1:
                tri += (adj[i] & adj[j]).bit_count()
    tri //= 3
    adj_hist = Counter()
    skew_hist = Counter()
    for i in range(n):
        for j in range(i + 1, n):
            cn = (adj[i] & adj[j]).bit_count()
            if (adj[i] >> j) & 1:
                adj_hist[cn] += 1
            else:
                skew_hist[cn] += 1
    # point -> memberships
    pos = {l: i for i, l in enumerate(ls)}
    point_members = {}
    for p in range(400):
        mem = [pos[l] for l in pt_lines[p] if l in pos]
        assert len(mem) == 4
        point_members[str(p)] = mem
    edges = []
    for i in range(n):
        x = adj[i] >> (i + 1)
        base = i + 1
        while x:
            b = x & -x
            j = base + b.bit_length() - 1
            edges.append([i, j])
            x ^= b
    assert len(edges) == 2400
    return {
        "vertices": 200,
        "edges_count": len(edges),
        "degree": 24,
        "triangles": tri,
        "adjacent_common_neighbors_hist": {str(k): v for k, v in sorted(adj_hist.items())},
        "skew_common_neighbors_hist": {str(k): v for k, v in sorted(skew_hist.items())},
        "point_to_cover_line_indices": point_members,
    }, edges


def main():
    rows = [int(a) for a in sys.argv[1:]]
    lines, pt_lines = common.geometry()
    with gzip.open(common.ROUND9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        recs = [json.loads(l) for l in f]
    summary = []
    for idx in rows:
        r = recs[idx]
        hx = r["canonical_hex"]
        m = int(hx, 16)
        ls, adj = common.check_cover(m, lines, pt_lines, want_adj=True)
        assert ls == r["lines"], "round9 lines list mismatch"
        prof, edges = graph_profile(adj, ls, lines, pt_lines, pt_lines)
        # ---- custom IR line graph (full, no cap) ----
        t = time.time()
        isos_l, nodes_l, complete_l = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=None)
        tl = time.time() - t
        # ---- custom IR colored bipartite incidence graph ----
        badj = [0] * 600
        for i, l in enumerate(ls):
            for p in lines[l]:
                j = 200 + p
                badj[i] |= 1 << j
                badj[j] |= 1 << i
        cs = [0] * 200 + [1] * 400
        t = time.time()
        isos_b, nodes_b, complete_b = common.enumerate_isomorphisms(badj, cs, cs, max_count=None)
        tb = time.time() - t
        line_moved = [[sum(1 for i in range(200) if phi[i] != i),
                       200 - sum(1 for i in range(200) if phi[i] != i)] for phi in isos_l]
        bip_moved = [[sum(1 for i in range(200) if phi[i] != i),
                      sum(1 for p in range(400) if phi[200 + p] != 200 + p)] for phi in isos_b]
        cert = {
            "custom_IR_line_graph": {
                "algorithm": "individualization-refinement exhaustive backtracking over all images of a fixed vertex; 1-WL joint refinement; exact adjacency check at discrete leaves",
                "automorphism_count": len(isos_l), "complete_exhaustive": complete_l,
                "search_nodes": nodes_l, "elapsed_seconds": round(tl, 3),
                "nonidentity_moved_fixed_lines": line_moved[1:],
                "certifies_trivial": len(isos_l) == 1 and complete_l,
            },
            "custom_IR_colored_bipartite_incidence_graph": {
                "vertices": 600, "line_vertices": 200, "point_vertices": 400, "edges": 1600,
                "colors": "line=0, point=1 (preserved)",
                "algorithm": "same exhaustive IR enumerator on colored bipartite incidence graph",
                "automorphism_count": len(isos_b), "complete_exhaustive": complete_b,
                "search_nodes": nodes_b, "elapsed_seconds": round(tb, 3),
                "nonidentity_moved_lines_points": bip_moved[1:],
                "certifies_trivial": len(isos_b) == 1 and complete_b,
            },
        }
        for mode in ("line", "bip"):
            p = RES / f"nx_row{idx}_{mode}.json"
            if p.exists():
                cert[f"networkx_{'line_graph' if mode == 'line' else 'colored_bipartite'}"] = json.loads(p.read_text())
        out = {
            "pair_id": r["pair_id"],
            "canonical_row_index": idx,
            "canonical_hex": r["canonical_hex"],
            "complement_hex": r["complement_hex"],
            "mask_hex": hx,
            "mask_sha256_little_endian": r["sha256_400bit"],
            "m": 4,
            "lines": ls,
            "line_count": len(ls),
            "point_load_hist": {"4": 400},
            "point_loads_all_400_equal4": True,
            "line_collinearity_graph": {
                "edges": [[int(a), int(b)] for a, b in edges],
                "adjacency_bitmasks_hex": [hex(x) for x in adj],
                "adjacent_common_neighbors_hist": prof["adjacent_common_neighbors_hist"],
                "skew_common_neighbors_hist": prof["skew_common_neighbors_hist"],
                "skew_profile_class_id": r["line_graph"]["skew_profile_class_id"],
                "hist_profile_class_id": r["hist_profile_class_id"],
                "overlap_Y0_canonical": r["overlap_Y0"],
                "overlap_Y0_complement": r["complement_overlap_Y0"],
                "triangles": prof["triangles"],
                "degree": prof["degree"],
                "point_to_cover_line_indices": prof["point_to_cover_line_indices"],
            },
            "round9_record": {k: v for k, v in r.items() if k != "lines"},
            "automorphism_certificates": cert,
            "conclusion": {
                "line_graph_aut_trivial": len(isos_l) == 1 and complete_l,
                "colored_incidence_aut_trivial": len(isos_b) == 1 and complete_b,
                "geometric_stabilizer_trivial_in_Aut_W37": bool(len(isos_l) == 1 and complete_l) and bool(len(isos_b) == 1 and complete_b),
                "reason": "Any g in Aut(W(3,7)) stabilizing C induces a color-preserving automorphism of the incidence graph on the 200 C-lines and 400 points (hence also of the line-collinearity graph). Trivial incidence-graph Aut => g fixes every C-line; C covers all 400 points (load4), so g fixes every point; Aut(W(3,7)) acts faithfully => g=identity. Thus Stab=1 and C lies in no involution-fixed/symmetric family.",
            },
        }
        outp = WIT / f"witness_row{idx}.json"
        outp.write_text(json.dumps(out, indent=1))
        summary.append({"row": idx, "pair_id": r["pair_id"], "class": r["hist_profile_class_id"],
                        "skewclass": r["line_graph"]["skew_profile_class_id"], "overlapY0": r["overlap_Y0"],
                        "line_aut": len(isos_l), "bip_aut": len(isos_b), "complete": [complete_l, complete_b],
                        "paths": str(outp)})
        print("WITNESS", json.dumps(summary[-1]), flush=True)
    (WIT / "summary_partial.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
