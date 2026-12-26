"""Independent NetworkX GraphMatcher exhaustive verification for selected covers.

Usage: python nx_verify.py <row_index> <line|bip> <out.json>
Runs nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter() to full
exhaustion.  line: 200-vertex line-collinearity graph.
bip: 600-vertex colored incidence graph, line vertices color0, point vertices color1.
Counts all automorphisms (no cap, no early exit).
"""
from __future__ import annotations

import gzip
import json
import sys
import time
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def main():
    idx = int(sys.argv[1])
    mode = sys.argv[2]
    outp = Path(sys.argv[3]) if len(sys.argv) > 3 else HERE / "results" / f"nx_row{idx}_{mode}.json"
    with gzip.open(common.ROUND9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        recs = [json.loads(l) for l in f]
    r = recs[idx]
    hx = r["canonical_hex"]
    m = int(hx, 16)
    lines, pt = common.geometry()
    ls, adj = common.check_cover(m, lines, pt, want_adj=True)
    t0 = time.time()
    if mode == "line":
        G = nx.Graph()
        G.add_nodes_from(range(200))
        for i in range(200):
            x = adj[i] >> (i + 1)
            base = i + 1
            while x:
                b = x & -x
                j = base + b.bit_length() - 1
                G.add_edge(i, j)
                x ^= b
        assert G.number_of_nodes() == 200 and G.number_of_edges() == 2400
        gm = nx.algorithms.isomorphism.GraphMatcher(G, G)
        isos = []
        for mapping in gm.isomorphisms_iter():
            isos.append(mapping)
            if len(isos) <= 4:
                print(f"row{idx} line iso {len(isos)} at {time.time()-t0:.2f}s moved={sum(1 for k,v in mapping.items() if k!=v)}", flush=True)
        elapsed = time.time() - t0
        moved = [sum(1 for k, v in mp.items() if k != v) for mp in isos]
    elif mode == "bip":
        G = nx.Graph()
        for i in range(200):
            G.add_node(i, color=0)
        for p in range(400):
            G.add_node(200 + p, color=1)
        for i, l in enumerate(ls):
            for p in lines[l]:
                G.add_edge(i, 200 + p)
        assert G.number_of_nodes() == 600 and G.number_of_edges() == 1600
        nm = lambda a, b: a["color"] == b["color"]  # noqa: E731
        gm = nx.algorithms.isomorphism.GraphMatcher(G, G, node_match=nm)
        isos = []
        for mapping in gm.isomorphisms_iter():
            isos.append(mapping)
            if len(isos) <= 4:
                ml = sum(1 for i in range(200) if mapping[i] != i)
                mp = sum(1 for p in range(400) if mapping[200 + p] != 200 + p)
                print(f"row{idx} bip iso {len(isos)} at {time.time()-t0:.2f}s moved_lines={ml} moved_points={mp}", flush=True)
        elapsed = time.time() - t0
        moved = [[sum(1 for i in range(200) if mp[i] != i),
                  sum(1 for p in range(400) if mp[200 + p] != 200 + p)] for mp in isos]
    else:
        raise SystemExit("mode must be line or bip")
    res = {
        "row_index": idx, "pair_id": r["pair_id"], "mask_hex": hx,
        "hist_profile_class_id": r["hist_profile_class_id"],
        "graph": "line_collinearity_200" if mode == "line" else "colored_incidence_bipartite_600",
        "method": "networkx " + nx.__version__ + " GraphMatcher(G,G) full isomorphisms_iter() exhaustion",
        "automorphism_count": len(isos), "identity_only": len(isos) == 1 and isos == [dict((i, i) for i in isos[0])] if len(isos) == 1 else False,
        "moved_per_automorphism": moved,
        "elapsed_seconds": round(elapsed, 3),
        "nodes": 200 if mode == "line" else 600,
        "edges": 2400 if mode == "line" else 1600,
    }
    # explicit identity check
    if len(isos) == 1:
        res["identity_only"] = all(k == v for k, v in isos[0].items())
    outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(json.dumps(res, indent=1))
    print("SAVED", outp, "count", len(isos), "elapsed", round(elapsed, 2), flush=True)


if __name__ == "__main__":
    main()
