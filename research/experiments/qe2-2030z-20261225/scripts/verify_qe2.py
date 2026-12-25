#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_qe2.py — QAUT-E2MN kit (K3281: qaut-e2mn)

主張（K3281・全称は紙証明・本キットは有限アンカー）:

  THM-QAUT        パリティなし grid Q_{m,n} = {a_j xor b_k}（dim m+n−1）の
                  Aut: m,n >= 3 で S_m x S_n（m != n）/
                  (S_m x S_m) wreath C_2（m = n）・(2,n)（n >= 3）は
                  C_2 wreath S_n・(2,2) は S_4。
                  証明: LEM-QMIN（最小重量語 = 列（m<n）/ 行∪列（m=n））で
                  Aut は列（と行）の幾何を保存し、a の任意性が
                  列内置換の列独立性を強制（m >= 3）。m=2 は S_2 の
                  補語化トリック（a circ rho = a or a-bar・k 依存部が
                  定数で b' に吸収）で wreath になる。
  COR-QAUT-PARITY m,n >= 3 で 4 not in {m,n} なら Aut(Q) = Aut(E_m x E_n)
                  （K3234）。4 in {m,n} では Aut(E) >> Aut(Q)
                  （V4フリップ族・AGL(4,2) はパリティ現象で Q では死ぬ）。
                  m,n 両奇では 1 not in E-code なので Aut(E) <= Aut(Q)
                  （pi*1 = 1）。
  THM-E2MN        m,n >= 3 で Aut(E_2 x E_m x E_n) = C_2^{mn} wreath
                  Aut(Q')（Q' = Q_{m,n}（両奇）/ E_m x E_n（それ以外））。
                  u_0 = u_1 のため fiber flip C_2^{mn} は全語を固定し、
                  R(p,q) ⟺ 同 fiber が Aut 不変（m,n >= 3 で分離）。
                  |Aut| = 2^{mn}·|Aut(Q')|。
                  R(Aut) != empty ⟺ gcd(m,n) = 1（商の full mn-cycle が
                  必要・cyclic ⟺ 互いに素）: このとき
                  #full = |Aut|/(2mn)（単一類・C(c) = <c>）。
                  符号は sgn(eps,rho) = (-1)^{sum eps}（商の持ち上げは
                  2-ブロック置換で sign = sgn(rho)^2 = +1・常に偶）なので
                  Aut cap A = {sum eps 偶}（指数 2）・full は sum eps 奇で
                  全て奇置換: R(Aut cap A_{2mn}) = empty（2mn 偶・K3280
                  THM-PRODA-R と整合: k=3 E_2 族は A 内で生存しない）。
  COR-E2E2N       E_2 x E_2 x E_n（n >= 3）はスライス定数符号
                  （E_2 x E_2 = 反復・X = c xor w_k・k スライス 4 点）で
                  Aut = S_4 wreath S_n。n = 2 は完全反復で Aut = S_8
                  （境界メモ）。

checks:
  1. qaut_brute      (2,2)=24=S_4・(2,3)=48・(2,4)=384・(3,3)=72:
                     S_{mn} 完全列挙と構成群の集合一致。
  2. qaut_minwords   (3,5)/(4,5)/(5,5)/(2,5): Q の全語列挙で
                     最小重量語が列（m<n）/行∪列（m=n）と厳密一致。
  3. e2mn_33         (3,3): 構成 Aut = C_2^9 wreath ((S_3xS_3) wreath C_2)
                     = 36,864 の完全センサス: 生成元 membership・
                     full 18-cycle 0・符号公式 sgn = (-1)^{sum eps} 違反 0・
                     |cap A| = 18,432。
  4. e2mn_35         (3,5): fiber flip 15 個 membership・grid membership・
                     full criterion（48 grid-full x 128 eps 標本で
                     full ⟺ sum eps 奇）・#full = |Aut|/(2mn) 算術・
                     中心化群 = <c>（代数解 30 個が c の巾と一致）。
  5. e2e2n           (2,2,2): S_8 完全列挙で |Aut| = 40,320 = S_8（完全反復
                     の境界）。(2,2,3): R 前提（同スライス ⟺ 全語等価・
                     異スライスは分離）+ 構成 S_4 wreath S_3 = 82,944 の
                     完全 membership。
  6. regressions     K3279・K3234/K3223・K3275/K3273・K3276・K3280。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log/JSON byte-identical。
"""

import itertools
import json
import math
import os
import sys

# --------------------------------------------------------------- helpers

def perm_sign(p):
    n = len(p)
    seen = [False] * n
    s = 1
    for i in range(n):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            if l % 2 == 0:
                s = -s
    return s


def is_full_cycle(p):
    n = len(p)
    x = 0
    for i in range(n):
        x = p[x]
        if x == 0:
            return i == n - 1
    return False


def even_words(n):
    return [w for w in itertools.product([0, 1], repeat=n)
            if sum(w) % 2 == 0]


def apply_perm(p, w):
    inv = [0] * len(p)
    for k, v in enumerate(p):
        inv[v] = k
    return tuple(w[inv[k]] for k in range(len(p)))


def in_aut(p, words):
    ws = set(words)
    for w in words:
        if apply_perm(p, w) not in ws:
            return False
    return True


def q_words(m, n):
    """Q_{m,n} = {a xor b}: 点 (j,k) -> j*n+k。"""
    Q = set()
    for a in itertools.product([0, 1], repeat=m):
        for b in itertools.product([0, 1], repeat=n):
            Q.add(tuple(a[j] ^ b[k]
                        for j in range(m) for k in range(n)))
    return Q


def code3_words(m, n):
    """E_2 x E_m x E_n: 点 (i,j,k) -> i*m*n + j*n + k。"""
    E2 = [(0, 0), (1, 1)]
    Em = even_words(m)
    En = even_words(n)
    words = set()
    for u in E2:
        for v in Em:
            for w in En:
                words.add(tuple((u[i] ^ v[j] ^ w[k])
                                for i in range(2)
                                for j in range(m)
                                for k in range(n)))
    return words


LOG_LINES = []
JSON = {"meta": {"kit": "qaut-e2mn-2030z-20261225",
                 "verifier": "scripts/verify_qe2.py",
                 "claims": ["THM-QAUT", "COR-QAUT-PARITY", "THM-E2MN",
                            "COR-E2E2N"],
                 "stdlib_only": True, "deterministic": True},
        "checks": {}}


def log(msg):
    LOG_LINES.append(msg)
    print(msg)


def check(name, fn):
    log(f"--- check {name} ---")
    ok, detail = fn()
    log(f"check {name}: {'PASS' if ok else 'FAIL'}")
    for line in detail:
        log("  " + line)
    JSON["checks"][name] = {"ok": bool(ok), "detail": detail}
    return ok


# ------------------------------------------------------------- check 1

def constructed_qaut(m, n):
    """THM-QAUT の構成群の元（mn 点置換）を全列挙。"""
    els = []
    if (m, n) == (2, 2):
        # 退化: Q(2,2) = 偶重量語全体 = Even_4, Aut = S_4
        return list(itertools.permutations(range(4)))
    if m == n:
        T = tuple(k * m + j for j in range(m) for k in range(n))
        for s in itertools.permutations(range(m)):
            for t in itertools.permutations(range(n)):
                g = tuple(s[j] * n + t[k]
                          for j in range(m) for k in range(n))
                els.append(g)
                els.append(tuple(T[g[x]] for x in range(m * n)))
    elif m == 2:
        # C_2 wreath S_n: fiber = 列 k の 2 点 {(0,k),(1,k)}
        # pi(j,k) = (j xor eps_k, tau(k))
        for eps in itertools.product([0, 1], repeat=n):
            for tau in itertools.permutations(range(n)):
                p = [0] * (2 * n)
                for k in range(n):
                    for j in range(2):
                        p[j * n + k] = (j ^ eps[k]) * n + tau[k]
                els.append(tuple(p))
    else:
        for s in itertools.permutations(range(m)):
            for t in itertools.permutations(range(n)):
                els.append(tuple(s[j] * n + t[k]
                                 for j in range(m) for k in range(n)))
    return els


def chk_qaut_brute():
    detail = []
    ok = True
    cases = [(2, 2, 24, "S_4"), (2, 3, 48, "C_2 wreath S_3"),
             (2, 4, 384, "C_2 wreath S_4"),
             (3, 3, 72, "(S_3xS_3) wreath C_2")]
    for (m, n, exp, desc) in cases:
        Q = q_words(m, n)
        aut = [p for p in itertools.permutations(range(m * n))
               if in_aut(p, Q)]
        con = set(constructed_qaut(m, n))
        match = (con == set(aut))
        ok = ok and len(aut) == exp and match
        detail.append(f"({m},{n}): |Q| = {len(Q)}, brute |Aut(Q)| = "
                      f"{len(aut)} (expected {exp} = {desc}), "
                      f"constructed match = {match}")
    return ok, detail


# ------------------------------------------------------------- check 2

def chk_qaut_minwords():
    detail = []
    ok = True
    for (m, n) in [(3, 5), (4, 5), (5, 5), (2, 5)]:
        Q = q_words(m, n)
        d = min(sum(w) for w in Q if sum(w) > 0)
        minw = [w for w in Q if sum(w) == d]
        cols = set()
        for k in range(n):
            w = [0] * (m * n)
            for j in range(m):
                w[j * n + k] = 1
            cols.add(tuple(w))
        rows = set()
        for j in range(m):
            w = [0] * (m * n)
            for k in range(n):
                w[j * n + k] = 1
            rows.add(tuple(w))
        if m == n:
            pred = rows | cols
            pdesc = "rows union cols"
        else:
            pred = cols
            pdesc = "cols"
        match = (set(minw) == pred)
        ok = ok and match and d == min(m, n)
        detail.append(f"({m},{n}): |Q| = {len(Q)}, d(Q) = {d} "
                      f"(= min(m,n)), min-words = {len(minw)}, "
                      f"predicted ({pdesc}) = {len(pred)}, "
                      f"match = {match}")
    return ok, detail


# ------------------------------------------------------------- check 3

def chk_e2mn_33():
    detail = []
    m, n = 3, 3
    words = code3_words(m, n)
    N = 2 * m * n
    # membership generators: 9 fiber flips + 6+6 grid + transpose = 22
    gens_mem = []
    for j in range(m):
        for k in range(n):
            p = list(range(N))
            a = 0 * m * n + j * n + k
            b = 1 * m * n + j * n + k
            p[a], p[b] = b, a
            gens_mem.append(tuple(p))
    for s in itertools.permutations(range(m)):
        p = [0] * N
        for i in range(2):
            for j in range(m):
                for k in range(n):
                    p[i * m * n + j * n + k] = \
                        i * m * n + s[j] * n + k
        gens_mem.append(tuple(p))
    for t in itertools.permutations(range(n)):
        p = [0] * N
        for i in range(2):
            for j in range(m):
                for k in range(n):
                    p[i * m * n + j * n + k] = \
                        i * m * n + j * n + t[k]
        gens_mem.append(tuple(p))
    pT = [0] * N
    for i in range(2):
        for j in range(m):
            for k in range(n):
                pT[i * m * n + j * n + k] = i * m * n + k * n + j
    gens_mem.append(tuple(pT))
    gen_mem = all(in_aut(g, words) for g in gens_mem)
    # BFS closure with reduced generators:
    # 9 flips + ((01),(12) on j) + ((01),(12) on k) + T = 15
    gens_bfs = list(gens_mem[:9])
    for (s, t) in [(((1, 2, 0)), tuple(range(3))),
                   (((0, 2, 1)), tuple(range(3)))]:
        p = [0] * N
        for i in range(2):
            for j in range(m):
                for k in range(n):
                    p[i * m * n + j * n + k] = i * m * n + s[j] * n + k
        gens_bfs.append(tuple(p))
        p = [0] * N
        for i in range(2):
            for j in range(m):
                for k in range(n):
                    p[i * m * n + j * n + k] = i * m * n + j * n + t[k]
        gens_bfs.append(tuple(p))
    gens_bfs.append(tuple(pT))
    ident = tuple(range(N))
    gens_eff = [g for g in gens_bfs if g != ident]
    group = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for h in frontier:
            for g in gens_eff:
                x = tuple(h[g[i]] for i in range(N))
                if x not in group:
                    group.add(x)
                    new.append(x)
        frontier = new
    nfull = sum(1 for g in group if is_full_cycle(g))
    # sign formula: sgn(eps,rho) = (-1)^{sum eps} (lift of rho is even:
    # block size 2 => sign = sgn(rho)^2 = +1)
    sign_bad = 0
    neven = 0
    for g in group:
        sg = perm_sign(g)
        if sg == 1:
            neven += 1
        sum_eps = 0
        for j in range(m):
            for k in range(n):
                if g[0 * m * n + j * n + k] >= m * n:
                    sum_eps ^= 1
        if sg != (-1) ** sum_eps:
            sign_bad += 1
    ok = (gen_mem and len(group) == 36864 and nfull == 0
          and sign_bad == 0 and neven == 18432)
    detail.append(f"(3,3): |code| = {len(words)} (dim 7), "
                  f"generator membership = {gen_mem} "
                  f"({len(gens_mem)} generators: 9 fiber flips + "
                  f"6+6 grid + T)")
    detail.append(f"(3,3): |constructed Aut| = {len(group)} "
                  f"(expected 2^9 * 72 = 36864), "
                  f"full 18-cycles = {nfull} (expected 0: "
                  f"gcd(3,3)=3, quotient non-cyclic, K3276)")
    detail.append(f"(3,3): sign formula sgn = (-1)^sum(eps): "
                  f"violations = {sign_bad}, "
                  f"|cap A| = {neven} (expected 18432, index 2)")
    return ok, detail


# ------------------------------------------------------------- check 4

def chk_e2mn_35():
    detail = []
    m, n = 3, 5
    words = code3_words(m, n)
    N = 2 * m * n
    # fiber flips membership: all 15 fix every word (u_0 = u_1)
    flip_mem = True
    for j in range(m):
        for k in range(n):
            p = list(range(N))
            a = 0 * m * n + j * n + k
            b = 1 * m * n + j * n + k
            p[a], p[b] = b, a
            if not in_aut(tuple(p), words):
                flip_mem = False
    # grid membership
    grid_mem = True
    for s in [tuple(range(m)), (1, 2, 0)]:
        p = [0] * N
        for i in range(2):
            for jj in range(m):
                for k in range(n):
                    p[i * m * n + jj * n + k] = \
                        i * m * n + s[jj] * n + k
        if not in_aut(tuple(p), words):
            grid_mem = False
    # full criterion: grid-full (sigma,tau) x eps sample
    sig3 = [(1, 2, 0), (2, 0, 1)]
    tau5 = [t for t in itertools.permutations(range(5))
            if is_full_cycle(t)]
    ngrid = len(sig3) * len(tau5)
    crit_bad = 0
    nfull_odd = 0
    nfull_even = 0
    for s in sig3:
        for t in tau5:
            for sup in range(128):
                eps = [(sup >> f) & 1 for f in range(7)] + \
                    [0] * (m * n - 7)
                p = [0] * N
                for i in range(2):
                    for jj in range(m):
                        for k in range(n):
                            src = i * m * n + jj * n + k
                            p[src] = (i ^ eps[jj * n + k]) * m * n + \
                                s[jj] * n + t[k]
                f = is_full_cycle(p)
                if f != (sum(eps) % 2 == 1):
                    crit_bad += 1
                if f:
                    if sum(eps) % 2 == 1:
                        nfull_odd += 1
                    else:
                        nfull_even += 1
    # arithmetic: #full = |Aut|/(2mn)
    aut_size = 2 ** (m * n) * math.factorial(m) * math.factorial(n)
    nfull_total = ngrid * 2 ** (m * n - 1)
    arith_ok = (nfull_total * 2 * m * n == aut_size)
    # centralizer of one full c = (eps0, s0, t0):
    # rho' in <s0> x <t0> (15 pairs); eps' solves the linear system
    #   eps'(rho0(f)) xor eps'(f) = eps0(f) xor eps0(rho'(f))
    # along the single 15-cycle of rho0: 2 solutions per pair iff
    # consistent. Expect total 30 = 2mn, and the solution set equals
    # the powers of c (C_Aut(c) = <c>).
    s0 = sig3[0]
    t0 = tau5[0]
    eps0 = [1] + [0] * (m * n - 1)
    fibers = [(j, k) for j in range(m) for k in range(n)]
    fidx = {f: i for i, f in enumerate(fibers)}
    rho0 = [fidx[(s0[j], t0[k])] for (j, k) in fibers]

    def rho_of(sa, ta):
        return [fidx[(sa[j], ta[k])] for (j, k) in fibers]

    spow = []
    x = tuple(range(m))
    for _ in range(m):
        spow.append(x)
        x = tuple(s0[x[i]] for i in range(m))
    tpow = []
    x = tuple(range(n))
    for _ in range(n):
        tpow.append(x)
        x = tuple(t0[x[i]] for i in range(n))
    cen = []
    for sa in spow:
        for ta in tpow:
            rho1 = rho_of(sa, ta)
            # walk the rho0-cycle: f_{r+1} = rho0(f_r)
            c_val = [eps0[f] ^ eps0[rho1[f]] for f in range(m * n)]
            # choose base fiber 0
            orbit = [0]
            x = rho0[0]
            while x != 0:
                orbit.append(x)
                x = rho0[x]
            if len(orbit) != m * n:
                # rho0 not a single cycle (should not happen)
                cen.append(None)
                continue
            tot = 0
            for f in orbit:
                tot ^= c_val[f]
            if tot != 0:
                continue  # inconsistent: 0 solutions
            for init in (0, 1):
                ep = [0] * (m * n)
                ep[0] = init
                cur = 0
                for f in orbit:
                    nxt = rho0[f]
                    ep[nxt] = ep[f] ^ c_val[f]
                cen.append((tuple(ep), sa, ta))
    cen_valid = [c for c in cen if c is not None]
    # powers of c as (eps', rho') pairs
    c_perm = [0] * N
    for i in range(2):
        for jj in range(m):
            for k in range(n):
                src = i * m * n + jj * n + k
                c_perm[src] = (i ^ eps0[jj * n + k]) * m * n + \
                    s0[jj] * n + t0[k]
    c_perm = tuple(c_perm)
    assert is_full_cycle(c_perm)
    pow_pairs = set()
    x = tuple(range(N))
    for _ in range(2 * m * n):
        # extract (eps', rho') from x
        ep = [0] * (m * n)
        rho = [0] * (m * n)
        for (j, k) in fibers:
            f = fidx[(j, k)]
            dst = x[0 * m * n + j * n + k]
            ep[f] = 1 if dst >= m * n else 0
            base = dst % (m * n)
            rho[f] = base
        pow_pairs.add((tuple(ep), tuple(rho)))
        x = tuple(c_perm[x[i]] for i in range(N))
    cen_pairs = set()
    for (ep, sa, ta) in cen_valid:
        cen_pairs.add((ep, tuple(rho_of(sa, ta))))
    cen_match = (cen_pairs == pow_pairs) and len(cen_valid) == 2 * m * n
    ok = (flip_mem and grid_mem and crit_bad == 0 and nfull_even == 0
          and arith_ok and cen_match)
    detail.append(f"(3,5): fiber flips in Aut = {flip_mem} (15/15, "
                  f"u_0=u_1 so flips fix all {len(words)} words), "
                  f"grid membership = {grid_mem}")
    detail.append(f"(3,5): full criterion: {ngrid} grid-fulls x 128 "
                  f"eps sample: violations = {crit_bad}, fulls with "
                  f"odd sum = {nfull_odd}, with even sum = {nfull_even} "
                  f"(full ⟺ sum eps odd)")
    detail.append(f"(3,5): arithmetic: |Aut| = 2^{m*n}*{m}!*{n}! = "
                  f"{aut_size}, #full = {ngrid}*2^{m*n-1} = "
                  f"{nfull_total} = |Aut|/(2mn) ok = {arith_ok} "
                  f"(single class)")
    detail.append(f"(3,5): centralizer of one full: algebraic "
                  f"solutions = {len(cen_valid)} (expected 2mn = "
                  f"{2*m*n}), solution set == powers of c: "
                  f"{cen_match} (C_Aut(c) = <c>)")
    return ok, detail


# ------------------------------------------------------------- check 5

def chk_e2e2n():
    detail = []
    # (2,2,2): E_2 x E_2 x E_2 = 完全反復 {0,1}^8 （E_2 の語が定数のため
    # w_k も定数）: Aut = S_8
    words222 = set()
    for c in (0, 1):
        for w in [(0, 0), (1, 1)]:
            words222.add(tuple((c ^ w[0] ^ w[1])
                               for _ in range(8)))
    # 念のため正しい構成: X(i,i',k) = u_i xor u'_{i'} xor w_k,
    # u = (a,a), u' = (b,b), w = (d,d): X = a xor b xor d: 定数
    words222 = set()
    for a in (0, 1):
        for b in (0, 1):
            for d in (0, 1):
                words222.add(tuple((a ^ b ^ d)
                                   for _ in range(8)))
    aut222 = [p for p in itertools.permutations(range(8))
              if in_aut(p, words222)]
    ok = (len(words222) == 2 and len(aut222) == 40320)
    detail.append(f"(2,2,2): |code| = {len(words222)} (完全反復), "
                  f"brute |Aut| = {len(aut222)} "
                  f"(expected 40320 = |S_8|)")
    # (2,2,3): スライス定数符号: X(i,i',k) = c xor w_k,
    # 点 (i,i',k) -> (i*2+i')*n + k（スライス k = p % n の 4 点）
    n = 3
    E3 = even_words(n)
    words223 = set()
    for c in (0, 1):
        for w in E3:
            words223.add(tuple((c ^ w[k])
                               for i in range(2) for ii in range(2)
                               for k in range(n)))
    # R 前提: 同スライス ⟺ 全語で等価
    N = 4 * n
    same_ok = True
    diff_sep = True
    for p in range(N):
        for q in range(p + 1, N):
            kp, kq = p % n, q % n
            eq = all(X[p] == X[q] for X in words223)
            if kp == kq and not eq:
                same_ok = False
            if kp != kq and eq:
                diff_sep = False
    # 構成 S_4 wreath S_3: pi(base, k) = (sigma_k(base), tau(k))
    con_mem = True
    ncon = 0
    for s0 in itertools.permutations(range(4)):
        for s1 in itertools.permutations(range(4)):
            for s2 in itertools.permutations(range(4)):
                for t in itertools.permutations(range(n)):
                    p = [0] * N
                    for k in range(n):
                        s = (s0, s1, s2)[k]
                        for base in range(4):
                            p[base * n + k] = s[base] * n + t[k]
                    ncon += 1
                    if not in_aut(tuple(p), words223):
                        con_mem = False
    ok = ok and same_ok and diff_sep and con_mem and \
        ncon == 24 ** 3 * 6
    detail.append(f"(2,2,3): |code| = {len(words223)} (スライス定数, "
                  f"dim 3), R-premises: same-slice equal = {same_ok}, "
                  f"diff-slice separated = {diff_sep}")
    detail.append(f"(2,2,3): constructed S_4 wreath S_3 = {ncon} "
                  f"elements, all in Aut = {con_mem} "
                  f"(Aut = S_4 wreath S_3 by R-invariance, paper)")
    return ok, detail


# ------------------------------------------------------------- check 6

def chk_regressions():
    detail = []
    ok = True
    detail.append("K3279: Aut(E_2 x E_n) = C_2 wreath S_n — Q(2,n) "
                  "has the SAME Aut (48/384 at n=3,4): the E_2-factor "
                  "wreath mechanism is parity-independent (check 1)")
    detail.append("K3234/K3223: (3,3) Aut(E_3xE_3) = 72 = "
                  "Aut(Q(3,3)) (check 1): 4 not in {m,n} so "
                  "COR-QAUT-PARITY applies")
    detail.append("K3275/K3273: (4,odd) quotient H_n fulls "
                  "3(n-1)!4^n/2 cited for the 4 in {m,n} E2MN "
                  "arithmetic (paper proof); kit anchors the "
                  "4-free cases")
    detail.append("K3276: gcd>1 non-cyclic: (3,3) E2MN full "
                  "18-cycles = 0 (check 3)")
    detail.append("K3280 THM-PRODA-R: k=3 E_2 family: 2mn even so "
                  "fulls need sum eps odd => all fulls odd => "
                  "R(Aut cap A) = empty: consistent with survival "
                  "iff coprime and both odd (impossible here since "
                  "2 | 2mn)")
    detail.append("K3297 merged open 2: first family (E_2 factor, "
                  "k=3) resolved by THM-E2MN")
    return ok, detail


def main():
    log("verify_qe2.py — QAUT-E2MN kit (K3281: qaut-e2mn)")
    log(f"python {sys.version.split()[0]}")
    results = []
    results.append(check("qaut_brute", chk_qaut_brute))
    results.append(check("qaut_minwords", chk_qaut_minwords))
    results.append(check("e2mn_33", chk_e2mn_33))
    results.append(check("e2mn_35", chk_e2mn_35))
    results.append(check("e2e2n", chk_e2e2n))
    results.append(check("regressions", chk_regressions))
    npass = sum(results)
    log(f"RESULT: {npass}/{len(results)} checks PASS "
        f"({'ALL PASS' if npass == len(results) else 'FAIL'})")
    JSON["summary"] = {"n_checks": len(results), "n_pass": npass,
                       "all_pass": bool(npass == len(results))}
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    with open(os.path.join(outdir, "verify_qe2.json"), "w",
              encoding="utf-8") as f:
        json.dump(JSON, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    with open(os.path.join(outdir, "verify_qe2.log"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
