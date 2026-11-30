"""Exploration 3: forward (P,U) characterisation, cap count, Sp(4,3) orbit."""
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
    point_lines = [[] for _ in range(40)]
    for li, L in enumerate(line_pts):
        for p in L:
            point_lines[p].append(li)
    adj = [0] * 40
    for p in range(40):
        for q in range(40):
            if p != q and bilin(pts[p], pts[q]) == 0:
                adj[p] |= 1 << q
    return pts, pidx, line_pts, line_mask, cover, point_lines, adj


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


def subspaces_2d_in(S, pts, pidx):
    """All 2-dim subspaces (projective lines) contained in point set S."""
    out = set()
    Sl = sorted(S)
    for a, b in combinations(Sl, 2):
        x, y = pts[a], pts[b]
        span = frozenset(pidx[canon(z)] for z in
                         [x, y, vadd(x, y), vadd(x, vadd(y, y))])
        if span <= S:
            out.add(span)
    return out


def count_caps(k, point_lines, node_limit=30_000_000):
    res = []
    line_count = [0] * 40
    chosen = []
    nodes = [0]
    stop = [False]

    def rec(start):
        nodes[0] += 1
        if nodes[0] > node_limit:
            stop[0] = True
            return
        if len(chosen) == k:
            res.append(tuple(chosen))
            return
        if 40 - start < k - len(chosen):
            return
        for p in range(start, 40):
            if stop[0]:
                return
            if all(line_count[li] < 2 for li in point_lines[p]):
                chosen.append(p)
                for li in point_lines[p]:
                    line_count[li] += 1
                rec(p + 1)
                for li in point_lines[p]:
                    line_count[li] -= 1
                chosen.pop()

    rec(0)
    return res, nodes[0], stop[0]


def main():
    t0 = time.time()
    pts, pidx, line_pts, line_mask, cover, point_lines, adj = build()
    s11 = enum_blocking(line_pts, cover, 11)
    fam = {frozenset(p for p in range(40) if (s >> p) & 1) for s in s11}
    print("enum", len(fam), time.time() - t0)

    perp = []
    for P in range(40):
        perp.append(frozenset(Q for Q in range(40) if bilin(pts[P], pts[Q]) == 0))
    H = [perp[P] - {P} for P in range(40)]

    # ---------- forward construction from (P,U) ----------
    t1 = time.time()
    built = {}
    for P in range(40):
        cand = perp[P] - {P}
        subs = subspaces_2d_in(cand, pts, pidx)
        for U in subs:
            if P in U:
                continue
            U = frozenset(U)
            Uperp = frozenset(Q for Q in range(40)
                             if all(bilin(pts[Q], pts[u]) == 0 for u in U))
            C = frozenset((perp[P] - U - {P}) | (Uperp - {P}))
            assert len(C) == 11, (P, U, len(C))
            built.setdefault(C, []).append((P, U))
    print("built", len(built), "pairs", sum(len(v) for v in built.values()),
          "time", round(time.time() - t1, 3))
    print("built == searched family:", set(built) == fam)
    print("representations per set:", Counter(len(v) for v in built.values()))

    # every built set blocking?
    def is_blocking(C):
        return all(C & set(L) for L in line_pts)
    print("all built blocking:", all(is_blocking(C) for C in built))
    # no three collinear / cap
    print("cap (no 3 collinear):", all(all((line_mask[li] & sum(1 << p for p in C)).bit_count() <= 2
                                           for li in range(40)) for C in built))

    # ---------- profile of |C n H_Q| ----------
    profiles = Counter()
    for C in fam:
        prof = Counter(len(C & H[Q]) for Q in range(40))
        profiles[tuple(sorted(prof.items()))] += 1
    print("profiles |C^H_Q|:", profiles)

    # identity check of profile classes for all sets
    ok_profile = True
    for C in fam:
        ((P, U),) = built[C]
        Uperp = frozenset(Q for Q in range(40)
                          if all(bilin(pts[Q], pts[u]) == 0 for u in U))
        exp = {}
        exp[P] = 8
        for q in U:
            exp[q] = 5
        for q in C & H[P]:
            exp[q] = 1
        for q in C - H[P]:
            exp[q] = 0
        rest = set(range(40)) - set(exp)
        for q in rest:
            exp[q] = 4
        if any(len(C & H[q]) != exp[q] for q in range(40)):
            ok_profile = False
            break
    print("profile class identity:", ok_profile)

    # ---------- complement shape ----------
    ok_comp = True
    for C in list(fam)[:360]:
        (P, U), = built[C]
        Uperp = frozenset(Q for Q in range(40)
                          if all(bilin(pts[Q], pts[u]) == 0 for u in U))
        L = frozenset(range(40)) - C
        Lexp = (frozenset(range(40)) - perp[P] - Uperp) | U | {P}
        if L != Lexp or len(L) != 29:
            ok_comp = False
    print("complement formula L=(V\\(P^+ u U^+)) u U u {P}:", ok_comp)

    # ---------- cap enumeration (optional; can be expensive) ----------
    import sys
    if "--caps" in sys.argv:
        t2 = time.time()
        caps, nodes, stopped = count_caps(11, point_lines, node_limit=3_000_000)
        print("11-caps:", len(caps), "nodes", nodes, "stopped", stopped,
              "time", round(time.time() - t2, 2), flush=True)
        capfam = {frozenset(c) for c in caps}
        print("caps == blocking family:", capfam == fam,
              "caps blocking:", sum(1 for c in capfam if is_blocking(c)), flush=True)

    # ---------- Sp(4,3) orbit ----------
    t3 = time.time()
    import numpy as np
    vecs = [(a, b, c, d) for a in range(3) for b in range(3)
            for c in range(3) for d in range(3)]
    nonzero = [v for v in vecs if any(v)]
    mats = []
    for v1 in nonzero:
        c2 = [v for v in nonzero if bilin(v1, v) == 1]
        for v2 in c2:
            W = [v for v in nonzero if bilin(v1, v) == 0 and bilin(v2, v) == 0]
            span12 = {canon(v1), canon(v2), canon(vadd(v1, v2)),
                      canon(vadd(v1, vadd(v2, v2)))}
            for v3 in W:
                if canon(v3) in span12:
                    continue
                for v4 in W:
                    if bilin(v3, v4) == 1:
                        mats.append((v1, v2, v3, v4))
    print("group elements:", len(mats), "time", round(time.time() - t3, 2))
    M = np.array(mats, dtype=np.int16).reshape(-1, 4, 4)  # rows = basis images
    # M[n] has rows e_i -> v_i ; matrix columns are v_i
    J = np.array([[0, 1, 0, 0], [2, 0, 0, 0], [0, 0, 0, 1], [0, 0, 2, 0]],
                 dtype=np.int16)
    lhs = np.einsum('nji,jk,nkl->nil', M, J, M) % 3
    print("all preserve B:", bool((lhs == J).all()))
    Pts = np.array(pts, dtype=np.int16)  # (40,4)
    img = np.einsum('nij,pj->npi', M, Pts) % 3  # (N,40,4)
    nz = img != 0
    first = nz.argmax(axis=2)  # (N,40)
    val = np.take_along_axis(img, first[..., None], axis=2)  # (N,40,1)
    norm = (img * val) % 3
    code = norm @ np.array([1, 3, 9, 27], dtype=np.int16)
    lut = np.full(81, -1, dtype=np.int16)
    for i, p in enumerate(pts):
        c = p[0] + 3 * p[1] + 9 * p[2] + 27 * p[3]
        lut[c] = i
    perm = lut[code]  # (N,40)
    assert (perm >= 0).all()
    C0 = sorted(next(iter(fam)))
    orb = set()
    stab = 0
    cols = np.array(C0)
    for row in perm:
        t = tuple(np.sort(row[cols]).tolist())
        orb.add(t)
        if t == tuple(C0):
            stab += 1
    print("orbit size:", len(orb), "stabiliser (Sp):", stab,
          "orbit*stab:", len(orb) * stab, "time", round(time.time() - t3, 2))
    print("total time", round(time.time() - t0, 2))


if __name__ == "__main__":
    main()
