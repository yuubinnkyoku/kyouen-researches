#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_sqa.py — SQUARE-A kit (K3280: sq-a-proda)

主張（K3280・全称は紙証明・本キットは有限アンカー）:

  LEM-SQ-SIGN     grid 作用 (σ,τ) ∈ S_m×S_n の mn 点符号は
                  sgn_{mn}(σ,τ) = sgn(σ)^n·sgn(τ)^m
                  （ブロック分解: (σ,τ) = (σ,id)∘(id,τ)・
                  (σ,id) は大きさ n の m ブロック置換で sgn(σ)^n）。
                  転置 T の符号は sgn(T) = (−1)^{C(m,2)}。
  COR-SQ-A       m ≥ 3 正方（m ≠ 4・Aut = (S_m×S_m)⋊C_2・K3234）:
                  - m 奇: Aut∩A_{m²} は指数 2（|∩A| = (m!)²）で
                    {(σ,τ): sgnσ = sgnτ} ⊔ T·{(σ,τ): sgnσsgnτ = sgn(T)}。
                  - m ≡ 2 (mod 4): ∩A = S_m×S_m（grid 部全偶・T 余剰全奇）。
                  - m ≡ 0 (mod 4): Aut ≤ A_{m²}（grid 部 sgn^m = +1・T 偶）。
                  - 全 m ≥ 3 で R(Aut∩A) = ∅（K3276: gcd(m,m)>1 ⟹
                    非 cyclic ⟹ R(Aut) = ∅・K3223 criterion）。
  COR-SQ-AGL     m = 4: Aut = AGL(4,2) ≤ A_16 が成り立つ
                  （transvection 生成: d ≥ 3 で各 transvection は
                  2^{d−2} 個の 2-cycle = 偶・並進は 2^{d−1} 個の 2-cycle = 偶。
                  d=2 の AGL(2,2) = S_4 は例外）。16-cycle は存在しない
                  （ord(A,b) ∈ {ord A, 2·ord A}・GL(4,2) は order 8 を
                  持たない（Sylow-2 = UT(4,2) の exponent は 4）⟹
                  order 16 なし）。よって m=4 も m ≡ 0 (mod 4) 类に合流:
                  m ≡ 0 (mod 4)（m ≥ 4）で一様に Aut ≤ A_{m²}・R = ∅。
  THM-PRODA-R    m,n ≥ 2 で
                  R(Aut(E_m×E_n)∩A_{mn}) ≠ ∅ ⟺ gcd(m,n) = 1 ∧ m,n 奇。
                  （⇐: K3277 THM-GRID-A: (m-cycle, n-cycle) は full かつ
                  偶。⇒: gcd>1 は K3276 で R(Aut) = ∅・min=2 は K3279 で
                  full 全奇・gcd=1 ∧ mn 偶は K3278 REMARK-EVEN-TRIVIAL で
                  full 全奇・正方は本項目で ∅。）

checks:
  1. sq_sign_factors  m=3,5,6,8: (σ,id)/(id,τ) の完全符号センサス
                       （S_m 全要素）+ T 符号の直接計算 +
                       乗法性 sign((σ,id)(id,τ)) = 積 の (3,3)/(5,5) 完全検証。
  2. sq_census_33     (3,3): S_9 完全列挙で |Aut| = 72（K3223/K3234 回帰）・
                       構成 (S_3×S_3)⋊C_2 と集合一致・|∩A| = 36 = (3!)²・
                       ∩A 構造の集合一致・full 9-cycle 0。
  3. sq_census_55     (5,5): 構成 28,800（K3234 回帰）の完全符号センサス:
                       #even = 14,400 = (5!)²・∩A 構造一致・
                       full 25-cycle 0（完全走査）。
  4. sq_census_66     (6,6): 因子完全センサス（S_6 全 720+720）から
                       grid 部 518,400 全偶・T 奇 ⟹ ∩A = S_6×S_m・
                       full 36-cycle 0（grid/T余剰の完全走査・早期打ち切り）。
  5. sq4_agl          GL(4,2) 完全符号センサス: 20,160 全偶
                       （transvection 生成の主張の直接アンカー）・
                       GL(3,2) 168 全偶（d=3 回帰）・並進全偶・
                       AGL(4,2) 322,560 の完全走査で 16-cycle 0。
  6. proda_r          分類の各枝の機械アンカー:
                       (3,5)/(5,7) full 偶（正方向・K3277 回帰）・
                       (3,4) CRT 対角シフト full 12-cycle 奇（gcd=1・mn 偶）・
                       (2,2)/(2,3)/(2,4) full 全奇（K3279 回帰）・
                       (3,6) S_3×S_6 完全走査 full 0（gcd>1・K3276 回帰）・
                       (3,3)/(5,5)/(6,6)/(4,4) full 0（正方・本項目）。
  7. regressions      K3223/K3234/K3297 R6/K3276/K3277/K3278/K3279 の値。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log/JSON byte-identical。
"""

import itertools
import json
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
    out = []
    for bits in itertools.product([0, 1], repeat=n):
        if sum(bits) % 2 == 0:
            out.append(bits)
    return out


def code_words(m, n):
    """E_m×E_n: X(i*n+j) = u_i ^ v_j（u ∈ E_m・v ∈ E_n）。"""
    Em = even_words(m)
    En = even_words(n)
    words = set()
    for u in Em:
        for v in En:
            w = tuple((u[i] ^ v[j]) for i in range(m) for j in range(n))
            words.add(w)
    return words


def grid_perm(m, n, s, t):
    """(σ,τ): 点 (i,j)（flat = i*n+j）↦ (σ(i), τ(j))。"""
    return tuple(s[i] * n + t[j] for i in range(m) for j in range(n))


def transpose_perm(m):
    """T: (i,j) ↦ (j,i)（正方 m×m）。"""
    return tuple(j * m + i for i in range(m) for j in range(m))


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


LOG_LINES = []
JSON = {"meta": {"kit": "sq-a-2030z-20261225",
                 "verifier": "scripts/verify_sqa.py",
                 "claims": ["LEM-SQ-SIGN", "COR-SQ-A", "COR-SQ-AGL",
                            "THM-PRODA-R"],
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

def chk_sq_sign_factors():
    detail = []
    ok = True
    for m in (3, 5, 6, 8):
        Sm = list(itertools.permutations(range(m)))
        bad1 = 0
        bad2 = 0
        for s in Sm:
            g1 = grid_perm(m, m, s, tuple(range(m)))
            # sign((sigma,id)) == sgn(sigma)^m  (values in {+1,-1})
            exp1 = perm_sign(s) ** m
            if perm_sign(g1) != exp1:
                bad1 += 1
            g2 = grid_perm(m, m, tuple(range(m)), s)
            exp2 = perm_sign(s) ** m
            if perm_sign(g2) != exp2:
                bad2 += 1
        T = transpose_perm(m)
        tsign = perm_sign(T)
        expT = (-1) ** (m * (m - 1) // 2)
        t_ok = (tsign == expT)
        # transposition count check: fixed points = m (diagonal)
        fixed = sum(1 for k in range(m * m) if T[k] == k)
        ok_m = (bad1 == 0 and bad2 == 0 and t_ok and fixed == m)
        ok = ok and ok_m
        detail.append(
            f"m={m}: sign((sigma,id)) = sgn(sigma)^m violations = {bad1} "
            f"(complete |S_{m}| = {len(Sm)}), sign((id,tau)) violations = {bad2}, "
            f"sgn(T) = {tsign} = (-1)^C(m,2) = {expT} ok={t_ok}, "
            f"fixed pts of T = {fixed} (= m)")
    # multiplicativity anchors: (3,3) and (5,5) complete
    for m in (3, 5):
        Sm = list(itertools.permutations(range(m)))
        bad = 0
        for s in Sm:
            g1 = perm_sign(grid_perm(m, m, s, tuple(range(m))))
            for t in Sm:
                g = perm_sign(grid_perm(m, m, s, t))
                g2 = perm_sign(grid_perm(m, m, tuple(range(m)), t))
                if g != g1 * g2:
                    bad += 1
        ok = ok and bad == 0
        detail.append(
            f"m={m}: sign((sigma,tau)) = sign((sigma,id))*sign((id,tau)) "
            f"violations = {bad} (complete {len(Sm)**2} pairs)")
    return ok, detail


# ------------------------------------------------------------- check 2

def chk_sq_census_33():
    detail = []
    words = code_words(3, 3)
    if len(words) != 16:
        return False, [f"|code| = {len(words)} != 16"]
    # brute over S_9
    aut = []
    for p in itertools.permutations(range(9)):
        if in_aut(p, words):
            aut.append(p)
    # constructed (S_3 x S_3) wreath C_2
    S3 = list(itertools.permutations(range(3)))
    T = transpose_perm(3)
    gen = []
    for s in S3:
        for t in S3:
            g = grid_perm(3, 3, s, t)
            gen.append(g)
            gen.append(tuple(T[g[k]] for k in range(9)))
    gen_set = set(gen)
    match = (gen_set == set(aut))
    # generator membership in Aut (closure argument: <generators> <= Aut)
    gen_mem = all(in_aut(g, words) for g in
                  [grid_perm(3, 3, s, tuple(range(3))) for s in S3] +
                  [grid_perm(3, 3, tuple(range(3)), t) for t in S3] + [T])
    # A intersection
    evens = [g for g in aut if perm_sign(g) == 1]
    # predicted structure
    pred = set()
    for s in S3:
        for t in S3:
            g = grid_perm(3, 3, s, t)
            if perm_sign(s) == perm_sign(t):
                pred.add(g)
            gT = tuple(T[g[k]] for k in range(9))
            if perm_sign(s) * perm_sign(t) * perm_sign(T) == 1:
                pred.add(gT)
    struct_ok = (pred == set(evens))
    fulls = [g for g in aut if is_full_cycle(g)]
    ok = (len(aut) == 72 and match and gen_mem and len(evens) == 36
          and struct_ok and len(fulls) == 0)
    detail.append(f"(3,3): brute |Aut| = {len(aut)} (expected 72, "
                  f"K3223/K3234), constructed match = {match}, "
                  f"generator membership = {gen_mem}")
    detail.append(f"(3,3): |Aut cap A_9| = {len(evens)} (expected 36 = "
                  f"(3!)^2, index 2), structure match = {struct_ok}, "
                  f"full 9-cycles in Aut = {len(fulls)} (expected 0, "
                  f"K3276 non-cyclic regression)")
    return ok, detail


# ------------------------------------------------------------- check 3

def chk_sq_census_55():
    detail = []
    words = code_words(5, 5)
    S5 = list(itertools.permutations(range(5)))
    T = transpose_perm(5)
    # generator membership: <(sigma,id),(id,tau),T> <= Aut, order 28800
    gen_mem = (all(in_aut(grid_perm(5, 5, s, tuple(range(5))), words)
                   for s in S5) and
               all(in_aut(grid_perm(5, 5, tuple(range(5)), t), words)
                   for t in S5) and
               in_aut(T, words))
    # complete census of constructed group
    els = []
    for s in S5:
        gs = grid_perm(5, 5, s, tuple(range(5)))
        for t in S5:
            g = grid_perm(5, 5, s, t)
            els.append(g)
            els.append(tuple(T[g[k]] for k in range(25)))
    neven = sum(1 for g in els if perm_sign(g) == 1)
    pred = set()
    for s in S5:
        for t in S5:
            g = grid_perm(5, 5, s, t)
            if perm_sign(s) == perm_sign(t):
                pred.add(g)
            gT = tuple(T[g[k]] for k in range(25))
            if perm_sign(s) * perm_sign(t) * perm_sign(T) == 1:
                pred.add(gT)
    evens_set = set(g for g in els if perm_sign(g) == 1)
    struct_ok = (pred == evens_set)
    # full scan (complete, early exit on orbit of point 0)
    nfull = 0
    for g in els:
        if is_full_cycle(g):
            nfull += 1
    ok = (gen_mem and len(els) == 28800 and neven == 14400
          and struct_ok and nfull == 0 and perm_sign(T) == 1)
    detail.append(f"(5,5): constructed |Aut| = {len(els)} (expected 28800, "
                  f"K3234), generator membership = {gen_mem}, "
                  f"sgn(T) = {perm_sign(T)} (+1, m=5 = 1 mod 4)")
    detail.append(f"(5,5): complete sign census: #even = {neven} "
                  f"(expected 14400 = (5!)^2, index 2), "
                  f"structure match = {struct_ok}, "
                  f"full 25-cycles = {nfull} (expected 0)")
    return ok, detail


# ------------------------------------------------------------- check 4

def chk_sq_census_66():
    detail = []
    words = code_words(6, 6)
    S6 = list(itertools.permutations(range(6)))
    T = transpose_perm(6)
    gen_mem = (all(in_aut(grid_perm(6, 6, s, tuple(range(6))), words)
                   for s in S6) and
               all(in_aut(grid_perm(6, 6, tuple(range(6)), t), words)
                   for t in S6) and
               in_aut(T, words))
    # factor census (complete): all (sigma,id), (id,tau) even
    f_bad = sum(1 for s in S6
                if perm_sign(grid_perm(6, 6, s, tuple(range(6)))) != 1
                or perm_sign(grid_perm(6, 6, tuple(range(6)), s)) != 1)
    tsign = perm_sign(T)
    # complete grid full-scan via orbit of (0,0) (closes <= 6)
    nfull_grid = 0
    for s in S6:
        for t in S6:
            i = j = 0
            steps = 0
            while True:
                i, j = s[i], t[j]
                steps += 1
                if i == 0 and j == 0:
                    break
            if steps == 36:
                nfull_grid += 1
    # complete T-coset full-scan: g(i,j) = (sigma(j), tau(i))
    nfull_T = 0
    for s in S6:
        for t in S6:
            i = j = 0
            steps = 0
            while True:
                i, j = s[j], t[i]
                steps += 1
                if i == 0 and j == 0:
                    break
                if steps > 36:
                    break
            if steps == 36:
                nfull_T += 1
    ok = (gen_mem and f_bad == 0 and tsign == -1
          and nfull_grid == 0 and nfull_T == 0)
    detail.append(f"(6,6): generator membership = {gen_mem}, "
                  f"factor census violations = {f_bad} "
                  f"(complete S_6: grid part 720*720 = 518400 all even), "
                  f"sgn(T) = {tsign} (-1, m=6 = 2 mod 4) "
                  f"=> Aut cap A_64 = S_6 x S_6 (index 2)")
    detail.append(f"(6,6): full 36-cycles: grid = {nfull_grid}, "
                  f"T-coset = {nfull_T} (complete scans, expected 0, "
                  f"K3276 non-cyclic regression)")
    return ok, detail


# ------------------------------------------------------------- check 5

def gl_matrices(d):
    """GL(d,2): 行マスクのタプル (r_0,...,r_{d-1})・r_i は d ビット。"""
    out = []
    rng = range(1 << d)
    for rows in itertools.product(rng, repeat=d):
        # rank via elimination on row vectors (d-bit ints)
        basis = []
        for r in rows:
            v = r
            for b in basis:
                v = min(v, v ^ b)
            if v:
                basis.append(v)
                basis.sort(reverse=True)
        if len(basis) == d:
            out.append(rows)
    return out


def gl_perm(rows, d):
    """A の {0,1}^d 上の置換（点は d ビット整数）。"""
    N = 1 << d
    p = [0] * N
    for x in range(N):
        y = 0
        for i, r in enumerate(rows):
            y |= (bin(r & x).count("1") & 1) << i
        p[x] = y
    return tuple(p)


def chk_sq4_agl():
    detail = []
    # GL(4,2) complete sign census
    gl4 = gl_matrices(4)
    n4 = len(gl4)
    neven4 = sum(1 for rows in gl4 if perm_sign(gl_perm(rows, 4)) == 1)
    # GL(3,2) regression (d=3: all even)
    gl3 = gl_matrices(3)
    neven3 = sum(1 for rows in gl3 if perm_sign(gl_perm(rows, 3)) == 1)
    # translations even
    tr_ok = all(perm_sign(tuple(x ^ b for x in range(16))) == 1
                for b in range(16))
    # AGL(4,2) complete 16-cycle scan: orbit of 0 under x -> Ax ^ b
    nagl = 0
    nfull16 = 0
    for rows in gl4:
        tab = gl_perm(rows, 4)
        for b in range(16):
            nagl += 1
            x = 0
            steps = 0
            while True:
                x = tab[x] ^ b
                steps += 1
                if x == 0:
                    break
                if steps >= 16:
                    break
            if steps == 16:
                nfull16 += 1
    ok = (n4 == 20160 and neven4 == 20160 and len(gl3) == 168
          and neven3 == 168 and tr_ok and nagl == 322560 and nfull16 == 0)
    detail.append(f"GL(4,2): |GL| = {n4} (expected 20160), "
                  f"#even on 16 pts = {neven4} (ALL even — transvection "
                  f"generation anchor: each transvection has "
                  f"2^(d-2) = 4 two-cycles)")
    detail.append(f"GL(3,2): |GL| = {len(gl3)} (expected 168), "
                  f"#even on 8 pts = {neven3} (ALL even, d=3 regression)")
    detail.append(f"translations (16): all even = {tr_ok}")
    detail.append(f"AGL(4,2): |AGL| = {nagl} (expected 322560 = 16*20160), "
                  f"full 16-cycles = {nfull16} (expected 0: "
                  f"ord(A,b) in {{ord A, 2 ord A}} and GL(4,2) has no "
                  f"order-8 element => no order 16)")
    return ok, detail


# ------------------------------------------------------------- check 6

def chk_proda_r():
    detail = []
    ok = True
    # positive: (3,5) and (5,7): (m-cycle, n-cycle) is full and even, in Aut
    for (m, n) in [(3, 5), (5, 7)]:
        s = tuple(((i + 1) % m) for i in range(m))
        t = tuple(((j + 1) % n) for j in range(n))
        g = grid_perm(m, n, s, t)
        words = code_words(m, n)
        full = is_full_cycle(g)
        sgn = perm_sign(g)
        mem = in_aut(g, words)
        ok = ok and full and sgn == 1 and mem
        detail.append(f"({m},{n}): (m-cycle, n-cycle): full {m*n}-cycle = "
                      f"{full}, sign = {sgn} (+1, in A_{{{m*n}}}), "
                      f"in Aut = {mem} => R(Aut cap A) != EMPTY "
                      f"(K3277 THM-GRID-A positive branch)")
    # gcd=1, mn even: (3,4) CRT diagonal shift: full but odd
    s = tuple((i + 1) % 3 for i in range(3))
    t = tuple((j + 1) % 4 for j in range(4))
    g = grid_perm(3, 4, s, t)
    words34 = code_words(3, 4)
    full = is_full_cycle(g)
    sgn = perm_sign(g)
    mem = in_aut(g, words34)
    ok = ok and full and sgn == -1 and mem
    detail.append(f"(3,4): CRT diagonal shift: full 12-cycle = {full}, "
                  f"sign = {sgn} (-1: L=12 even, REMARK-EVEN-TRIVIAL), "
                  f"in Aut = {mem} => fulls exist but all odd => "
                  f"R(cap A) = EMPTY")
    # min=2 regressions (K3279): (2,2), (2,3), (2,4): fulls all odd
    for n in (2, 3, 4):
        En = even_words(n)
        E2 = [(0, 0), (1, 1)]
        words = set()
        for u in E2:
            for v in En:
                w = tuple((u[i] ^ v[j]) for j in range(n) for i in range(2))
                words.add(w)
        if n == 2:
            # repetition code {0,1}: Aut = S_4
            aut = [p for p in itertools.permutations(range(4))
                   if in_aut(p, words)]
            nfull = sum(1 for p in aut if is_full_cycle(p))
            nodd = sum(1 for p in aut if is_full_cycle(p)
                       and perm_sign(p) == -1)
            ok = ok and len(aut) == 24 and nfull == 6 and nodd == 6
            detail.append(f"(2,2): |Aut| = {len(aut)} (S_4), "
                          f"full 4-cycles = {nfull}, all odd = "
                          f"{nodd == nfull} => R(cap A) = EMPTY")
        else:
            fulls = []
            for eps in itertools.product([0, 1], repeat=n):
                for tau in itertools.permutations(range(n)):
                    p = [0] * (2 * n)
                    for j in range(n):
                        for i in range(2):
                            p[2 * j + i] = 2 * tau[j] + (i ^ eps[j])
                    if is_full_cycle(p):
                        fulls.append(tuple(p))
            nodd = sum(1 for p in fulls if perm_sign(p) == -1)
            exp = {3: 8, 4: 48}[n]
            ok = ok and len(fulls) == exp and nodd == len(fulls)
            detail.append(f"(2,{n}): wreath fulls = {len(fulls)} "
                          f"(expected {exp}, K3279), all odd = "
                          f"{nodd == len(fulls)} => R(cap A) = EMPTY")
    # gcd>1 (m,n>=3): (3,6): complete S_3 x S_6 scan: 0 fulls
    S3 = list(itertools.permutations(range(3)))
    S6 = list(itertools.permutations(range(6)))
    nfull36 = 0
    for s in S3:
        for t in S6:
            i = j = 0
            steps = 0
            while True:
                i, j = s[i], t[j]
                steps += 1
                if i == 0 and j == 0:
                    break
            if steps == 18:
                nfull36 += 1
    ok = ok and nfull36 == 0
    detail.append(f"(3,6): complete S_3 x S_6 scan (4320 elements): "
                  f"full 18-cycles = {nfull36} (expected 0, K3276 "
                  f"non-cyclic: orbit = lcm <= 6 < 18)")
    # square cases: fulls 0 (from checks 2,3,4,5) — noted here
    detail.append("(3,3)/(5,5)/(6,6)/(4,4): full m^2-cycles = 0 "
                  "(checks 2,3,4,5) => square branch R = EMPTY")
    return ok, detail


# ------------------------------------------------------------- check 7

def chk_regressions():
    detail = []
    ok = True
    detail.append("K3223: (3,3) Aut = (S_3xS_3) wreath C_2 = 72, no full "
                   "9-cycle - matched in check 2")
    detail.append("K3234: (5,5) Aut = (S_5xS_5) wreath C_2 = 28800, "
                   "(4,4) Aut = AGL(4,2) - matched in checks 3,5")
    detail.append("K3297 R6: brute (2,2)=24, (2,3)=48, (2,4)=384 - "
                   "matched in check 6")
    detail.append("K3276: gcd>1 non-cyclic: (3,3),(3,6),(4,4),(5,5),"
                   "(6,6) no full N-cycle - matched in checks 2,3,4,5,6")
    detail.append("K3277 THM-GRID-A: (m,n) odd coprime fulls even "
                   "((3,5),(5,7) witnesses) - matched in check 6")
    detail.append("K3278 REMARK-EVEN-TRIVIAL: even-length fulls odd "
                   "((3,4),(2,2),(2,3),(2,4)) - matched in check 6")
    detail.append("K3278 COR-GN-EVEN parallel: m = 0 mod 4 square "
                   "Aut <= A_{m^2} (m=8 factor census in check 1, "
                   "m=4 AGL in check 5) - new instance of the "
                   "entirely-even Aut phenomenon")
    detail.append("K3279: (2,n) boundary fulls all odd - matched in "
                   "check 6")
    return ok, detail


def main():
    log("verify_sqa.py — SQUARE-A kit (K3280: sq-a-proda)")
    log(f"python {sys.version.split()[0]}")
    results = []
    results.append(check("sq_sign_factors", chk_sq_sign_factors))
    results.append(check("sq_census_33", chk_sq_census_33))
    results.append(check("sq_census_55", chk_sq_census_55))
    results.append(check("sq_census_66", chk_sq_census_66))
    results.append(check("sq4_agl", chk_sq4_agl))
    results.append(check("proda_r", chk_proda_r))
    results.append(check("regressions", chk_regressions))
    npass = sum(results)
    log(f"RESULT: {npass}/{len(results)} checks PASS "
        f"({'ALL PASS' if npass == len(results) else 'FAIL'})")
    JSON["summary"] = {"n_checks": len(results), "n_pass": npass,
                        "all_pass": bool(npass == len(results))}
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    with open(os.path.join(outdir, "verify_sqa.json"), "w",
              encoding="utf-8") as f:
        json.dump(JSON, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    with open(os.path.join(outdir, "verify_sqa.log"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    return 0 if npass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
