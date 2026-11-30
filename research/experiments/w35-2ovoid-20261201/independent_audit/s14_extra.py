"""Verification of the claims added to the items after the first read:

  K1473 "構造（2-intersection set として）" section + output/w35_2ovoid_characterisation.json
        (planes 7 / 12, 52*31 = 1612, induced graph 52 vertices 156 edges 0 triangles,
         collinear partners 6, q=3 hemisystem -> {5,8})
  K1472 table row  W(3,7)（部分） + independent_w37/result.json
        (400 points, 400 lines, k=8, rank 225, corank 175, 200-point 4-ovoid)

All boards are rebuilt here from F_q definitions; the ovoid point lists are read
from the artifacts and checked against the rebuilt boards.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = HERE / "extra_checks.json"


def gf_canon(vec, q):
    for x in vec:
        if x % q:
            inv = pow(x % q, -1, q)
            return tuple((y * inv) % q for y in vec)
    raise ValueError


def board_w3q(p):
    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p

    vecs = [v for v in itertools.product(range(p), repeat=4) if any(v)]
    pts = sorted({gf_canon(v, p) for v in vecs})
    idx = {q: i for i, q in enumerate(pts)}
    lines = set()
    for i, j in itertools.combinations(range(len(pts)), 2):
        if B(pts[i], pts[j]) != 0:
            continue
        span = set()
        for a in range(p):
            for b in range(p):
                if (a, b) == (0, 0):
                    continue
                span.add(idx[gf_canon(tuple((a * x + b * y) % p for x, y in zip(pts[i], pts[j])), p)])
        lines.add(frozenset(span))
    return pts, [sorted(L) for L in sorted(lines, key=lambda S: sorted(S))], B


def w3q_structure(pts, lines, B, q):
    v, b = len(pts), len(lines)
    lines_of_point = [[] for _ in range(v)]
    line_sets = [set(L) for L in lines]
    for li, L in enumerate(line_sets):
        for i in L:
            lines_of_point[i].append(li)
    adj = [0] * v
    for L in line_sets:
        for a, c in itertools.combinations(sorted(L), 2):
            adj[a] |= 1 << c
            adj[c] |= 1 << a
    degs = {bin(a).count("1") for a in adj}
    lam_set, mu_set = set(), set()
    for i in range(v):
        for j in range(i + 1, v):
            common = bin(adj[i] & adj[j]).count("1")
            (lam_set if (adj[i] >> j) & 1 else mu_set).add(common)
    kk, lam, mu = q * (q + 1), q - 1, q + 1
    disc = (lam - mu) ** 2 + 4 * (kk - mu)
    root = int(disc ** 0.5)
    r_ev, s_ev = ((lam - mu) + root) // 2, ((lam - mu) - root) // 2
    m_r = ((v - 1) - (2 * kk + (v - 1) * (lam - mu)) // (r_ev - s_ev)) // 2
    m_s = ((v - 1) + (2 * kk + (v - 1) * (lam - mu)) // (r_ev - s_ev)) // 2
    return {
        "v": v, "b": b,
        "line_size_set": sorted({len(L) for L in lines}),
        "point_degree_set": sorted({len(x) for x in lines_of_point}),
        "srg": {"lambda_set": sorted(lam_set), "mu_set": sorted(mu_set), "degree_set": sorted(degs),
                "is_srg": degs == {kk} and lam_set == {lam} and mu_set == {mu}},
        "spectrum": {"eigenvalues": [kk, r_ev, s_ev], "multiplicities": [1, m_r, m_s],
                     "trace": kk + m_r * r_ev + m_s * s_ev,
                     "sum_sq": kk * kk + m_r * r_ev ** 2 + m_s * s_ev ** 2, "vk": v * kk},
        "corank_from_srg": m_s, "rank_from_srg": v - m_s,
        "closed_form_rank": 1 + q * (q + 1) ** 2 // 2,
        "closed_form_corank": q * (q * q + 1) // 2,
        "lines_of_point": lines_of_point, "line_sets": line_sets, "adj": adj,
    }


def planes_intersections(pts, S, B, q):
    """|S cap p^perp| for every point p (the q^3+q^2+q+1 planes via the symplectic polarity)."""
    inS = set(S)
    Spts = [pts[j] for j in S]
    hist = {}
    inside_hist, outside_hist = {}, {}
    for i, p in enumerate(pts):
        # B(p, r) == 0 is well defined on projective classes
        c = sum(1 for r in Spts if B(p, r) == 0)
        hist[c] = hist.get(c, 0) + 1
        d = inside_hist if i in inS else outside_hist
        d[c] = d.get(c, 0) + 1
    return {"histogram": {str(k): x for k, x in sorted(hist.items())},
            "inside": {str(k): x for k, x in sorted(inside_hist.items())},
            "outside": {str(k): x for k, x in sorted(outside_hist.items())}}


def search_m_ovoid(v, line_sets, lines_of_point, m, max_sols=1, cap_nodes=2_000_000):
    nl = len(line_sets)
    sols = []
    nodes = 0

    def rec(chosen, cnt, forbidden):
        nonlocal nodes
        nodes += 1
        if nodes > cap_nodes or len(sols) >= max_sols:
            return
        changed = True
        while changed:
            changed = False
            for li in range(nl):
                if cnt[li] > m:
                    return
                free = [p for p in line_sets[li] if not (forbidden >> p) & 1 and p not in chosen]
                if cnt[li] + len(free) < m:
                    return
                if cnt[li] == m and free:
                    for p in free:
                        forbidden |= 1 << p
                    changed = True
        best, best_free = None, None
        for li in range(nl):
            if cnt[li] == m:
                continue
            free = [p for p in line_sets[li] if not (forbidden >> p) & 1 and p not in chosen]
            if not free:
                return
            if best_free is None or len(free) < len(best_free):
                best, best_free = li, free
        if best is None:
            sols.append(tuple(sorted(chosen)))
            return
        need = m - cnt[best]
        for combo in itertools.combinations(best_free, need):
            if len(sols) >= max_sols:
                return
            if any(((forbidden >> p) & 1) or p in chosen for p in combo):
                continue
            nchosen = chosen | set(combo)
            ncnt = list(cnt)
            bad = False
            for p in combo:
                for li in lines_of_point[p]:
                    ncnt[li] += 1
                    if ncnt[li] > m:
                        bad = True
                        break
                if bad:
                    break
            if bad:
                continue
            rec(nchosen, ncnt, forbidden)

    rec(frozenset(), [0] * nl, 0)
    return sols, nodes


def main():
    res = {}

    # ---------------- W(3,5): characterisation claims of K1473 ----------------
    pts, lines, B = board_w3q(5)
    st = w3q_structure(pts, lines, B, 5)
    stored = json.load(open(REPO / "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json",
                            encoding="utf8"))
    S = stored["points"]
    Sm = 0
    for i in S:
        Sm |= 1 << i
    hist = {}
    for m in [sum(1 << i for i in L) for L in lines]:
        c = bin(Sm & m).count("1")
        hist[c] = hist.get(c, 0) + 1
    # induced collinearity graph on S
    edges, triangles = 0, 0
    for a, c in itertools.combinations(sorted(S), 2):
        if (st["adj"][a] >> c) & 1:
            edges += 1
    for a, c, d in itertools.combinations(sorted(S), 3):
        if ((st["adj"][a] >> c) & 1) and ((st["adj"][a] >> d) & 1) and ((st["adj"][c] >> d) & 1):
            triangles += 1
    partners = {i: bin(st["adj"][i] & Sm).count("1") for i in S}
    planes = planes_intersections(pts, S, B, 5)
    total = sum(int(k) * v for k, v in planes["histogram"].items())
    res["w35_characterisation"] = {
        "size": len(S),
        "line_histogram": {str(k): v for k, v in sorted(hist.items())},
        "planes_total": len(pts),
        "plane_histogram_two_valued": len(planes["histogram"]) == 2,
        "plane_intersection_histogram": planes["histogram"],
        "plane_histogram_on_S_points": planes["inside"],
        "plane_histogram_off_S_points": planes["outside"],
        "sum_over_planes_of_intersection": total,
        "52_times_31": 52 * 31,
        "52_times_7_plus_104_times_12": 52 * 7 + 104 * 12,
        "collinear_partner_histogram": {str(k): sum(1 for x in partners.values() if x == k)
                                        for k in sorted(set(partners.values()))},
        "induced_graph": {"vertices": len(S), "edges": edges, "triangles": triangles,
                          "edge_formula": len(S) * 6 // 2},
        "matches_artifact": None,
    }
    art = json.load(open(REPO / "research/experiments/w35-2ovoid-20261201/output/w35_2ovoid_characterisation.json",
                        encoding="utf8"))
    mine = res["w35_characterisation"]
    diffs = {}
    for k, v in art.items():
        mkey = {"plane_histogram": "plane_intersection_histogram",
                "polar_plane_inside_histogram": "plane_histogram_on_S_points",
                "polar_plane_outside_histogram": "plane_histogram_off_S_points",
                "collinear_partners_histogram": "collinear_partner_histogram"}.get(k, k)
        if mkey not in mine:
            diffs[k] = {"artifact": v, "recomputed": "<no such key>"}
        elif isinstance(v, dict) and isinstance(mine[mkey], dict):
            sub = {kk: vv for kk, vv in v.items() if mine[mkey].get(kk) != vv}
            if sub:
                diffs[k] = {"artifact": v, "recomputed": mine[mkey]}
        elif mine[mkey] != v:
            diffs[k] = {"artifact": v, "recomputed": mine[mkey]}
    res["w35_characterisation"]["matches_artifact"] = (len(diffs) == 0)
    res["w35_characterisation"]["artifact_diffs"] = diffs

    # q=3 hemisystem: {5,8}
    pts3, lines3, B3 = board_w3q(3)
    st3 = w3q_structure(pts3, lines3, B3, 3)
    sols3, nodes3 = search_m_ovoid(40, st3["line_sets"], st3["lines_of_point"], 2, max_sols=1)
    hem = list(sols3[0]) if sols3 else None
    res["w33_hemisystem"] = {"found": bool(sols3), "nodes": nodes3, "size": len(hem or []),
                             "line_histogram": None, "planes": None}
    if hem:
        Hm = 0
        for i in hem:
            Hm |= 1 << i
        hh = {}
        for m in [sum(1 << i for i in L) for L in lines3]:
            c = bin(Hm & m).count("1")
            hh[c] = hh.get(c, 0) + 1
        res["w33_hemisystem"]["line_histogram"] = {str(k): v for k, v in sorted(hh.items())}
        res["w33_hemisystem"]["planes"] = planes_intersections(pts3, hem, B3, 3)
        res["w33_hemisystem"]["size_formula"] = 2 * (3 * 3 + 1)
        res["w33_hemisystem"]["sum_check"] = {"20_times_13": 20 * 13,
                                              "20_times_5_plus_20_times_8": 20 * 5 + 20 * 8}

    # ---------------- W(3,7): the new K1472 row ----------------
    pts7, lines7, B7 = board_w3q(7)
    st7 = w3q_structure(pts7, lines7, B7, 7)
    w37 = json.load(open(REPO / "research/experiments/w35-2ovoid-20261201/independent_w37/result.json",
                         encoding="utf8"))
    O = w37["ovoid"]
    Om = 0
    for i in O:
        Om |= 1 << i
    hh7 = {}
    for L in lines7:
        m = 0
        for i in L:
            m |= 1 << i
        c = bin(Om & m).count("1")
        hh7[c] = hh7.get(c, 0) + 1
    comp7 = [i for i in range(len(pts7)) if not (Om >> i) & 1]
    ch7 = {}
    for L in lines7:
        m = 0
        for i in L:
            m |= 1 << i
        c = bin((((1 << len(pts7)) - 1) ^ Om) & m).count("1")
        ch7[c] = ch7.get(c, 0) + 1
    res["w37"] = {
        "v": st7["v"], "b": st7["b"], "line_size_set": st7["line_size_set"],
        "point_degree_set": st7["point_degree_set"], "srg": st7["srg"],
        "spectrum": st7["spectrum"],
        "rank_from_srg": st7["rank_from_srg"], "corank_from_srg": st7["corank_from_srg"],
        "closed_form_rank": st7["closed_form_rank"], "closed_form_corank": st7["closed_form_corank"],
        "artifact_rank": w37["rank_A"], "artifact_corank": w37["corank"],
        "ovoid_size": len(O), "ovoid_distinct": len(set(O)),
        "ovoid_in_range": all(0 <= i < len(pts7) for i in O),
        "ovoid_line_histogram": {str(k): v for k, v in sorted(hh7.items())},
        "ovoid_is_4_ovoid": hh7 == {4: st7["b"]},
        "complement_size": len(comp7), "complement_line_histogram": {str(k): v for k, v in sorted(ch7.items())},
        "size_formula_m_q2plus1": 4 * (7 * 7 + 1),
        "artifact_line_histogram": {str(k): v for k, v in w37["line_histogram"].items()},
        "artifact_m": w37["m"], "artifact_size": w37["size"],
    }

    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf8")
    print(json.dumps(res, indent=1, ensure_ascii=False))
    print("\nwrote", OUT)


if __name__ == "__main__":
    main()
