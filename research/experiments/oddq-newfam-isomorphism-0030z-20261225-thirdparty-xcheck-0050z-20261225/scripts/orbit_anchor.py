#!/usr/bin/env python3
"""Anchored orbit search: recover a sigma-cycle (v_0..v_{m-1}) in Aut(K_atom(q))
such that psi(v_k) = k (psi = iso to the cyclic class). Anchored by the class's
triple-invariant table Phi(d1,d2) = inv_class(0, d1, d2).
Sanity check on q=929 (known labeling), then the real run on q=593."""
import json
from collections import Counter
from itertools import combinations

def cosets(n):
    seen, cs = set(), []
    for i in range(n):
        if i in seen: continue
        c, x = [], i
        while x not in c:
            c.append(x); x = (x * 2) % n
        c = tuple(sorted(set(c)))
        cs.append(c); seen.update(c)
    return cs

GF_POLY = {10: 0b10000001001}
def make_gf(L):
    poly = GF_POLY[L]; pdeg = poly.bit_length() - 1
    def mul(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            x <<= 1; y >>= 1
        while r.bit_length() > pdeg:
            sh = r.bit_length() - 1 - pdeg
            r ^= poly << sh
        return r
    def gpow(e):
        r, b = 1, 2
        while e:
            if e & 1: r = mul(r, b)
            b = mul(b, b); e >>= 1
        return r
    return mul, gpow
def gen_from_cosets(used, n, L, mul, gpow):
    order = (1 << L) - 1; step = order // n
    g = [1]
    for c in used:
        coeffs = [1]
        for r in c:
            ar = gpow(step * r % order)
            newc = [0] * (len(coeffs) + 1)
            for dd, cc in enumerate(coeffs):
                newc[dd + 1] ^= cc
                newc[dd] ^= mul(cc, ar)
            coeffs = newc
        mp = [1 if x else 0 for x in coeffs]
        ng = [0] * (len(g) + len(mp) - 1)
        for d1, c1 in enumerate(g):
            if c1:
                for d2, c2 in enumerate(mp):
                    if c2: ng[d1 + d2] ^= c1 * c2
        g = ng
    return g
def cyclic_words(g, n):
    k = n - (len(g) - 1)
    words = []
    for a in range(1 << k):
        res = [0] * n
        for i in range(k):
            if (a >> i) & 1:
                for d, c in enumerate(g):
                    if c: res[(i + d) % n] ^= 1
        w = 0
        for pos, c in enumerate(res):
            if c: w |= 1 << pos
        words.append(w)
    return words

def build_inv(words, n):
    """Return (sig per atom, inv table for sorted triples, pair index)."""
    wl = sorted(words)
    idx = {w: i for i, w in enumerate(wl)}
    sig = [0] * n
    for w in wl:
        for t in range(n):
            if (w >> t) & 1:
                sig[t] |= 1 << idx[w]
    wts = sorted(set(bin(w).count('1') for w in wl))
    masks = {}
    for ww in wts:
        mk = 0
        for w in wl:
            if bin(w).count('1') == ww: mk |= 1 << idx[w]
        masks[ww] = mk
    sigw = {ww: [sig[t] & masks[ww] for t in range(n)] for ww in wts}
    inv = {}
    for tri in combinations(range(n), 3):
        a, b, c = tri
        key = []
        for ww in wts:
            sa, sb, sc = sigw[ww][a], sigw[ww][b], sigw[ww][c]
            cab = (sa & sb).bit_count()
            cac = (sa & sc).bit_count()
            cbc = (sb & sc).bit_count()
            cabc = (sa & sb & sc).bit_count()
            na, nb, nc = sa.bit_count(), sb.bit_count(), sc.bit_count()
            ntot = masks[ww].bit_count()
            # 8 pattern counts (symmetric functional: sorted below)
            p111 = cabc
            p110 = cab - cabc
            p101 = cac - cabc
            p011 = cbc - cabc
            p100 = na - cab - cac + cabc
            p010 = nb - cab - cbc + cabc
            p001 = nc - cac - cbc + cabc
            p000 = ntot - na - nb - nc + cab + cac + cbc - cabc
            key.append(tuple(sorted((p111, p110, p101, p011, p100, p010, p001, p000))))
        inv[tri] = tuple(key)
    pair_index = {}
    for (a, b, c), v in inv.items():
        for (u, w, z) in ((a, b, c), (b, a, c), (a, c, b), (c, a, b), (b, c, a), (c, b, a)):
            pair_index.setdefault((u, w), {}).setdefault(v, []).append(z)
    return sig, inv, pair_index, wts

def anchored_search(Kwords, Cwords, n, v0, max_solutions=3, verbose=False):
    """search orbit v_k with psi(v_k)=k, anchored Phi from class."""
    _, invK, pairK, _ = build_inv(Kwords, n)
    _, invC, _, _ = build_inv(Cwords, n)
    Phi = {}
    for (i, j, k) in combinations(range(n), 3):
        if i == 0:
            Phi[(j, k)] = invC[(0, j, k)]
    # also need Phi(d1,d2) for all 1<=d1<d2<=n-1: covered since (0,d1,d2) ranges all
    solutions = []
    def check(t, x, placed):
        # all constraints (i,j,t), 1<=i<j<t
        for i in range(1, t - 1):
            for j in range(i + 1, t):
                tri = tuple(sorted((placed[i], placed[j], x)))
                if invK[tri] != Phi[(j - i, t - i)]:
                    return False
        return True
    def dfs(placed, used):
        t = len(placed)
        if t == n:
            solutions.append(list(placed)); return len(solutions) >= max_solutions
        if t <= 2:
            cands = [x for x in range(n) if x not in used]
        else:
            cand_list = pairK.get((placed[1], placed[2]), {}).get(Phi[(1, t - 1)], [])
            cands = [x for x in cand_list if x not in used]
        for x in cands:
            if t >= 3 and not check(t, x, placed): continue
            placed.append(x); used.add(x)
            stop = dfs(placed, used)
            placed.pop(); used.remove(x)
            if stop: return True
        return False
    dfs([v0], {v0})
    return solutions

def verify_full(Kwords, Cwords, orbit, n):
    lab = {}
    for k, x in enumerate(orbit):
        lab[x] = k
    rel = set()
    for w in Kwords:
        nw = 0
        for t in range(n):
            if (w >> t) & 1: nw |= 1 << lab[t]
        rel.add(nw)
    return rel == set(Cwords)

# ============ sanity: q=929 ============
n = 93
L = 1
while pow(2, L, n) != 1: L += 1
mul, gpow = make_gf(L)
cs = cosets(n)
reps = [0, 1, 5, 7, 9, 11, 15, 17, 21, 23, 33]
used = [next(c for c in cs if c[0] == r) for r in reps]
g = gen_from_cosets(used, n, L, mul, gpow)
C93 = set(cyclic_words(g, n))
katom = json.load(open('/home/user/work/katom_newfam.json'))['929']
dim, m, GK = katom['dim'], katom['m'], katom['G']
K929 = set()
for a in range(1 << dim):
    w = 0
    for i in range(dim):
        if (a >> i) & 1: w ^= GK[i]
    K929.add(w)
print('--- sanity on 929 (v0=79 per saved labeling) ---')
import time
t0 = time.time()
sols = anchored_search(K929, C93, 93, v0=79, max_solutions=1)
print('solutions:', len(sols), 'time %.1fs' % (time.time() - t0))
if sols:
    print('full word-by-word verify:', verify_full(K929, C93, sols[0], 93))
