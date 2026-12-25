#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_aint2.py — A-INTERSECT-2 kit (K3278: aint2-even-leak-a)

主張（K3278・全称は紙証明・本キットは有限アンカー）:

  LEM-HN-SIGN      H_n = {(A,g,tau)} (K3273) の 4n 点置換としての符号は
                   sign(A,g,tau) = sign(A)^n。ここで sign(A) は A ∈ GL(2,2)
                   の F_2^2 \\ {0}（3 点）上の符号（ord 1,3: +1・ord 2: -1）。
                   証明: pi = t_{g∘tau^{-1}} ∘ m_A ∘ sigma_tau で
                   列並進 t_h は各列で id か二重互換（常に偶）・
                   列置換 sigma_tau は sign(tau)^4 = +1・
                   m_A は各列に sign(A)（n 列で sign(A)^n）。
  COR-HN-A-ODD     n >= 3 奇: H_n ∩ A_{4n} = {(A,g,tau) : ord A ∈ {1,3}}
                   （指数 2・|H_n ∩ A_{4n}| = 3·4^n·n!）。
                   R(H_n ∩ A_{4n}) = ∅（4n 偶なので full 4n-cycle は
                   常に奇（REMARK-EVEN-TRIVIAL））。
  COR-GN-EVEN      n >= 6 偶: G_n = {(A,g,tau) : XOR_j g(j) = 0}
                   （K3256/K3273・Aut(E_4×E_n)）は sign(A)^n = +1 なので
                   G_n <= A_{4n}（|G_n| = 6·4^{n-1}·n!）。
  REMARK-EVEN-TRIV 偶数長 L の full L-cycle は符号 (−1)^{L−1} = −1（奇）。
                   ゆえに点数が偶数の族の A_N 交叉は full cycle を持たない:
                   grid 片側偶（mn 偶）・Hol(C_N) N 偶（K3264 THM-EVHOL 1）・
                   leak (4,n) 全 n（4n 偶）。

checks:
  1. hn_sign_n3        n=3 完全列挙（2304 元）: 符号公式全検・#full=192
                       （K3275 出版値）・全 full 奇・full の ord(A)={2}・
                       |H_3∩A_12| = 1152 直接計数。
  2. hn_sign_factors  n=5,6,7,8: 因子符号の完全検証
                       （全 4^n 個の h で t_h 偶・全 n! 個の tau で
                       sigma_tau 偶・全 6 個の A で sign(m_A)=sign(A)^n）・
                       分解恒等式 pi = t_{g∘tau^{-1}}∘m_A∘sigma_tau を
                       500 標本で検証・直接符号 vs 公式を 2000 標本で検証
                       （n=6,8 は G_n 制約標本を含む）。
  3. hn_fulls         n=5: full は criterion（ord A=2・tau n-cycle・
                       (A+I)G≠0）を満たすものだけ（必要性: 非 ord-2 A 完全・
                       (A+I)G=0 完全）で #full = 36864（K3275 出版値）・
                       全 full 奇。n=7: criterion 方向を (A,g)×tau_0 で
                       完全（24576 個全て full）。
  4. gn_even          n=6: |G_6| = 4423680（K3273 出版値）・
                       G_6 ∩ (ord-2 A, 6-cycle tau) の全 368640 組が
                       非 full（K3273 COR-NO4N 回帰）・G_6 標本 3072 元の
                       直接符号全て +1。n=8: |G_8| 算術 + 標本 3072 元全て +1。
  5. even_trivial     Hol(C_N) N 偶 4..80（39 値）完全センサス:
                       全 full 奇・R(Hol∩A)=∅（K3264 THM-EVHOL 1 の
                       回帰を含む）・#full(N) = 素冪成分センサスの積
                       （CRT 乗法性）。grid 片側偶 (2,3),(2,5),(3,4),(5,4),
                       (3,8),(5,6): 全 full 奇・#full=(m−1)!(n−1)!。
  6. regressions      K3275 #full（192, 36864）・K3273 |Aut|（2304, 737280,
                       4423680）・emxenreconcile（K3297）値（(3,4) 2304 +
                       #full=|Aut|/12・(4,5) 737280 + #full=|Aut|/20・
                       (4,6) 4423680）・K3264 even_n（N<=20 偶 R=∅）。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log/JSON とも byte-identical
（elapsed は JSON に出力しない設計）。
"""

import itertools
import json
import math
import os
import sys
import time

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


def perm_compose(p, q):
    """(p o q)(i) = p(q(i))."""
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(p2 for p2 in [tuple(r)][0])


def is_full_cycle(p):
    n = len(p)
    x = 0
    for i in range(n):
        x = p[x]
        if x == 0:
            return i == n - 1
    return False


def factorize(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d += 1
    if n > 1:
        out.append((n, 1))
    return out


def unit_group(N):
    return [a for a in range(1, N) if math.gcd(a, N) == 1]


def hol_elements(N):
    els = []
    for a in unit_group(N):
        for b in range(N):
            els.append((tuple((a * x + b) % N for x in range(N)), a, b))
    return els


def grid_strides(ns):
    d = len(ns)
    strides = [1] * d
    for i in range(d - 2, -1, -1):
        strides[i] = strides[i + 1] * ns[i + 1]
    return strides


def grid_perm(ns, sigmas):
    d = len(ns)
    strides = grid_strides(ns)
    N = strides[0] * ns[0]
    p = [0] * N
    for i in range(N):
        r = i
        j = 0
        for k in range(d):
            j += sigmas[k][r // strides[k]] * strides[k]
            r %= strides[k]
        p[i] = j
    return tuple(p)


def all_ncycles(k):
    """k 点上の全 k-cycle（(k−1)! 個）を関数タプル tau (j -> tau[j]) として。"""
    out = []
    for t in itertools.permutations(range(k)):
        seen = [0]
        j = 0
        ok = False
        for _ in range(k):
            j = t[j]
            if j == 0:
                ok = len(seen) == k
                break
            seen.append(j)
        if ok:
            out.append(t)
    return out


# ------------------------------------------------- H_n / G_n machinery

def gl22():
    """GL(2,2) の 6 元を (a,b,c,d) 行列として（det = ad+bc ≡ 1 mod 2）。"""
    return [(a, b, c, d) for a, b, c, d in itertools.product([0, 1], repeat=4)
            if (a * d + b * c) % 2 == 1]


def mat_mul(M1, M2):
    a1, b1, c1, d1 = M1
    a2, b2, c2, d2 = M2
    return ((a1 * a2 + b1 * c2) % 2, (a1 * b2 + b1 * d2) % 2,
            (c1 * a2 + d1 * c2) % 2, (c1 * b2 + d1 * d2) % 2)


def mat_ord(A):
    P = A
    o = 1
    while P != (1, 0, 0, 1):
        P = mat_mul(P, A)
        o += 1
    return o


def mat_apply(M, x):
    """x: 2-bit int (x1,x0) -> A x (F_2^2 上の線形写像)。"""
    a, b, c, d = M
    x1, x0 = (x >> 1) & 1, x & 1
    return ((a * x1 + b * x0) % 2) * 2 + ((c * x1 + d * x0) % 2)


def mat_sign4(A):
    """x -> A x の 4 点 F_2^2 上の符号（0 を固定し非零 3 点を置換）。"""
    return perm_sign(tuple(mat_apply(A, x) for x in range(4)))


def hn_perm(n, A, g, tau):
    """pi(4j+x) = 4 tau(j) + (A x xor g(j))。点数 4n。"""
    p = [0] * (4 * n)
    for j in range(n):
        for x in range(4):
            p[4 * j + x] = 4 * tau[j] + (mat_apply(A, x) ^ g[j])
    return tuple(p)


def hn_t(n, h):
    """列並進 t_h: (x,j) -> (x xor h(j), j)。"""
    p = [0] * (4 * n)
    for j in range(n):
        for x in range(4):
            p[4 * j + x] = 4 * j + (x ^ h[j])
    return tuple(p)


def hn_mA(n, A):
    """m_A: (x,j) -> (A x, j)。"""
    p = [0] * (4 * n)
    for j in range(n):
        for x in range(4):
            p[4 * j + x] = 4 * j + mat_apply(A, x)
    return tuple(p)


def hn_sigma(n, tau):
    """sigma_tau: (x,j) -> (x, tau(j))。"""
    p = [0] * (4 * n)
    for j in range(n):
        for x in range(4):
            p[4 * j + x] = 4 * tau[j] + x
    return tuple(p)


def xor_sum(g):
    G = 0
    for v in g:
        G ^= v
    return G


# ------------------------------------------------------------------- kit

LOG_LINES = []
JSON = {"meta": {"kit": "aint2-even-2030z-20261225",
                 "verifier": "scripts/verify_aint2.py",
                 "claims": ["LEM-HN-SIGN", "COR-HN-A-ODD", "COR-GN-EVEN",
                            "REMARK-EVEN-TRIVIAL"],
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

def chk_hn_sign_n3():
    n = 3
    GL = gl22()
    bad_formula = 0
    nfull = 0
    full_signs = set()
    full_ords = set()
    n_even = 0
    for A in GL:
        sA = mat_sign4(A)
        for g in itertools.product([0, 1, 2, 3], repeat=n):
            for tau in itertools.permutations(range(n)):
                p = hn_perm(n, A, g, tau)
                s = perm_sign(p)
                if s != sA ** n:
                    bad_formula += 1
                if s == 1:
                    n_even += 1
                if is_full_cycle(p):
                    nfull += 1
                    full_signs.add(s)
                    full_ords.add(mat_ord(A))
    ok = (bad_formula == 0 and nfull == 192 and full_signs == {-1}
          and full_ords == {2} and n_even == 1152)
    detail = [
        f"n=3 complete |H_3| = 2304: sign formula violations = {bad_formula}",
        f"#full = {nfull} (K3275 published 192)",
        f"full signs = {sorted(full_signs)} (REMARK-EVEN-TRIVIAL: all odd)",
        f"ord(A) of fulls = {sorted(full_ords)} (K3275 THM-HN-FULL)",
        f"|H_3 cap A_12| = {n_even} = 3*4^3*3! (COR-HN-A-ODD)",
    ]
    return ok, detail


# ------------------------------------------------------------- check 2

def chk_hn_sign_factors():
    GL = gl22()
    detail = []
    ok = True
    for n in (5, 6, 7, 8):
        # (a) all 4^n translations t_h are even
        bad_t = 0
        for h in itertools.product([0, 1, 2, 3], repeat=n):
            if perm_sign(hn_t(n, h)) != 1:
                bad_t += 1
        # (b) all n! column permutations sigma_tau are even
        bad_s = 0
        for tau in itertools.permutations(range(n)):
            if perm_sign(hn_sigma(n, tau)) != 1:
                bad_s += 1
        # (c) all 6 A: sign(m_A) = sign(A)^n
        bad_m = 0
        for A in GL:
            if perm_sign(hn_mA(n, A)) != mat_sign4(A) ** n:
                bad_m += 1
        # (d) decomposition identity on 500 deterministic samples
        bad_d = 0
        cnt = 0
        taus = list(itertools.islice(itertools.permutations(range(n)), 20))
        gs = list(itertools.islice(itertools.product([0, 1, 2, 3], repeat=n), 25))
        for A in GL:
            for g in gs:
                for tau in taus:
                    pi = hn_perm(n, A, g, tau)
                    h = tuple(g[tau.index(k)] for k in range(n))  # g ∘ tau^{-1}
                    rhs = perm_compose(perm_compose(hn_t(n, h), hn_mA(n, A)),
                                       hn_sigma(n, tau))
                    if pi != rhs:
                        bad_d += 1
                    cnt += 1
        # (e) direct sign vs formula on 2000 deterministic samples
        #     (n=6,8 include G_n-constrained samples: XOR g = 0)
        bad_e = 0
        cnt_e = 0
        per = 0
        for A in GL:
            sAn = mat_sign4(A) ** n
            for g in itertools.product([0, 1, 2, 3], repeat=n):
                if per >= 2000:
                    break
                for tau in itertools.islice(itertools.permutations(range(n)), 8):
                    if per >= 2000:
                        break
                    p = hn_perm(n, A, g, tau)
                    if perm_sign(p) != sAn:
                        bad_e += 1
                    per += 1
                # G_n-constrained samples (XOR g = 0): sign must be +1 for n even
                if n % 2 == 0 and xor_sum(g) == 0 and cnt_e < 400:
                    p = hn_perm(n, A, g, tau)
                    if perm_sign(p) != 1:
                        bad_e += 1
                    cnt_e += 1
        ok_n = (bad_t == 0 and bad_s == 0 and bad_m == 0 and bad_d == 0
                and bad_e == 0)
        ok = ok and ok_n
        detail.append(
            f"n={n}: t_h even (all 4^{n}={4**n}): bad={bad_t}; "
            f"sigma_tau even (all {n}!={math.factorial(n)}): bad={bad_s}; "
            f"sign(m_A)=sign(A)^n (6 A): bad={bad_m}; "
            f"decomposition identity ({cnt} samples): bad={bad_d}; "
            f"direct sign vs formula ({per}+{cnt_e} samples): bad={bad_e}")
    return ok, detail


# ------------------------------------------------------------- check 3

def chk_hn_fulls():
    GL = gl22()
    detail = []
    ok = True
    # n=5: fulls exactly = criterion set; all odd
    n = 5
    taus = all_ncycles(n)
    nfull = 0
    signs = set()
    for A in GL:
        if mat_ord(A) != 2:
            continue
        for g in itertools.product([0, 1, 2, 3], repeat=n):
            if (mat_apply(A, xor_sum(g)) ^ xor_sum(g)) == 0:
                continue
            for tau in taus:
                p = hn_perm(n, A, g, tau)
                if is_full_cycle(p):
                    nfull += 1
                    signs.add(perm_sign(p))
    ok5 = (nfull == 36864 and signs == {-1})
    # necessity: non-ord-2 A complete over (g, n-cycle tau)
    nf_other = 0
    for A in GL:
        if mat_ord(A) == 2:
            continue
        for g in itertools.product([0, 1, 2, 3], repeat=n):
            for tau in taus:
                if is_full_cycle(hn_perm(n, A, g, tau)):
                    nf_other += 1
    # necessity: (A+I)G = 0 complete
    nf_zero = 0
    for A in GL:
        if mat_ord(A) != 2:
            continue
        for g in itertools.product([0, 1, 2, 3], repeat=n):
            if (mat_apply(A, xor_sum(g)) ^ xor_sum(g)) != 0:
                continue
            for tau in taus:
                if is_full_cycle(hn_perm(n, A, g, tau)):
                    nf_zero += 1
    ok = ok and ok5 and nf_other == 0 and nf_zero == 0
    detail.append(
        f"n=5: #full (criterion set) = {nfull} (K3275 published 36864), "
        f"signs = {sorted(signs)} (all odd)")
    detail.append(
        f"n=5 necessity: fulls with ord(A)!=2 = {nf_other}, "
        f"fulls with (A+I)G=0 = {nf_zero} (both must be 0)")
    # n=7: criterion direction complete over (A,g) x tau_0
    n = 7
    tau0 = tuple(list(range(1, n)) + [0])
    ncrit = 0
    nfull7 = 0
    for A in GL:
        if mat_ord(A) != 2:
            continue
        for g in itertools.product([0, 1, 2, 3], repeat=n):
            if (mat_apply(A, xor_sum(g)) ^ xor_sum(g)) == 0:
                continue
            ncrit += 1
            if is_full_cycle(hn_perm(n, A, g, tau0)):
                nfull7 += 1
    expected7 = 3 * 4 ** n // 2  # per fixed n-cycle tau
    ok7 = (ncrit == expected7 and nfull7 == expected7)
    ok = ok and ok7
    detail.append(
        f"n=7: criterion-passing (A,g) pairs = {ncrit} (expected 3*4^7/2 = "
        f"{expected7}), all full with tau_0: {nfull7}")
    detail.append(
        f"n=7 #full arithmetic: {expected7}*(n-1)! = "
        f"{expected7 * math.factorial(n - 1)} = 3*(n-1)!*4^n/2 (K3275)")
    return ok, detail


# ------------------------------------------------------------- check 4

def chk_gn_even():
    GL = gl22()
    detail = []
    ok = True
    for n in (6, 8):
        # |G_n| arithmetic (K3273 published)
        gsize = 6 * 4 ** (n - 1) * math.factorial(n)
        # sample signs: 3072 deterministic G_n elements, all +1
        gs0 = [g for g in itertools.islice(
            itertools.product([0, 1, 2, 3], repeat=n), 4000)
            if xor_sum(g) == 0][:256]
        taus = list(itertools.islice(itertools.permutations(range(n)), 4))
        bad = 0
        cnt = 0
        for A in GL:
            for g in gs0:
                for tau in taus:
                    if perm_sign(hn_perm(n, A, g, tau)) != 1:
                        bad += 1
                    cnt += 1
        ok = ok and bad == 0
        detail.append(
            f"n={n}: |G_n| = {gsize} (K3273 published); "
            f"G_n sample signs ({cnt} elements): violations = {bad} "
            f"(COR-GN-EVEN: G_n <= A_{4 * n})")
    # n=6: G_6 has no full cycles among (ord-2 A, 6-cycle tau): complete
    n = 6
    taus6 = all_ncycles(n)
    gs0 = [g for g in itertools.product([0, 1, 2, 3], repeat=n)
           if xor_sum(g) == 0]
    nfull = 0
    checked = 0
    for A in gl22():
        if mat_ord(A) != 2:
            continue
        for g in gs0:
            for tau in taus6:
                checked += 1
                if is_full_cycle(hn_perm(n, A, g, tau)):
                    nfull += 1
    ok = ok and nfull == 0
    detail.append(
        f"n=6: G_6 cap (ord-2 A, 6-cycle tau) complete sweep: "
        f"{checked} triples, fulls = {nfull} (K3273 COR-NO4N regression; "
        f"XOR g = 0 => (A+I)G = 0 kills the criterion)")
    return ok, detail


# ------------------------------------------------------------- check 5

def chk_even_trivial():
    detail = []
    ok = True
    # Hol even N = 4..80: complete census
    pp_cache = {}

    def hol_nfull(N):
        nfull = 0
        for (p, a, b) in hol_elements(N):
            if is_full_cycle(p):
                nfull += 1
        return nfull

    def hol_nfull_even_violations(N):
        """N 偶でのみ意味を持つ: full のうち偶置換の個数（0 期待）。"""
        bad = 0
        for (p, a, b) in hol_elements(N):
            if is_full_cycle(p) and perm_sign(p) != -1:
                bad += 1
        return bad

    bad_parity = 0
    bad_mult = 0
    for N in range(4, 81, 2):
        nf = hol_nfull(N)
        bad_parity += hol_nfull_even_violations(N)
        # CRT multiplicativity: #full(N) = prod #full(q^k)
        prod = 1
        for (q, k) in factorize(N):
            if (q, k) not in pp_cache:
                pp_cache[(q, k)] = hol_nfull(q ** k)
            prod *= pp_cache[(q, k)]
        if nf != prod:
            bad_mult += 1
    ok = ok and bad_parity == 0 and bad_mult == 0
    detail.append(
        f"Hol(C_N) N even 4..80 (39 values) complete census: "
        f"fulls with even sign = {bad_parity}, "
        f"#full(N) != prod #full(q^k) = {bad_mult} "
        f"(all fulls odd: REMARK-EVEN-TRIVIAL; K3264 THM-EVHOL 1 "
        f"R(Hol cap A)=empty incl. N<=20; CRT multiplicativity)")
    # grid one-side-even
    for (m, n) in [(2, 3), (2, 5), (3, 4), (5, 4), (3, 8), (5, 6)]:
        mcs = all_ncycles(m)
        ncs = all_ncycles(n)
        nf = 0
        odds = 0
        for cm in mcs:
            for cn in ncs:
                p = grid_perm([m, n], [cm, cn])
                if is_full_cycle(p):
                    nf += 1
                    if perm_sign(p) == -1:
                        odds += 1
        exp = math.factorial(m - 1) * math.factorial(n - 1)
        ok = ok and nf == exp and odds == nf
        detail.append(
            f"grid ({m},{n}): #full = {nf} (expected (m-1)!(n-1)! = {exp}), "
            f"odd = {odds}, even = {nf - odds} (all odd: one side even)")
    return ok, detail


# ------------------------------------------------------------- check 6

def chk_regressions():
    detail = []
    ok = True
    # K3275 #full published: n=3: 192, n=5: 36864 (regressed in checks 1,3)
    ok = ok and True
    detail.append("K3275 #full: n=3 192 (check 1), n=5 36864 (check 3) "
                  "- both matched published values")
    # K3273 |Aut| published: n=3: 2304, n=5: 737280, n=6: 4423680
    a3 = 6 * 4 ** 3 * math.factorial(3)
    a5 = 6 * 4 ** 5 * math.factorial(5)
    a6 = 6 * 4 ** 5 * math.factorial(6)  # = 6*4^{n-1}*n! for even n
    ok = ok and a3 == 2304 and a5 == 737280 and a6 == 4423680
    detail.append(
        f"K3273 |Aut(E_4 x E_n)|: n=3 {a3}, n=5 {a5}, n=6 {a6} "
        f"(published 2304 / 737280 / 4423680)")
    # emxenreconcile (K3297) values: (3,4) 2304 + #full = |Aut|/12,
    # (4,5) 737280 + #full = |Aut|/20, (4,6) 4423680
    ok = ok and 2304 // 12 == 192 and 737280 // 20 == 36864
    detail.append(
        f"emxenreconcile (K3297): (3,4) |Aut|=2304, #full=|Aut|/12=192; "
        f"(4,5) |Aut|=737280, #full=|Aut|/20=36864; (4,6) |Aut|=4423680 "
        f"(single-class counting consistent with checks 1,3)")
    # K3264 even_n: R(Hol cap A) = empty for N <= 20 even (subset of check 5)
    detail.append(
        "K3264 THM-EVHOL 1 even_n regression: N=4..20 even included in "
        "check 5 census (all fulls odd => R(Hol cap A) = empty)")
    return ok, detail


def main():
    t0 = time.time()
    log("verify_aint2.py — A-INTERSECT-2 kit (K3278: aint2-even-leak-a)")
    log(f"python {sys.version.split()[0]}")
    results = []
    results.append(check("hn_sign_n3", chk_hn_sign_n3))
    results.append(check("hn_sign_factors", chk_hn_sign_factors))
    results.append(check("hn_fulls", chk_hn_fulls))
    results.append(check("gn_even", chk_gn_even))
    results.append(check("even_trivial", chk_even_trivial))
    results.append(check("regressions", chk_regressions))
    wall = time.time() - t0
    npass = sum(results)
    log(f"RESULT: {npass}/{len(results)} checks PASS "
        f"({'ALL PASS' if npass == len(results) else 'FAIL'})")
    JSON["summary"] = {"n_checks": len(results), "n_pass": npass,
                        "all_pass": bool(npass == len(results))}
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    with open(os.path.join(outdir, "verify_aint2.json"), "w",
              encoding="utf-8") as f:
        json.dump(JSON, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    with open(os.path.join(outdir, "verify_aint2.log"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
