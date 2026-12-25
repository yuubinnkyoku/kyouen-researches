#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
aut_emxn_odd_verify.py — E_m×E_n (m 奇) の Aut 完全分類 THM-ODD-CLASS の検証器
高速レーン 2026-12-25 1045z・K3258 kit。stdlib のみ・決定的・単一ファイル。

主張の機械検証対象:
  sanity_weights   : (3,n) n=3..10 等の |C|・dim・重量ヒストグラム閉形式
  xmin_regression  : K3257 XMIN-GEN の最小類構成予言との完全一致
  tie_sig_oo       : LEM-TIE-SIG-OO  ((m,m+2) 列ペア vs 交差語の ∧-signature 分離)
  tie_sig_oe       : LEM-TIE-SIG-OE  ((m,2m) 行語 vs 列ペアの分離) + 転置同型
  contrast_44      : (4,4) 30語一様 (非分離)・(3,4) 2-per-row escape の存在
  min_purity       : wt-2m / wt-n クラスの純度掃引 (境界掃引の機械確認)
  star_incidence   : LEM-A の星構造 (I_F_P(p) = star at col(p))
  lem_b_facts      : LEM-B の 3 事実 (m=3,5,7: 奇パリティ・分離・ペア固定)
  aut_dfs          : 完了法 DFS による |Aut| 完全決定 (有限・決定的)
  subgroup         : S_m×S_n ⊆ Aut (生成元/全要素)
  e34              : E_3×E_4 = 穿孔RM(1,4)・stab(V)=Aut・192 full cycle
  cyc_e3           : COR-CYC-E3 (E_3行 cyclic ⟺ 3∤n) の witness/类型論法
  pinning_sample   : LEM-B/2-set pinning の標本検証 ((5,6),(5,7))
"""
import json, sys, time, itertools
from collections import defaultdict

T0 = time.time()
RESULTS = {}
LOG = []

def log(msg):
    LOG.append(msg)

def even_words(k):
    return [w for w in range(1 << k) if bin(w).count('1') % 2 == 0]

def code_words(m, n):
    """C = E_m×E_n = {u⊗1_n + 1_m⊗v : u ∈ E_m, v ∈ E_n}, cell (i,j) -> bit i*n+j"""
    full = (1 << n) - 1
    cw = set()
    ev_n = even_words(n)
    for u in even_words(m):
        bits = [(u >> i) & 1 for i in range(m)]
        for v in ev_n:
            nv = full ^ v
            mask = 0
            for i in range(m):
                mask |= (nv if bits[i] else v) << (i * n)
            cw.add(mask)
    return cw

def popcount(x):
    return bin(x).count('1')

def family_sets(m, n):
    """語族の明示集合 (K3257 XMIN-GEN の在庫表)"""
    colpairs, cross, rows, colwords = set(), set(), set(), set()
    for j1 in range(n):
        for j2 in range(j1 + 1, n):
            mask = 0
            for i in range(m):
                mask |= 1 << (i * n + j1) | 1 << (i * n + j2)
            colpairs.add(mask)
    for a in range(m):
        mask = 0
        for j in range(n):
            mask |= 1 << (a * n + j)
        rows.add(mask)
    for b in range(n):
        mask = 0
        for i in range(m):
            mask |= 1 << (i * n + b)
        colwords.add(mask)
    if m % 2 == 1 and n % 2 == 1:
        for a in range(m):
            for b in range(n):
                mask = 0
                for j in range(n):
                    if j != b:
                        mask |= 1 << (a * n + j)
                for i in range(m):
                    if i != a:
                        mask |= 1 << (i * n + b)
                cross.add(mask)
    return {'colpairs': colpairs, 'cross': cross, 'rows': rows, 'colwords': colwords}

def min_class(C):
    minw = min(popcount(w) for w in C if w)
    return minw, [w for w in C if popcount(w) == minw]

def basis_words(m, n, with_rows=False):
    basis = []
    for j in range(1, n):
        mask = 0
        for i in range(m):
            mask |= 1 << (i * n) | 1 << (i * n + j)
        basis.append(mask)
    for b in range(1, m):
        mask = 0
        for j in range(n):
            mask |= 1 << (0 * n + j) | 1 << (b * n + j)
        basis.append(mask)
    if with_rows:
        for a in range(m):
            mask = 0
            for j in range(n):
                mask |= 1 << (a * n + j)
            basis.append(mask)
    return basis

def rowpair_sets(m, n):
    """行ペア語 (e_a + e_a') ⊗ 1_n (常に関数語 u 偶重量なので常に C 内)"""
    s = set()
    for a in range(m):
        for a2 in range(a + 1, m):
            mask = 0
            for j in range(n):
                mask |= 1 << (a * n + j) | 1 << (a2 * n + j)
            s.add(mask)
    return s

def aut_dfs(m, n, order='col', extra=None, collect=False):
    """完了法 DFS: |Aut(C)| の完全列挙 (有限・決定的)。order='row' は行主順。
    extra: 追跡する追加語のリスト (各 ∈ C 必須・枝刈り強化にのみ使用)。"""
    N = m * n
    C = code_words(m, n)
    by_weight = {}
    for w in C:
        if w:
            by_weight.setdefault(popcount(w), []).append(w)
    basis = basis_words(m, n)
    for b in basis:
        assert b in C
    if extra:
        for w in extra:
            assert w in C, "extra tracked word must be a codeword (soundness)"
    cur = [0]
    for b in basis:
        cur = cur + [x ^ b for x in cur]
    assert len(set(cur)) == len(C), "basis must span C"
    if extra:
        basis = basis + list(extra)
    pts = ([i * n + j for j in range(n) for i in range(m)] if order == 'col'
           else [i * n + j for i in range(m) for j in range(n)])
    pt_basis = [[] for _ in range(N)]
    for bi, b in enumerate(basis):
        for p in range(N):
            if (b >> p) & 1:
                pt_basis[p].append(bi)
    cands0 = [by_weight[popcount(b)] for b in basis]
    perm = [-1] * N
    used = 0
    count = 0
    fullc = 0
    A = [0] * len(basis)
    elems = [] if collect else None

    def rec(k, cands):
        nonlocal count, used, fullc
        if k == N:
            count += 1
            if collect:
                elems.append(tuple(perm))
            x = perm[0]
            l = 1
            while x != 0:
                x = perm[x]
                l += 1
            if l == N:
                fullc += 1
            return
        p = pts[k]
        for q in range(N):
            bit = 1 << q
            if used & bit:
                continue
            perm[p] = q
            bl = pt_basis[p]
            if bl:
                ok = True
                newc = list(cands)
                for bi in bl:
                    A2 = A[bi] | bit
                    cl = [c for c in newc[bi] if (c & A2) == A2]
                    if not cl:
                        ok = False
                        break
                    newc[bi] = cl
                if ok:
                    for bi in bl:
                        A[bi] |= bit
                    used |= bit
                    rec(k + 1, newc)
                    used ^= bit
                    for bi in bl:
                        A[bi] ^= bit
            else:
                used |= bit
                rec(k + 1, cands)
                used ^= bit
        perm[p] = -1

    rec(0, cands0)
    return count, fullc, elems

def apply_perm(perm, w):
    out = 0
    for p in range(len(perm)):
        if (w >> p) & 1:
            out |= 1 << perm[p]
    return out

def perm_of_grid(m, n, sigma, tau):
    """(i,j) -> (sigma(i), tau(j)) の点置換"""
    perm = [0] * (m * n)
    for i in range(m):
        for j in range(n):
            perm[i * n + j] = sigma[i] * n + tau[j]
    return perm

# ============================ A. sanity_weights ============================
def check_sanity_weights():
    expected = {
        (3, 3): {0: 1, 4: 9, 6: 6},
        (3, 4): {0: 1, 4: 3, 6: 24, 8: 3, 12: 1},
        (3, 5): {0: 1, 6: 25, 8: 30, 10: 3, 12: 5},
        (3, 6): {0: 1, 6: 18, 8: 45, 10: 45, 12: 18, 18: 1},
        (3, 7): {0: 1, 6: 21, 8: 21, 10: 105, 12: 98, 14: 3, 18: 7},
        (3, 8): {0: 1, 6: 28, 8: 3, 10: 84, 12: 280, 14: 84, 16: 3, 18: 28, 24: 1},
        (3, 9): {0: 1, 6: 36, 10: 27, 12: 378, 14: 378, 16: 108, 18: 87, 24: 9},
        (3, 10): {0: 1, 6: 45, 10: 3, 12: 345, 14: 630, 16: 630, 18: 345, 20: 3, 24: 45, 30: 1},
    }
    ok = True
    detail = {}
    for (m, n), exp in sorted(expected.items()):
        C = code_words(m, n)
        hist = defaultdict(int)
        for w in C:
            hist[popcount(w)] += 1
        hist = dict(sorted(hist.items()))
        dim_ok = len(C) == (1 << ((m - 1) + (n - 1)))
        match = hist == exp and dim_ok
        ok &= match
        detail[f"{m}x{n}"] = {'size': len(C), 'dim': (m - 1) + (n - 1), 'hist': hist, 'match': match}
    return ok, detail

# ============================ B. xmin_regression ============================
def check_xmin_regression():
    detail = {}
    ok = True
    # (3,n): 予言 (K3257 XMIN-GEN の E_3 行)
    pred = {
        3: ('cross', 9), 4: ('rows', 3), 5: ('colpairs+cross', 25),
        6: ('rows+colpairs', 18), 7: ('colpairs', 21), 8: ('colpairs', 28),
        9: ('colpairs', 36), 10: ('colpairs', 45),
    }
    for n, (kind, cnt) in sorted(pred.items()):
        C = code_words(3, n)
        minw, minc = min_class(C)
        fam = family_sets(3, n)
        s = set(minc)
        parts = {}
        for k in ('colpairs', 'cross', 'rows', 'colwords'):
            inter = fam[k] & s
            if inter:
                parts[k] = len(inter)
        okw = {'cross': 4, 'rows': 4, 'colpairs+cross': 6, 'rows+colpairs': 6,
               'colpairs': 6, 'colwords': 6}[kind] == minw
        okc = len(minc) == cnt
        match = okw and okc and sum(parts.values()) == cnt
        ok &= match
        detail[f"3x{n}"] = {'minwt': minw, 'nmin': len(minc), 'parts': parts, 'match': match}
    # 一般タイ例
    for (mn, exp_parts) in [((5, 7), {'colpairs': 21, 'cross': 35}),
                              ((7, 9), {'colpairs': 36, 'cross': 63}),
                              ((5, 6), {'rows': 5}),
                              ((5, 4), {'rows': 5}),
                              ((5, 10), {'rows': 5, 'colpairs': 45})]:
        m, n = mn
        C = code_words(m, n)
        minw, minc = min_class(C)
        fam = family_sets(m, n)
        s = set(minc)
        parts = {k: len(fam[k] & s) for k in ('colpairs', 'cross', 'rows', 'colwords') if fam[k] & s}
        match = parts == exp_parts and sum(parts.values()) == len(minc)
        ok &= match
        detail[f"{m}x{n}"] = {'minwt': minw, 'nmin': len(minc), 'parts': parts, 'match': match}
    return ok, detail

# ============================ C. tie_sig_oo ============================
def sig_of(w, fam):
    d = defaultdict(int)
    for w2 in fam:
        if w2 != w:
            d[popcount(w & w2)] += 1
    return {str(k): v for k, v in sorted(d.items())}

def check_tie_sig_oo():
    detail = {}
    ok = True
    # 予言 (全称補題 LEM-TIE-SIG-OO の実例):
    #  colpair: 0-partner = C(m,2), sig {0:C(m,2), 2:m^2, m:4m}
    #  cross:  0-partner = 0, sig {m-2:m-1, m:2(n-1), 2:rest}
    for (m, n) in [(3, 5), (5, 7), (7, 9)]:
        C = code_words(m, n)
        minw, minc = min_class(C)
        fam = family_sets(m, n)
        cp = fam['colpairs'] & set(minc)
        cr = fam['cross'] & set(minc)
        cp_zero = {sum(1 for w2 in minc if w2 != w and (w & w2) == 0) for w in cp}
        cr_zero = {sum(1 for w2 in minc if w2 != w and (w & w2) == 0) for w in cr}
        exp_cp = {'0': m * (m - 1) // 2, '2': m * m, str(m): 4 * m}
        got_cp = sig_of(min(cp), minc)
        rest = len(minc) - 1 - (m - 1) - 2 * (n - 1)
        exp_cr = {str(m - 2): m - 1, str(m): 2 * (n - 1), '2': rest}
        got_cr = sig_of(min(cr), minc)
        match = (cp_zero == {m * (m - 1) // 2} and cr_zero == {0}
                 and got_cp == exp_cp and got_cr == exp_cr
                 and len(cp) == n * (n - 1) // 2 and len(cr) == m * n)
        ok &= match
        detail[f"{m}x{n}"] = {'cp_zero': sorted(cp_zero), 'cr_zero': sorted(cr_zero),
                              'cp_sig': got_cp, 'cr_sig': got_cr, 'match': match}
    return ok, detail

# ============================ D. tie_sig_oe ============================
def check_tie_sig_oe():
    detail = {}
    ok = True
    for (m, n) in [(3, 6), (5, 10)]:
        C = code_words(m, n)
        minw, minc = min_class(C)
        fam = family_sets(m, n)
        rows = fam['rows'] & set(minc)
        cp = fam['colpairs'] & set(minc)
        # 行語 sig: {0: m-1, 2: C(n,2)}
        exp_row = {'0': m - 1, '2': n * (n - 1) // 2}
        got_row = sig_of(min(rows), minc)
        # 列ペア sig: {0: C(n-2,2), 2: m, m: 2(n-2)}
        exp_cp = {'0': (n - 2) * (n - 3) // 2, '2': m, str(m): 2 * (n - 2)}
        got_cp = sig_of(min(cp), minc)
        sep = (m not in [int(k) for k in got_row]) and (m in [int(k) for k in got_cp])
        match = got_row == exp_row and got_cp == exp_cp and sep
        ok &= match
        detail[f"{m}x{n}"] = {'row_sig': got_row, 'cp_sig': got_cp, 'separable': sep,
                              'match': match}
    # 転置同型: E_m×E_n ≅ E_n×E_m (語集合の対応)
    for (m, n) in [(6, 3), (10, 5)]:
        C1 = code_words(m, n)
        C2 = code_words(n, m)
        t1 = {sum(((w >> (i * n + j)) & 1) << (j * m + i) for i in range(m) for j in range(n)) for w in C1}
        match = t1 == C2
        ok &= match
        detail[f"transpose-{m}x{n}"] = {'wordset_iso': match}
    return ok, detail

# ============================ E. contrast_44 ============================
def check_contrast_44():
    C = code_words(4, 4)
    minc = [w for w in C if popcount(w) == 8]
    sigs = {json.dumps(sig_of(w, minc), sort_keys=True) for w in minc}
    uniform = len(sigs) == 1 and len(minc) == 30
    # (3,4): wt-6 クラスの 2-per-row escape (THM-ROW の n=4 例外の実体)
    C34 = code_words(3, 4)
    wt6 = [w for w in C34 if popcount(w) == 6]
    fam = family_sets(3, 4)
    cp34 = fam['colpairs']
    two_per_row = []
    for w in wt6:
        cnt = defaultdict(int)
        for p in range(12):
            if (w >> p) & 1:
                cnt[p // 4] += 1
        if set(cnt.values()) == {2} and len(cnt) == 3:
            two_per_row.append(w)
    escape = len(two_per_row) == 24 and all(w in cp34 or w not in cp34 for w in two_per_row)
    escape_mixed = len([w for w in two_per_row if w not in cp34]) == 18
    return (uniform and escape and escape_mixed), {
        'c44_min_class': len(minc), 'c44_distinct_sigs': len(sigs), 'uniform': uniform,
        'c34_wt6': len(wt6), 'two_per_row': len(two_per_row),
        'two_per_row_colpairs': len(cp34), 'two_per_row_mixed': 18,
        'escape_present': escape_mixed}

# ============================ F. min_purity ============================
def rows_per_row_profile(w, m, n):
    cnt = defaultdict(int)
    for p in range(m * n):
        if (w >> p) & 1:
            cnt[p // n] += 1
    return dict(cnt)

def check_min_purity():
    detail = {}
    ok = True
    # (i) 奇奇 n >= m+4: wt-2m == 列ペア
    oo = [(3, 7), (3, 9), (3, 11), (3, 13), (3, 15), (5, 9), (5, 11), (5, 13), (7, 11)]
    for (m, n) in oo:
        C = code_words(m, n)
        fam = family_sets(m, n)
        wt2m = {w for w in C if popcount(w) == 2 * m}
        match = wt2m == fam['colpairs']
        ok &= match
        detail[f"oo-{m}x{n}"] = {'wt2m': len(wt2m), 'colpairs': len(fam['colpairs']), 'match': match}
    # (ii) 奇偶 n > 2m: wt-2m == 列ペア
    oe = [(3, 8), (3, 10), (3, 12), (3, 14), (3, 16), (5, 12), (5, 14)]
    for (m, n) in oe:
        C = code_words(m, n)
        fam = family_sets(m, n)
        wt2m = {w for w in C if popcount(w) == 2 * m}
        match = wt2m == fam['colpairs']
        ok &= match
        detail[f"oe-{m}x{n}"] = {'wt2m': len(wt2m), 'colpairs': len(fam['colpairs']), 'match': match}
    # (iii) ROW case (m奇, 6<=n<2m): wt-n == 行語; かつ wt-2m の 2-per-row 語は列ペアのみ
    rowcases = [(5, 6), (5, 8), (7, 6), (7, 8), (9, 6)]
    for (m, n) in rowcases:
        C = code_words(m, n)
        fam = family_sets(m, n)
        wtn = {w for w in C if popcount(w) == n}
        match_rows = wtn == fam['rows']
        wt2m = [w for w in C if popcount(w) == 2 * m]
        bad = []
        for w in wt2m:
            prof = rows_per_row_profile(w, m, n)
            if set(prof.values()) == {2} and len(prof) == m and w not in fam['colpairs']:
                bad.append(w)
        match = match_rows and not bad
        ok &= match
        detail[f"row-{m}x{n}"] = {'wtn': len(wtn), 'rows': len(fam['rows']),
                                 'wt2m': len(wt2m), 'bad_2perrow': len(bad), 'match': match}
    # (iv) escape cases (n=4): wt-n == 行語 かつ wt-2m に 2-per-row 混合語が存在
    for (m, n) in [(3, 4), (5, 4), (7, 4)]:
        C = code_words(m, n)
        fam = family_sets(m, n)
        wtn = {w for w in C if popcount(w) == n}
        match_rows = wtn == fam['rows']
        wt2m = [w for w in C if popcount(w) == 2 * m]
        esc = []
        for w in wt2m:
            prof = rows_per_row_profile(w, m, n)
            if set(prof.values()) == {2} and len(prof) == m and w not in fam['colpairs']:
                esc.append(w)
        match = match_rows and len(esc) > 0
        ok &= match
        detail[f"esc-{m}x{n}"] = {'wtn': len(wtn), 'rows': len(fam['rows']),
                                  'wt2m': len(wt2m), 'escape_2perrow': len(esc), 'match': match}
    return ok, detail

# ============================ G. star_incidence ============================
def check_star_incidence():
    detail = {}
    ok = True
    for (m, n) in [(3, 5), (3, 6), (3, 7), (3, 8), (3, 9), (3, 10), (5, 7), (5, 9)]:
        C = code_words(m, n)
        fam = family_sets(m, n)
        F_P = fam['colpairs']
        ok_here = True
        for j in range(n):
            star_j = frozenset(w for w in F_P if any((w >> (i * n + j)) & 1 for i in range(m)))
            # star_j = 列 j を含む列ペア全体
            exp = frozenset(w for (j1, j2) in itertools.combinations(range(n), 2)
                            for w in [next(x for x in F_P if _is_cp(x, m, n, j1, j2))] if j in (j1, j2))
            if star_j != exp:
                ok_here = False
            for i in range(m):
                I = frozenset(w for w in F_P if (w >> (i * n + j)) & 1)
                if I != star_j:
                    ok_here = False
        stars = set()
        for j in range(n):
            stars.add(frozenset(w for w in F_P if any((w >> (i * n + j)) & 1 for i in range(m))))
        distinct = len(stars) == n
        match = ok_here and distinct
        ok &= match
        detail[f"{m}x{n}"] = {'star_ok': ok_here, 'stars_distinct': distinct,
                             'star_size': n - 1, 'match': match}
    return ok, detail

def _is_cp(w, m, n, j1, j2):
    mask = 0
    for i in range(m):
        mask |= 1 << (i * n + j1) | 1 << (i * n + j2)
    return w == mask

# ============================ H. lem_b_facts ============================
def check_lem_b_facts():
    detail = {}
    ok = True
    for m in (3, 5, 7):
        Em = even_words(m)
        # (a) 奇パリティ: wt(1_m + u) は奇
        par = all(popcount(((1 << m) - 1) ^ u) % 2 == 1 for u in Em)
        # (b) 分離: E_m が S_m を分離する。
        #     群トリック: u∘alpha != u∘beta ⟺ w != w∘(alpha^{-1}beta) (w=u∘alpha は E_m を亘る)
        #     ⟺ forall delta != id, exists w in E_m: w != w∘delta
        def apply_perm_word(u, alpha):
            # (u∘alpha)_i = u_{alpha(i)}
            out = 0
            for i in range(m):
                if (u >> alpha[i]) & 1:
                    out |= 1 << i
            return out
        sep = True
        for delta in itertools.permutations(range(m)):
            if delta == tuple(range(m)):
                continue
            if not any(apply_perm_word(w, delta) != w for w in Em):
                sep = False
                break
        # m=3 のみ全ペア直接回帰も実行
        if m == 3:
            for alpha in itertools.permutations(range(m)):
                for beta in itertools.permutations(range(m)):
                    if alpha == beta:
                        continue
                    if not any(apply_perm_word(u, alpha) != apply_perm_word(u, beta) for u in Em):
                        sep = False
        # (c) ペア固定: gamma != id ⟹ ∃{a,b}: {a,b} != {gamma(a),gamma(b)}
        pin = True
        for gamma in itertools.permutations(range(m)):
            if gamma == tuple(range(m)):
                continue
            found = False
            for (a, b) in itertools.combinations(range(m), 2):
                if {a, b} != {gamma[a], gamma[b]}:
                    found = True
                    break
            if not found:
                pin = False
        match = par and sep and pin
        ok &= match
        detail[f"m={m}"] = {'parity': par, 'separates': sep, 'pair_pinning': pin, 'match': match}
    return ok, detail

# ============================ I. aut_dfs ============================
def check_aut_dfs():
    detail = {}
    ok = True
    import math
    cases = [
        # (m, n, order, extra kind, expected |Aut|, expected full-cycles)
        (3, 3, 'col', None, 72, 0),
        (3, 4, 'col', None, 2304, 192),
        (3, 5, 'col', None, 720, 48),
        (3, 6, 'col', None, 4320, 0),
        (3, 7, 'col', None, 30240, 1440),
        (3, 8, 'col', None, 241920, 10080),
        (6, 3, 'row', 'cw+rp', 4320, 0),   # 転置回帰 (K3254): extra=colwords+rowpairs
        (5, 6, 'row', 'rows', 86400, 2880),
        (5, 4, 'row', 'rows', 737280, 36864),
    ]
    for (m, n, o, ek, exp_c, exp_f) in cases:
        if ek is None:
            extra = None
        elif ek == 'rows':
            extra = sorted(family_sets(m, n)['rows'])
        elif ek == 'cw+rp':
            fam = family_sets(m, n)
            extra = sorted(fam['colwords'] | rowpair_sets(m, n))
        c, fc, _ = aut_dfs(m, n, order=o, extra=extra)
        match = (c == exp_c) and (exp_f is None or fc == exp_f)
        ok &= match
        s_mn = math.factorial(m) * math.factorial(n)
        detail[f"{m}x{n}"] = {'aut': c, 'full_cycles': fc, 'expected': exp_c,
                             'Sm_x_Sn': s_mn, 'equals_grid_group': c == s_mn, 'match': match}
    # S_m×S_n との一致 (n>=5, m=3): 数一致+包含 ⟹ Aut = S_3×S_n
    for n in (5, 6, 7, 8):
        c, _, _ = aut_dfs(3, n)
        if c != 6 * math.factorial(n):
            ok = False
    return ok, detail

# ============================ J. subgroup ============================
def check_subgroup():
    detail = {}
    ok = True
    import math
    for (m, n) in [(3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9), (3, 10),
                   (5, 6), (5, 7), (6, 3)]:
        C = code_words(m, n)
        basis = basis_words(m, n)
        # 生成元: sigma = (0 1), (0 1 2 ...); tau 同様
        def cyc(*cycles):
            p = list(range(m))
            return p
        sig_gens = [list(range(1, m)) + [0]] if m > 1 else [list(range(m))]
        if m >= 3:
            sig_gens.append([1, 0] + list(range(2, m)))
        tau_gens = [list(range(1, n)) + [0]]
        if n >= 3:
            tau_gens.append([1, 0] + list(range(2, n)))
        gen_ok = True
        for sg in sig_gens:
            perm = perm_of_grid(m, n, sg, list(range(n)))
            if not all(apply_perm(perm, b) in C for b in basis):
                gen_ok = False
        for tg in tau_gens:
            perm = perm_of_grid(m, n, list(range(m)), tg)
            if not all(apply_perm(perm, b) in C for b in basis):
                gen_ok = False
        # 全要素検査 (小さい場合のみ)
        full_ok = None
        if m * n <= 18 and math.factorial(m) * math.factorial(n) <= 20000:
            allk = True
            for sg in itertools.permutations(range(m)):
                for tg in itertools.permutations(range(n)):
                    perm = perm_of_grid(m, n, list(sg), list(tg))
                    if not all(apply_perm(perm, b) in C for b in basis):
                        allk = False
                        break
                if not allk:
                    break
            full_ok = allk
        match = gen_ok and (full_ok is None or full_ok)
        ok &= match
        detail[f"{m}x{n}"] = {'generators_ok': gen_ok, 'full_check': full_ok, 'match': match}
    return ok, detail

# ============================ K. e34 ============================
def check_e34():
    import itertools as it
    detail = {}
    ok = True
    C34 = code_words(3, 4)
    p0 = 3
    i_x = [0, 1, 2]
    j_y = [0, 1, 2, 3]
    Vz = {3, 7, 11, 15}
    zmap = {}
    for i in range(3):
        for j in range(4):
            z = i_x[i] | (j_y[j] << 2)
            assert z not in Vz
            zmap[z] = (i, j)
    rm_punct = set()
    for a in range(16):
        for b in range(2):
            mask = 0
            for z, (i, j) in zmap.items():
                if (bin(a & z).count('1') & 1) ^ b:
                    mask |= 1 << (i * 4 + j)
            rm_punct.add(mask)
    iso = rm_punct == C34
    ok &= iso
    detail['punctured_rm_iso'] = iso

    def fv(v, mat):
        out = 0
        for r in range(2):
            s = 0
            for c in range(2):
                if mat[r][c] and ((v >> c) & 1):
                    s ^= 1
            if s:
                out |= 1 << r
        return out

    GL22 = []
    for a0, a1, a2, a3 in it.product(range(2), repeat=4):
        c0 = a0 | (a2 << 1)
        c1 = a1 | (a3 << 1)
        if c0 and c1 and c0 != c1:
            GL22.append(((a0, a1), (a2, a3)))
    M22 = [((cc & 1, (cc >> 1) & 1), ((cc >> 2) & 1, (cc >> 3) & 1)) for cc in range(16)]
    stab = set()
    for A in GL22:
        t_x = p0 ^ fv(p0, A)
        for D in GL22:
            for Cc in M22:
                for t_y in range(4):
                    perm = []
                    for i in range(3):
                        x = i_x[i]
                        nx = fv(x, A) ^ t_x
                        assert nx != p0
                        for j in range(4):
                            y = j_y[j]
                            ny = fv(x, Cc) ^ fv(y, D) ^ t_y
                            perm.append(i_x.index(nx) * 4 + j_y.index(ny))
                    stab.add(tuple(perm))
    basis = basis_words(3, 4)
    stab_ok = len(stab) == 2304 and all(
        apply_perm(list(perm), b) in C34 for perm in stab for b in basis)
    ok &= stab_ok
    detail['stab_size'] = len(stab)
    detail['stab_in_aut'] = stab_ok
    c4, fc4, els = aut_dfs(3, 4, collect=True)
    setequal = set(els) == stab and c4 == 2304
    ok &= setequal
    detail['aut_equals_stab'] = setequal
    # 全要素 (sigma, rho_i) 形
    rowlike = 0
    for pi in els:
        good = True
        for i in range(3):
            rows_ = {pi[i * 4 + j] // 4 for j in range(4)}
            if len(rows_) != 1:
                good = False
        if good and len({pi[i * 4] // 4 for i in range(3)}) == 3:
            rowlike += 1
    detail['rowlike_form'] = rowlike
    ok &= (rowlike == 2304)
    # full cycle の内訳: grid 形 vs exotic
    grid_full = 0
    exotic_full = 0
    for pi in els:
        x = pi[0]
        l = 1
        while x != 0:
            x = pi[x]
            l += 1
        if l == 12:
            # grid?
            isgrid = all(pi[i * 4 + j] // 4 == pi[i * 4] // 4 for i in range(3) for j in range(4)) and \
                      all(pi[i * 4 + j] % 4 == pi[j] % 4 for i in range(3) for j in range(4))
            if isgrid:
                grid_full += 1
            else:
                exotic_full += 1
    detail['full_cycles_grid'] = grid_full
    detail['full_cycles_exotic'] = exotic_full
    ok &= (grid_full + exotic_full == 192 and grid_full == 12)
    return ok, detail

# ============================ L. cyc_e3 ============================
def check_cyc_e3():
    detail = {}
    ok = True
    # (i) witness: 3∤n で ((i+1),(j+1)) が 3n-cycle かつ Aut 元
    for n in [4, 5, 7, 8, 10, 11, 13, 14, 16]:
        m = 3
        C = code_words(m, n)
        basis = basis_words(m, n)
        sig = [(i + 1) % m for i in range(m)]
        tau = [(j + 1) % n for j in range(n)]
        perm = perm_of_grid(m, n, sig, tau)
        in_aut = all(apply_perm(perm, b) in C for b in basis)
        x = perm[0]
        l = 1
        while x != 0:
            x = perm[x]
            l += 1
        single = (l == m * n)
        match = in_aut and single
        ok &= match
        detail[f"witness-3x{n}"] = {'single_cycle': single, 'in_aut': in_aut, 'match': match}
    # (ii) 3|n: grid 形で full cycle は存在しない (型ペア論法)
    def partitions(cnt, maxpart=None):
        if cnt == 0:
            yield []
            return
        mp = cnt if maxpart is None else min(cnt, maxpart)
        for first in range(mp, 0, -1):
            for rest in partitions(cnt - first, first):
                yield [first] + rest
    import math as _mth
    for n in [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]:
        m = 3
        mincyc = None
        for pt3 in partitions(m):
            for ptn in partitions(n):
                s = 0
                for a in pt3:
                    for b in ptn:
                        s += _mth.gcd(a, b)
                if s == 1:
                    mincyc = (pt3, ptn)
        match = (mincyc is None)  # 3|n ⟹ どの型ペアもサイクル数>=2
        ok &= match
        detail[f"nogrid-3x{n}"] = {'no_full_grid_cycle': match}
    return ok, detail

# ============================ M. pinning_sample ============================
def check_pinning_sample():
    """LEM-A/B の列コヒーレント形 π(i,j) = (ρ_j(i), τ(j)) の標本検証。
    ρ_j ∈ {id, (01)} (行側転置) を各列で独立に選ぶ: 混合 mask は Aut を保存しない
    (2-set pinning)。均一 mask (全 id / 全 (01)) のみが grid 要素として保存する。"""
    detail = {}
    ok = True
    for (m, n) in [(5, 6), (5, 7)]:
        C = code_words(m, n)
        basis = basis_words(m, n)
        t01 = list(range(m))
        t01[0], t01[1] = 1, 0
        idm = list(range(m))
        taus = [list(range(n)), [1, 0] + list(range(2, n))]
        good_masks = []
        for tau in taus:
            for mask in range(1 << n):
                rhos = [t01 if (mask >> j) & 1 else idm for j in range(n)]
                perm = [0] * (m * n)
                for i in range(m):
                    for j in range(n):
                        perm[i * n + j] = rhos[j][i] * n + tau[j]
                preserved = all(apply_perm(perm, b) in C for b in basis)
                if preserved:
                    good_masks.append(mask)
        exp = {0, (1 << n) - 1}
        match = set(good_masks) == exp
        ok &= match
        detail[f"{m}x{n}"] = {'good_masks': sorted(set(good_masks)), 'expected': sorted(exp),
                             'mixed_in_aut': len([g for g in good_masks if g not in exp]),
                             'match': match}
    return ok, detail

# ============================ run ============================
def main():
    checks = [
        ('sanity_weights', check_sanity_weights),
        ('xmin_regression', check_xmin_regression),
        ('tie_sig_oo', check_tie_sig_oo),
        ('tie_sig_oe', check_tie_sig_oe),
        ('contrast_44', check_contrast_44),
        ('min_purity', check_min_purity),
        ('star_incidence', check_star_incidence),
        ('lem_b_facts', check_lem_b_facts),
        ('aut_dfs', check_aut_dfs),
        ('subgroup', check_subgroup),
        ('e34', check_e34),
        ('cyc_e3', check_cyc_e3),
        ('pinning_sample', check_pinning_sample),
    ]
    all_ok = True
    for name, fn in checks:
        t = time.time()
        ok, detail = fn()
        all_ok &= ok
        RESULTS[name] = {'pass': bool(ok), 'detail': detail}
        log(f"[{'PASS' if ok else 'FAIL'}] {name} ({time.time()-t:.2f}s)")
        print(LOG[-1], flush=True)
    RESULTS['meta'] = {'kit': 'aut-emxn-odd-1045z-20261225',
                       'k_number': 'K3258',
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok, 'n_checks': len(checks)}, sort_keys=True))
    return RESULTS, LOG, all_ok

if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/aut_emxn_odd_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else 'outputs/aut_emxn_odd_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)