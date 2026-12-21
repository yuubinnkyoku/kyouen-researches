"""Audit A: K1483 double-pencil numerics at q=2,3; K1508 q=3 census and q=4 ovoids."""
import itertools
import json
import sys
import time

import geom

OUT = {}
t0 = time.time()


def log(*a):
    print("[%6.1fs]" % (time.time() - t0), *a, flush=True)


# ---------------------------------------------------------------- q=2,3 double pencil
def dp_audit(q, sample_all=True, max_pairs=None):
    g = geom.build(q)
    log("q=%d built: %d pts %d lines" % (q, g.n, g.m))
    pairs = [(a, b) for (a, b) in g.pairline if a < b]
    pairs.sort()
    if max_pairs:
        pairs = pairs[:max_pairs]
    res = {
        "q": q, "npts": g.n, "nlines": g.m, "npairs": len(pairs),
        "perp_size": set(), "D_size": set(), "U_size": set(), "W_size": set(),
        "inter_size": set(), "ncomp": set(), "comp_shapes": set(),
        "eq_sets_per_pencil": set(), "eq_size": set(), "eq_blocking": True,
        "min_vertex_covers_per_comp": set(),
        "forced_lemma_ok": True, "edge_lemma_ok": True,
        "S(T)_distinct": None, "min_inside_D": None,
    }
    alleq = set()
    perp_cache = {}
    for (x, y) in pairs:
        if x not in perp_cache:
            perp_cache[x] = g.perp(x)
        if y not in perp_cache:
            perp_cache[y] = g.perp(y)
        px, py = perp_cache[x], perp_cache[y]
        res["perp_size"].add(len(px))
        L = set(g.lines[g.pairline[(x, y)]])
        res["inter_size"].add(len(px & py))
        D = px | py
        res["D_size"].add(len(D))
        U, W = px - L, py - L
        res["U_size"].add(len(U))
        res["W_size"].add(len(W))
        # components
        Lm = L - {x, y}
        # forced lemma: z in Lm, lines through z != L meet D only at z
        for z in Lm:
            for li in g.lines_through[z]:
                if li == g.pairline[(x, y)]:
                    continue
                if set(g.lines[li]) & D != {z}:
                    res["forced_lemma_ok"] = False
        # edge/pair lemma: u in U, w in W collinear -> line uw meets D exactly {u,w}
        adj = {u: set() for u in U}
        for u in U:
            for w in W:
                if g.coll(u, w):
                    adj[u].add(w)
                    if set(g.lines[g.pairline[(u, w)]]) & D != {u, w}:
                        res["edge_lemma_ok"] = False
        # connected components
        seen = set()
        comps = []
        for u0 in sorted(U):
            if u0 in seen:
                continue
            cu, cw = {u0}, set()
            seen.add(u0)
            st = [u0]
            while st:
                u = st.pop()
                for w in adj[u]:
                    if w not in cw:
                        cw.add(w)
                        for u2 in U:
                            if u2 not in cu and g.coll(u2, w):
                                cu.add(u2)
                                seen.add(u2)
                                st.append(u2)
            comps.append((cu, cw))
        res["ncomp"].add(len(comps))
        shapes = set()
        for (cu, cw) in comps:
            shapes.add((len(cu), len(cw), sum(1 for u in cu for w in cw if w in adj[u])))
            # min vertex covers of this K_{q,q} of size q: enumerate subsets of cu|cw
            node = sorted(cu | cw)
            cnt = 0
            for sub in itertools.combinations(node, q):
                s = set(sub)
                if all((u in s or w in s) for u in cu for w in cw):
                    cnt += 1
            res["min_vertex_covers_per_comp"].add(cnt)
        res["comp_shapes"].add(tuple(sorted(shapes)))
        # equality sets S(T)
        neq = 0
        for bits in range(1 << q):
            if bits == 0 or bits == (1 << q) - 1:
                continue
            S = set(Lm)
            for t, (cu, cw) in enumerate(comps):
                S |= cu if (bits >> t & 1) else cw
            neq += 1
            res["eq_size"].add(len(S))
            if not g.blocking(S):
                res["eq_blocking"] = False
            alleq.add(frozenset(S))
        res["eq_sets_per_pencil"].add(neq)
    res["S(T)_total_incidence"] = len(pairs) * (2 ** q - 2)
    res["S(T)_distinct"] = len(alleq)
    return g, res, alleq


# ---------------------------------------------------------------- q=3 spread census
def point_line_masks(g):
    pl = [0] * g.n
    for li, L in enumerate(g.lines):
        for p in L:
            pl[p] |= 1 << li
    return pl


def linemasks(g):
    return [sum(1 << p for p in L) for L in g.lines]


def find_spread(g, LM):
    full = (1 << g.n) - 1
    chosen = []

    def rec(covered):
        if covered == full:
            return list(chosen)
        best = None
        for p in range(g.n):
            if covered >> p & 1:
                continue
            cands = [li for li in g.lines_through[p] if not (LM[li] & covered)]
            if not cands:
                return None
            if best is None or len(cands) < len(best[1]):
                best = (p, cands)
        for li in best[1]:
            chosen.append(li)
            r = rec(covered | LM[li])
            if r is not None:
                return r
            chosen.pop()
        return None

    return rec(0)


def q3_census(g):
    LM = linemasks(g)
    plm = point_line_masks(g)
    full = (1 << g.n) - 1
    fullL = (1 << g.m) - 1
    spread = find_spread(g, LM)
    assert spread and len(spread) == g.q * g.q + 1
    classes = [[p for p in g.lines[li]] for li in spread]
    res = {"spread_size": len(spread), "class_sizes": sorted(set(len(c) for c in classes))}
    blocking_trans = 0
    pairs = 0
    sets = set()

    def rec(ci, covered, chosen):
        nonlocal blocking_trans, pairs
        if ci == len(classes):
            if covered == fullL:
                blocking_trans += 1
                return
            unc = fullL & ~covered
            li0 = (unc & -unc).bit_length() - 1
            mask = 0
            for p in chosen:
                mask |= 1 << p
            for e in g.lines[li0]:
                if unc & ~plm[e] == 0:
                    pairs += 1
                    sets.add(mask | (1 << e))
            return
        for p in classes[ci]:
            chosen.append(p)
            rec(ci + 1, covered | plm[p], chosen)
            chosen.pop()

    rec(0, 0, [])
    res["blocking_transversals"] = blocking_trans
    res["transversal_extra_pairs"] = pairs
    res["census_count"] = len(sets)
    # histograms
    hists = {}
    for mask in sets:
        C = [p for p in range(g.n) if mask >> p & 1]
        h = g.histogram(C)
        hists[str(h)] = hists.get(str(h), 0) + 1
    res["histograms"] = hists
    # point / line incidence
    ptdeg = [0] * g.n
    l1 = l2 = 0
    for mask in sets:
        C = [p for p in range(g.n) if mask >> p & 1]
        for p in C:
            ptdeg[p] += 1
        for li in range(g.m):
            k = bin(mask & LM[li]).count("1")
            if k == 1:
                l1 += 1
            elif k == 2:
                l2 += 1
    res["point_incidence_set"] = sorted(set(ptdeg))
    res["line_1secant_total"] = l1
    res["line_2secant_total"] = l2
    return res, sets


def q3_dp_vs_census(g, census):
    pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
    alleq = set()
    Dsets = {}
    for (x, y) in pairs:
        L, U, W, comps, Ss = geom.equality_sets(g, x, y)
        D = g.perp(x) | g.perp(y)
        Dsets[(x, y)] = frozenset(D)
        for S in Ss:
            alleq.add(frozenset(S))
    res = {"pencils": len(pairs), "eq_incidence": len(pairs) * (2 ** g.q - 2),
           "eq_distinct": len(alleq)}
    cset = set(frozenset(p for p in range(g.n) if m >> p & 1) for m in census)
    res["eq_distinct_equals_census"] = (alleq == cset)
    res["census_minus_eq"] = len(cset - alleq)
    res["eq_minus_census"] = len(alleq - cset)
    # each census set in how many double pencils
    counts = []
    for S in cset:
        c = sum(1 for (x, y) in pairs if S <= Dsets[(x, y)])
        counts.append(c)
    res["sets_per_pencil_count_set"] = sorted(set(counts))
    res["incidence_sum"] = sum(counts)
    res["incidence_expected"] = len(pairs) * (2 ** g.q - 2)
    return res


# ---------------------------------------------------------------- q=4 ovoids
def enum_ovoids(g):
    q = g.q
    LM = linemasks(g)
    full = (1 << g.m) - 1
    perpmask = []
    for p in range(g.n):
        m = 0
        for r in g.perp(p):
            m |= 1 << r
        perpmask.append(m)
    plm = point_line_masks(g)
    sols = []
    nodes = [0]

    def rec2(chosen, forbidden, covered):
        nodes[0] += 1
        if covered == full:
            sols.append(tuple(sorted(chosen)))
            return
        bc = None
        for li in range(g.m):
            if covered >> li & 1:
                continue
            cand = [p for p in g.lines[li] if not (forbidden >> p & 1)]
            if not cand:
                return
            if bc is None or len(cand) < len(bc):
                bc = cand
                if len(cand) == 1:
                    break
        for p in bc:
            rec2(chosen + [p], forbidden | perpmask[p], covered | plm[p])

    rec2([], 0, 0)
    return sols, nodes[0]


def main():
    qmax = sys.argv[1] if len(sys.argv) > 1 else "all"
    out = {}
    if qmax in ("all", "dp"):
        for q in (2, 3):
            g, res, alleq = dp_audit(q)
            # exact min inside a double plane for representative pairs
            pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
            mins = []
            for (x, y) in pairs[:3]:
                D = g.perp(x) | g.perp(y)
                v, st, ch = geom.min_cover(g, D)
                mins.append({"pair": [x, y], "min": v, "hist": g.histogram(ch), "status": st})
            res["min_inside_D_samples"] = mins
            out["dp_q%d" % q] = {k: (sorted(v) if isinstance(v, set) else v) for k, v in res.items()}
            log("q=%d dp done" % q, json.dumps({k: (sorted(v) if isinstance(v, set) else v) for k, v in res.items()})[:600])
    if qmax in ("all", "q3"):
        g = geom.build(3)
        LM = linemasks(g)
        cen, sets = q3_census(g)
        log("q3 census", cen)
        dpr = q3_dp_vs_census(g, sets)
        log("q3 dp vs census", dpr)
        # global min inside whole board (should be 11)
        v, st, ch = geom.min_cover(g, range(g.n))
        log("q3 global min", v, st)
        cen["global_min"] = v
        cen["global_min_hist"] = g.histogram(ch)
        out["q3"] = {"census": cen, "dp_vs_census": dpr}
    if qmax in ("all", "q4"):
        g = geom.build(4)
        sols, nodes = enum_ovoids(g)
        log("q4 ovoids", len(sols), "nodes", nodes)
        per_pt = [0] * g.n
        allhit1 = True
        for O in sols:
            for p in O:
                per_pt[p] += 1
            for L in g.lines:
                if len(set(L) & set(O)) != 1:
                    allhit1 = False
        v, st, ch = geom.min_cover(g, range(g.n))
        log("q4 global min", v, st)
        # double planes
        pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
        mx = 0
        for (x, y) in pairs:
            D = g.perp(x) | g.perp(y)
            for O in sols:
                mx = max(mx, len(set(O) & D))
        dmin = []
        for (x, y) in pairs[:5]:
            D = g.perp(x) | g.perp(y)
            v2, st2, ch2 = geom.min_cover(g, D)
            dmin.append({"pair": [x, y], "min": v2, "status": st2, "Dsize": len(D)})
        out["q4"] = {"ovoids": len(sols), "nodes": nodes,
                     "ovoid_hit_every_line_once": allhit1,
                     "points_per_ovoid": sorted(set(per_pt)),
                     "per_point_ovoids": sorted(set(per_pt)),
                     "sum_incidence": sum(per_pt),
                     "max_ovoid_meets_D": mx,
                     "npairs": len(pairs),
                     "min_inside_D_samples": dmin,
                     "global_min": v, "global_min_hist": g.histogram(ch)}
        log("q4", json.dumps(out["q4"])[:800])
    with open("audit_A.json", "w") as f:
        json.dump(out, f, indent=1)
    log("written audit_A.json")


main()
