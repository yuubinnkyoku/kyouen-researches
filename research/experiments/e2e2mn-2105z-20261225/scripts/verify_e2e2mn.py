#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_e2e2mn.py — K3286 E2E2MN 検証器 (stdlib のみ・決定的)

主張 (K3286・claim 2026-12-25 2105z):
1. THM-E2E2MN (全称・証明つき): E_2×E_2×E_m×E_n (積符号・k=4・4mn 点・
   m,n ≥ 3) について
   - **細胞正準性**: 全符号語は 4 点細胞 {(i,i',j,k)} 上定数
     (E_2 = {00,11} の値は i 非依存) であり、「全符号語で等値」同値類
     (= Aut 不変系) は細胞とちょうど一致する (e_j + e_{j''} による分離)。
   - よって **Aut = S_4 ≀ Aut(Q')** (Q' = 細胞符号 = k=3 THM-E2MN と同一
     の商符号: 両奇なら Q_{m,n}・それ以外は E_m×E_n+⟨1⟩ = E_m×E_n)。
     |Aut| = 24^{mn}·|Aut(Q')|。
   - **full 4mn-cycle (下側 G wreath)**: π = (σ_c, τ) が single 4mn-cycle
     ⟺ τ ∈ Aut(Q') が single mn-cycle ∧ 輪積 P = σ_{τ^{mn−1}(0)}∘⋯∘σ_0
     が 4-cycle。#full = 6·24^{mn−1}·ν (ν = Aut(Q') 内 mn-cycle 数)・
     共役類 ⟷ Aut(Q') 内 mn-cycle の共役類・C(c) = ⟨c⟩ (|C| = 4mn)。
   - **cyclic ⟺ gcd(m,n) = 1** (m,n ≥ 3): K3223 criterion (cyclic ⟺
     Aut ∋ full cycle) + K3234/K3276 THM-GCD-NONCYC より
     ν > 0 ⟺ gcd = 1。gcd=1・m≠n・4 ∉ {m,n}:
     **#full = 6·24^{mn−1}·(m−1)!(n−1)! = |Aut|/(4mn) 単一類**。
     4 ∈ {m,n} は K3275 Aut(E_4×E_n) = H_n の ν = 3(k−1)!·4^k/2 で置換。
     full は偶長 single cycle なので全て奇置換 → R(Aut∩A_{4mn}) = ∅
     (THM-PRODA-R の E_2² 族拡張: N = 4mn 偶なので A 内生存なし)。
2. 検証 (決定的・有限):
   - check_prodcode: 3 ≤ m ≤ n ≤ 8 全 21 ケース: 次元公式
     dim = m+n−1−[m 偶]−[n 偶] (ガウス消去ランク)・細胞正準性
     (等値類 = 4 点細胞)・細胞符号 = ⟨1⟩+E_m×E_n・
     重量分布 hist_4fold[4w] = hist_Q'[w] (全語列挙)。
   - check_k3reg: E_2×E_m×E_n (k=3) の 2 点細胞と同一の商 Q' を回帰
     (K3281 THM-E2MN 構造との整合)。
   - check_autgens: S_4≀Aut(Q') 生成元 (細胞内 S_4・行/列置換・m=n 交換)
     が積符号を保存することを基底所属で機械検査 (4 ∈ {m,n} は
     S_m×S_n 部分のみ)。細胞レベル Aut(Q') の全数探索 ((3,3): S_9 全列挙
     → |Aut(Q_{3,3})| = 72 = (S_3×S_3)⋊C_2)。
   - check_wreath_census: S_4≀G 完全センサス (G = C_2/C_3/S_3 (nc≤3)・
     V_4/C_4/D_4/A_4/S_4 (nc=4)・最大 7,962,624 元): full 4·nc-cycle を
     全列挙し #full = ν_G·6·24^{nc−1}・全奇・類構造 (κ_G クラス・
     類サイズ = |S_4≀G|/(4·nc)) を直接検証。
     (4,3)/(4,4) センサスは K3284 WREATH-FULL アンカー
     (6912 / 497664) と一致する回帰でもある。
   - check_nu: S_m×S_n (グリッド作用) の mn-cycle 数を直接数え上げ
     (3 ≤ m ≤ n ≤ 6): (m−1)!(n−1)!·[gcd=1] を検証。
   - check_arith: coprime バッテリーで #full = |Aut|/(4mn) の算術恒等式。

エピステミック状態: m,n ≥ 3 の k=4 E_2² 積符号族の Aut 分類と cyclicity
は本項目で完結 (境界 m or n = 2 (E_2³×E_n 族) は未着手)。11×11 空盤の
勝敗 UNKNOWN は不変・verdicts 不消費。
"""

import json
import os
import sys
import time
from itertools import permutations

T0 = time.time()
LOG = []


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------------- F_2 行空間 (ビットマスク語・ガウス消去) ----------------
def rank_f2(words):
    basis = []
    for w in words:
        for b in basis:
            w = min(w, w ^ b)
        if w:
            basis.append(w)
            basis.sort(reverse=True)
    return len(basis)


def echelon(words):
    basis = []
    for w in words:
        for b in basis:
            w = min(w, w ^ b)
        if w:
            basis.append(w)
            basis.sort(reverse=True)
    return basis


def in_span(ech, w):
    for b in ech:
        w = min(w, w ^ b)
    return w == 0


# ---------------- 積符号 E_2×E_2×E_m×E_n ----------------
def point(i, i2, j, k, m, n):
    return ((i * 2 + i2) * m + j) * n + k


def prod4_basis(m, n):
    """4mn 点・基底 [one, u_1..u_{m−1}, v_1..v_{n−1}] (u_j = 行 0,j 全細胞・
    v_k = 列 0,k 全細胞・one = 全 1)。E_2 因子の寄与は全 1 語のみ。"""
    N4 = 4 * m * n
    one = (1 << N4) - 1
    basis = [one]
    for j in range(1, m):
        w = 0
        for jj in range(m):
            if jj in (0, j):
                for kk in range(n):
                    for ii in range(4):
                        w |= 1 << point(ii // 2, ii % 2, jj, kk, m, n)
        basis.append(w)
    for k in range(1, n):
        w = 0
        for kk in range(n):
            if kk in (0, k):
                for jj in range(m):
                    for ii in range(4):
                        w |= 1 << point(ii // 2, ii % 2, jj, kk, m, n)
        basis.append(w)
    return basis


def prod3_basis(m, n):
    """E_2×E_m×E_n (k=3)・2mn 点・[one, u_j, v_k]。"""
    N3 = 2 * m * n

    def p3(i, j, k):
        return (i * m + j) * n + k

    one = (1 << N3) - 1
    basis = [one]
    for j in range(1, m):
        w = 0
        for jj in range(m):
            if jj in (0, j):
                for kk in range(n):
                    w |= 1 << p3(0, jj, kk)
                    w |= 1 << p3(1, jj, kk)
        basis.append(w)
    for k in range(1, n):
        w = 0
        for kk in range(n):
            if kk in (0, k):
                for jj in range(m):
                    w |= 1 << p3(0, jj, kk)
                    w |= 1 << p3(1, jj, kk)
        basis.append(w)
    return basis


def eq_classes(basis, npts):
    """「全符号語で等値」同値類: 各点の基底値シグネチャで分類。"""
    sig = [0] * npts
    for bi, b in enumerate(basis):
        for p in range(npts):
            if (b >> p) & 1:
                sig[p] |= 1 << bi
    groups = {}
    for p in range(npts):
        groups.setdefault(sig[p], []).append(p)
    return sorted(sorted(g) for g in groups.values())


def cells4(m, n):
    out = []
    for j in range(m):
        for k in range(n):
            out.append(sorted(point(ii // 2, ii % 2, j, k, m, n)
                              for ii in range(4)))
    return sorted(out)


def cells3(m, n):
    out = []
    for j in range(m):
        for k in range(n):
            out.append(sorted([((0 * m + j) * n + k),
                               ((1 * m + j) * n + k)]))
    return sorted(out)


def qp_basis(m, n):
    """細胞符号 Q' の基底 (mn 点): [one, r_j, s_k]。"""
    one = (1 << (m * n)) - 1
    basis = [one]
    for j in range(1, m):
        w = 0
        for jj in (0, j):
            for kk in range(n):
                w |= 1 << (jj * n + kk)
        basis.append(w)
    for k in range(1, n):
        w = 0
        for kk in (0, k):
            for jj in range(m):
                w |= 1 << (jj * n + kk)
        basis.append(w)
    return basis


def emn_basis(m, n):
    """E_m×E_n (emxen 流): [u_a (a=1..m−1), v_b (b=1..n−1)]。"""
    basis = []
    for a in range(1, m):
        w = 0
        for kk in range(n):
            w |= 1 << (0 * n + kk)
            w |= 1 << (a * n + kk)
        basis.append(w)
    for b in range(1, n):
        w = 0
        for jj in range(m):
            w |= 1 << (jj * n + 0)
            w |= 1 << (jj * n + b)
        basis.append(w)
    return basis


def gray_hist(basis, npts):
    k = len(basis)
    hist = [0] * (npts + 1)
    word = 0
    hist[0] = 1
    prev = 0
    for i in range(1, 1 << k):
        gi = i ^ (i >> 1)
        d = gi ^ prev
        word ^= basis[d.bit_length() - 1]
        hist[word.bit_count()] += 1
        prev = gi
    return hist


# ---------------- check 1: prodcode ----------------
BATTERY = [(m, n) for m in range(3, 9) for n in range(m, 9)]


def check_prodcode():
    ok = True
    detail = {}
    for (m, n) in BATTERY:
        dim_exp = m + n - 1 - (1 if m % 2 == 0 else 0) \
            - (1 if n % 2 == 0 else 0)
        b4 = prod4_basis(m, n)
        ech4 = echelon(b4)
        dim4 = len(ech4)
        # 細胞正準性
        cls = eq_classes(ech4, 4 * m * n)
        cel = cells4(m, n)
        canon = (cls == cel)
        # 細胞符号 = ⟨1⟩+E_m×E_n (ランク恒等)
        qp = qp_basis(m, n)
        eb = emn_basis(m, n)
        r_qp = rank_f2(qp)
        r_emn1 = rank_f2(eb + [qp[0]])
        r_all = rank_f2(qp + eb)
        qp_ok = (r_qp == dim4) and (r_emn1 == r_qp) and (r_all == r_qp)
        # 重量分布: hist_4fold[4w] = hist_Q'[w]
        h4 = gray_hist(ech4, 4 * m * n)
        echq = echelon(qp)
        hq = gray_hist(echq, m * n)
        wt_ok = all(h4[4 * w] == hq[w] for w in range(m * n + 1)) \
            and all(h4[t] == 0 for t in range(4 * m * n + 1) if t % 4)
        case_ok = (dim4 == dim_exp) and canon and qp_ok and wt_ok
        ok &= case_ok
        detail['(%d,%d)' % (m, n)] = {
            'dim': dim4, 'dim_expected': dim_exp,
            'cell_canonical': canon, 'n_classes': len(cls),
            'cell_code_is_EMnp1': qp_ok, 'weight_4x_ok': wt_ok,
        }
        if not case_ok:
            log('  prodcode MISMATCH (%d,%d): dim=%d/%d canon=%s qp=%s wt=%s'
                % (m, n, dim4, dim_exp, canon, qp_ok, wt_ok))
    log('  prodcode: %d cases, dim/canonical/cellcode/weight all %s'
        % (len(BATTERY), 'OK' if ok else 'FAIL'))
    return ok, detail


# ---------------- check 2: k=3 regression ----------------
def check_k3reg():
    ok = True
    detail = {}
    for (m, n) in [(3, 3), (3, 4), (4, 5), (5, 6)]:
        b3 = prod3_basis(m, n)
        ech3 = echelon(b3)
        cls = eq_classes(ech3, 2 * m * n)
        cel = cells3(m, n)
        canon = (cls == cel)
        qp = qp_basis(m, n)
        qp_ok = rank_f2(qp) == len(ech3)
        case_ok = canon and qp_ok
        ok &= case_ok
        detail['(%d,%d)' % (m, n)] = {
            'dim': len(ech3), 'cell_canonical': canon,
            'cell_code_rank_eq': qp_ok,
        }
    log('  k3reg: 4 cases %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


# ---------------- check 3: autgens ----------------
def perm_word(b, pi, npts):
    """π·b: w[π(p)] = b[p]。"""
    w = 0
    for p in range(npts):
        if (b >> p) & 1:
            w |= 1 << pi[p]
    return w


def check_preserves(ech, pi, npts):
    for b in ech:
        if not in_span(ech, perm_word(b, pi, npts)):
            return False
    return True


def cell_perm4(m, n, cellperm, within):
    """細胞置換 cellperm: [mn→mn] と細胞内置換 within: {cell→S_4 の元
    (4→4)} から 4mn 点置換を作る。"""
    npts = 4 * m * n
    pi = [0] * npts
    for j in range(m):
        for k in range(n):
            c = j * n + k
            c2 = cellperm[c]
            j2, k2 = divmod(c2, n)
            for ii in range(4):
                i, i2 = ii // 2, ii % 2
                pi[point(i, i2, j, k, m, n)] = \
                    point(within[c][ii] // 2, within[c][ii] % 2, j2, k2,
                          m, n)
    return pi


def check_autgens():
    ok = True
    detail = {}
    for (m, n) in BATTERY:
        b4 = prod4_basis(m, n)
        ech4 = echelon(b4)
        npts = 4 * m * n
        idw = [0, 1, 2, 3]
        # 細胞内 S_4 (全細胞・3 生成元)
        s4_ok = True
        tr = [(1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)]
        for c in range(m * n):
            for t in tr:
                within = {cc: (t if cc == c else idw) for cc in range(m * n)}
                pi = cell_perm4(m, n, list(range(m * n)), within)
                s4_ok &= check_preserves(ech4, pi, npts)
        # 行・列置換 (S_m×S_n ⊆ Aut(Q') のリフト)
        def rowperm(sj):
            return [(sj(j) * n + k) for j in range(m) for k in range(n)]
        def colperm(sk):
            return [(j * n + sk(k)) for j in range(m) for k in range(n)]
        rc_ok = True
        for j in range(m - 1):
            sj = lambda x, j=j: (j + 1 if x == j else (j if x == j + 1 else x))
            pi = cell_perm4(m, n, rowperm(sj),
                            {c: idw for c in range(m * n)})
            rc_ok &= check_preserves(ech4, pi, npts)
        for k in range(n - 1):
            sk = lambda x, k=k: (k + 1 if x == k else (k if x == k + 1 else x))
            pi = cell_perm4(m, n, colperm(sk),
                            {c: idw for c in range(m * n)})
            rc_ok &= check_preserves(ech4, pi, npts)
        # m = n 交換 (転置)
        swap_ok = None
        if m == n:
            sw = [(k * n + j) for j in range(m) for k in range(n)]
            pi = cell_perm4(m, n, sw, {c: idw for c in range(m * n)})
            swap_ok = check_preserves(ech4, pi, npts)
            rc_ok &= swap_ok
        case_ok = s4_ok and rc_ok
        ok &= case_ok
        detail['(%d,%d)' % (m, n)] = {
            'within_cell_S4': s4_ok, 'row_col': rc_ok,
            'transpose_swap': swap_ok,
        }
    log('  autgens: %d cases %s' % (len(BATTERY), 'OK' if ok else 'FAIL'))
    return ok, detail


def check_cellaut_brute():
    """(3,3): 細胞符号 Q_{3,3} の Aut を S_9 全列挙で決定 → 72 元。"""
    m, n = 3, 3
    qp = echelon(qp_basis(m, n))
    cnt = 0
    for perm in permutations(range(9)):
        if check_preserves(qp, list(perm), 9):
            cnt += 1
    ok = (cnt == 72)
    log('  cellaut_brute (3,3): |Aut(Q_{3,3})| = %d (expect 72) %s'
        % (cnt, 'OK' if ok else 'FAIL'))
    return ok, {'n_points': 9, 'aut_size': cnt, 'expected': 72,
                'structure': '(S_3 x S_3) ⋊ C_2 (K3234/K3281 m=n case)'}


# ---------------- check 4: wreath census ----------------
def perm_compose(a, b):
    """a∘b (b 先適用)。"""
    return [a[x] for x in b]


def perm_inv(a):
    inv = [0] * len(a)
    for i, x in enumerate(a):
        inv[x] = i
    return inv


def is_single_cycle(a):
    """a が single |a|-cycle か (0 から orbit follow)。"""
    n = len(a)
    x = a[0]
    steps = 1
    while x != 0:
        x = a[x]
        steps += 1
        if steps > n:
            return False
    return steps == n


def group_elements(gens, degree, expected_order):
    ident = list(range(degree))
    seen = {tuple(ident)}
    elems = [ident]
    i = 0
    while i < len(elems):
        e = elems[i]
        for g in gens:
            ne = perm_compose(g, e)
            t = tuple(ne)
            if t not in seen:
                seen.add(t)
                elems.append(ne)
        i += 1
    assert len(elems) == expected_order, (len(elems), expected_order)
    return elems


S4_ALL = [list(p) for p in permutations(range(4))]
ID4 = [0, 1, 2, 3]
TR_S4 = [[1, 0, 2, 3], [0, 2, 1, 3], [0, 1, 3, 2]]

G_CASES = [
    # (name, nc, 生成元, |G|, 類検査をするか)
    ('C2', 2, [[1, 0]], 2, True),
    ('C3', 3, [[1, 2, 0]], 3, True),
    ('S3', 3, [[1, 0, 2], [1, 2, 0]], 6, True),
    ('V4', 4, [[1, 0, 3, 2], [2, 3, 0, 1]], 4, False),
    ('C4', 4, [[1, 2, 3, 0]], 4, True),
    ('D4', 4, [[1, 2, 3, 0], [0, 3, 2, 1]], 8, True),
    ('A4', 4, [[1, 2, 0, 3], [1, 0, 3, 2]], 12, False),
    ('S4', 4, [[1, 0, 2, 3], [0, 1, 3, 2], [1, 2, 0, 3]], 24, True),
]


def census_case(name, gens, g_order, nc, do_classes):
    """S_4 ≀ G (4·nc 点) の全要素を列挙し full 4·nc-cycle を直接数える。
    π(4c + r) = 4·τ(c) + σ_c(r)。orbit follow は π を構成せず
    (c, r) ← (τ(c), σ_c(r)) で追跡 (criterion に依らない独立路)。"""
    from itertools import product as iproduct
    gels = group_elements(gens, nc, g_order)
    npts = 4 * nc
    nu = sum(1 for g in gels if is_single_cycle(g))
    exp_full = nu * 6 * (24 ** (nc - 1))
    # κ_G: G 内 nc-cycle の G-共役類数
    ncy = [g for g in gels if is_single_cycle(g)]
    ncy_tuples = set(tuple(g) for g in ncy)
    kappa = 0
    seen_c = set()
    for c in ncy:
        tc = tuple(c)
        if tc in seen_c:
            continue
        kappa += 1
        for h in gels:
            hc = perm_compose(perm_compose(h, list(tc)), perm_inv(h))
            seen_c.add(tuple(hc))
    # 全列挙
    nfull = 0
    sample = None
    for tau in gels:
        t = tau
        for combo in iproduct(S4_ALL, repeat=nc):
            c, r = 0, 0
            steps = 0
            while True:
                c = t[c]
                r = combo[c][r]
                steps += 1
                if c == 0 and r == 0:
                    break
            if steps == npts:
                nfull += 1
                if sample is None:
                    sample = (combo, list(tau))
    ok = (nfull == exp_full)
    detail = {'G': name, 'nc': nc, 'order_G': g_order,
              'order_wreath': 24 ** nc * g_order,
              'nu_G': nu, 'kappa_G': kappa,
              'n_full_expected': exp_full, 'n_full': nfull,
              'pass': ok}
    log('  census %s: |G|=%d nu=%d kappa=%d full=%d/%d %s'
        % (name, g_order, nu, kappa, nfull, exp_full,
           'OK' if ok else 'FAIL'))
    # 類検査: 代表 full の共役軌道サイズ = |W|/(4nc)・#full = κ·類サイズ
    if do_classes and nfull > 0:
        combo0, tau0 = sample
        npts4 = 4 * nc

        def wperm(sig, tau):
            pi = [0] * npts4
            for c in range(nc):
                for r in range(4):
                    pi[4 * c + r] = 4 * tau[c] + sig[c][r]
            return pi

        pi0 = wperm(combo0, tau0)
        # W の生成元: 細胞 0 内 S_4 生成元 (σ=id, τ=id) + G 生成元
        w_gens = []
        for tr in TR_S4:
            sig = [ID4] * nc
            sig[0] = tr
            w_gens.append(wperm(sig, list(range(nc))))
        for g in gens:
            w_gens.append(wperm([ID4] * nc, g))
        # 共役軌道 BFS
        seen = {tuple(pi0)}
        frontier = [pi0]
        while frontier:
            cur = frontier.pop()
            for h in w_gens:
                hi = perm_inv(h)
                ne = perm_compose(perm_compose(h, cur), hi)
                t = tuple(ne)
                if t not in seen:
                    seen.add(t)
                    frontier.append(ne)
        cls_size = len(seen)
        exp_cls = (24 ** nc * g_order) // (4 * nc)
        ok_cls = (cls_size == exp_cls)
        ok_k = (nfull == kappa * exp_cls)
        detail['sample_class_size'] = cls_size
        detail['expected_class_size'] = exp_cls
        detail['class_size_ok'] = ok_cls
        detail['nfull_eq_kappa_times_class'] = ok_k
        log('    class: size=%d/%d kappa-consistency=%s %s'
            % (cls_size, exp_cls, ok_k, 'OK' if (ok_cls and ok_k)
               else 'FAIL'))
        ok = ok and ok_cls and ok_k
    return ok, detail


def check_wreath_census():
    ok = True
    detail = {}
    for (name, nc, gens, g_order, do_cls) in G_CASES:
        cok, cdet = census_case(name, gens, g_order, nc, do_cls)
        ok &= cok
        detail[name] = cdet
    return ok, detail


# ---------------- check 5: nu (S_m x S_n grid mn-cycles) ----------------
def check_nu():
    ok = True
    detail = {}
    from math import gcd
    for m in range(3, 7):
        for n in range(m, 7):
            cnt = 0
            for sp in permutations(range(m)):
                for tp in permutations(range(n)):
                    # grid perm: (j,k) -> (sp[j], tp[k])
                    seen = {(0, 0)}
                    cur = (sp[0], tp[0])
                    while cur != (0, 0):
                        seen.add(cur)
                        cur = (sp[cur[0]], tp[cur[1]])
                    if len(seen) == m * n and cur == (0, 0):
                        cnt += 1
            exp = 0
            if gcd(m, n) == 1 and m != n:
                import math
                exp = math.factorial(m - 1) * math.factorial(n - 1)
            case_ok = (cnt == exp)
            ok &= case_ok
            detail['(%d,%d)' % (m, n)] = {'nu': cnt, 'expected': exp,
                                          'pass': case_ok}
            if not case_ok:
                log('  nu MISMATCH (%d,%d): %d != %d' % (m, n, cnt, exp))
    log('  nu: %d cases %s' % (len(detail), 'OK' if ok else 'FAIL'))
    return ok, detail


# ---------------- check 6: arithmetic ----------------
def check_arith():
    from math import gcd, factorial
    ok = True
    detail = {}
    for m in range(3, 9):
        for n in range(m, 9):
            if gcd(m, n) != 1 or m == n or 4 in (m, n):
                continue
            aut = 24 ** (m * n) * factorial(m) * factorial(n)
            nfull = 6 * 24 ** (m * n - 1) * factorial(m - 1) \
                * factorial(n - 1)
            case_ok = (aut == nfull * 4 * m * n)
            ok &= case_ok
            detail['(%d,%d)' % (m, n)] = {
                'aut_order': aut, 'n_full': nfull,
                'class_size_4mn': 4 * m * n,
                'single_class_identity': case_ok,
            }
    log('  arith: %d coprime cases %s' % (len(detail),
                                          'OK' if ok else 'FAIL'))
    return ok, detail


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    log('e2e2mn verify start')
    checks = {}
    log('[1/6] prodcode')
    ok, d = check_prodcode()
    checks['prodcode'] = {'pass': ok, 'detail': d}
    log('[2/6] k3reg')
    ok, d = check_k3reg()
    checks['k3reg'] = {'pass': ok, 'detail': d}
    log('[3/6] autgens')
    ok, d = check_autgens()
    checks['autgens'] = {'pass': ok, 'detail': d}
    ok2, d2 = check_cellaut_brute()
    checks['cellaut_brute'] = {'pass': ok2, 'detail': d2}
    log('[4/6] wreath_census')
    ok3, d3 = check_wreath_census()
    checks['wreath_census'] = {'pass': ok3, 'detail': d3}
    log('[5/6] nu')
    ok4, d4 = check_nu()
    checks['nu'] = {'pass': ok4, 'detail': d4}
    log('[6/6] arith')
    ok5, d5 = check_arith()
    checks['arith'] = {'pass': ok5, 'detail': d5}
    all_pass = all(c['pass'] for c in checks.values())
    meta = {
        'all_pass': all_pass,
        'elapsed_sec': round(time.time() - T0, 2),
        'k_numbers': ['K3286 (new)', 'K3281 (regression)',
                      'K3284 (anchor)', 'K3275 (cited)', 'K3234 (cited)',
                      'K3276 (cited)', 'K3223 (cited)'],
        'kit': 'e2e2mn-2105z-20261225',
        'session': '2026-12-25 2100z fastlane',
    }
    with open(os.path.join(outdir, 'verify_e2e2mn.json'), 'w') as f:
        json.dump({'checks': checks, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_e2e2mn.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_pass else 'FAIL')
    return 0 if all_pass else 1


if __name__ == '__main__':
    sys.exit(main())
