#!/usr/bin/env python3
"""Supplementary provenance check: is the normalized a25 hint in the same
bipartite incidence-isomorphism class as a tracked round5 certificate trade?
Also records tracked-document provenance strings (read only)."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
import networkx as nx
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane

lines = [tuple(sorted(L)) for L in wplane.build(7)["iso_lines"]]
T = json.loads((ROOT / "research/experiments/w37-trades25-20261226/output/a25_normalized_hint.json").read_text())
cert = json.loads((ROOT / "research/experiments/w37-trades25-20261226/output/trades25_verified.json").read_text())

def graph(S, R):
    G = nx.Graph()
    G.add_nodes_from([(("P", li), {"side": "p"}) for li in S])
    G.add_nodes_from([(("N", li), {"side": "n"}) for li in R])
    for x in S:
        for y in R:
            if set(lines[x]) & set(lines[y]):
                G.add_edge(("P", x), ("N", y))
    return G

Gh = graph(T["P"], T["N"])
res = []
for t in cert:
    Gt = graph(t["P_lines"], t["N_lines"])
    gm = nx.algorithms.isomorphism.GraphMatcher(
        Gh, Gt, node_match=lambda a, b: a["side"] == b["side"])
    iso = gm.is_isomorphic()
    # count automorphisms of hint graph (for information)
    res.append({"trade": t["trade"], "isomorphic_color_preserving": iso,
                "certificate_edges": Gt.number_of_edges(),
                "hint_edges": Gh.number_of_edges()})

Gh_auto = nx.algorithms.isomorphism.GraphMatcher(
    Gh, Gh, node_match=lambda a, b: a["side"] == b["side"])
# count only up to a bound; graph may have nontrivial automorphism group
auto_count = 0
for _ in Gh_auto.isomorphisms_iter():
    auto_count += 1
    if auto_count >= 10000:
        break

out = {
    "hint_graph": {"vertices": Gh.number_of_nodes(), "edges": Gh.number_of_edges(),
                   "degree_histogram": {str(k): v for k, v in sorted(
                       __import__("collections").Counter(dict(Gh.degree()).values()).items())},
                   "color_preserving_automorphism_count_capped_10000": auto_count},
    "certificate_trade_isomorphism": res,
    "note": "Graph isomorphism is a necessary consistency check for Sp-equivalence (Sp acts on lines preserving incidence), not a proof of a specific Sp transport. The tracked provenance is documented in K3390 and min_trade_cpsat.py.",
}
(HERE / "results/a25_graph_isomorphism.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
