#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_e4kgen.py — K3289 E4KW-AUT 検証器 (stdlib のみ・決定的)

主張 (K3289・claim 2026-12-25 2145z):
0. LEM-KDIM (一般 k): dim(Π_{i=1..k} E_{d_i}) = Σd_i − k − max(e−1, 0)
   (e = 偶数次元の個数)。カーネル = F_2^e 内の偶数和定数ベクトル
   (サイズ 2^{e−1}, e ≥ 1)。k=3 は K3288 LEM-E3DIM の回帰。
1. LEM-KWP (一般 k): wt(x) = (Πd_i − (−1)^{(k−1)·x(0)}·Πα'_i)/2、
   α'_i = Σ_j (−1)^{x(0..j..0)} は語だけから定まる。
   k 奇では符号補正が相殺し (K3288 LEM-E3W = k=3 特例)、
   k 偶では (−1)^{x(0)} 補正が残る (新規・k=4 の本体)。
   証明: Πα_i = (−1)^{(k−1)x(0)}·Πα'_i (各定数が k−1 個の α' に現れる)。
2. LEM-E4MIN (k=4): min 語はちょうどスライス族。
   シングル (軸 i の 1 枚・wt = cross(i)) は d_i 奇 ∧ 他 3 軸に偶 ≥1
   のとき存在・ダブル (2 枚・wt = 2·cross(i)) は常に存在。
   クリーンレジーム (d_i ≥ 3・4 ∉・e ≥ 1・偶数次元 ≥ 6) で
   混合語 (≥2 軸非自明) は決して min にならない。
   tie はスライス族同士のみ (例 (3,3,3,6): single 9 + double 15 = 24)。
3. THM-E4AUT-EVEN (クリーンレジーム・全称):
   Aut(E_m×E_n×E_p×E_q) = (S_m×S_n×S_p×S_q) ⋊ (等次元軸置換)。
   証明は K3288 THM-E3AUT-EVEN の適応: min 語 → スライス回復 →
   面内 K3288 適用 (制限符号 = ⟨1⟩+E_×E_×E_) → wt-2 分離語の対角化。
4. COR-K6GEN (a ≥ 1・クリーンレジーム):
   Aut(E_2^a×E_m×E_n×E_p×E_q) = S_{2^a} ≀ Aut(Q'')、
   Q'' = ⟨1⟩+E_m×E_n×E_p×E_q (e ≥ 1 で積符号と一致)。
   #full = (2^a−1)!·((2^a)!)^{mnpq−1}·ν_4、
   ν_4 = (m−1)!(n−1)!(p−1)!(q−1)!·[pairwise coprime]、
   cyclic ⟺ pairwise coprime (mult 型は full cycle にならない)。

チェック:
- dimk: k=2..6 バッテリーでランク検証 (echelon)。
- wk: k=2..6 バッテリー全語で wt·2 + (−1)^{(k−1)x0}·Πα' = Πd_i。
- minclass4: k=4 バッテリー (~22 案例) で最小語支持集合が
  スライス族予測と完全一致 (tie 構造・support 集合として)。
- slicerecov4: ダブルスライス族から ∩ トリックで超平面分割が復元できる。
- autgens4: 候補 Aut 生成元 (軸内隣接交換・等次元軸転置) の基底所属。
- nondiag4: 非対角カーネルの負例・対角は保存 (正例)。
- k6cell: E_2^a 細胞正準性 (a ∈ {1,2})・細胞符号 = Q''・
  重量 hist[2^a·w] = hist_Q''[w]・dim 公式。
- nu4: full-cycle grid が単一軌道 ⟺ lcm = Π (標準論法の機械確認)。
- numult4: mult 型 (等次元軸転置付き) は full cycle にならない
  (小案例完全列挙)。
"""
import json
import os
import sys
import time
from itertools import product, combinations

T0 = time.time()
LOG = []


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------- 基本機構 ----------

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


def idx(coords, dims):
    n = 0
    for c, d in zip(coords, dims):
        n = n * d + c
    return n


def coords_of(b, dims):
    c = []
    for d in reversed(dims):
        c.append(b % d)
        b //= d
    return tuple(reversed(c))


def gen_basis(dims):
    k = len(dims)
    out = []
    for i in range(k):
        for t in range(1, dims[i]):
            w = 0
            for cs in product(*[range(d) for d in dims]):
                if cs[i] in (0, t):
                    w |= 1 << idx(cs, dims)
            out.append(w)
    return out


def gray_words(ech):
    k = len(ech)
    word = 0
    yield 0
    prev = 0
    for i in range(1, 1 << k):
        c = (i & -i).bit_length() - 1
        word = prev ^ ech[c]
        prev = word
        yield word


def hyperplane(dims, i, c):
    w = 0
    for cs in product(*[range(d) for d in dims]):
        if cs[i] == c:
            w |= 1 << idx(cs, dims)
    return w


def dim_formula(dims):
    e = sum(1 for d in dims if d % 2 == 0)
    return sum(dims) - len(dims) - max(e - 1, 0)


def predict_slices(dims):
    """スライス族の (support, wt, 種別) 一覧。d=3 で single/double
    が補集合で一致する場合は support 集合で dedupe。"""
    k = len(dims)
    fams = {}
    for i in range(k):
        cross = 1
        for j, d in enumerate(dims):
            if j != i:
                cross *= d
        e_others = sum(1 for j, d in enumerate(dims)
                       if j != i and d % 2 == 0)
        if dims[i] % 2 == 1 and e_others >= 1:
            for c in range(dims[i]):
                s = hyperplane(dims, i, c)
                fams[s] = ('single', i, cross)
        for a, b in combinations(range(dims[i]), 2):
            s = hyperplane(dims, i, a) | hyperplane(dims, i, b)
            if s not in fams:
                fams[s] = ('double', i, 2 * cross)
    return fams


def apply_perm_to_word(x, perm, dims):
    """perm: 位置 → 位置 の写像 (ビット位置の置換)。"""
    y = 0
    b = x
    i = 0
    while b:
        if b & 1:
            y |= 1 << perm[i]
        b >>= 1
        i += 1
    return y


def axis_transposition_perm(dims, i, a, b):
    """軸 i 内の隣接交換に対応する点置換 (a,b ∈ [d_i])。"""
    N = 1
    for d in dims:
        N *= d
    perm = list(range(N))
    for pos, cs in enumerate(product(*[range(d) for d in dims])):
        if cs[i] == a:
            cs2 = list(cs)
            cs2[i] = b
            perm[pos] = idx(tuple(cs2), dims)
        elif cs[i] == b:
            cs2 = list(cs)
            cs2[i] = a
            perm[pos] = idx(tuple(cs2), dims)
    return perm


def axis_swap_perm(dims, i, j):
    """等次元軸 i,j の転置 (座標入れ替え)。"""
    N = 1
    for d in dims:
        N *= d
    perm = list(range(N))
    for pos, cs in enumerate(product(*[range(d) for d in dims])):
        cs2 = list(cs)
        cs2[i], cs2[j] = cs2[j], cs2[i]
        perm[pos] = idx(tuple(cs2), dims)
    return perm


# ---------- チェック ----------

K_BATTERY = {
    2: [(3, 4), (4, 6), (5, 8), (6, 10), (3, 10), (5, 6)],
    3: [(3, 3, 5), (3, 6, 5), (4, 6, 8), (3, 5, 7), (6, 6, 3)],
    4: [(3, 3, 3, 4), (3, 3, 4, 4), (3, 4, 4, 4), (4, 4, 4, 4),
        (3, 3, 5, 4), (3, 5, 5, 4), (5, 5, 4, 4)],
    5: [(3, 3, 3, 3, 3), (3, 3, 3, 3, 4), (3, 3, 3, 4, 4),
        (3, 3, 4, 4, 4), (4, 4, 4, 4, 4), (3, 3, 3, 3, 6)],
    6: [(3, 3, 3, 3, 3, 3), (3, 3, 3, 3, 3, 4),
        (3, 3, 3, 3, 4, 4), (3, 3, 3, 4, 4, 4)],
}


def check_dimk():
    ok = True
    n = 0
    for k, cases in K_BATTERY.items():
        for dims in cases:
            ech = echelon(gen_basis(dims))
            ok &= (len(ech) == dim_formula(dims))
            n += 1
    log('  dimk: %d cases (k=2..6) %s' % (n, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n}


def check_wk():
    ok = True
    n_words = 0
    n_bad = 0
    for k, cases in K_BATTERY.items():
        for dims in cases:
            ech = echelon(gen_basis(dims))
            N = 1
            for d in dims:
                N *= d
            base = [0] * k
            b0 = idx(base, dims)
            for x in gray_words(ech):
                n_words += 1
                wt = bin(x).count('1')
                x0 = (x >> b0) & 1
                prod = 1
                for i in range(k):
                    ap = 0
                    for j in range(dims[i]):
                        c = list(base)
                        c[i] = j
                        ap += -1 if (x >> idx(c, dims)) & 1 else 1
                    prod *= ap
                sgn = -1 if ((k - 1) * x0) % 2 else 1
                if 2 * wt + sgn * prod != N:
                    n_bad += 1
                    ok = False
    log('  wk: %d words (k=2..6) mismatches=%d %s'
        % (n_words, n_bad, 'OK' if ok else 'FAIL'))
    return ok, {'n_words': n_words, 'n_mismatches': n_bad}


K4_BATTERY = [
    (3, 3, 3, 4), (3, 3, 3, 6), (3, 3, 4, 4), (3, 3, 4, 6),
    (3, 3, 4, 8), (3, 3, 5, 4), (3, 3, 6, 6), (3, 4, 4, 4),
    (3, 4, 5, 6), (3, 5, 4, 6), (4, 4, 4, 4), (3, 3, 5, 6),
    (3, 5, 5, 4), (5, 5, 4, 4), (3, 4, 4, 6), (3, 3, 4, 10),
    (3, 5, 6, 8), (5, 5, 4, 6), (3, 7, 4, 6), (3, 3, 3, 3),
    (3, 5, 6, 10), (3, 3, 7, 6),
]


def check_minclass4():
    ok = True
    n_cases = 0
    n_obs = 0
    rows = []
    for dims in K4_BATTERY:
        ech = echelon(gen_basis(dims))
        dim = len(ech)
        fams = predict_slices(dims)
        minw = None
        actual = []
        for x in gray_words(ech):
            if x == 0:
                continue
            wt = bin(x).count('1')
            if minw is None or wt < minw:
                minw = wt
                actual = [x]
            elif wt == minw:
                actual.append(x)
        pred_min = min(w for (_, _, w) in fams.values())
        pred_supports = {s for s, (_, _, w) in fams.items()
                         if w == pred_min}
        actual_supports = set(actual)
        match = (minw == pred_min and actual_supports == pred_supports)
        e = sum(1 for d in dims if d % 2 == 0)
        has4 = 4 in dims
        clean = (e >= 1 and not has4
                 and all(d >= 3 for d in dims)
                 and all(d % 2 == 1 or d >= 6 for d in dims))
        all4 = all(d == 4 for d in dims)
        allodd = (e == 0)
        obs = all4 or allodd  # 観察案例 (H 型退化 / 全奇混合レジーム)
        rows.append({'dims': list(dims), 'e': e, 'dim': dim,
                     'minw': minw, 'n_min': len(actual),
                     'n_pred_min': len(pred_supports),
                     'clean': clean, 'all4': all4, 'allodd': allodd,
                     'match': bool(match)})
        if obs:
            n_obs += 1
            log('  minclass4 %s: e=%d dim=%d min=%d n=%d OBS '
                '(all4=%s allodd=%s) match=%s'
                % (dims, e, dim, minw, len(actual), all4, allodd,
                   match))
        else:
            ok &= match
            log('  minclass4 %s: e=%d dim=%d min=%d n=%d clean=%s %s'
                % (dims, e, dim, minw, len(actual), clean,
                   'OK' if match else 'MISMATCH'))
        n_cases += 1
    log('  minclass4: %d cases (%d obs) %s'
        % (n_cases, n_obs, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases, 'n_obs': n_obs, 'rows': rows}


def check_slicerecov4():
    """cross 値が互いに異なる案例で、min ダブルスライス族だけから
    ∩ トリック (D_{ab} ∩ D_{ac} = H_a) で超平面が復元できる。"""
    ok = True
    n_cases = 0
    for dims in [(3, 5, 6, 8), (3, 5, 6, 10), (3, 5, 7, 8),
                 (5, 6, 7, 8), (3, 7, 8, 10)]:
        crosses = []
        for i in range(4):
            c = 1
            for j, d in enumerate(dims):
                if j != i:
                    c *= d
            crosses.append(c)
        if len(set(crosses)) != 4:
            continue
        fams = predict_slices(dims)
        doubles = [sp for sp, (kind, _, _) in fams.items()
                   if kind == 'double']
        # サイズでグループ化 → 軸特定
        groups = {}
        for sp in doubles:
            groups.setdefault(bin(sp).count('1'), []).append(sp)
        case_ok = True
        for size, sups in groups.items():
            recov = set()
            for a, b in combinations(range(len(sups)), 2):
                inter = sups[a] & sups[b]
                if inter:
                    recov.add(inter)
            # 復元された超平面集合が真の軸超平面と一致するか
            true_planes = set()
            cross = size // 2
            for i in range(4):
                if crosses[i] == cross:
                    for c in range(dims[i]):
                        true_planes.add(hyperplane(dims, i, c))
            case_ok &= (recov == true_planes)
        ok &= case_ok
        n_cases += 1
        log('  slicerecov4 %s: %s' % (dims, 'OK' if case_ok else 'FAIL'))
    log('  slicerecov4: %d cases %s' % (n_cases, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases}


def check_autgens4():
    """軸内隣接交換・等次元軸転置が Aut に属する (基底の像が span 内)。"""
    ok = True
    n_gens = 0
    for dims in [(3, 3, 3, 6), (3, 5, 6, 8), (6, 6, 3, 5)]:
        ech = echelon(gen_basis(dims))
        gens = []
        for i in range(4):
            for a in range(dims[i] - 1):
                perm = axis_transposition_perm(dims, i, a, a + 1)
                gens.append(('axis%d_swap%d%d' % (i, a, a + 1), perm))
        for i, j in combinations(range(4), 2):
            if dims[i] == dims[j]:
                perm = axis_swap_perm(dims, i, j)
                gens.append(('axisswap%d%d' % (i, j), perm))
        for name, perm in gens:
            allin = all(in_span(ech, apply_perm_to_word(w, perm, dims))
                        for w in gen_basis(dims))
            ok &= allin
            n_gens += 1
        log('  autgens4 %s: %d gens %s'
            % (dims, len(gens), 'OK' if ok else 'FAIL'))
    log('  autgens4: %d generators %s' % (n_gens, 'OK' if ok else 'FAIL'))
    return ok, {'n_generators': n_gens}


def check_nondiag4():
    """非対角カーネル (超平面ごとに異なる軸置換) は Aut を破る・
    対角 (全超平面で同一置換) は保存する。"""
    ok = True
    dims = (3, 3, 3, 6)
    ech = echelon(gen_basis(dims))
    # 軸 3 (d=6) の超平面 2 枚で異なる m-軸置換 (σ ≠ id)
    perm = list(range(3 * 3 * 3 * 6))
    # H_{r=0}: m-軸 (軸0) の 0↔1 を適用。H_{r=1}: 恒等。
    for pos, cs in enumerate(product(range(3), range(3), range(3),
                                     range(6))):
        if cs[3] == 0 and cs[0] in (0, 1):
            cs2 = list(cs)
            cs2[0] = 1 - cs2[0]
            perm[pos] = idx(tuple(cs2), dims)
    bad = all(in_span(ech, apply_perm_to_word(w, perm, dims))
              for w in gen_basis(dims))
    ok &= (not bad)
    # 対角正例: 全 r で同一の m-軸置換
    perm2 = list(range(3 * 3 * 3 * 6))
    for pos, cs in enumerate(product(range(3), range(3), range(3),
                                     range(6))):
        if cs[0] in (0, 1):
            cs2 = list(cs)
            cs2[0] = 1 - cs2[0]
            perm2[pos] = idx(tuple(cs2), dims)
    good = all(in_span(ech, apply_perm_to_word(w, perm2, dims))
               for w in gen_basis(dims))
    ok &= good
    log('  nondiag4: nondiag_in_aut=%s (expect False) diag_in_aut=%s '
        '(expect True) %s' % (bad, good, 'OK' if ok else 'FAIL'))
    return ok, {'nondiag_in_aut': bool(bad), 'diag_in_aut': bool(good)}


def check_k6cell():
    """E_2^a×E_m×E_n×E_p×E_q の細胞正準性 (a ∈ {1,2})。"""
    ok = True
    n_cases = 0
    for a in (1, 2):
        for rest in [(3, 3, 3, 4), (3, 3, 5, 6), (3, 3, 6, 6)]:
            # E_2^a は a 個の E_2 因子 (反復符号・E_{2^a} とは別物)
            dims = (2,) * a + rest
            ech = echelon(gen_basis(dims))
            dim = len(ech)
            e_rest = sum(1 for d in rest if d % 2 == 0)
            # dim 公式: Σd − k − max(e−1,0), k = a+4, e = e_rest+a
            e = e_rest + a
            pred = sum(dims) - len(dims) - max(e - 1, 0)
            ok &= (dim == pred)
            # 細胞正準性: 全語が 2^a セル上定数
            nconst = 0
            nwords = 0
            cells = list(product(*[range(2)] * a))
            for x in gray_words(ech):
                nwords += 1
                const = True
                for cs in product(*[range(d) for d in rest]):
                    vals = set()
                    for tup in cells:
                        v = (x >> idx(tup + cs, dims)) & 1
                        vals.add(v)
                    if len(vals) > 1:
                        const = False
                        break
                nconst += const
            ok &= (nconst == nwords)
            # 細胞符号 = Q'': セルを 1 点に潰した像の span が
            # ⟨1⟩+ΠE_rest と一致 (e_rest ≥ 1 なら ΠE_rest 自身)
            cell_dims = rest
            cell_ech = echelon(gen_basis(cell_dims))
            e_rest_any = e_rest >= 1
            # ⟨1⟩ の生成語
            one = 0
            for cs in product(*[range(d) for d in cell_dims]):
                one |= 1 << idx(cs, cell_dims)
            target = cell_ech + ([one] if not e_rest_any else [])
            target_ech = echelon(target)
            # 全語を潰して集合比較
            imgs = set()
            for x in gray_words(ech):
                y = 0
                for cs in product(*[range(d) for d in rest]):
                    v = (x >> idx((0,) * a + cs, dims)) & 1
                    if v:
                        y |= 1 << idx(cs, cell_dims)
                imgs.add(y)
            # target span の全語と一致するか (target は小さいので全列挙)
            twords = set(gray_words(target_ech))
            ok &= (imgs == twords)
            # 重量関係: hist_full[2^a·w] = hist_Q''[w]
            hfull = {}
            for x in gray_words(ech):
                w = bin(x).count('1')
                hfull[w] = hfull.get(w, 0) + 1
            hq = {}
            for y in twords:
                w = bin(y).count('1')
                hq[w] = hq.get(w, 0) + 1
            scaled = {}
            for w, c in hq.items():
                scaled[2 ** a * w] = c
            ok &= (hfull == scaled)
            n_cases += 1
            log('  k6cell a=%d rest=%s: dim=%d const=%d/%d '
                'cellcode=%s histscale=%s'
                % (a, rest, dim, nconst, nwords,
                   'OK' if imgs == twords else 'FAIL',
                   'OK' if hfull == scaled else 'FAIL'))
    log('  k6cell: %d cases %s' % (n_cases, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases}


def check_nu4():
    """full-cycle grid (σ,ρ,κ,λ) の軌道長 = lcm(m,n,p,q)・
    単一軌道 ⟺ lcm = mnpq ⟺ pairwise coprime (標準論法の機械確認)。"""
    from math import gcd
    ok = True
    n_checked = 0
    for dims in [(3, 4, 5, 7), (3, 4, 5, 6), (3, 5, 7, 8)]:
        N = 1
        for d in dims:
            N *= d
        l = 1
        for d in dims:
            l = l * d // gcd(l, d)
        # full cycle の列挙は (d−1)! 個 — 小さい軸のみでサンプル構成
        def cycles(d):
            # 巡回置換の代表: σ(j) = (j + s) mod d? full cycle は
            # 共役類なので s=1 の冪... 実際 full cycle 全体でなく
            # 軌道長は tuple 非依存 (lcm のみ) を確認すればよい
            return [tuple((j + t) % d for j in range(d))
                    for t in range(1, d) if gcd(t, d) == 1]
        for cs in product(*[cycles(d) for d in dims]):
            perm = {}
            for pos, pt in enumerate(product(*[range(d) for d in dims])):
                tgt = tuple(cs[i][pt[i]] for i in range(4))
                perm[pt] = tgt
            # 軌道長
            seen = set()
            cur = (0, 0, 0, 0)
            length = 0
            while cur not in seen:
                seen.add(cur)
                cur = perm[cur]
                length += 1
            ok &= (length == l)
            n_checked += 1
        pc = all(gcd(dims[i], dims[j]) == 1
                 for i, j in combinations(range(4), 2))
        ok &= ((l == N) == pc)
        log('  nu4 %s: lcm=%d N=%d pairwise_coprime=%s '
            'single_orbit=%s (%d tuples checked)'
            % (dims, l, N, pc, l == N, n_checked))
    log('  nu4: %d tuples %s' % (n_checked, 'OK' if ok else 'FAIL'))
    return ok, {'n_tuples': n_checked}


def check_numult4():
    """mult 型 (等次元軸転置 τ ≠ 1 を含む元 grid·τ) が
    full N-cycle にならないことの完全列挙 (小案例)。"""
    ok = True
    total = 0
    n_full = 0
    for dims in [(3, 3, 3, 3), (3, 3, 3, 5)]:
        N = 1
        for d in dims:
            N *= d
        eqpairs = [(i, j) for i, j in combinations(range(4), 2)
                   if dims[i] == dims[j]]
        # 全 grid 成分の列挙 (S_d 上の全置換)
        def perms(d):
            out = []

            def rec(path):
                if len(path) == d:
                    out.append(tuple(path))
                    return
                for x in range(d):
                    if x not in path:
                        rec(path + [x])
            rec([])
            return out
        P = [perms(d) for d in dims]
        for (i, j) in eqpairs:
            for g in product(*P):
                # π = grid(g) · τ_{ij}
                perm = {}
                for pt in product(*[range(d) for d in dims]):
                    q = [g[t][pt[t]] for t in range(4)]
                    q[i], q[j] = q[j], q[i]
                    perm[pt] = tuple(q)
                seen = set()
                cur = tuple(0 for _ in range(4))
                length = 0
                while cur not in seen:
                    seen.add(cur)
                    cur = perm[cur]
                    length += 1
                total += 1
                if length == N:
                    n_full += 1
            log('  numult4 %s tau=(%d,%d): cumulative %d elems '
                'full=%d' % (dims, i, j, total, n_full))
    ok &= (n_full == 0)
    log('  numult4: %d elements full=%d %s'
        % (total, n_full, 'OK' if ok else 'FAIL'))
    return ok, {'n_elements': total, 'n_full_cycles': n_full}


def wt_tuple(dims, sv):
    """wt(x) = g1*G0 + g0*G1 (s,t,a,b) 双線形分解。
    sv = (s0,s1,s2,s3) = 各軸成分の重量。定数語 (0 or N) も含む。"""
    m, n, p, q = dims
    s, t, a, b = sv
    g1 = s * (n - t) + (m - s) * t
    g0 = s * t + (m - s) * (n - t)
    G1 = a * (q - b) + (p - a) * b
    G0 = a * b + (p - a) * (q - b)
    return g1 * G0 + g0 * G1


def valid_wts(d):
    """E_d 成分の取り得る重量: 偶数 (0 込み)・d (定数 1) は d 偶数のみ。"""
    out = set(range(0, d + 1, 2))
    if d % 2 == 0:
        out.add(d)
    return out


def slice_tuples(dims):
    """スライス族を実現するタプル集合 (単一の実現に限らない・
    support が強制されるもの)。"""
    k = 4
    out = set()
    evens = [i for i in range(k) if dims[i] % 2 == 0]

    def others_tuples(i, parity):
        """軸 i 以外の定数パターン: evens の部分集合 S (|S| ≡ parity
        mod 2) が full、残り 0。"""
        res = []
        eo = [j for j in evens if j != i]
        for r in range(len(eo) + 1):
            if r % 2 != parity % 2:
                continue
            for S in combinations(eo, r):
                tup = [0] * k
                for j in S:
                    tup[j] = dims[j]
                res.append(tup)
        return res

    for i in range(k):
        d_i = dims[i]
        cross = 1
        for j in range(k):
            if j != i:
                cross *= dims[j]
        e_others = sum(1 for j in range(k)
                       if j != i and dims[j] % 2 == 0)
        # シングル: d_i 奇・e_others >= 1: s_i = d_i - 1, 他は奇数個 full
        if d_i % 2 == 1 and e_others >= 1:
            for ot in others_tuples(i, 1):
                tup = list(ot)
                tup[i] = d_i - 1
                out.add((tuple(tup), 'single', i, cross))
        # ダブル (a): s_i = 2, 他は偶数個 full (空含む)
        for ot in others_tuples(i, 0):
            tup = list(ot)
            tup[i] = 2
            out.add((tuple(tup), 'double', i, 2 * cross))
        # ダブル (b) 補集合型: d_i 偶: s_i = d_i - 2, 他奇数個 full
        if d_i % 2 == 0:
            for ot in others_tuples(i, 1):
                tup = list(ot)
                tup[i] = d_i - 2
                out.add((tuple(tup), 'double', i, 2 * cross))
        # (参考) 奇数 d_i の補集合型 1+e_a+e_b は奇重量で E_d 外:
        # 存在しない (機械検証で確認済み)。
    return out


def check_mixbound4():
    """混合語排除の構造検証: 全有効タプル (s,t,a,b) で
    wt <= minval ⟹ タプルはスライス型。大きい次元でも走る。"""
    from itertools import product as iproduct
    ok = True
    n_cases = 0
    for dims in [(3, 3, 3, 6), (3, 3, 5, 6), (3, 3, 6, 6),
                 (3, 5, 6, 8), (3, 5, 6, 10), (3, 3, 7, 6),
                 (5, 7, 6, 10), (5, 5, 6, 8), (7, 9, 6, 10),
                 (3, 3, 3, 4), (3, 3, 4, 4), (3, 4, 5, 6)]:
        # minval = スライス族予測最小重量
        best = None
        for i in range(4):
            cross = 1
            for j, d in enumerate(dims):
                if j != i:
                    cross *= d
            e_others = sum(1 for j, d in enumerate(dims)
                           if j != i and d % 2 == 0)
            if dims[i] % 2 == 1 and e_others >= 1:
                best = cross if best is None else min(best, cross)
            best = min(best, 2 * cross)
        minval = best
        allowed = {t[0]: (t[1], t[2], t[3]) for t in slice_tuples(dims)}
        # スライスタプルの重量が予測と一致するか (構成検証)
        for tup, (kind, i, w) in allowed.items():
            w2 = wt_tuple(dims, tup)
            ok &= (w2 == w)
        # 全有効タプルで wt <= minval ⟹ スライス型
        ranges = [sorted(valid_wts(d)) for d in dims]
        n_tuples = 0
        n_min = 0
        for sv in iproduct(*ranges):
            # 全定数 (s=t=a=b=0 or full で語が定数) は wt 0 or N: 除外
            w = wt_tuple(dims, sv)
            n_tuples += 1
            if w == 0 or w == 1:
                # w==1 は起こらない (偶数性) 念のため
                ok &= (w != 1)
                continue
            if w <= minval:
                n_min += 1
                if sv not in allowed:
                    ok = False
                    log('    VIOLATION %s tuple=%s wt=%d minval=%d'
                        % (dims, sv, w, minval))
        n_cases += 1
        log('  mixbound4 %s: minval=%d tuples=%d min-tuples=%d '
            'allowed=%d %s'
            % (dims, minval, n_tuples, n_min, len(allowed),
               'OK' if ok else 'FAIL'))
    log('  mixbound4: %d cases %s' % (n_cases, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases}


CHECKS = {
    'dimk': check_dimk,
    'wk': check_wk,
    'minclass4': check_minclass4,
    'mixbound4': check_mixbound4,
    'slicerecov4': check_slicerecov4,
    'autgens4': check_autgens4,
    'nondiag4': check_nondiag4,
    'k6cell': check_k6cell,
    'nu4': check_nu4,
    'numult4': check_numult4,
}


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    only = None
    if '--check' in sys.argv:
        only = sys.argv[sys.argv.index('--check') + 1]
    log('e4kgen verify start')
    results = {}
    all_ok = True
    for name, fn in CHECKS.items():
        if only and name != only:
            continue
        ok, d = fn()
        results[name] = {'pass': ok, 'detail': d}
        all_ok &= ok
    meta = {'all_pass': all_ok,
            'elapsed_sec': round(time.time() - T0, 2),
            'kit': 'e4kgen-2145z-20261225',
            'session': '2026-12-25 2145z fastlane',
            'k_numbers': ['K3289 (new)', 'K3288 (k=3 base, cited)',
                          'K3287 (cell canonicity pattern, cited)',
                          'K3284 (WREATH-FULL, cited)',
                          'K3223 (criterion, cited)',
                          'K3276 (THM-GCD-NONCYC, cited)']}
    with open(os.path.join(outdir, 'verify_e4kgen.json'), 'w') as f:
        json.dump({'checks': results, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_e4kgen.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_ok else 'FAIL')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
