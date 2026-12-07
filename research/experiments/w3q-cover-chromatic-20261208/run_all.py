"""Deterministic driver: covering numbers of W(3,q) for q = 2,3,5.

Writes output/cover.json.  No timestamps, no stdlib randomness, sorted keys, so
two runs are byte identical.  Any search that hits its node cap is recorded with
exhausted=false, and the published interval says so.
"""

import json
import os

import colour
import cover

# mu(q) = maximum size of a partial ovoid of W(3,q), i.e. alpha of the
# collinearity graph.  q=2,3 were settled by exhaustive enumeration in K1463 /
# K1824; q=5 by the complete branch and bound recorded in K1824 (46.6M nodes,
# complete=true).  They are inputs here, not recomputed.
MU = {2: 5, 3: 7, 5: 18}
MU_SOURCE = {2: "K1824 (q^2+1, ovoid)", 3: "K1824 / K1463", 5: "K1824 (exact search)"}

DSATUR_SEEDS = 60


def ovoid_report(q, pts, lns):
    """Count the q^2+1-point caps (ovoids) and test for an ovoid partition.

    Only run for small q: it enumerates C(v, q^2+1) subsets.
    """
    import itertools

    n = len(pts)
    adj = cover.adjacency(q, pts)
    size = q * q + 1
    ovoids = []
    for sub in itertools.combinations(range(n), size):
        if cover.independent(adj, sum(1 << i for i in sub)):
            ovoids.append(frozenset(sub))
    inter = {}
    for a in range(len(ovoids)):
        for b in range(a + 1, len(ovoids)):
            k = len(ovoids[a] & ovoids[b])
            inter[str(k)] = inter.get(str(k), 0) + 1
    partition = False
    nclass = q + 1
    if n == nclass * size:
        if nclass == 3:
            s = set(ovoids)
            for a in ovoids:
                for b in ovoids:
                    if a & b:
                        continue
                    c = frozenset(set(range(n)) - a - b)
                    if len(c) == size and c in s:
                        partition = True
                        break
                if partition:
                    break
    return {"ovoids": len(ovoids), "size": size,
            "pairwise_intersection_histogram": dict(sorted(inter.items())),
            "partition_into_q_plus_1_ovoids": partition}


def classes_of(col, k):
    return [[i for i in range(len(col)) if col[i] == c] for c in range(k)]


def kneser_isomorphism(q, adj, n):
    """For q=2 only: exhibit W(3,2)'s collinearity graph as the Kneser graph
    K(6,2), so that Lovasz's theorem chi(K(n,2)) = n-4+2 = 4 applies.  This
    verifies chi(2)=4 by a route independent of any search."""
    import itertools

    pairs = list(itertools.combinations(range(6), 2))
    m = len(pairs)
    kadj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if not (set(pairs[i]) & set(pairs[j])):
                kadj[i] |= 1 << j
                kadj[j] |= 1 << i
    mapping = {}
    found = [None]

    def rec(i, used):
        if found[0]:
            return
        if i == n:
            found[0] = dict(mapping)
            return
        for u in range(m):
            if (used >> u) & 1:
                continue
            good = True
            for v, u2 in mapping.items():
                if bool((adj[i] >> v) & 1) != bool((kadj[u] >> u2) & 1):
                    good = False
                    break
            if not good:
                continue
            mapping[i] = u
            rec(i + 1, used | (1 << u))
            del mapping[i]
            if found[0]:
                return

    rec(0, 0)
    if not found[0]:
        return {"isomorphic_to_K62": False}
    mp = found[0]
    bad = sum(1 for i in range(n) for j in range(i + 1, n)
              if bool((adj[i] >> j) & 1) != bool((kadj[mp[i]] >> mp[j]) & 1))
    return {"isomorphic_to_K62": True,
            "edge_mismatches": bad,
            "lovasz_chi_K62": 4,
            "map": {str(i): list(pairs[mp[i]]) for i in sorted(mp)}}


def main():
    out = {"problem": "minimum number of partial ovoids partitioning the points"
                      " of W(3,q) = chromatic number of the collinearity graph",
           "rows": []}
    for q in (2, 3, 5):
        pts = cover.points(q)
        lns = cover.lines(q, pts)
        adj = cover.adjacency(q, pts)
        n = len(pts)
        alpha = MU[q]
        dsat = min((colour.dsatur(adj, n, s)[1], s) for s in range(DSATUR_SEEDS))
        row = {
            "q": q,
            "v": n,
            "lines": len(lns),
            "degree": bin(adj[0]).count("1"),
            "alpha": alpha,
            "alpha_source": MU_SOURCE[q],
            "omega": q + 1,
            "lb_clique": q + 1,
            "lb_packing": -(-n // alpha),
            "lb_fan": q + 2,
            "chi_fractional_numerator": n,
            "chi_fractional_denominator": alpha,
            "chi_fractional": n / alpha,
            "dsatur_best": dsat[0],
        }
        cap = 3_000_000 if q < 5 else 2_000_000
        chi, col, exhausted = colour.colour_exact(
            adj, n, ub=dsat[0], alpha=alpha, node_cap=cap)
        row["exact"] = bool(exhausted)
        if exhausted:
            # no colouring with fewer than dsat[0] classes exists
            row["chi"] = chi
            if col is None:
                col, _ = colour.dsatur(adj, n, dsat[1])
            cls = classes_of(col, chi)
            ver = cover.verify_colouring(q, cls, pts)
            row["witness"] = {
                "classes": cls,
                "verified_partition": ver["partition"],
                "verified_collinear_pairs": ver["collinear_pairs"],
                "class_sizes": ver["sizes"],
                "line_histogram_first_class":
                    cover.line_histogram_of_class(q, cls[0], pts, lns),
            }
            row["lower"] = max(row["lb_clique"], row["lb_packing"], row["lb_fan"])
            row["upper"] = chi
        else:
            row["chi"] = None
            row["lower"] = max(row["lb_clique"], row["lb_packing"], row["lb_fan"])
            row["upper"] = dsat[0]
        if q == 2:
            row["ovoid_structure"] = ovoid_report(q, pts, lns)
            row["kneser_cross_check"] = kneser_isomorphism(q, adj, n)
        out["rows"].append(row)

    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "output", "cover.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")
    return out


if __name__ == "__main__":
    res = main()
    for r in res["rows"]:
        print(r["q"], "v=", r["v"], "alpha=", r["alpha"],
              "lb=", r["lower"], "chi=", r["chi"], "upper=", r["upper"],
              "exact=", r["exact"], flush=True)
