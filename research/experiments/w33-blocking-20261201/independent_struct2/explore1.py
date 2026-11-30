"""Exploration: build W(3,3), enumerate minimum blocking sets, basic invariants."""
from itertools import combinations
from collections import Counter

MOD = 3
ALL = (1 << 40) - 1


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
    assert len(pts) == 40
    pidx = {v: i for i, v in enumerate(pts)}
    lines = set()
    for i, j in combinations(range(40), 2):
        x, y = pts[i], pts[j]
        if bilin(x, y) != 0:
            continue
        quad = {canon(x), canon(y), canon(vadd(x, y)), canon(vadd(x, vadd(y, y)))}
        assert len(quad) == 4
        lines.add(frozenset(pidx[q] for q in quad))
    lines = sorted(lines, key=lambda s: sorted(s))
    assert len(lines) == 40
    line_pts = [tuple(sorted(L)) for L in lines]
    line_mask = [sum(1 << p for p in L) for L in line_pts]
    point_lines = [[] for _ in range(40)]
    for li, L in enumerate(line_pts):
        for p in L:
            point_lines[p].append(li)
    cover = [0] * 40
    for p, ls in enumerate(point_lines):
        m = 0
        for li in ls:
            m |= 1 << li
        cover[p] = m
    adj = [0] * 40
    for p in range(40):
        m = 0
        for q in range(40):
            if p != q and bilin(pts[p], pts[q]) == 0:
                m |= 1 << q
        adj[p] = m
    return pts, line_pts, line_mask, point_lines, cover, adj


def enum_blocking(line_pts, cover, budget):
    res = set()

    def rec(chosen, uncovered, left):
        if uncovered == 0:
            res.add(chosen)
            return
        if left == 0:
            return
        if uncovered.bit_count() > 4 * left:
            return
        l = (uncovered & -uncovered).bit_length() - 1
        for p in line_pts[l]:
            if not (chosen >> p) & 1:
                rec(chosen | (1 << p), uncovered & ~cover[p], left - 1)

    rec(0, ALL, budget)
    return res


def perp_masks(pts):
    out = []
    for p in range(40):
        m = 0
        for q in range(40):
            if q != p and bilin(pts[p], pts[q]) == 0:
                m |= 1 << q
        out.append(m)
    return out


def main():
    pts, line_pts, line_mask, point_lines, cover, adj = build()
    print("points", len(pts), "lines", len(line_pts))
    t0 = __import__("time").time()
    s10 = enum_blocking(line_pts, cover, 10)
    t1 = __import__("time").time()
    s11 = enum_blocking(line_pts, cover, 11)
    t2 = __import__("time").time()
    print("tau10", len(s10), "tau11", len(s11), "times", round(t1 - t0, 3), round(t2 - t1, 3))
    print("all size 11:", all(x.bit_count() == 11 for x in s11))
    # blocking check
    print("all blocking:", all(all((x & line_mask[li]) for li in range(40)) for x in s11))

    perp = perp_masks(pts)
    hist_counter = Counter()
    deg_counter = Counter()
    occdeg_counter = Counter()
    line_bool = Counter()
    two_clique = Counter()
    pair_counter = Counter()
    triple_counter = Counter()
    quad_counter = Counter()
    inside_perp = Counter()
    multi = Counter()
    examples = {}
    for x in s11:
        C = [p for p in range(40) if (x >> p) & 1]
        hist = tuple(sum(1 for li in range(40) if (line_mask[li] & x).bit_count() == t) for t in range(5))
        hist_counter[hist] += 1
        degs = tuple(sorted(((adj[p] & x).bit_count() for p in C)))
        deg_counter[degs] += 1
        occ = tuple(sorted(sum(1 for li in point_lines[p] if (line_mask[li] & x).bit_count() >= 2) for p in C))
        occdeg_counter[occ] += 1
        n4 = hist[4]
        line_bool[n4 > 0] += 1
        # pairs/triples/quads mutually collinear
        pr = sum(t * (t - 1) // 2 for t in [hist[i] * 0 + i for i in range(5)])  # placeholder
        pr = sum(hist[t] * (t * (t - 1) // 2) for t in range(5))
        tr = sum(hist[t] * (t * (t - 1) * (t - 2) // 6) for t in range(5))
        pair_counter[pr] += 1
        triple_counter[tr] += 1
        quad_counter[n4] += 1
        # containment in the 40 H_P
        cnt = 0
        for P in range(40):
            if x & ~perp[P] == 0:
                cnt += 1
        inside_perp[cnt] += 1
        # two disjoint full lines in C?
        full = [li for li in range(40) if (line_mask[li] & x) == line_mask[li]]
        disj = 0
        for a in range(len(full)):
            for b in range(a + 1, len(full)):
                if line_mask[full[a]] & line_mask[full[b]] == 0:
                    disj += 1
        two_clique[disj] += 1
    print("hist", hist_counter)
    print("indeg", deg_counter)
    print("occdeg", occdeg_counter)
    print("contains line", line_bool)
    print("pairs", pair_counter)
    print("triples", triple_counter)
    print("quads", quad_counter)
    print("inside H_P", inside_perp)
    print("disjoint line pairs", two_clique)

    # inspect a couple
    for x in list(s11)[:3]:
        C = [p for p in range(40) if (x >> p) & 1]
        print("C", C, [pts[p] for p in C])
        print("  hist", [sum(1 for li in range(40) if (line_mask[li] & x).bit_count() == t) for t in range(5)])
        print("  degs", sorted((adj[p] & x).bit_count() for p in C))
        # lines with >=2
        for li in range(40):
            if (line_mask[li] & x).bit_count() >= 2:
                print("   line", li, line_pts[li], "inter", [p for p in line_pts[li] if (x >> p) & 1])
    return s11


if __name__ == "__main__":
    main()
