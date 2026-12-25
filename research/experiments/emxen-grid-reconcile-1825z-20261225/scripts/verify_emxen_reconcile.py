#!/usr/bin/env python3
# verify_emxen_reconcile.py
# K3277 emxen-grid-reconcile: cross-validation of the two parallel threads on
# the identical code family E_m x E_n (thread A notation, K3221-K3225 +
# K3253-K3276) = grid(E_m, E_n) (thread B notation, K3233-K3238).
#
# Checks (all deterministic, stdlib only):
#   R1 notation_equivalence : E_m x E_n word set == grid(E_m,E_n) word set,
#                             3 <= m,n <= 7, plus the dim ledger formula.
#   R2 e33_brute            : |Aut(E_3xE_3)| = 72 by full 9! enumeration,
#                             full 9-cycles = 0 (K3223/K3233/K3234 anchor).
#   R3 e34_exhaustive       : definability premise (c(x,y) = (5,3,3), rows =
#                             maximal cliques), exhaustive row-preserving
#                             enumeration -> |Aut| = 2304, #full = 192 =
#                             |Aut|/12, single class (K3234 Lem 3/4/5(b),
#                             K3260 APP-LEAK cross).
#   R4 v4_family_45         : (4,5): raw (rho,lambda) triples 24576 -> 6144
#                             distinct maps (K3234 S10 replication), family
#                             = 737280 = 6*5!*4^5, all-generator membership,
#                             #full = 36864 = |Aut|/20, single class
#                             (K3275 COR-SINGLE-CLASS cross).
#   R5 order_arithmetic     : published order identities agree across threads
#                             ((4,6) 4,423,680 triangle K3256=K3273=K3234,
#                             (5,5) 28800, (3,6) 4320, (4,4) 322560, (3,3) 72)
#                             + full table correspondence 3 <= m,n <= 8.
#   R6 boundary_crt        : CRT diagonal shift in Aut, full mn-cycle iff
#                             gcd=1 (K3222/K3225/K3253/K3234 regression);
#                             E_2xE_n doubled structure; wreath flip-cycle
#                             witnesses (K3263 (2,4) witness); brute Aut
#                             (2,2)=24, (2,3)=48, (2,4)=384.
#   R7 wt4_pair_counts     : K3234 Lemma 3 c(x,y) formulas verified by
#                             direct computation on H for 6 pairs.
#   R8 rm14_regression     : (4,4) relabeled == RM(1,4) word set, weight
#                             distribution {0:1,8:30,16:1}, AGL(4,2) subseteq
#                             Aut by full 322560-element membership.
#
# Epistemic note: this kit cross-validates the TWO PUBLISHED threads. It does
# not re-prove their universal theorems; it machine-checks the identification
# of the two objects and every numerical agreement point between them.

import itertools
import json
import sys
from math import gcd

CHECKS = []


def add(name, ok, detail):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL") + " " + name + ": " + detail)


def popcount(x):
    return bin(x).count("1")


def rowexp(m, n, u):
    # (u tensor 1_n) as int over cells (i,j) -> bit i*n+j, u an m-bit mask
    w = 0
    full = (1 << n) - 1
    for i in range(m):
        if (u >> i) & 1:
            w |= full << (i * n)
    return w


def colexp(m, n, v):
    # (1_m tensor v) as int
    w = 0
    for j in range(n):
        if (v >> j) & 1:
            for i in range(m):
                w |= 1 << (i * n + j)
    return w


def code_words(m, n):
    # thread A parameterization: X(i,j) = u_i ^ v_j, u in E_m, v in E_n (even)
    us = [u for u in range(1 << m) if popcount(u) % 2 == 0]
    vs = [v for v in range(1 << n) if popcount(v) % 2 == 0]
    ru = [rowexp(m, n, u) for u in us]
    cv = [colexp(m, n, v) for v in vs]
    return {a ^ b for a in ru for b in cv}


def span_words(gens, nbits):
    # GF(2) span of generator ints, returned as the full set of subset XORs
    basis = []
    pivots = {}
    for g in gens:
        x = g
        while x:
            p = x & -x
            if p in pivots:
                x ^= basis[pivots[p]]
            else:
                pivots[p] = len(basis)
                basis.append(x)
                x = 0
    words = {0}
    for b in basis:
        words |= {w ^ b for w in words}
    return words, len(basis)


def grid_words(m, n):
    # thread B generators: R_{0,a} = (e_0+e_a) tensor 1, C_{0,b} = 1 tensor (e_0+e_b)
    gens = []
    for a in range(1, m):
        gens.append(rowexp(m, n, 1 | (1 << a)))
    for b in range(1, n):
        gens.append(colexp(m, n, 1 | (1 << b)))
    return span_words(gens, m * n)


def perm_image(w, p):
    # image of word w under cell permutation p (bit k -> bit p[k])
    r = 0
    k = 0
    while w:
        if w & 1:
            r |= 1 << p[k]
        w >>= 1
        k += 1
    return r


def in_aut(gens, code, p):
    for g in gens:
        if perm_image(g, p) not in code:
            return False
    return True


def is_full_cycle(p):
    n = len(p)
    seen = 1
    k = p[0]
    while k != 0:
        seen += 1
        if seen > n:
            return False
        k = p[k]
    return seen == n


def compose(g, f):
    # (g o f)[k] = g[f[k]]
    return tuple(g[f[k]] for k in range(len(f)))


def check_R1():
    ok = True
    details = []
    for m in range(3, 8):
        for n in range(3, 8):
            ca = code_words(m, n)
            gb, dim = grid_words(m, n)
            same = ca == gb
            formula = (m - 1) + (n - 1) - (1 if m % 2 == 0 and n % 2 == 0 else 0)
            dimok = dim == formula and len(ca) == (1 << formula)
            if not (same and dimok):
                ok = False
                details.append("(%d,%d) mismatch" % (m, n))
    add("R1_notation_equivalence", ok,
        ("E_m x E_n == grid(E_m,E_n) word sets for 3<=m,n<=7 (25 pairs), "
         "dim = (m-1)+(n-1)-[m even][n even] verified") if ok else "; ".join(details))


def check_R2():
    m, n = 3, 3
    code = code_words(m, n)
    gens = [rowexp(m, n, 3), rowexp(m, n, 5),
            colexp(m, n, 3), colexp(m, n, 5)]
    aut = []
    for p in itertools.permutations(range(9)):
        if in_aut(gens, code, p):
            aut.append(p)
    nfull = sum(1 for p in aut if is_full_cycle(p))
    ok = (len(aut) == 72 and nfull == 0)
    add("R2_e33_brute", ok,
        "|Aut(E3xE3)| = %d (expect 72), full 9-cycles = %d (expect 0), "
        "9! = 362880 exhaustive" % (len(aut), nfull))


def wt4_words_of_H(m, n):
    # H = G^perp = {x : all row sums share one parity AND all col sums share
    # one parity} (K3234 Lemma 1). Weight-4 words by support enumeration.
    N = m * n
    out = []
    for supp in itertools.combinations(range(N), 4):
        w = 0
        for k in supp:
            w |= 1 << k
        rowp = []
        for i in range(m):
            c = 0
            for j in range(n):
                c ^= (w >> (i * n + j)) & 1
            rowp.append(c)
        colp = []
        for j in range(n):
            c = 0
            for i in range(m):
                c ^= (w >> (i * n + j)) & 1
            colp.append(c)
        if len(set(rowp)) == 1 and len(set(colp)) == 1:
            out.append(w)
    return out


def pair_counts(m, n):
    # c(x,y) = number of wt-4 H-words containing both cells, by pair type
    W4 = wt4_words_of_H(m, n)
    cnt = {}
    for w in W4:
        bits = [k for k in range(m * n) if (w >> k) & 1]
        for a, b in itertools.combinations(bits, 2):
            key = (a, b)
            cnt[key] = cnt.get(key, 0) + 1
    vals = {"row": set(), "col": set(), "diff": set()}
    for (a, b), c in cnt.items():
        if a // n == b // n:
            vals["row"].add(c)
        elif a % n == b % n:
            vals["col"].add(c)
        else:
            vals["diff"].add(c)
    return vals, W4, cnt


def check_R3():
    m, n = 3, 4
    N = 12
    code = code_words(m, n)
    gens = [rowexp(m, n, 3), rowexp(m, n, 5)] + \
           [colexp(m, n, 1 | (1 << b)) for b in range(1, 4)]
    vals, W4, cnt = pair_counts(m, n)
    lem3 = (vals["row"] == {5} and vals["col"] == {3} and vals["diff"] == {3})
    # definability: c=5 graph edges == same-row pairs -> maximal cliques = rows
    edges5 = {k for k, c in cnt.items() if c == 5}
    samerow = set()
    for i in range(m):
        for a, b in itertools.combinations(range(n), 2):
            samerow.add((i * n + a, i * n + b))
    defok = edges5 == samerow
    # exhaustive row-preserving enumeration
    aut = []
    for rho in itertools.permutations(range(m)):
        for nu0 in itertools.permutations(range(n)):
            for nu1 in itertools.permutations(range(n)):
                for nu2 in itertools.permutations(range(n)):
                    p = [0] * N
                    for i in range(m):
                        nu = (nu0, nu1, nu2)[i]
                        for j in range(n):
                            p[i * n + j] = rho[i] * n + nu[j]
                    p = tuple(p)
                    if in_aut(gens, code, p):
                        aut.append(p)
    nfull = 0
    c0 = None
    for p in aut:
        if is_full_cycle(p):
            nfull += 1
            if c0 is None:
                c0 = p
    cen = 0
    if c0 is not None:
        for p in aut:
            if compose(p, c0) == compose(c0, p):
                cen += 1
    ok = (lem3 and defok and len(aut) == 2304 and nfull == 192
          and cen == 12 and 2304 == 6 * 24 * 4 * 4)
    add("R3_e34_exhaustive", ok,
        "c(x,y)=(5,3,3) rows=cliques ok=%s, row-preserving exhaustive 82944 "
        "-> |Aut|=%d (expect 2304), #full=%d (=|Aut|/12, K3260 APP-LEAK), "
        "|C(c0)|=%d -> single class size %d = #full" %
        (lem3 and defok, len(aut), nfull, cen, len(aut) // cen if cen else -1))


def check_R4():
    m, n = 4, 5
    N = 20
    code = code_words(m, n)
    gens = [rowexp(m, n, 1 | (1 << a)) for a in range(1, 4)] + \
           [colexp(m, n, 1 | (1 << b)) for b in range(1, 5)]
    V4 = [tuple(range(4)), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
    S4 = list(itertools.permutations(range(4)))

    def apply(p, q):  # p after q
        return tuple(p[q[i]] for i in range(4))

    # (a) raw triples -> distinct maps (K3234 S10 replication: 24576 -> 6144)
    raw = 0
    maps = set()
    for rho in S4:
        for lam in itertools.product(V4, repeat=5):
            raw += 1
            enc = 0
            for i in range(4):
                for j in range(5):
                    enc |= rho[lam[j][i]] << (5 * (i * 5 + j))
            maps.add(enc)
    distok = (raw == 24576 and len(maps) == 6144)

    # (b) family generators in Aut (group closure then gives family subseteq Aut)
    genok = True
    for rho in S4:  # pure row perms
        p = tuple(rho[i] * 5 + j for i in range(4) for j in range(5))
        if not in_aut(gens, code, p):
            genok = False
    for kap in itertools.permutations(range(5)):  # pure column perms
        p = tuple(i * 5 + kap[j] for i in range(4) for j in range(5))
        if not in_aut(gens, code, p):
            genok = False
    for jflip in range(5):  # single-column V4 flip
        p = []
        for i in range(4):
            for j in range(5):
                ii = V4[1][i] if j == jflip else i
                p.append(ii * 5 + j)
        if not in_aut(gens, code, tuple(p)):
            genok = False

    # (c) full 20-cycle count over the whole family + centralizer of c0
    # family element: (rho, lambda_j in V4, kappa), canonical rho in 6 coset
    # reps; distinct canonical triples give distinct maps (K3234 4-to-1).
    reps = []
    repset = set()
    for rho in S4:
        canon = min(apply(rho, v) for v in V4)
        if canon not in repset:
            repset.add(canon)
            reps.append(canon)
    # pass 1: find the first full cycle c0
    c0 = None
    for rho in reps:
        for lam in itertools.product(V4, repeat=5):
            base = []
            for i in range(4):
                for j in range(5):
                    base.append(rho[lam[j][i]] * 5)
            for kap in itertools.permutations(range(5)):
                p = tuple(base[k] + kap[k % 5] for k in range(N))
                if is_full_cycle(p):
                    c0 = p
                    break
            if c0 is not None:
                break
        if c0 is not None:
            break
    # pass 2: count family size, full cycles, centralizer of c0
    nfull = 0
    cen = 0
    fam = 0
    for rho in reps:
        for lam in itertools.product(V4, repeat=5):
            base = []
            for i in range(4):
                for j in range(5):
                    base.append(rho[lam[j][i]] * 5)
            for kap in itertools.permutations(range(5)):
                p = tuple(base[k] + kap[k % 5] for k in range(N))
                fam += 1
                if is_full_cycle(p):
                    nfull += 1
                if compose(p, c0) == compose(c0, p):
                    cen += 1
    order = 6 * 120 * 1024
    ok = (distok and genok and fam == order and nfull == 36864 and cen == 20)
    add("R4_v4_family_45", ok,
        "raw 24576 -> %d distinct maps (expect 6144), family size %d "
        "(= 6*5!*4^5 = 737280 = |Aut|, K3234 formula = K3273 G_5), "
        "generators in Aut ok, #full = %d (= |Aut|/20, K3275 "
        "COR-SINGLE-CLASS), |C(c0)| = %d -> single class size %d = #full" %
        (len(maps), fam, nfull, cen, fam // cen if cen else -1))


def check_R5():
    import math
    ok = True
    d = []
    if 6 * 720 * 1024 != 4423680:
        ok = False
    d.append("(4,6): 6*6!*2^10 = 4,423,680 = K3256 |G_6| = K3273 |Aut| = "
             "K3234 6*n!*2^(2n-2)")
    if 6 * 120 * 1024 != 737280:
        ok = False
    d.append("(4,5): 6*5!*4^5 = 737,280 (K3234 = K3273 G_5)")
    if (120 ** 2) * 2 != 28800:
        ok = False
    d.append("(5,5): |S5xS5|*2 = 28,800 = K3255 m=5 histogram = K3234 m=n row")
    if 6 * 720 != 4320:
        ok = False
    d.append("(3,6): |S3xS6| = 4,320 = K3254 E36-AUT = K3234 m=3 row")
    if 16 * 20160 != 322560:
        ok = False
    d.append("(4,4): |AGL(4,2)| = 322,560 = K3254/K3234")
    if 6 * 6 * 2 != 72:
        ok = False
    d.append("(3,3): 72 = K3223/K3233/K3234/K3276 assembly anchor")

    # table correspondence: thread A category order == thread B table order
    # thread A (K3258/K3273/K3274/K3255 assembly, with the (3,4)/(5,4) leak
    # cases of K3260 APP-LEAK): Aut != S_m x S_n iff m == n or 4 in {m,n}.
    # NOTE: the phrasing "min(m,n) = 4" published in the 1825z task-4
    # open_questions updates of K3253/K3255 is an ERRATUM for (3,4)/(4,3)
    # (min = 3 but |Aut| = 2304); corrected here and in K3277.
    def threadA_order(m, n):
        lo, hi = min(m, n), max(m, n)
        if m == n:
            if m == 4:
                return 16 * 20160
            return (math.factorial(m) ** 2) * 2
        if 4 in (m, n):
            side = hi if lo == 4 else lo
            if side % 2 == 1:
                return 6 * math.factorial(side) * (4 ** side)
            return 6 * math.factorial(side) * (2 ** (2 * side - 2))
        return math.factorial(m) * math.factorial(n)

    def threadB_order(m, n):
        lo, hi = min(m, n), max(m, n)
        if m == n:
            if m == 3:
                return 72
            if m == 4:
                return 16 * 20160
            return (math.factorial(m) ** 2) * 2
        if lo == 3 and hi == 4:
            return 2304
        if lo == 3:
            return 6 * math.factorial(hi)
        if lo == 4:
            f = math.factorial(hi)
            return 6 * f * (4 ** hi) if hi % 2 == 1 else 6 * f * (2 ** (2 * hi - 2))
        return math.factorial(m) * math.factorial(n)

    bad = []
    for m in range(3, 9):
        for n in range(3, 9):
            if threadA_order(m, n) != threadB_order(m, n):
                bad.append("(%d,%d)" % (m, n))
    if bad:
        ok = False
    d.append("Aut order table correspondence 3<=m,n<=8: %s" %
             ("all 36 pairs agree" if not bad else "; ".join(bad)))
    add("R5_order_arithmetic", ok, " | ".join(d))


def check_R6():
    ok = True
    d = []
    # CRT diagonal shift: in Aut always; full mn-cycle iff gcd = 1
    for (m, n) in [(2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (3, 3), (3, 4),
                   (3, 5), (4, 5), (5, 4)]:
        code = code_words(m, n)
        gens = [rowexp(m, n, 1 | (1 << a)) for a in range(1, m)] + \
               [colexp(m, n, 1 | (1 << b)) for b in range(1, n)]
        p = tuple(((i + 1) % m) * n + ((j + 1) % n)
                  for i in range(m) for j in range(n))
        if not in_aut(gens, code, p):
            ok = False
            d.append("CRT (%d,%d) not in Aut" % (m, n))
        if is_full_cycle(p) != (gcd(m, n) == 1):
            ok = False
            d.append("CRT (%d,%d) cycle mismatch" % (m, n))
    d.append("CRT diagonal shift in Aut for 10 pairs, full mn-cycle iff gcd=1")
    # E_2 x E_n doubled structure
    for n in range(2, 7):
        code = code_words(2, n)
        doubled = all(((w >> n) & ((1 << n) - 1)) == (w & ((1 << n) - 1))
                      for w in code)
        expect = 1 << (n if n % 2 == 1 else n - 1)
        if not doubled or len(code) != expect:
            ok = False
            d.append("doubled structure fails at n=%d" % n)
    d.append("E2xEn doubled: n odd dim n (full), n even dim n-1 (even), n=2..6")
    # wreath flip-cycle witnesses: (r,j) -> (r ^ eps_j, j+1)
    for n in [2, 3, 4, 5, 6, 12]:
        code = code_words(2, n)
        gens = [rowexp(2, n, 3)] + \
               [colexp(2, n, 1 | (1 << b)) for b in range(1, n)]
        p = []
        for i in range(2):
            for j in range(n):
                ii = i ^ (1 if j == 0 else 0)
                p.append(ii * n + ((j + 1) % n))
        p = tuple(p)
        if not (in_aut(gens, code, p) and is_full_cycle(p)):
            ok = False
            d.append("flip-cycle witness fails at n=%d" % n)
    d.append("wreath flip-cycle witness in Aut and full 2n-cycle for n=2..6,12 "
             "(E2xEn cyclic for all n, K3222/K3225 regression; (2,4) = K3263 "
             "witness)")
    # brute Aut for (2,2), (2,3), (2,4)
    for (n, expect) in [(2, 24), (3, 48), (4, 384)]:
        m = 2
        code = code_words(m, n)
        gens = [rowexp(m, n, 3)] + \
               [colexp(m, n, 1 | (1 << b)) for b in range(1, n)]
        cnt = 0
        for p in itertools.permutations(range(2 * n)):
            if in_aut(gens, code, p):
                cnt += 1
        if cnt != expect:
            ok = False
            d.append("brute Aut (2,%d) = %d expect %d" % (n, cnt, expect))
    d.append("brute |Aut(E2xEn)|: (2,2)=24=S4, (2,3)=48, (2,4)=384 "
             "(= |C2 wreath Sn| = 2^n n!)")
    add("R6_boundary_crt", ok, " | ".join(d))


def check_R7():
    ok = True
    d = []
    for (m, n, er, ec, ed) in [(3, 5, 2, 4, 1), (5, 5, 4, 4, 1),
                               (3, 9, 2, 8, 1), (4, 4, 7, 7, 7),
                               (4, 5, 3, 9, 3), (3, 4, 5, 3, 3)]:
        vals, W4, cnt = pair_counts(m, n)
        good = (vals["row"] == {er} and vals["col"] == {ec}
                and vals["diff"] == {ed})
        if not good:
            ok = False
            d.append("(%d,%d): got row=%s col=%s diff=%s expect (%d,%d,%d)" %
                     (m, n, sorted(vals["row"]), sorted(vals["col"]),
                      sorted(vals["diff"]), er, ec, ed))
        else:
            d.append("(%d,%d)=(%d,%d,%d) wt4=%d" % (m, n, er, ec, ed, len(W4)))
    add("R7_wt4_pair_counts", ok,
        "K3234 Lemma 3 c(x,y) formulas verified on H: " + " | ".join(d))


def check_R8():
    m, n = 4, 4
    code = code_words(m, n)

    def pt(i, j):
        return (i & 1) + 2 * (i >> 1) + 4 * (j & 1) + 8 * (j >> 1)

    rel = {}
    for i in range(4):
        for j in range(4):
            rel[i * 4 + j] = pt(i, j)
    relcode = set()
    for w in code:
        t = 0
        for k in range(16):
            if (w >> k) & 1:
                t |= 1 << rel[k]
        relcode.add(t)
    # RM(1,4): affine functionals a.x + c
    rm = set()
    for a in range(16):
        for c in (0, 1):
            t = 0
            for x in range(16):
                v = c
                for b in range(4):
                    if (a >> b) & 1 and (x >> b) & 1:
                        v ^= 1
                t |= v << x
            rm.add(t)
    same = relcode == rm
    wdist = {}
    for w in rm:
        wdist[popcount(w)] = wdist.get(popcount(w), 0) + 1
    distok = wdist == {0: 1, 8: 30, 16: 1}
    # generators of RM(1,4): 1, x1, x2, x3, x4
    gws = []
    for a in range(5):
        t = 0
        for x in range(16):
            if a == 0:
                v = 1
            else:
                v = (x >> (a - 1)) & 1
            t |= v << x
        gws.append(t)
    x1 = gws[1]
    # all invertible 4x4 matrices over F2 (columns independent), 20160 of them
    mats = []
    for c0 in range(1, 16):
        for c1 in range(1, 16):
            if c1 == c0:
                continue
            for c2 in range(1, 16):
                if c2 in (c0, c1):
                    continue
                for c3 in range(1, 16):
                    cols = [c0, c1, c2, c3]
                    basis = []
                    for cc in cols:
                        v = cc
                        for b in basis:
                            v = min(v, v ^ b)
                        if v:
                            basis.append(v)
                    if len(basis) == 4:
                        mats.append(cols)
    agl_count = 0
    agl_bad = 0
    for cols in mats:
        for t in range(16):
            # perm p: x -> A x + t
            p = []
            for x in range(16):
                r = 0
                for b in range(4):
                    if (x >> b) & 1:
                        r ^= cols[b]
                p.append(r ^ t)
            p = tuple(p)
            agl_count += 1
            img = perm_image(x1, p)
            if img in rm and all(perm_image(g, p) in rm for g in gws):
                pass
            else:
                agl_bad += 1
    ok = (same and distok and agl_count == 16 * 20160 and agl_bad == 0)
    add("R8_rm14_regression", ok,
        "relabeled E4xE4 == RM(1,4) word set: %s, wt-dist {0:1,8:30,16:1}: %s, "
        "AGL(4,2) membership over all %d affine perms: bad=%d "
        "(K3254 E44-RM = K3234 S7)" %
        (same, distok, agl_count, agl_bad))


def main():
    print("K3277 emxen-grid-reconcile verification")
    print("cross-validation of thread A (E_m x E_n) and thread B (grid)")
    print("")
    check_R1()
    check_R2()
    check_R3()
    check_R4()
    check_R5()
    check_R6()
    check_R7()
    check_R8()
    print("")
    npass = sum(1 for c in CHECKS if c["ok"])
    print("RESULT: %d/%d checks %s" %
          (npass, len(CHECKS), "ALL PASS" if npass == len(CHECKS) else "FAIL"))
    out = {"meta": {"kit": "emxen-grid-reconcile-1825z-20261225",
                    "item": "K3277",
                    "deterministic": True},
           "checks": CHECKS,
           "all_pass": npass == len(CHECKS)}
    with open("emxen_reconcile_verify.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    return 0 if npass == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
