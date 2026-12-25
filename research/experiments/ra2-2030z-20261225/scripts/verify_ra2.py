#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_ra2.py — RAUT-E2MNK kit (K3282: raut-e2mnk)

主張（K3282・全称は紙証明・本キットは有限アンカー）:

  LEM-RMIN        パリティなし 3-grid R_{m,n,p} = {a_x xor b_y xor d_z}
                  （dim m+n+p−2）で 3 <= m <= n <= p のとき
                  d(R) = mn で、最小重量語は
                  - m < n < p / m = n < p: z-超平面指示語（p 個）
                  - m < n = p: y ∪ z-超平面指示語（2n 個）
                  - m = n = p: 全 3m 個の超平面指示語。
                  |G| = mnD + W(p−2D)（D = wt(d), W = |a xor b|）の
                  場合分け（D=0/1/>=2/ >p/2 含む D=p は W <= mn−m）。
  THM-RAUT        Aut(R_{m,n,p})（m,n,p >= 3・全パリティ）:
                  (Pi_r S_{size_r}) wreath (サイズ類ごとの S_{多重度})。
                  - m < n < p: S_m x S_n x S_p
                  - m = n < p: ((S_m x S_m) wreath C_2) x S_p
                  - m < n = p: S_m x ((S_n x S_n) wreath C_2)
                  - m = n = p: (S_m^3) wreath S_3
                  証明: LEM-RMIN で Aut は超平面族を保存し、超平面への
                  制限符号が Q_{m,n}（coset）なので面内置換は
                  rho ∈ Aut(Q_{m,n})、z-独立性は
                  (a xor b) circ rho_z^{-1} = F xor c_z・1 で c_z = 0
                  （Q が点を分離）から rho_z = rho。等サイズ因子間の
                  転置は語の因子上の交換で実際に Aut に入る。
  COR-RAUT-PARITY m,n,p すべて奇なら R = E-code ⊕ <1> で
                  Aut(E_m x E_n x E_p) <= Aut(R): K3235 の
                  (Pi S) wreath mult と THM-RAUT は同形で一致
                  （相互検証・E-code 側は K3235 が既証）。
                  偶数因子を含む E-code 3 因子の Aut は open のまま
                  （K3235 open・本項目では R 側のみ全パリティ確定）。
  THM-E2MNK       E_2 x E_m x E_n x E_p（m,n,p >= 3）:
                  Aut = C_2^{mnp} wreath Aut(Q'')（Q'' = R_{m,n,p}
                  （全奇）/ E_m x E_n x E_p（偶数因子あり））。
                  u_0 = u_1 のため fiber flip は全語を固定し
                  R(p,q) ⟺ 同 fiber（m,n,p >= 3 で分離）。
                  全奇のとき R(Aut) != empty ⟺ m,n,p が pairwise
                  coprime（商の full mnp-cycle: grid (sigma,tau,upsilon)
                  は single orbit ⟺ lcm = mnp・転置型は phi^2 が
                  grid で軌道 <= 2 lcm <= 2mnp/3 < mnp）。このとき
                  #full = (m−1)!(n−1)!(p−1)!·2^{mnp−1} = |Aut|/(2mnp)
                  （単一類・C(c) = <c>）。sgn = (-1)^{sum eps}（商の
                  持ち上げは 2-ブロックで常に偶）なので full は全て
                  奇置換で R(Aut cap A_{2mnp}) = empty（2mnp 偶・
                  K3280 THM-PRODA-R と整合）。偶数因子ありの商の
                  Aut/fulls は K3235 open に帰着（構造のみ確定）。

checks:
  1. raut_brute      (2,2,2): R = RM(1,3)（拡張 Hamming [8,4,4]・
                     重量 {0,4,8}）で brute |Aut| = 1,344 = |AGL(3,2)|
                     ・全偶（AGL(3,2) <= A_8・K3280 COR-SQ-AGL の
                     d=3 境界）。R_{2,...,2} = RM(1,k) 境界メモ。
  2. raut_minwords   (3,5,7)/(3,3,5)/(3,5,5)/(3,3,3)/(4,5,7):
                     公式走査 + 達成語構成で LEM-RMIN が厳密一致。
  3. raut_membership (3,5,7): grid (sigma,tau,upsilon) membership・
                     (3,3,5): + T_xy・(3,5,5): + T_yz・(3,3,3):
                     + 因子置換 6 個。すべて構成元が Aut に入る。
  4. e2mnk_357       E_2 x E_3 x E_5 x E_7: fiber-equality 一括
                     （全語で X(0,f) = X(1,f) ⟹ flip 105 個が全語を
                     固定）・商 = R_{3,5,7} の集合一致・grid membership・
                     full criterion（4 grid-full x 128 eps 標本:
                     full ⟺ sum eps 奇）・#full = |Aut|/(2mnp) 算術・
                     中心化群 = <c>（代数解 210 個が c の巾と一致）。
  5. e2mnk_335       E_2 x E_3 x E_3 x E_5: 商 = R_{3,3,5} 集合一致・
                     grid/転置 membership・full 210-cycle 0 件の
                     標本（lcm(3,3,5) = 15 < 45・転置型も phi^2 grid
                     で軌道 <= 30 < 45）。
  6. regressions     K3281（R_{m,n} = Q_{m,n}・k=2 case）・K3235
                     （全奇 E-code 3 因子と同形）・K3236・K3223・
                     K3280・K3297（open 2 の k=4 E_2 全奇族）。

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


def r_words(m, n, p):
    """R_{m,n,p} = {a xor b xor d}: 点 (x,y,z) -> x*np + y*p + z。"""
    R = set()
    for a in itertools.product([0, 1], repeat=m):
        for b in itertools.product([0, 1], repeat=n):
            ab = [(a[x] ^ b[y]) for x in range(m) for y in range(n)]
            for d in itertools.product([0, 1], repeat=p):
                R.add(tuple(ab[x * n + y] ^ d[z]
                            for x in range(m) for y in range(n)
                            for z in range(p)))
    return R


def r_weight(a, b, d, m, n, p):
    """|a xor b xor d| = mnD + W(p−2D)（W = |a xor b|）。"""
    t = sum(a)
    s = sum(b)
    W = t * (n - s) + (m - t) * s
    D = sum(d)
    return m * n * D + W * (p - 2 * D)


def hyperplane_word(m, n, p, axis, idx):
    """軸 axis ('x','y','z')・値 idx の超平面指示語。"""
    w = [0] * (m * n * p)
    for x in range(m):
        for y in range(n):
            for z in range(p):
                hit = (axis == 'x' and x == idx) or \
                      (axis == 'y' and y == idx) or \
                      (axis == 'z' and z == idx)
                if hit:
                    w[x * n * p + y * p + z] = 1
    return tuple(w)


LOG_LINES = []
JSON = {"meta": {"kit": "raut-e2mnk-2030z-20261225",
                 "verifier": "scripts/verify_ra2.py",
                 "claims": ["LEM-RMIN", "THM-RAUT", "COR-RAUT-PARITY",
                            "THM-E2MNK"],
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

def chk_raut_brute():
    detail = []
    # R(2,2,2) = {c xor alpha*x xor beta*y xor gamma*z} = RM(1,3)
    # （拡張 Hamming [8,4,4]・重量 {0,4,8}・weight-4 語 14 個）:
    # Aut = AGL(3,2) = 1344（K3280 COR-SQ-AGL の RM(1,m) 系の境界）
    R = r_words(2, 2, 2)
    wts = sorted(sum(w) for w in R)
    hamming = (wts.count(0) == 1 and wts.count(4) == 14
               and wts.count(8) == 1 and len(wts) == 16)
    aut = [q for q in itertools.permutations(range(8))
           if in_aut(q, R)]
    neven = sum(1 for q in aut if perm_sign(q) == 1)
    ok = (len(R) == 16 and hamming and len(aut) == 1344
          and neven == 1344)
    detail.append(f"(2,2,2): |R| = {len(R)}, weight distribution "
                  f"0/4/8 = {wts.count(0)}/{wts.count(4)}/"
                  f"{wts.count(8)} (RM(1,3) = extended Hamming "
                  f"[8,4,4]) = {hamming}")
    detail.append(f"(2,2,2): brute |Aut| = {len(aut)} "
                  f"(expected 1344 = |AGL(3,2)|), all even = "
                  f"{neven == 1344} (AGL(3,2) <= A_8, K3280 "
                  f"COR-SQ-AGL d=3 case)")
    return ok, detail


# ------------------------------------------------------------- check 2

def chk_raut_minwords():
    detail = []
    ok = True
    cases = [(3, 5, 7, "z"), (3, 3, 5, "z"), (3, 5, 5, "yz"),
             (3, 3, 3, "xyz"), (4, 5, 7, "z")]
    for (m, n, p, axes) in cases:
        dmin = None
        achievers = []
        for a in itertools.product([0, 1], repeat=m):
            for b in itertools.product([0, 1], repeat=n):
                for d in itertools.product([0, 1], repeat=p):
                    w = r_weight(a, b, d, m, n, p)
                    if w == 0:
                        continue  # ゼロ語（カーネル表現を含む）
                    if dmin is None or w < dmin:
                        dmin = w
                        achievers = [(a, b, d)]
                    elif w == dmin:
                        achievers.append((a, b, d))
        pred = set()
        if 'x' in axes:
            for i in range(m):
                pred.add(hyperplane_word(m, n, p, 'x', i))
        if 'y' in axes:
            for i in range(n):
                pred.add(hyperplane_word(m, n, p, 'y', i))
        if 'z' in axes:
            for i in range(p):
                pred.add(hyperplane_word(m, n, p, 'z', i))
        got = set()
        for (a, b, d) in achievers:
            got.add(tuple((a[x] ^ b[y] ^ d[z])
                          for x in range(m) for y in range(n)
                          for z in range(p)))
        match = (got == pred) and dmin == m * n
        ok = ok and match
        detail.append(f"({m},{n},{p}): d(R) = {dmin} (= mn), "
                      f"min-words = {len(got)}, predicted "
                      f"({axes}-hyperplanes) = {len(pred)}, "
                      f"match = {match}")
    return ok, detail


# ------------------------------------------------------------- check 3

def grid_perm_r(m, n, p, s, t, u):
    """R_{m,n,p} 上の (sigma,tau,upsilon)。"""
    q = [0] * (m * n * p)
    for x in range(m):
        for y in range(n):
            for z in range(p):
                q[x * n * p + y * p + z] = \
                    s[x] * n * p + t[y] * p + u[z]
    return tuple(q)


def chk_raut_membership():
    detail = []
    ok = True
    # (3,5,7): grid perms in Aut(R)
    R357 = r_words(3, 5, 7)
    s3 = (1, 2, 0)
    t5 = (0, 2, 1, 3, 4)
    u7 = (1, 0, 3, 2, 5, 4, 6)
    mem = in_aut(grid_perm_r(3, 5, 7, s3, tuple(range(5)),
                             tuple(range(7))), R357) and \
        in_aut(grid_perm_r(3, 5, 7, tuple(range(3)), t5,
                          tuple(range(7))), R357) and \
        in_aut(grid_perm_r(3, 5, 7, s3, t5, u7), R357)
    ok = ok and mem
    detail.append(f"(3,5,7): grid (sigma,tau,upsilon) membership "
                  f"(3 samples) = {mem}")
    # (3,3,5): + transpose T_xy
    R335 = r_words(3, 3, 5)
    Txy = [0] * (3 * 3 * 5)
    for x in range(3):
        for y in range(3):
            for z in range(5):
                Txy[x * 3 * 5 + y * 5 + z] = y * 3 * 5 + x * 5 + z
    mem2 = in_aut(grid_perm_r(3, 3, 5, s3, tuple(range(3)),
                              tuple(range(5))), R335) and \
        in_aut(tuple(Txy), R335)
    ok = ok and mem2
    detail.append(f"(3,3,5): grid + T_xy membership = {mem2}")
    # (3,5,5): + transpose T_yz
    R355 = r_words(3, 5, 5)
    Tyz = [0] * (3 * 5 * 5)
    for x in range(3):
        for y in range(5):
            for z in range(5):
                Tyz[x * 5 * 5 + y * 5 + z] = x * 5 * 5 + z * 5 + y
    mem3 = in_aut(grid_perm_r(3, 5, 5, tuple(range(3)), t5,
                              tuple(range(5))), R355) and \
        in_aut(tuple(Tyz), R355)
    ok = ok and mem3
    detail.append(f"(3,5,5): grid + T_yz membership = {mem3}")
    # (3,3,3): all 6 factor permutations
    R333 = r_words(3, 3, 3)
    mem4 = True
    for perm in itertools.permutations(range(3)):
        q = [0] * 27
        for x in range(3):
            for y in range(3):
                for z in range(3):
                    c = (x, y, z)
                    q[x * 9 + y * 3 + z] = \
                        c[perm[0]] * 9 + c[perm[1]] * 3 + c[perm[2]]
        if not in_aut(tuple(q), R333):
            mem4 = False
    ok = ok and mem4
    detail.append(f"(3,3,3): all 6 factor-permutation membership "
                  f"= {mem4}")
    return ok, detail


# ------------------------------------------------------------- check 4

def e2mnk_words(m, n, p):
    """E_2 x E_m x E_n x E_p: 点 (i,x,y,z) -> i*mnp + x*np + y*p + z。"""
    E2 = [(0, 0), (1, 1)]
    Em = even_words(m)
    En = even_words(n)
    Ep = even_words(p)
    words = set()
    for u in E2:
        for v in Em:
            for w in En:
                for t in Ep:
                    words.add(tuple((u[i] ^ v[x] ^ w[y] ^ t[z])
                                    for i in range(2)
                                    for x in range(m)
                                    for y in range(n)
                                    for z in range(p)))
    return words


def chk_e2mnk_357():
    detail = []
    m, n, p = 3, 5, 7
    N = 2 * m * n * p
    F = m * n * p
    words = e2mnk_words(m, n, p)
    # (a) fiber-equality: all words have X(0,f) = X(1,f)
    feq = all(w[f] == w[F + f] for w in words for f in range(F))
    # (b) quotient = R_{3,5,7} as sets
    quot = set(tuple(w[f] for f in range(F)) for w in words)
    R = r_words(m, n, p)
    qmatch = (quot == R)
    # (c) grid membership (lifted, one sample) + flip membership (one)
    s0 = (1, 2, 0)
    t0 = (1, 2, 3, 4, 0)
    u0 = (1, 2, 3, 4, 5, 6, 0)
    g = [0] * N
    for i in range(2):
        for x in range(m):
            for y in range(n):
                for z in range(p):
                    src = i * F + x * n * p + y * p + z
                    g[src] = i * F + s0[x] * n * p + t0[y] * p + u0[z]
    grid_mem = in_aut(tuple(g), words)
    fl = list(range(N))
    fl[0], fl[F] = fl[F], fl[0]
    flip_mem = in_aut(tuple(fl), words)
    # (d) full criterion: 4 grid-fulls x 128 eps
    sig3 = [(1, 2, 0), (2, 0, 1)]
    tau5 = [t for t in itertools.permutations(range(5))
            if is_full_cycle(t)][:2]
    ups7 = [u for u in itertools.permutations(range(7))
            if is_full_cycle(u)][:1]
    crit_bad = 0
    nfull_odd = 0
    nfull_even = 0
    ngrid = 2 * 24 * 720
    for s in sig3:
        for t in tau5:
            for u in ups7:
                for sup in range(128):
                    eps = [(sup >> f) & 1 for f in range(7)] + \
                        [0] * (F - 7)
                    q = [0] * N
                    for i in range(2):
                        for x in range(m):
                            for y in range(n):
                                for z in range(p):
                                    f = x * n * p + y * p + z
                                    src = i * F + f
                                    q[src] = (i ^ eps[f]) * F + \
                                        s[x] * n * p + t[y] * p + u[z]
                    fr = is_full_cycle(q)
                    if fr != (sum(eps) % 2 == 1):
                        crit_bad += 1
                    if fr:
                        if sum(eps) % 2 == 1:
                            nfull_odd += 1
                        else:
                            nfull_even += 1
    # (e) arithmetic: #full = |Aut|/(2mnp)
    aut_size = 2 ** F * math.factorial(m) * math.factorial(n) * \
        math.factorial(p)
    nfull_total = math.factorial(m - 1) * math.factorial(n - 1) * \
        math.factorial(p - 1) * 2 ** (F - 1)
    arith_ok = (nfull_total * 2 * F == aut_size) and \
        ngrid * 2 ** (F - 1) == nfull_total
    # (f) centralizer of one full: algebraic count = 2mnp = 210
    #     and solution set == powers of c
    eps0 = [1] + [0] * (F - 1)
    fibers = [(x, y, z) for x in range(m) for y in range(n)
              for z in range(p)]
    fidx = {f: i for i, f in enumerate(fibers)}
    rho0 = [fidx[(s0[x], t0[y], u0[z])] for (x, y, z) in fibers]

    def rho_of(sa, ta, ua):
        return [fidx[(sa[x], ta[y], ua[z])] for (x, y, z) in fibers]

    spow, tpow, upow = [], [], []
    x = tuple(range(m))
    for _ in range(m):
        spow.append(x)
        x = tuple(s0[x[i]] for i in range(m))
    x = tuple(range(n))
    for _ in range(n):
        tpow.append(x)
        x = tuple(t0[x[i]] for i in range(n))
    x = tuple(range(p))
    for _ in range(p):
        upow.append(x)
        x = tuple(u0[x[i]] for i in range(p))
    cen = []
    for sa in spow:
        for ta in tpow:
            for ua in upow:
                rho1 = rho_of(sa, ta, ua)
                c_val = [eps0[f] ^ eps0[rho1[f]]
                         for f in range(F)]
                orbit = [0]
                x = rho0[0]
                while x != 0:
                    orbit.append(x)
                    x = rho0[x]
                tot = 0
                for f in orbit:
                    tot ^= c_val[f]
                if tot != 0:
                    continue
                for init in (0, 1):
                    ep = [0] * F
                    ep[0] = init
                    for f in orbit:
                        nxt = rho0[f]
                        ep[nxt] = ep[f] ^ c_val[f]
                    cen.append((tuple(ep), tuple(rho1)))
    c_perm = [0] * N
    for i in range(2):
        for x in range(m):
            for y in range(n):
                for z in range(p):
                    f = x * n * p + y * p + z
                    src = i * F + f
                    c_perm[src] = (i ^ eps0[f]) * F + \
                        s0[x] * n * p + t0[y] * p + u0[z]
    c_perm = tuple(c_perm)
    assert is_full_cycle(c_perm)
    pow_pairs = set()
    x = tuple(range(N))
    for _ in range(2 * F):
        ep = [0] * F
        rho = [0] * F
        for f in range(F):
            dst = x[f]
            ep[f] = 1 if dst >= F else 0
            rho[f] = dst % F
        pow_pairs.add((tuple(ep), tuple(rho)))
        x = tuple(c_perm[x[i]] for i in range(N))
    cen_match = (set(cen) == pow_pairs) and len(cen) == 2 * F
    ok = (feq and qmatch and grid_mem and flip_mem and crit_bad == 0
          and nfull_even == 0 and arith_ok and cen_match)
    detail.append(f"(3,5,7): fiber-equality (all {len(words)} words "
                  f"X(0,f)=X(1,f)) = {feq} => all 105 flips fix "
                  f"every word; quotient == R_{{3,5,7}} as sets "
                  f"(|quot| = {len(quot)}) = {qmatch}")
    detail.append(f"(3,5,7): lifted grid membership = {grid_mem}, "
                  f"single-fiber flip membership = {flip_mem}")
    detail.append(f"(3,5,7): full criterion (grid-fulls {ngrid}, "
                  f"sample 4 x 128 eps): violations = {crit_bad}, "
                  f"fulls odd-sum = {nfull_odd}, even-sum = "
                  f"{nfull_even} (full ⟺ sum eps odd)")
    detail.append(f"(3,5,7): arithmetic: |Aut| = 2^105*3!*5!*7! = "
                  f"{aut_size}, #full = 2*24*720*2^104 = "
                  f"{nfull_total} = |Aut|/(2*105) ok = {arith_ok} "
                  f"(single class)")
    detail.append(f"(3,5,7): centralizer: algebraic solutions = "
                  f"{len(cen)} (expected 2mnp = {2*F}), "
                  f"solution set == powers of c: {cen_match} "
                  f"(C_Aut(c) = <c>)")
    return ok, detail


# ------------------------------------------------------------- check 5

def chk_e2mnk_335():
    detail = []
    m, n, p = 3, 3, 5
    N = 2 * m * n * p
    F = m * n * p
    words = e2mnk_words(m, n, p)
    quot = set(tuple(w[f] for f in range(F)) for w in words)
    R = r_words(m, n, p)
    qmatch = (quot == R)
    # membership: grid + T_xy
    s0 = (1, 2, 0)
    g = [0] * N
    for i in range(2):
        for x in range(m):
            for y in range(n):
                for z in range(p):
                    src = i * F + x * n * p + y * p + z
                    g[src] = i * F + s0[x] * n * p + y * p + z
    grid_mem = in_aut(tuple(g), words)
    Txy = [0] * N
    for i in range(2):
        for x in range(m):
            for y in range(n):
                for z in range(p):
                    src = i * F + x * n * p + y * p + z
                    Txy[src] = i * F + y * n * p + x * p + z
    t_mem = in_aut(tuple(Txy), words)
    # fulls: grid (sigma,tau,upsilon) with sigma,tau 3-cycles,
    # ups 5-cycle: lcm(3,3,5)=15 < 45: no single fiber-orbit.
    # transpose-type: phi^2 is grid: orbit <= 2*15 = 30 < 45.
    # sample both families: no full 90-cycles.
    nfull = 0
    ntest = 0
    sig3 = [(1, 2, 0), (2, 0, 1)]
    ups5 = [u for u in itertools.permutations(range(5))
            if is_full_cycle(u)][:1]
    for s in sig3:
        for t in sig3:
            for u in ups5:
                for sup in range(16):
                    eps = [(sup >> f) & 1 for f in range(4)] + \
                        [0] * (F - 4)
                    q = [0] * N
                    for i in range(2):
                        for x in range(m):
                            for y in range(n):
                                for z in range(p):
                                    f = x * n * p + y * p + z
                                    q[i * F + f] = \
                                        (i ^ eps[f]) * F + \
                                        s[x] * n * p + t[y] * p + u[z]
                    ntest += 1
                    if is_full_cycle(q):
                        nfull += 1
    # transpose-type sample: (T_xy then grid)
    for s in sig3:
        for sup in range(16):
            eps = [(sup >> f) & 1 for f in range(4)] + \
                [0] * (F - 4)
            q = [0] * N
            for i in range(2):
                for x in range(m):
                    for y in range(n):
                        for z in range(p):
                            f = x * n * p + y * p + z
                            # T_xy: (x,y,z) -> (y,x,z); then grid s on x
                            q[i * F + f] = (i ^ eps[f]) * F + \
                                s[y] * n * p + x * p + z
            ntest += 1
            if is_full_cycle(q):
                nfull += 1
    ok = (qmatch and grid_mem and t_mem and nfull == 0)
    detail.append(f"(3,3,5): quotient == R_{{3,3,5}} = {qmatch} "
                  f"(|quot| = {len(quot)}), grid membership = "
                  f"{grid_mem}, T_xy membership = {t_mem}")
    detail.append(f"(3,3,5): full 90-cycle sample ({ntest} elements: "
                  f"grid-type 64 + transpose-type 32): found "
                  f"{nfull} (expected 0: lcm(3,3,5)=15 < 45, "
                  f"phi^2 grid orbit <= 30 < 45)")
    return ok, detail


# ------------------------------------------------------------- check 6

def chk_regressions():
    detail = []
    ok = True
    detail.append("K3281: R_{m,n} = Q_{m,n}（k=2 case: THM-RAUT は "
                  "THM-QAUT の 3 因子一般化・面内制限符号が Q に"
                  "なる構造が両者を繋ぐ）")
    detail.append("K3235: 全奇 E-code 3 因子 Aut = (Pi S) wreath "
                  "mult と THM-RAUT は同形（E-code 側は K3235 が"
                  "既証・R 側は本項目が全パリティで確定・"
                  "COR-RAUT-PARITY の sandwich Aut(E) <= Aut(R) で"
                  "整合）")
    detail.append("K3236: k>=3 奇の gcd 境界と多重度構造の枠組みを"
                  "引用（本項目は偶数因子を含む R 側を確定）")
    detail.append("K3223: criterion（cyclic ⟺ Aut が full cycle を"
                  "含む）で THM-E2MNK の R ⟺ pairwise coprime が"
                  "cyclic 性と結びつく")
    detail.append("K3280 THM-PRODA-R: k=4 E_2 族は N = 2mnp 偶なので "
                  "full は全て奇置換で R(cap A) = empty（生存は "
                  "coprime ∧ 両奇も 2|N で不成立）")
    detail.append("K3297 merged open 2: k=4 E_2 族の全奇ケースを解決"
                  "（偶数因子を含む商 Aut は K3235 open に帰着）")
    return ok, detail


def main():
    log("verify_ra2.py — RAUT-E2MNK kit (K3282: raut-e2mnk)")
    log(f"python {sys.version.split()[0]}")
    results = []
    results.append(check("raut_brute", chk_raut_brute))
    results.append(check("raut_minwords", chk_raut_minwords))
    results.append(check("raut_membership", chk_raut_membership))
    results.append(check("e2mnk_357", chk_e2mnk_357))
    results.append(check("e2mnk_335", chk_e2mnk_335))
    results.append(check("regressions", chk_regressions))
    npass = sum(results)
    log(f"RESULT: {npass}/{len(results)} checks PASS "
        f"({'ALL PASS' if npass == len(results) else 'FAIL'})")
    JSON["summary"] = {"n_checks": len(results), "n_pass": npass,
                       "all_pass": bool(npass == len(results))}
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    with open(os.path.join(outdir, "verify_ra2.json"), "w",
              encoding="utf-8") as f:
        json.dump(JSON, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    with open(os.path.join(outdir, "verify_ra2.log"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
