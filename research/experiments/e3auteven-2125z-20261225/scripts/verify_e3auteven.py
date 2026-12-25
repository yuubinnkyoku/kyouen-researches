#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_e3auteven.py — K3288 E3AUT-EVEN 検証器 (stdlib のみ・決定的)

主張 (K3288・claim 2026-12-25 2125z):
0. LEM-E3DIM (初回検証で修正・厳密化): dim(E_m×E_n×E_p) =
   m+n+p−3−max(e−1, 0) (e = 偶数次元の個数)。カーネルは F_2^e 内の
   偶数和定数ベクトル (サイズ 2^{e−1}, e≥1)。旧案
   m+n+p−3−[e≥1]−[e≥2] は e∈{0,3} でのみ正しく、機械検証が
   e=1,2 で反例を検出して修正された。
   系: dim(E_2^a×E_m×E_n×E_p) = dim(Q'') = m+n+p−2−e (e≥1) / m+n+p−2 (e=0)。
1. LEM-E3W: 3 重積符号 E_m×E_n×E_p (E_d = 偶数重量符号) の語の重量は
   wt(x) = (mnp − αβγ)/2 (α = Σ(−1)^{u(j)} 等)。語だけから
   α' = Σ_j (−1)^{x(j,0,0)} 等をとると符号差は積で相殺し
   α'β'γ' = αβγ が常に成り立つ (全語機械検証)。
2. LEM-E3MIN: 最小重量語の完全分類 (候補 = シングル/ダブルスライス):
   シングル軸 d のスライス (wt = cross(d)) は d 奇数 ∧ (他 2 次元
   のいずれか偶数) のとき存在・ダブル (wt = 2·cross(d)) は常に存在。
   偶数因子ケース (E1/E2/E3) では混合語は決して min にならない
   (不等式)・全奇では (3,3,3)/(3,5,5) 型の混合 tie がありうる
   (K3235 レジーム・観察)。
3. THM-E3AUT-EVEN (クリーンレジーム): Aut = (S_m×S_n×S_p)⋊mult。
4. COR-K5GEN: E_2^a×E_m×E_n×E_p (k = a+3): Aut = S_{2^a}≀Aut(Q'')。

チェック:
- wformula: バッテリー全語で wt·2 + α'β'γ' = mnp を検証。
- minclass: 偶数因子ケースで最小語支持集合が予測 (スライス族の和
  集合) と完全一致。全奇は回帰 (予測包含 + 値一致)・混合 tie 案例
  は観察記録。
- slicerecov: ダブルスライス族から ∩_{b≠a} S_{ab} でスライス分割が
  復元できること (⊆ 証明の機械部品)。
- autgens: 候補 Aut 生成元 (軸内隣接交換・等次元軸転置) の基底所属。
- nondiag: 非対角カーネル (スライスごとに異なる軸置換) が Aut を
  破る負例・対角は保存。
- dimformula: dim = m+n+p−3−max(e−1,0) (ランク検証・4 込み)。
- nu: pairwise coprime ⟺ grid (σ,ρ,κ) が単一軌道
  (計数 = (m−1)!(n−1)!(p−1)!)。
- numult: mult 型 (等次元軸転置 τ を含む元) は full
  mnp-cycle にならないことの完全列挙検証
  ((3,3,3),(3,3,5),(3,5,5) の転置付き全域) 。
- k5cell: E_2^a×E_m×E_n×E_p の細胞正準性・細胞符号 = Q''・
  重量 hist[2^a·w] = hist_Q''[w]・Aut 生成元。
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


def grid_basis(m, n, p):
    """E_m×E_n×E_p の生成語: u⊗1⊗1 (u = e_0+e_i) 等。点 (j,k,l) →
    (j*n+k)*p+l。"""
    N = m * n * p
    out = []
    for i in range(1, m):
        w = 0
        for j in (0, i):
            for k in range(n):
                for l in range(p):
                    w |= 1 << ((j * n + k) * p + l)
        out.append(w)
    for j in range(1, n):
        w = 0
        for k in (0, j):
            for jj in range(m):
                for l in range(p):
                    w |= 1 << ((jj * n + k) * p + l)
        out.append(w)
    for k in range(1, p):
        w = 0
        for l in (0, k):
            for jj in range(m):
                for kk in range(n):
                    w |= 1 << ((jj * n + kk) * p + l)
        out.append(w)
    return out


def gray_words(ech):
    """ech (独立基底) 上のグレイ列挙。"""
    k = len(ech)
    word = 0
    yield 0
    prev = 0
    for i in range(1, 1 << k):
        gi = i ^ (i >> 1)
        d = gi ^ prev
        word ^= ech[d.bit_length() - 1]
        yield word
        prev = gi


def single_slice(m, n, p, axis, idx):
    """axis 軸の idx 番スライスの指示語。axis: 0=m,1=n,2=p。"""
    N = m * n * p
    w = 0
    if axis == 0:
        for k in range(n):
            for l in range(p):
                w |= 1 << ((idx * n + k) * p + l)
    elif axis == 1:
        for jj in range(m):
            for l in range(p):
                w |= 1 << ((jj * n + idx) * p + l)
    else:
        for jj in range(m):
            for kk in range(n):
                w |= 1 << ((jj * n + kk) * p + idx)
    return w


def double_slice(m, n, p, axis, a, b):
    return single_slice(m, n, p, axis, a) ^ single_slice(m, n, p, axis, b)


def cross(m, n, p, axis):
    return [n * p, m * p, m * n][axis]


# 全奇混合 tie 案例 (K3235 レジーム) の実測期待値: (min_w, 個数)。
# (3,3,3): 3 軸それぞれ wt2 (二重スライス 2 つ分) の混合語 3^3=27。
# (3,5,5): (u=0, v wt4, w wt4) の 5*5=25 語 (αβγ = 3*(-3)*(-3) = 27)。
OBSMIX_EXPECT = {(3, 3, 3): (12, 27), (3, 5, 5): (24, 25)}


def predict_min(m, n, p):
    """候補集合に基づく最小語予測: (min_w, {support frozenset})。"""
    dims = [m, n, p]
    e = sum(1 for d in dims if d % 2 == 0)
    singles = []
    for ax in range(3):
        d = dims[ax]
        others = [dims[i] for i in range(3) if i != ax]
        ok = (d % 2 == 1) and any(o % 2 == 0 for o in others)
        singles.append(cross(m, n, p, ax) if ok else None)
    cands = []  # (wt, support frozenset)
    for ax in range(3):
        if singles[ax] is not None:
            for i in range(dims[ax]):
                w = single_slice(m, n, p, ax, i)
                cands.append((singles[ax], frozenset(
                    t for t in range(m * n * p) if (w >> t) & 1)))
        for a in range(dims[ax]):
            for b in range(a + 1, dims[ax]):
                w = double_slice(m, n, p, ax, a, b)
                cands.append((2 * cross(m, n, p, ax), frozenset(
                    t for t in range(m * n * p) if (w >> t) & 1)))
    minw = min(c[0] for c in cands)
    return minw, set(s for w, s in cands if w == minw)


def axis_perm(m, n, p, ax, i, j):
    """軸内で座標値 i,j を交換する点置換 (リスト)。"""
    N = m * n * p
    pi = list(range(N))
    if ax == 0:
        for k in range(n):
            for l in range(p):
                x = (i * n + k) * p + l
                y = (j * n + k) * p + l
                pi[x], pi[y] = y, x
    elif ax == 1:
        for jj in range(m):
            for l in range(p):
                x = (jj * n + i) * p + l
                y = (jj * n + j) * p + l
                pi[x], pi[y] = y, x
    else:
        for jj in range(m):
            for kk in range(n):
                x = (jj * n + kk) * p + i
                y = (jj * n + kk) * p + j
                pi[x], pi[y] = y, x
    return pi


def apply_perm(ech, pi):
    for b in ech:
        w = 0
        for t in range(len(pi)):
            if (b >> t) & 1:
                w |= 1 << pi[t]
        if not in_span(ech, w):
            return False
    return True


def check_wformula_minclass():
    ok = True
    detail = {}
    # (m,n,p, kind): kind = 'even' (完全一致) / 'oddreg' (回帰・包含) /
    # 'obsmix' (全奇混合 tie 観察) / 'obs4' (4 含む・観察)
    battery = [
        (3, 6, 5, 'even'), (3, 8, 5, 'even'), (3, 12, 5, 'even'),
        (5, 6, 7, 'even'), (5, 6, 5, 'even'), (3, 10, 5, 'even'),
        (3, 6, 3, 'even'), (6, 8, 3, 'even'), (6, 8, 5, 'even'),
        (8, 6, 3, 'even'), (6, 6, 3, 'even'), (6, 10, 5, 'even'),
        (10, 6, 5, 'even'), (10, 10, 3, 'even'), (6, 8, 7, 'even'),
        (6, 6, 6, 'even'), (6, 6, 8, 'even'), (6, 8, 8, 'even'),
        (6, 6, 10, 'even'),
        (3, 4, 5, 'obs4'), (5, 4, 3, 'obs4'), (4, 6, 5, 'obs4'),
        (6, 8, 4, 'obs4'), (4, 4, 5, 'obs4'), (4, 6, 3, 'obs4'),
        (3, 3, 5, 'oddreg'), (3, 5, 7, 'oddreg'), (5, 5, 7, 'oddreg'),
        (3, 3, 7, 'oddreg'),
        (3, 3, 3, 'obsmix'), (3, 5, 5, 'obsmix'),
    ]
    for (m, n, p, kind) in battery:
        N = m * n * p
        ech = echelon(grid_basis(m, n, p))
        dim = len(ech)
        e = sum(1 for d in (m, n, p) if d % 2 == 0)
        # カーネル = F_2^e の偶数和定数ベクトル (サイズ 2^{e-1}, e>=1)
        dim_exp = m + n + p - 3 - max(e - 1, 0)
        if dim != dim_exp:
            log('  DIM MISMATCH (%d,%d,%d): %d vs %d' %
                (m, n, p, dim, dim_exp))
            ok = False
        # 重量公式 + 最小語収集
        minw_pred, pred = predict_min(m, n, p)
        minw_act = None
        act = set()
        nwords = 0
        formula_bad = 0
        for w in gray_words(ech):
            nwords += 1
            if w == 0:
                continue
            # α'β'γ' 検証
            ap = sum(-1 if (w >> ((j * n + 0) * p + 0)) & 1 else 1
                     for j in range(m))
            bp = sum(-1 if (w >> ((0 * n + k) * p + 0)) & 1 else 1
                     for k in range(n))
            gp = sum(-1 if (w >> ((0 * n + 0) * p + l)) & 1 else 1
                     for l in range(p))
            if 2 * (w.bit_count()) + ap * bp * gp != N:
                formula_bad += 1
            wt = w.bit_count()
            if minw_act is None or wt < minw_act:
                minw_act = wt
                act = {frozenset(t for t in range(N) if (w >> t) & 1)}
            elif wt == minw_act:
                act.add(frozenset(t for t in range(N) if (w >> t) & 1))
        case = {'dim': dim, 'n_words': nwords, 'formula_bad': formula_bad,
                'min_w_actual': minw_act, 'min_w_predicted': minw_pred,
                'n_min_words': len(act), 'n_predicted': len(pred)}
        if formula_bad:
            ok = False
            log('  FORMULA FAIL (%d,%d,%d): %d bad' %
                (m, n, p, formula_bad))
        if minw_act != minw_pred and kind in ('even', 'oddreg'):
            ok = False
            log('  MINW MISMATCH (%d,%d,%d): %d vs %d' %
                (m, n, p, minw_act, minw_pred))
        if kind == 'even':
            exact = (act == pred)
            case['exact_match'] = exact
            if not exact:
                ok = False
                extra = len(act - pred)
                missing = len(pred - act)
                log('  MINSET MISMATCH (%d,%d,%d): extra=%d missing=%d'
                    % (m, n, p, extra, missing))
        elif kind == 'oddreg':
            case['predicted_subset_of_actual'] = (pred <= act)
            if not (pred <= act):
                ok = False
                log('  ODDREG CONTAINMENT FAIL (%d,%d,%d)' % (m, n, p))
            if minw_act != minw_pred:
                ok = False
                log('  ODDREG MINW FAIL (%d,%d,%d)' % (m, n, p))
            case['n_extra_min_words'] = len(act - pred)
        elif kind == 'obsmix':
            # 全奇混合 tie 観察 (K3235 レジーム): 実測値の記録が本体。
            obs = OBSMIX_EXPECT[(m, n, p)]
            case['expected_min'] = obs[0]
            case['expected_count'] = obs[1]
            good = (minw_act == obs[0] and len(act) == obs[1]
                    and minw_act < minw_pred)
            case['observation_ok'] = good
            if not good:
                ok = False
                log('  OBSMIX UNEXPECTED (%d,%d,%d): min=%d n=%d'
                    % (m, n, p, minw_act, len(act)))
            case['observation'] = {
                'predicted_subset': (pred <= act),
                'n_extra': len(act - pred),
                'n_actual': len(act),
            }
        detail['(%d,%d,%d)' % (m, n, p)] = case
    log('  wformula+minclass: %d cases %s' %
        (len(detail), 'OK' if ok else 'FAIL'))
    return ok, detail


def check_slicerecov():
    """ダブルスライス min 族からスライス分割が復元できること。"""
    ok = True
    detail = {}
    for (m, n, p, ax) in [(6, 8, 3, 1), (6, 6, 6, 0), (10, 10, 3, 0)]:
        dims = [m, n, p]
        d = dims[ax]
        # min 族 = axis の全ダブルスライス (これらの案例で確認済み)
        supports = []
        for a in range(d):
            for b in range(a + 1, d):
                w = double_slice(m, n, p, ax, a, b)
                supports.append(frozenset(
                    t for t in range(m * n * p) if (w >> t) & 1))
        # 復元: slice_a = ∩_{b≠a} S_{ab}
        rec = []
        for a in range(d):
            s = None
            for supp in supports:
                pts = supp
                has_a = any(
                    (ax == 0 and (t // (n * p)) == a) or
                    (ax == 1 and (t // p) % n == a) or
                    (ax == 2 and t % p == a)
                    for t in pts)
                if has_a:
                    s = set(pts) if s is None else (s & set(pts))
            rec.append(frozenset(s) if s else frozenset())
        actual = []
        for a in range(d):
            w = single_slice(m, n, p, ax, a)
            actual.append(frozenset(
                t for t in range(m * n * p) if (w >> t) & 1))
        case_ok = (rec == actual)
        ok &= case_ok
        detail['(%d,%d,%d)ax%d' % (m, n, p, ax)] = case_ok
        if not case_ok:
            log('  SLICERECOV FAIL (%d,%d,%d) ax%d' % (m, n, p, ax))
    log('  slicerecov: %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


def check_autgens():
    ok = True
    detail = {}
    for (m, n, p) in [(3, 6, 5), (6, 8, 3), (6, 6, 6), (10, 10, 3)]:
        ech = echelon(grid_basis(m, n, p))
        gens_ok = True
        # 軸内隣接交換
        for ax, dim in enumerate((m, n, p)):
            for i in range(dim - 1):
                gens_ok &= apply_perm(ech, axis_perm(m, n, p, ax, i, i + 1))
        # 等次元軸転置
        swaps = []
        if m == n:
            swaps.append((0, 1))
        if n == p:
            swaps.append((1, 2))
        if m == p:
            swaps.append((0, 2))
        for (a1, a2) in swaps:
            pi = list(range(m * n * p))
            for j in range(m):
                for k in range(n):
                    for l in range(p):
                        cs = [j, k, l]
                        x = (cs[0] * n + cs[1]) * p + cs[2]
                        cs2 = [j, k, l]
                        cs2[a1], cs2[a2] = cs2[a2], cs2[a1]
                        y = (cs2[0] * n + cs2[1]) * p + cs2[2]
                        pi[x] = y
            gens_ok &= apply_perm(ech, pi)
        detail['(%d,%d,%d)' % (m, n, p)] = gens_ok
        ok &= gens_ok
        if not gens_ok:
            log('  AUTGENS FAIL (%d,%d,%d)' % (m, n, p))
    log('  autgens: %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


def check_nondiag():
    """(3,6,5): p-スライスごとに異なる m 軸置換 → Aut を破る。
    対角 (全スライス同一) → 保存。"""
    m, n, p = 3, 6, 5
    ech = echelon(grid_basis(m, n, p))
    ok = True
    detail = {}
    # 非対角: スライス l=0 では m 軸 (0,1) を交換・他では恒等
    pi = list(range(m * n * p))
    for k in range(n):
        for l in range(p):
            x = (0 * n + k) * p + l
            y = (1 * n + k) * p + l
            if l == 0:
                pi[x], pi[y] = y, x
    nondiag_breaks = not apply_perm(ech, pi)
    detail['nondiagonal_breaks_aut'] = nondiag_breaks
    ok &= nondiag_breaks
    # 対角: 全スライスで m 軸 (0,1) を交換 = axis_perm(0,0,1)
    diag_ok = apply_perm(ech, axis_perm(m, n, p, 0, 0, 1))
    detail['diagonal_preserves'] = diag_ok
    ok &= diag_ok
    # 逆方向の非対角 (l=0 のみ恒等・他で交換)
    pi2 = list(range(m * n * p))
    for k in range(n):
        for l in range(p):
            x = (0 * n + k) * p + l
            y = (1 * n + k) * p + l
            if l != 0:
                pi2[x], pi2[y] = y, x
    nondiag2_breaks = not apply_perm(ech, pi2)
    detail['nondiagonal2_breaks_aut'] = nondiag2_breaks
    ok &= nondiag2_breaks
    log('  nondiag: %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


def check_dimformula():
    ok = True
    detail = {}
    for (m, n, p) in [(3, 3, 3), (3, 3, 4), (3, 4, 4), (4, 4, 4),
                      (3, 4, 5), (4, 6, 8), (5, 5, 5), (3, 6, 5),
                      (6, 8, 3), (4, 4, 6), (5, 6, 7), (8, 8, 8)]:
        ech = echelon(grid_basis(m, n, p))
        dim = len(ech)
        e = sum(1 for d in (m, n, p) if d % 2 == 0)
        exp = m + n + p - 3 - max(e - 1, 0)
        case_ok = (dim == exp)
        ok &= case_ok
        detail['(%d,%d,%d)' % (m, n, p)] = {'dim': dim, 'expected': exp,
                                           'ok': case_ok}
        if not case_ok:
            log('  DIMFORMULA FAIL (%d,%d,%d)' % (m, n, p))
    log('  dimformula: %d cases %s' % (len(detail),
                                       'OK' if ok else 'FAIL'))
    return ok, detail


def check_nu():
    """grid (σ,ρ,κ) の単一軌道条件: pairwise coprime ⟺
    計数 (m−1)!(n−1)!(p−1)!。"""
    ok = True
    detail = {}
    from math import gcd, factorial

    def single_orbit(perm3, dims):
        seen = set()
        x = (0, 0, 0)
        while x not in seen:
            seen.add(x)
            x = (perm3[0][x[0]], perm3[1][x[1]], perm3[2][x[2]])
        return len(seen) == dims[0] * dims[1] * dims[2]

    for (m, n, p) in [(3, 4, 5), (3, 4, 6), (3, 5, 5), (3, 5, 4)]:
        cnt = 0
        for pm in permutations(range(m)):
            for pn in permutations(range(n)):
                for pp in permutations(range(p)):
                    if single_orbit((pm, pn, pp), (m, n, p)):
                        cnt += 1
        cop = (gcd(m, n) == 1 and gcd(n, p) == 1 and gcd(m, p) == 1)
        exp = factorial(m - 1) * factorial(n - 1) * factorial(p - 1) \
            if cop else 0
        case_ok = (cnt == exp)
        ok &= case_ok
        detail['(%d,%d,%d)' % (m, n, p)] = {
            'count': cnt, 'expected': exp, 'pairwise_coprime': cop,
            'ok': case_ok}
        if not case_ok:
            log('  NU FAIL (%d,%d,%d): %d vs %d' % (m, n, p, cnt, exp))
    log('  nu: %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


def check_numult():
    """mult 型 (等次元軸転置 τ を含む) 元は決して full mnp-cycle
    にならないことの完全列挙検証。証明: π = (σ,ρ,κ)·τ とすると
    π² = (σ², ρκ, κρ) ∈ ΠS で、π² の軌道長 ≤ lcm(軌道長たち) は
    N/2 に届かない (N 偶) / π² が N-cycle なら pairwise coprime が
    必要だが等次元 d ≥ 3 で gcd = d > 1 (N 奇)。"""
    ok = True
    detail = {}

    def cycle_lens(perm, npts):
        seen = [False] * npts
        lens = []
        for s in range(npts):
            if seen[s]:
                continue
            c = 0
            x = s
            while not seen[x]:
                seen[x] = True
                x = perm[x]
                c += 1
            lens.append(c)
        return lens

    for (m, n, p, ax1, ax2) in [(3, 3, 3, 0, 1), (3, 3, 5, 0, 1),
                                (3, 5, 5, 1, 2)]:
        dims = [m, n, p]
        d1, d2 = dims[ax1], dims[ax2]
        assert d1 == d2
        N = m * n * p
        cnt_full = 0
        checked = 0
        for pm in permutations(range(m)):
            for pn in permutations(range(n)):
                for pp in permutations(range(p)):
                    # 点置換 π = (σ,ρ,κ)·τ_{ax1,ax2}
                    perm = [0] * N
                    for j in range(m):
                        for k in range(n):
                            for l in range(p):
                                x = (j * n + k) * p + l
                                cs = [pm[j], pn[k], pp[l]]
                                cs[ax1], cs[ax2] = cs[ax2], cs[ax1]
                                y = (cs[0] * n + cs[1]) * p + cs[2]
                                perm[x] = y
                    checked += 1
                    lens = cycle_lens(perm, N)
                    if lens == [N]:
                        cnt_full += 1
        case_ok = (cnt_full == 0)
        ok &= case_ok
        detail['(%d,%d,%d)tau%d%d' % (m, n, p, ax1, ax2)] = {
            'checked': checked, 'full_cycles': cnt_full, 'ok': case_ok}
        if not case_ok:
            log('  NUMULT FAIL (%d,%d,%d): %d full' %
                (m, n, p, cnt_full))
    log('  numult: %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


def k5_basis(a, m, n, p):
    """E_2^a×E_m×E_n×E_p の基底。点 (i,j,k,l) → ((i*m+j)*n+k)*p+l。"""
    A = 1 << a
    N = A * m * n * p
    one = (1 << N) - 1
    out = [one]
    for i in range(1, m):
        w = 0
        for j in (0, i):
            for ii in range(A):
                for k in range(n):
                    for l in range(p):
                        w |= 1 << (((ii * m + j) * n + k) * p + l)
        out.append(w)
    for j in range(1, n):
        w = 0
        for k in (0, j):
            for ii in range(A):
                for jj in range(m):
                    for l in range(p):
                        w |= 1 << (((ii * m + jj) * n + k) * p + l)
        out.append(w)
    for k in range(1, p):
        w = 0
        for l in (0, k):
            for ii in range(A):
                for jj in range(m):
                    for kk in range(n):
                        w |= 1 << (((ii * m + jj) * n + kk) * p + l)
        out.append(w)
    return out


def eq_classes(ech, npts):
    sig = [0] * npts
    for bi, b in enumerate(ech):
        for t in range(npts):
            if (b >> t) & 1:
                sig[t] |= 1 << bi
    groups = {}
    for t in range(npts):
        groups.setdefault(sig[t], []).append(t)
    return sorted(sorted(g) for g in groups.values())


def check_k5cell():
    ok = True
    detail = {}
    for (a, m, n, p) in [(1, 3, 6, 5), (1, 6, 8, 3), (2, 3, 3, 5),
                         (2, 6, 8, 3), (1, 5, 5, 7), (1, 6, 6, 5),
                         (2, 3, 5, 5)]:
        A = 1 << a
        N = A * m * n * p
        b = k5_basis(a, m, n, p)
        ech = echelon(b)
        dim = len(ech)
        e = sum(1 for d in (m, n, p) if d % 2 == 0)
        # dim(E_2^a×E_m×E_n×E_p) = dim(Q'') = m+n+p-2-e (e>=1),
        # m+n+p-2 (e=0)
        dim_exp = m + n + p - 2 - (e if e >= 1 else 0)
        # 細胞
        cells = []
        for j in range(m):
            for k in range(n):
                for l in range(p):
                    cells.append(sorted(
                        ((ii * m + j) * n + k) * p + l
                        for ii in range(A)))
        cells.sort()
        cls = eq_classes(ech, N)
        canon = (cls == cells)
        # 細胞符号 Q'': grid 基底 + one とのランク比較
        gridb = grid_basis(m, n, p)
        qpp = echelon(gridb + [(1 << (m * n * p)) - 1])
        r_qp = len(qpp)
        qp_ok = (r_qp == dim)
        # 重量: hist[2^a·w] = hist_Q''[w]
        def hist_of(e2, npts):
            h = {}
            for w in gray_words(e2):
                c = w.bit_count()
                h[c] = h.get(c, 0) + 1
            return h
        hA = hist_of(ech, N)
        hq = hist_of(qpp, m * n * p)
        wt_ok = all(hA.get(A * w, 0) == c for w, c in hq.items()) and \
            all(t % A == 0 for t in hA)
        # Aut 生成元: 細胞内 S_{2^a} 隣接交換 + 軸内隣接交換 + 等次元転置
        gens_ok = True

        def perm_ok(pi):
            for bb in ech:
                w = 0
                for t in range(N):
                    if (bb >> t) & 1:
                        w |= 1 << pi[t]
                if not in_span(ech, w):
                    return False
            return True

        for j in range(m):
            for k in range(n):
                for l in range(p):
                    for t in range(a):
                        pi = list(range(N))
                        for ii in range(A):
                            i2 = ii ^ (1 << t)
                            if i2 > ii:
                                x = ((ii * m + j) * n + k) * p + l
                                y = ((i2 * m + j) * n + k) * p + l
                                pi[x], pi[y] = y, x
                        gens_ok &= perm_ok(pi)
        for ax, dimx in enumerate((m, n, p)):
            for i in range(dimx - 1):
                pi = list(range(N))
                for ii in range(A):
                    for jj in range(m):
                        for kk in range(n):
                            for ll in range(p):
                                cs = [jj, kk, ll]
                                if cs[ax] != i:
                                    continue
                                x = ((ii * m + cs[0]) * n + cs[1]) * p \
                                    + cs[2]
                                cs2 = [jj, kk, ll]
                                cs2[ax] = i + 1
                                y = ((ii * m + cs2[0]) * n + cs2[1]) * p \
                                    + cs2[2]
                                pi[x], pi[y] = y, x
                gens_ok &= perm_ok(pi)
        # 等次元軸転置 (最初に見つかった等次元ペア)
        swap_pair = None
        if m == n:
            swap_pair = (0, 1)
        elif n == p:
            swap_pair = (1, 2)
        elif m == p:
            swap_pair = (0, 2)
        if swap_pair is not None:
            a1, a2 = swap_pair
            pi = list(range(N))
            for ii in range(A):
                for jj in range(m):
                    for kk in range(n):
                        for ll in range(p):
                            x = ((ii * m + jj) * n + kk) * p + ll
                            cs = [jj, kk, ll]
                            cs[a1], cs[a2] = cs[a2], cs[a1]
                            y = ((ii * m + cs[0]) * n + cs[1]) * p + cs[2]
                            pi[x] = y
            gens_ok &= perm_ok(pi)
        case_ok = (dim == dim_exp) and canon and qp_ok and wt_ok \
            and gens_ok
        ok &= case_ok
        detail['(a=%d,%d,%d,%d)' % (a, m, n, p)] = {
            'dim': dim, 'dim_expected': dim_exp,
            'cell_canonical': canon, 'cell_code_ok': qp_ok,
            'weight_ok': wt_ok, 'aut_gens_ok': gens_ok}
        if not case_ok:
            log('  K5CELL MISMATCH (a=%d,%d,%d,%d)' % (a, m, n, p))
    log('  k5cell: %d cases %s' % (len(detail), 'OK' if ok else 'FAIL'))
    return ok, detail


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    log('e3auteven verify start')
    checks = {}
    log('[1/8] wformula + minclass')
    ok, d = check_wformula_minclass()
    checks['wformula_minclass'] = {'pass': ok, 'detail': d}
    log('[2/8] slicerecov')
    ok, d = check_slicerecov()
    checks['slicerecov'] = {'pass': ok, 'detail': d}
    log('[3/8] autgens')
    ok, d = check_autgens()
    checks['autgens'] = {'pass': ok, 'detail': d}
    log('[4/8] nondiag')
    ok, d = check_nondiag()
    checks['nondiag'] = {'pass': ok, 'detail': d}
    log('[5/8] dimformula')
    ok, d = check_dimformula()
    checks['dimformula'] = {'pass': ok, 'detail': d}
    log('[6/8] nu')
    ok, d = check_nu()
    checks['nu'] = {'pass': ok, 'detail': d}
    log('[7/8] numult')
    ok, d = check_numult()
    checks['numult'] = {'pass': ok, 'detail': d}
    log('[8/8] k5cell')
    ok, d = check_k5cell()
    checks['k5cell'] = {'pass': ok, 'detail': d}
    all_pass = all(c['pass'] for c in checks.values())
    meta = {
        'all_pass': all_pass,
        'elapsed_sec': round(time.time() - T0, 2),
        'k_numbers': ['K3288 (new)', 'K3235 (all-odd regression)',
                      'K3234 (slice-code Aut, cited)',
                      'K3281 (Q-Aut, cited)', 'K3284 (WREATH-FULL, cited)',
                      'K3287 (k=a+2 family, cited)', 'K3223 (criterion)',
                      'K3282 (open resolved)'],
        'kit': 'e3auteven-2125z-20261225',
        'session': '2026-12-25 2100z fastlane',
    }
    with open(os.path.join(outdir, 'verify_e3auteven.json'), 'w') as f:
        json.dump({'checks': checks, 'meta': meta}, f, indent=1,
                  sort_keys=True, default=str)
    with open(os.path.join(outdir, 'verify_e3auteven.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_pass else 'FAIL')
    return 0 if all_pass else 1


if __name__ == '__main__':
    sys.exit(main())
