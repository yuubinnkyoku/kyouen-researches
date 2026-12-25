#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lerch_sign_verify.py — K3261 LERCH-SIGN 検証器 (stdlibのみ・決定的)

検証対象 (K3261-lerch-sign):
  LEM-CYC       sgn(π) = (−1)^{N − #cycles(π)}
  LEM-CRT-SIGN  sgn(π1 × π2 on X1×X2) = sgn(π1)^{n2} · sgn(π2)^{n1}
  LEM-QP        p奇素数・k≥1: φ(p^k)/ord_{p^k}(a) ≡ (p−1)/ord_p(a) (mod 2)
  LEM-PP        p奇素数: sgn(m_a on Z/p^e) = (a/p)^e   (Legendre)
  LEM-2P        sgn(m_a on Z/2^{e0}) = −1 ⟺ e0≥2 ∧ a≡3 (mod 4)
  LEM-AFF       c = (x↦x+1) の S_N 内正規化群 N_{S_N}(⟨c⟩) = {x↦ax+b : a∈U(N), b∈Z/N}
                (特に c と c^a を結ぶ共役者全体 = {m_{a,b} : b})
  THM-LERCH     sgn(m_a on Z/N) の閉形式:
                  N奇数  : ∏_{p^e||N, e奇} (a/p)  (= Jacobi (a/sf(N))・sf は平方核)
                  N≡2 mod 4 : +1
                  4|N    : −1 ⟺ a≡3 (mod 4)
                および統一積形式 sgn_N(a) = ∏_{p^e||N} sgn_{p^e}(a)^{N/p^e}
  COR-E         E_N := {a∈U(N) : sgn(m_a on Z/N)=+1} の完全決定:
                  N奇: E_N = ker(a ↦ (a/sf(N)))・[U(N):E_N] = 2 ⟺ sf(N)>1
                       (⟺ N が完全平方でない)・E_N = U(N) ⟺ N が完全平方
                  N≡2 mod 4: E_N = U(N) / 4|N: E_N = {a ≡ 1 (mod 4)}
  COR-ALTN-UNIV N奇≥3: A_N の R 上軌道数 = 1 (非平方) / 2 (平方)
                |N_{A_N}(⟨c⟩)| = N·|E_N|・Hol(C_N) ≤ A_N ⟺ N 平方
  COR-ALTN-LB   N奇非平方・G ≤ A_N が full cycle を含む ⟹ #full(G) ≥ 2|G|/N
  APP-LEAK-REF  E_12={1,5}・E_20={1,9,13,17}・E_24={1,5,13,17} (leak家族Nの参照値)

checks:
  1 three_routes        N=2..240 全単数で route A(直接) == B(閉形式) == C(CRT積)
  2 quotient_parity     LEM-QP + LEM-PP (p≤71, p^e≤512)
  3 twopower            LEM-2P (e0≤9) + 商パリティ台帳
  4 translation_sign    sgn(t_b) = (−1)^{N−gcd(b,N)} (N≤80)・N奇 ⟹ 全て偶
  5 e_index             E_N 完全決定 (N≤240)
  6 altn_structure      A_N クラス構造 (N=3,5,7 全列挙 / N=9 軽量ルート+R-BFS /
                        奇N≤121 アフィン偶計数 + Hol≤A_N ⟺ 平方)
  7 conj_completeness   LEM-AFF 全称の有限アンカー (N≤7 S_N 全列挙)
  8 k3260_regression    K3260 アンカー回帰 + COR-ALTN-LB (奇非平方N≤49)
"""

import json
import sys
import time
from math import gcd, factorial, isqrt
from itertools import permutations

LOG_LINES = []


def log(s=""):
    LOG_LINES.append(s)
    print(s)


# ---------- 基本ユーティリティ ----------

def factorize(n):
    fs = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            fs.append((d, e))
        d += 1
    if n > 1:
        fs.append((n, 1))
    return fs


def phi(n):
    r = n
    for p, _ in factorize(n):
        r = r // p * (p - 1)
    return r


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def mult_order(a, m):
    t, x = 1, a % m
    while x != 1:
        x = x * a % m
        t += 1
    return t


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return 1 if r == 1 else -1


def sf_kernel(n):
    k = 1
    for p, e in factorize(n):
        if e % 2:
            k *= p
    return k


def is_square(n):
    r = isqrt(n)
    return r * r == n


# ---------- 置換ユーティリティ ----------

def perm_sign(p):
    n = len(p)
    seen = [False] * n
    ncyc = 0
    for i in range(n):
        if not seen[i]:
            ncyc += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
    return -1 if (n - ncyc) % 2 else 1


def sign_direct(a, n):
    return perm_sign([a * x % n for x in range(n)])


PRIMARY_CACHE = {}


def sign_primary(a, pe):
    key = (a % pe, pe)
    v = PRIMARY_CACHE.get(key)
    if v is None:
        v = sign_direct(a % pe, pe)
        PRIMARY_CACHE[key] = v
    return v


def sign_closed(a, n):
    if n % 2 == 1:
        s = 1
        for p, e in factorize(n):
            if e % 2:
                s *= legendre(a % p, p)
        return s
    if n % 4 == 2:
        return 1
    return -1 if a % 4 == 3 else 1


def sign_crt(a, n):
    s = 1
    for p, e in factorize(n):
        pe = p ** e
        s *= sign_primary(a, pe) ** (n // pe)
    return s


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def pow_perm(p, k):
    r = tuple(range(len(p)))
    while k:
        if k & 1:
            r = compose(p, r)
        p = compose(p, p)
        k >>= 1
    return r


def affine(a, b, n):
    return tuple((a * x + b) % n for x in range(n))


def cycle_add(n):
    return tuple(list(range(1, n)) + [0])


def is_full(p):
    n = len(p)
    seen = [False] * n
    j = 0
    cnt = 0
    while not seen[j]:
        seen[j] = True
        j = p[j]
        cnt += 1
    return cnt == n


def all_full_cycles(n):
    # 全 full N-cycle (0 から始まる標準形で生成)
    res = set()
    for rest in permutations(range(1, n)):
        cyc = (0,) + rest
        p = [0] * n
        for i in range(n):
            p[cyc[i]] = cyc[(i + 1) % n]
        res.add(tuple(p))
    return res


def subgroup_key(h):
    n = len(h)
    return frozenset(pow_perm(h, k) for k in range(n))


def a3_generators(n):
    gens = []
    for i in range(n - 2):
        g = list(range(n))
        g[i] = i + 1
        g[i + 1] = i + 2
        g[i + 2] = i
        gens.append(tuple(g))
    return gens


def orbit_bfs(start_key, gens):
    seen = {start_key}
    frontier = [start_key]
    while frontier:
        nxt = []
        for sub in frontier:
            # 正則巡回部分群の生成元 (full cycle 元) を選んで共役する
            h = None
            for cand in sub:
                if is_full(cand):
                    h = cand
                    break
            for g in gens:
                gi = inverse(g)
                img = compose(compose(g, h), gi)
                key = subgroup_key(img)
                if key not in seen:
                    seen.add(key)
                    nxt.append(key)
        frontier = nxt
    return seen


# ---------- E_N ----------

def e_set(n):
    return set(a for a in units(n) if sign_direct(a, n) == 1)


# ---------- checks ----------

def check_three_routes(nmax=240):
    bad = 0
    cases = 0
    for n in range(2, nmax + 1):
        for a in units(n):
            cases += 1
            sA = sign_direct(a, n)
            sB = sign_closed(a, n)
            sC = sign_crt(a, n)
            if sA != sB or sB != sC:
                bad += 1
                if bad <= 5:
                    log(f"  MISMATCH n={n} a={a} A={sA} B={sB} C={sC}")
    log(f"  three_routes: N=2..{nmax} units={cases} bad={bad}")
    return bad == 0, {"cases": cases, "bad": bad}


def check_quotient_parity():
    bad = 0
    cases = 0
    primes = [p for p in range(3, 72)
              if all(p % d for d in range(2, isqrt(p) + 1))]
    for p in primes:
        e = 1
        while p ** e <= 512:
            pe = p ** e
            for a in units(pe):
                cases += 1
                dp = mult_order(a, p)
                par = ((p - 1) // dp) % 2
                for k in range(1, e + 1):
                    q = phi(p ** k) // mult_order(a, p ** k)
                    if q % 2 != par:
                        bad += 1
                if sign_direct(a, pe) != legendre(a, p) ** e:
                    bad += 1
            e += 1
    log(f"  quotient_parity: primes={len(primes)} cases={cases} bad={bad}")
    return bad == 0, {"cases": cases, "bad": bad}


def check_twopower():
    bad = 0
    cases = 0
    for e0 in range(1, 10):
        n = 2 ** e0
        for a in range(1, n, 2):
            cases += 1
            sd = sign_direct(a, n)
            pred = -1 if (e0 >= 2 and a % 4 == 3) else 1
            if sd != pred:
                bad += 1
            # 商パリティ台帳: Σ_k φ(2^k)/ord_{2^k}(a) の偶奇
            # (a≡1 mod 4 → 奇 / e0≥2 かつ a≡3 mod 4 → 偶)
            s = 0
            for k in range(1, e0 + 1):
                s += phi(2 ** k) // mult_order(a, 2 ** k)
            spar = (0 if (e0 >= 2 and a % 4 == 3) else 1)
            if s % 2 != spar:
                bad += 1
    log(f"  twopower: e0=1..9 cases={cases} bad={bad}")
    return bad == 0, {"cases": cases, "bad": bad}


def check_translation_sign(nmax=80):
    bad = 0
    cases = 0
    odd_all_even = True
    for n in range(2, nmax + 1):
        for b in range(n):
            cases += 1
            sd = perm_sign([(x + b) % n for x in range(n)])
            pred = -1 if (n - gcd(b, n)) % 2 else 1
            if sd != pred:
                bad += 1
            if n % 2 == 1 and sd != 1:
                odd_all_even = False
    log(f"  translation_sign: N=2..{nmax} cases={cases} bad={bad} "
        f"odd_all_even={odd_all_even}")
    return bad == 0 and odd_all_even, {"cases": cases, "bad": bad}


def check_e_index(nmax=240):
    bad = 0
    cases = 0
    idx_hist = {}
    for n in range(3, nmax + 1):
        cases += 1
        U = units(n)
        E = e_set(n)
        if n % 2 == 1:
            sf = sf_kernel(n)
            # sf の各素因数 p について (a/p) = +1 なら E_N 予言
            E_pred = set()
            for a in U:
                v = 1
                for p, _ in factorize(sf):
                    v *= legendre(a % p, p)
                if v == 1:
                    E_pred.add(a)
            if E != E_pred:
                bad += 1
            if (E == set(U)) != is_square(n):
                bad += 1
            idx = len(U) // len(E)
            expect = 2 if sf > 1 else 1
            if idx != expect:
                bad += 1
            idx_hist[idx] = idx_hist.get(idx, 0) + 1
        elif n % 4 == 2:
            if E != set(U):
                bad += 1
        else:
            E_pred = set(a for a in U if a % 4 == 1)
            if E != E_pred:
                bad += 1
    log(f"  e_index: N=3..{nmax} cases={cases} bad={bad} "
        f"idx_hist={sorted(idx_hist.items())}")
    return bad == 0, {"cases": cases, "bad": bad,
                      "idx_hist": {str(k): v for k, v in idx_hist.items()}}


def altn_small_full(n):
    """N=3,5,7: A_N 全列挙でクラス構造を直接検証."""
    c = cycle_add(n)
    U = units(n)
    E = e_set(n)
    cls_c = set()
    cls_h = set()
    sw = list(range(n))
    sw[0], sw[1] = sw[1], sw[0]
    sw = tuple(sw)
    h2 = compose(compose(sw, c), inverse(sw))
    for pi in permutations(range(n)):
        if perm_sign(pi) != 1:
            continue
        ip = inverse(pi)
        cls_c.add(compose(compose(pi, c), ip))
        cls_h.add(compose(compose(pi, h2), ip))
    allfull = all_full_cycles(n)
    ok = True
    ok &= (len(cls_c) == factorial(n - 1) // 2)
    ok &= (len(cls_h) == factorial(n - 1) // 2)
    ok &= (cls_c.isdisjoint(cls_h))
    ok &= (cls_c | cls_h == allfull)
    ok &= (c in cls_c) and (h2 not in cls_c) and (h2 in cls_h)
    # power split
    for a in U:
        ca = pow_perm(c, a)
        inE = a in E
        if (ca in cls_c) != inE:
            ok = False
        if (ca in cls_h) == inE:
            ok = False
    # R 上軌道
    gens = a3_generators(n)
    orb = orbit_bfs(subgroup_key(c), gens)
    rsize = factorial(n) // (n * phi(n))
    expect_orbits = 2 // (len(U) // len(E))
    ok &= (len(orb) == rsize // expect_orbits)
    # |N_{A_N}(⟨c⟩)| = N·|E| (偶アフィン写像の直接計数)
    cnt = 0
    for a in U:
        for b in range(n):
            if perm_sign(affine(a, b, n)) == 1:
                cnt += 1
    ok &= (cnt == n * len(E))
    # c と c^a を結ぶ偶アフィンの存在 ⟺ a ∈ E
    for a in U:
        ex = any(perm_sign(affine(a, b, n)) == 1 for b in range(n))
        if ex != (a in E):
            ok = False
    log(f"  N={n}: |class(c)|={len(cls_c)} |class(h2)|={len(cls_h)} "
        f"#full={len(allfull)} orbits_R={expect_orbits} "
        f"|orb|={len(orb)}/{rsize} |N_A(c)|={n * len(E)} |E|={len(E)}/{len(U)} "
        f"ok={ok}")
    return ok, {"n": n, "orbits_R": expect_orbits,
                "n_full": len(allfull), "norm": n * len(E),
                "ratio": len(allfull) * n // (factorial(n) // 2)}


def altn_nine():
    """N=9: 軽量ルート (full cycle 全生成 + アフィン符号 + R-BFS)."""
    n = 9
    c = cycle_add(n)
    U = units(n)
    E = e_set(n)
    allfull = all_full_cycles(n)
    ok = (len(allfull) == factorial(n - 1))
    # power split: c^a ~_{A_9} c ⟺ a ∈ E (LEM-AFF + アフィン符号)
    for a in U:
        sa = sign_direct(a, n)
        for b in range(n):
            sb = perm_sign(affine(a, b, n))
            tb = perm_sign(affine(1, b, n))
            if sb != sa * tb:
                ok = False
        ex = any(perm_sign(affine(a, b, n)) == 1 for b in range(n))
        if ex != (a in E):
            ok = False
    # R-BFS: 軌道数 = 2 (平方)
    gens = a3_generators(n)
    orb1 = orbit_bfs(subgroup_key(c), gens)
    sw = list(range(n))
    sw[0], sw[1] = sw[1], sw[0]
    sw = tuple(sw)
    h2 = compose(compose(sw, c), inverse(sw))
    key_h2 = subgroup_key(h2)
    if is_square(n):
        ok &= (key_h2 not in orb1)
        orb2 = orbit_bfs(key_h2, gens)
        ok &= orb1.isdisjoint(orb2)
        rsize = factorial(n) // (n * phi(n))
        ok &= (len(orb1) + len(orb2) == rsize)
        norb = 2
        osz = (len(orb1), len(orb2))
    else:
        ok &= (key_h2 in orb1)
        norb = 1
        osz = (len(orb1),)
    # |N_{A_9}(⟨c⟩)| = 9·|E_9| = 54
    cnt = sum(1 for a in U for b in range(n)
              if perm_sign(affine(a, b, n)) == 1)
    ok &= (cnt == n * len(E))
    ok &= (n * len(E) == 54)
    ratio = len(allfull) // (factorial(n) // 2 // n)  # #full / (|A_9|/9)
    log(f"  N=9: #full={len(allfull)} orbits_R={norb} sizes={osz} "
        f"|N_A(c)|={cnt} |E_9|={len(E)} ratio={ratio} ok={ok}")
    return ok, {"n": 9, "n_full": len(allfull), "orbits_R": norb,
                "norm": cnt, "ratio": ratio}


def check_altn_structure():
    ok = True
    detail = []
    for n in (3, 5, 7):
        o, d = altn_small_full(n)
        ok &= o
        detail.append(d)
    o, d = altn_nine()
    ok &= o
    detail.append(d)
    # 奇 N ≤ 121: 偶アフィン計数 = N·|E_N|・Hol ≤ A_N ⟺ 平方
    bad = 0
    for n in range(3, 122, 2):
        U = units(n)
        E = e_set(n)
        cnt = sum(1 for a in U for b in range(n)
                  if perm_sign(affine(a, b, n)) == 1)
        if cnt != n * len(E):
            bad += 1
        allaff_even = all(sign_direct(a, n) == 1 for a in U)
        if allaff_even != is_square(n):
            bad += 1
    log(f"  altn_structure: odd N=3..121 affine-count bad={bad}")
    return ok and bad == 0, {"detail": detail, "affine_bad": bad}


def check_conj_completeness():
    bad = 0
    cases = 0
    for n in range(3, 8):
        c = cycle_add(n)
        U = units(n)
        aff = set(affine(a, b, n) for a in U for b in range(n))
        # N_{S_N}(⟨c⟩) == アフィン集合
        norm = set()
        for pi in permutations(range(n)):
            img = compose(compose(pi, c), inverse(pi))
            if img in set(pow_perm(c, k) for k in range(n)):
                norm.add(pi)
        cases += 1
        if norm != aff:
            bad += 1
        # 共役者集合 c→c^a == {m_{a,b}}
        cpow = {k: pow_perm(c, k) for k in range(n)}
        for a in U:
            conj = set()
            for pi in permutations(range(n)):
                if compose(compose(pi, c), inverse(pi)) == cpow[a]:
                    conj.add(pi)
            expect = set(affine(a, b, n) for b in range(n))
            cases += 1
            if conj != expect:
                bad += 1
    log(f"  conj_completeness: N=3..7 cases={cases} bad={bad}")
    return bad == 0, {"cases": cases, "bad": bad}


def check_k3260_regression():
    ok = True
    # E_N アンカー
    ok &= (e_set(5) == {1, 4})
    ok &= (e_set(7) == {1, 2, 4})
    ok &= (e_set(9) == {1, 2, 4, 5, 7, 8} == set(units(9)))
    ok &= (e_set(12) == {1, 5})
    ok &= (e_set(20) == {1, 9, 13, 17})
    ok &= (e_set(24) == {1, 5, 13, 17})
    # A_N アンカー (K3260: A_5/A_7 1軌道・A_9 2軌道・|N| 10/21/54・ratio 2)
    _, d3 = altn_small_full(3)
    _, d5 = altn_small_full(5)
    _, d7 = altn_small_full(7)
    _, d9 = altn_nine()
    ok &= (d5["orbits_R"] == 1 and d5["norm"] == 10 and d5["ratio"] == 2)
    ok &= (d7["orbits_R"] == 1 and d7["norm"] == 21 and d7["ratio"] == 2)
    ok &= (d9["orbits_R"] == 2 and d9["norm"] == 54 and d9["ratio"] == 2
           and d9["n_full"] == 40320)
    # trade-off 表: 奇 N 3..49: [U:E] = 2 ⟺ 非平方・#orbits = 2/[U:E]
    tb = 0
    for n in range(3, 50, 2):
        U = units(n)
        E = e_set(n)
        idx = len(U) // len(E)
        if idx != (2 if sf_kernel(n) > 1 else 1):
            tb += 1
        if 2 // idx != (2 if is_square(n) else 1):
            tb += 1
    ok &= (tb == 0)
    # COR-ALTN-LB: 奇非平方 N ≤ 49: G = {m_{a,b}: a∈E_N} ≤ A_N に対し
    # #full(G) ≥ 2|G|/N・#full·N ≡ 0 (mod |G|) (THM-COUNT 整合)
    lb_bad = 0
    ratios = {}
    for n in range(3, 50, 2):
        U = units(n)
        E = e_set(n)
        G = [affine(a, b, n) for a in sorted(E) for b in range(n)]
        nfull = sum(1 for g in G if is_full(g))
        ratios[n] = nfull * n // len(G) if len(G) else 0
        if not is_square(n):
            if nfull * n < 2 * len(G):
                lb_bad += 1
        if (nfull * n) % len(G) != 0:
            lb_bad += 1
    ok &= (lb_bad == 0)
    log(f"  k3260_regression: E-anchors ok={ok} tradeoff_bad={tb} "
        f"lb_bad={lb_bad}")
    log(f"  altn_lb ratios (odd N<=49): {dict(sorted(ratios.items()))}")
    return ok, {"tradeoff_bad": tb, "lb_bad": lb_bad,
                "ratios": {str(k): v for k, v in sorted(ratios.items())}}


def main():
    t0 = time.time()
    log("lerch_sign_verify.py — K3261 LERCH-SIGN")
    log(f"python={sys.version.split()[0]}")
    results = {}
    allpass = True
    for name, fn in [
        ("three_routes", lambda: check_three_routes()),
        ("quotient_parity", check_quotient_parity),
        ("twopower", check_twopower),
        ("translation_sign", lambda: check_translation_sign()),
        ("e_index", lambda: check_e_index()),
        ("altn_structure", check_altn_structure),
        ("conj_completeness", check_conj_completeness),
        ("k3260_regression", check_k3260_regression),
    ]:
        ok, detail = fn()
        results[name] = {"pass": bool(ok), "detail": detail}
        allpass &= bool(ok)
        log(f"[{'PASS' if ok else 'FAIL'}] {name}")
    elapsed = time.time() - t0
    log(f"ALL {'PASS' if allpass else 'FAIL'}")
    print(f"elapsed={elapsed:.1f}s")
    out = {
        "kit": "lerch-sign-1315z-20261225",
        "k_item": "K3261-lerch-sign",
        "meta": {"checks": len(results), "all_pass": bool(allpass),
                 "elapsed_sec": round(elapsed, 3),
                 "deterministic": True,
                 "note_nondet": "meta.elapsed_sec is the only nondeterministic field"},
        "checks": results,
    }
    with open("lerch_sign_verify.json", "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    with open("lerch_sign_verify.log", "w") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    return 0 if allpass else 1


if __name__ == "__main__":
    sys.exit(main())
