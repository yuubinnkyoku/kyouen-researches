"""Exploration 2: geometric structure + family match with independent_dual."""
import json
import time
from itertools import combinations
from collections import Counter

MOD = 3
ALL = (1 << 40) - 1
BASE = r"research/experiments/w33-blocking-20261201"


def canon(v):
    for x in v:
        if x % MOD:
            inv = 1 if x == 1 else 2
            return tuple((y * inv) % MOD for y in v)
    return None


def bilin(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % MOD


def vadd(x, y):
    return tuple((a + b) % MOD for a, b in zip(x, y))


def build():
    pts = []
    for a in range(MOD):
        for b in range(MOD):
            for c in range(MOD):
                for d in range(MOD):
                    v = (a, b, c, d)
                    if any(v) and canon(v) == v:
                        pts.append(v)
    pidx = {v: i for i, v in enumerate(pts)}
    lines = set()
    for i, j in combinations(range(40), 2):
        x, y = pts[i], pts[j]
        if bilin(x, y) != 0:
            continue
        quad = {canon(x), canon(y), canon(vadd(x, y)), canon(vadd(x, vadd(y, y)))}
        lines.add(frozenset(pidx[q] for q in quad))
    lines = sorted(lines, key=lambda s: sorted(s))
    line_pts = [tuple(sorted(L)) for L in lines]
    line_mask = [sum(1 << p for p in L) for L in line_pts]
    cover = [0] * 40
    for li, L in enumerate(line_pts):
        for p in L:
            cover[p] |= 1 << li
    adj = [0] * 40
    for p in range(40):
        for q in range(40):
            if p != q and bilin(pts[p], pts[q]) == 0:
                adj[p] |= 1 << q
    return pts, line_pts, line_mask, cover, adj


def enum_blocking(line_pts, cover, budget):
    res = set()

    def rec(chosen, uncovered, left):
        if uncovered == 0:
            res.add(chosen)
            return
        if left == 0 or uncovered.bit_count() > 4 * left:
            return
        l = (uncovered & -uncovered).bit_length() - 1
        for p in line_pts[l]:
            if not (chosen >> p) & 1:
                rec(chosen | (1 << p), uncovered & ~cover[p], left - 1)

    rec(0, ALL, budget)
    return res


def graph_iso(A, B):
    """Return perm: A-vertex -> B-vertex preserving adjacency (bitmask graphs)."""
    n = len(A)
    order = [0]
    seen = {0}
    for v in order:
        m = A[v]
        while m:
            u = (m & -m).bit_length() - 1
            m &= m - 1
            if u not in seen:
                seen.add(u)
                order.append(u)
    mapping = {}
    used = set()

    def rec(i):
        if i == n:
            return True
        v = order[i]
        cands = []
        for w in range(n):
            if w in used:
                continue
            ok = True
            for x, y in mapping.items():
                if ((A[v] >> x) & 1) != ((B[w] >> y) & 1):
                    ok = False
                    break
            if not ok:
                continue
            for x, y in mapping.items():
                if (A[v] & A[x]).bit_count() != (B[w] & B[y]).bit_count():
                    ok = False
                    break
            if ok:
                cands.append(w)
        for w in cands:
            mapping[v] = w
            used.add(w)
            if rec(i + 1):
                return True
            del mapping[v]
            used.remove(w)
        return False

    assert rec(0)
    return mapping


def load_dual():
    d = json.load(open(BASE + "/independent_dual/result.json"))
    qlines = d["board"]["q_line_point_indices"]
    dual_lines = [[] for _ in range(40)]
    for qi, qpts in enumerate(qlines):
        for j in qpts:
            dual_lines[j].append(qi)
    dual_lines = [tuple(sorted(L)) for L in dual_lines]
    adj = [0] * 40
    for L in dual_lines:
        for a in L:
            for b in L:
                if a != b:
                    adj[a] |= 1 << b
    return d, qlines, dual_lines, adj


def main():
    t0 = time.time()
    pts, line_pts, line_mask, cover, adj = build()
    s11 = enum_blocking(line_pts, cover, 11)
    assert len(s11) == 360
    print("enum ok", time.time() - t0)

    # ---- dual family ----
    dual, qlines, dual_lines, dadj = load_dual()
    perm = graph_iso(adj, dadj)  # my point -> dual point
    inv = {v: k for k, v in perm.items()}
    myfam = {frozenset(x for x in range(40) if (s >> x) & 1) for s in s11}
    dualfam_dual = {frozenset(x) for x in dual["minimum_sets"]}
    # map dual family into my indexing
    dualfam_mine = {frozenset(inv[q] for q in C) for C in dualfam_dual}
    print("family equal:", myfam == dualfam_mine)
    print("sizes", len(myfam), len(dualfam_mine), "intersection", len(myfam & dualfam_mine))
    # also: are the dual sets blocking in their own board?
    print("dual all blocking:", all(all(set(L) & set(c) for L in dual_lines) for c in dualfam_dual))
    # incidence/point graph sanity
    print("dual point graph 12-regular:", set((m.bit_count() for m in dadj)))

    # ---- structural analysis on my indexing ----
    def perp_set(P):
        return {Q for Q in range(40) if bilin(pts[P], pts[Q]) == 0}

    perp = [perp_set(P) for P in range(40)]
    H = [perp[P] - {P} for P in range(40)]

    stats = Counter()
    pairline_conc = Counter()
    nP8 = Counter()
    nP_hist = Counter()
    reps = Counter()
    bad = 0
    all_ok = True
    for s in s11:
        C = frozenset(p for p in range(40) if (s >> p) & 1)
        # 4 lines with 2 points
        two = [li for li in range(40) if (line_mask[li] & s).bit_count() == 2]
        assert len(two) == 4
        # the 4 pair lines
        pair_lines = [set(line_pts[li]) for li in two]
        common = set.intersection(*pair_lines)
        pairline_conc[len(common)] += 1
        P = next(iter(common))
        # omitted points: on each pair line, the point != P and not in C
        U = frozenset(q for L in pair_lines for q in L if q != P and q not in C)
        assert len(U) == 4
        # verify U is a 2D subspace (projective line)
        Ul = list(U)
        x, y = pts[Ul[0]], pts[Ul[1]]
        span = {canon(x), canon(y), canon(vadd(x, y)), canon(vadd(x, vadd(y, y)))}
        span_idx = {next(i for i, v in enumerate(pts) if v == w) for w in span}
        is_sub = span_idx == set(U)
        # U non-isotropic?
        noniso = any(bilin(pts[a], pts[b]) != 0 for a in U for b in U)
        # formula
        Uperp = frozenset(q for q in range(40) if all(bilin(pts[q], pts[u]) == 0 for u in U))
        Cform = (frozenset(perp[P]) - U - {P}) | (Uperp - {P})
        ok = Cform == C and is_sub and noniso and len(Uperp) == 4
        if not ok:
            bad += 1
            all_ok = False
        # count P with |C n H_P| == 8
        cnt8 = 0
        for Q in range(40):
            inter = len(C & H[Q])
            if inter == 8:
                cnt8 += 1
        nP8[cnt8] += 1
        reps[(is_sub, noniso)] += 1
        # histogram of |C n H_P| over all P
        nP_hist[tuple(sorted(Counter(len(C & H[Q]) for Q in range(40)).items()))] += 1

    print("pair lines concurrent at:", pairline_conc)
    print("num P with |C^H_P|=8:", nP8)
    print("structure formula ok:", all_ok, "bad", bad)
    print("U properties:", reps)
    print("profile |C n H_P| over P:", nP_hist)
    print("time", time.time() - t0)

    # count pairs (P,U): for each P, count U (2D subspaces of perp(P), P not in U)
    total_pairs = 0
    for P in range(40):
        cand = list(perp[P] - {P})
        cnt = 0
        for a, b in combinations(cand, 2):
            x, y = pts[a], pts[b]
            span = {canon(x), canon(y), canon(vadd(x, y)), canon(vadd(x, vadd(y, y)))}
            span_idx = frozenset(next(i for i, v in enumerate(pts) if v == w) for w in span)
            if P not in span_idx and len(span_idx) == 4 and span_idx <= perp[P]:
                cnt += 1
        total_pairs += cnt
    print("total (P,U) pairs by construction:", total_pairs)


if __name__ == "__main__":
    main()
