"""The BLP partition of W(3,7) into four 2-ovoids, tested against m-ovoids.

Theory (see PROOF.md, section 5).  Let P_1..P_4 be the BLP partition: four
pairwise disjoint 2-ovoids covering the 400 points, so every isotropic line
meets every P_i in exactly 2 points.  For an m-ovoid S and a line L put
k_i(L) = |S cap L cap P_i|.  Then

    sum_i k_i(L) = m,      0 <= k_i(L) <= 2,

so at most floor(m/2) of the k_i equal 2.  Since a pair of collinear points of
S inside P_i determines a line with k_i = 2, and conversely,

    e_i := #edges of the induced graph W[S] inside P_i = #{L : k_i(L) = 2},

hence

    sum_i e_i = #{L : some i has k_i(L) = 2}  <=  floor(m/2) * v,   v = #lines.

At m = 3 this reads: at most 400 of the 1200 collinear pairs of S lie inside a
single part, i.e. at least 2/3 of them cross the partition.

What is checked here
--------------------
(1) the stored partition really is four 2-ovoids (100 points each, 2 per line);
(2) the identity e_i = #{L : k_i(L) = 2}, per part and in total;
(3) the bound sum_i e_i <= floor(m/2) * v, and whether it is attained, for
    every stored q = 7 witness (m = 2 and m = 4).

Run:  python partition.py
"""

import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom import W, is_m_ovoid  # noqa: E402
from verify import REPO, W37, geo, orderings  # noqa: E402


def load_partition(w):
    path = os.path.join(W37, "independent_m3_partitions/partition_2ovoids.json")
    d = json.load(open(path, encoding="utf-8"))
    parts = []
    for name, indices in sorted(d["parts"].items()):
        S = {w.idx[w.pts[i]] for i in indices}  # 'lex' convention, validated in verify.py
        assert is_m_ovoid(w, S, 2), f"part {name} is not a 2-ovoid"
        parts.append(S)
    return parts


def pattern_analysis(w, S, parts, m):
    q = w.q
    S = set(S)
    t = [len(S & P) for P in parts]
    patterns = Counter()
    e_from_lines = [0] * len(parts)
    for L in w.iso_idx:
        k = [len(L & P) for P in parts]
        assert sum(k) == q + 1, k
        sel = [len(L & P & S) for P in parts]
        patterns[tuple(sorted(sel, reverse=True))] += 1
        for i, ki in enumerate(sel):
            if ki == 2:
                e_from_lines[i] += 1
    # edges of W[S] inside each part, computed from the graph itself
    e_graph = []
    for P in parts:
        inside = S & P
        e = 0
        for p in sorted(inside):
            for r in sorted(inside):
                if r > p and r in set(w.perp[p]):
                    e += 1
        e_graph.append(e)
    return {
        "m": m,
        "t": t,
        "pattern_histogram": {"".join(map(str, k)): v for k, v in sorted(patterns.items())},
        "e_from_lines": e_from_lines,
        "e_graph": e_graph,
        "sum_e": sum(e_graph),
        "bound": (m // 2) * len(w.iso_idx),
        "identity_ok": e_from_lines == e_graph,
        "bound_ok": sum(e_graph) <= (m // 2) * len(w.iso_idx),
        "attained": sum(e_graph) == (m // 2) * len(w.iso_idx),
        "edges_total": sum(len(({r for r in w.perp[p] if r in S} - {p})) for p in S) // 2,
    }


def main():
    w = geo(7)
    parts = load_partition(w)
    print(f"partition: {len(parts)} parts, sizes {[len(P) for P in parts]}", flush=True)
    out = {"partition_sizes": [len(P) for P in parts], "cases": []}

    cases = [
        ("m2_part0", parts[0], 2),
        ("m4_part0+1", parts[0] | parts[1], 4),
        ("m4_part2+3", parts[2] | parts[3], 4),
        ("m6_allbut0", parts[1] | parts[2] | parts[3], 6),
        ("m8_all", parts[0] | parts[1] | parts[2] | parts[3], 8),
    ]
    for name, S, m in cases:
        assert is_m_ovoid(w, S, m), (name, "not an m-ovoid")
        res = pattern_analysis(w, S, parts, m)
        res["name"] = name
        out["cases"].append(res)
        print(f"[{name}] m={m} t={res['t']} patterns={res['pattern_histogram']} "
              f"e={res['e_graph']} sum_e={res['sum_e']} bound={res['bound']} "
              f"identity_ok={res['identity_ok']} attained={res['attained']} "
              f"edges_total={res['edges_total']}", flush=True)

    # the hypothetical m = 3 case: what the inequality would demand
    v = len(w.iso_idx)
    out["m3_requirement"] = {
        "v": v,
        "bound_on_within_part_edges": (3 // 2) * v,
        "edges_of_W_S": (w.q + 1) * (3 - 1) * 3 * (w.q * w.q + 1) // 2,
        "crossing_edges_at_least": (w.q + 1) * (3 - 1) * 3 * (w.q * w.q + 1) // 2 - (3 // 2) * v,
    }
    print(f"[m=3] {out['m3_requirement']}", flush=True)

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "partition.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print("\nwrote output/partition.json")


if __name__ == "__main__":
    main()
