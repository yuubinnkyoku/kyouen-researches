"""Sound rooted color-refinement audit for induced line-intersection graphs.

For each root r, run 1-WL color refinement starting with r uniquely colored.
The multiset of final color-class sizes is an isomorphism invariant of the
rooted graph (G,r).  If all 100 roots have pairwise distinct rooted invariants,
every automorphism fixes every vertex: the graph is rigid (trivial Aut).
Differing root-invariant multisets between two graphs also certify
non-isomorphism.  Equality is not a proof of isomorphism.
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments",
                               "w37-3ovoid-plane-20261205"))
import wplane

geo = wplane.build(7)
lines = geo["iso_lines"]
lsets = [set(L) for L in lines]
seeds = json.load(open(os.path.join(HERE, "seeds.json")))


def read_candidate(path):
    out = []
    for line in open(path):
        if not line.startswith("#") and line.strip():
            out.append(int(line))
    return sorted(out)


def graph(S):
    S = sorted(S)
    return {u: {v for v in S if v != u and (lsets[u] & lsets[v])} for u in S}


def rooted_wl(adj, root, max_iter=200):
    col = {v: (1 if v == root else 0) for v in adj}
    prev_classes = len(set(col.values()))
    for it in range(max_iter):
        sig = {v: (col[v], tuple(sorted(col[u] for u in adj[v]))) for v in adj}
        vals = {s: i for i, s in enumerate(sorted(set(sig.values())))}
        new = {v: vals[sig[v]] for v in adj}
        nc = len(set(new.values()))
        col = new
        if nc == prev_classes:
            break
        prev_classes = nc
    # multiset of class sizes is invariant (colors themselves compressed canonically)
    return tuple(sorted(collections.Counter(col.values()).values(), reverse=True)), nc


def audit(S):
    adj = graph(S)
    inv = {u: rooted_wl(adj, u) for u in adj}
    sig_to_roots = collections.defaultdict(list)
    for u, (sig, nc) in inv.items():
        sig_to_roots[sig].append(u)
    return {
        "rooted_invariant_multiset": sorted(sig_to_roots.keys()),
        "root_invariant_classes": [sorted(v) for v in sig_to_roots.values()],
        "num_distinct_rooted_invariants": len(sig_to_roots),
        "all_rooted_refinements_discrete": all(nc == len(adj) for _, nc in inv.values()),
        "rigid_certified": len(sig_to_roots) == len(adj),
    }


if __name__ == "__main__":
    srcs = {
        "Y0": os.path.join(HERE, "seed_Y0.txt"),
        "seed1": os.path.join(HERE, "seed_q7_m2_seed1.txt"),
        "seed2": os.path.join(HERE, "seed_q7_m2_seed2.txt"),
        "pseudo9": os.path.join(HERE, "seed_pseudo_min9.txt"),
    }
    for p in sorted(os.listdir(os.path.join(HERE, "candidates"))):
        if p.endswith(".json"):
            rec = json.load(open(os.path.join(HERE, "candidates", p)))
            srcs[p[:-5]] = None
    results = {}
    for name, path in srcs.items():
        if path is None:
            S = json.load(open(os.path.join(HERE, "candidates", name + ".json")))["solution"]
        else:
            S = read_candidate(path)
        res = audit(S)
        results[name] = res
        print(name, "roots_distinct", res["num_distinct_rooted_invariants"], "/100",
              "rigid_certified", res["rigid_certified"],
              "refinement_discrete", res["all_rooted_refinements_discrete"])
    json.dump(results, open(os.path.join(HERE, "graph_audit.json"), "w"), indent=1)
    names = list(results)
    print("Non-isomorphism certificates (rooted-invariant multisets differ):")
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if results[a]["rooted_invariant_multiset"] != results[b]["rooted_invariant_multiset"]:
                print("  NOT_ISOMORPHIC", a, b)
