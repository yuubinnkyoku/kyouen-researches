#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_mixmstar.py — K3292 MIXMSTAR 検証器 (stdlib のみ・決定的)

主張 (K3292・claim 2026-12-25 2145z):
1. **THM-MIXMSTAR** (一般次元パリティ・一般 k ≥ 2・全称証明):
   M* = max(A, B1, B2, B3)、min(ΠE_{d_i}) = (N − M*)/2 は閉形式。
   - A = N·(D−4)/D (D = max d_i ≥ 4・D=4 で 0・D=3 で −∞):
     負因子 0 個の族の最大 (最大次元を 1 段下げる)。
   - B1 = N·(R−4)/R (偶数次元 ≥ 2 個・R = 「残り」の最大次元
     (反転する 2 偶数軸は最小の偶数 2 つを選ぶ)・R ≥ 4):
     偶数 2 つを最下段 (因子 −1・|因子| = 1) に落とし残りの
     最大次元を 1 段下げる族。k = 2 では無効。
   - B2 = N·(O−2)/O (偶数 ≥ 1・奇数 ≥ 1・O = 最大奇数次元):
     偶数 1 つを最下段 (因子 1) + 最大奇数を最下段 (因子
     (O−2)/O) に落とす族。
   - B3 = N·(O_1−2)(O_2−2)/(O_1 O_2) (奇数 ≥ 2・O_1, O_2 =
     最大 2 つの奇数次元): 奇数 2 つを最下段に落とす族
     (K3291 THM-ODD-MSTAR の F2)。
   証明: 積正のタプルは負因子 0 個 (→A) か偶数個。偶数個の
   場合、偶数次元の最下段は |因子| = 1 (α = −d) で他の
   負因子は |因子| ≤ (d−2)/d。2 負因子の最大は B1/B2/B3 の
   いずれか・4 個以上・「負 + 緩やか低下」の組合せはすべて
   既存族以下 (追加の因子は ≤ 1・奇数最下段因子 < 1)。
   積 = N (偶数 2 つ最下段 + 残り天頂) はちょうど除外される。
2. **COR-HAD**: M* = 0 ⟺ 全次元 = 4。このとき min = N/2 で、
   さらに非ゼロ語は x = 1 (wt = N) を除き全て wt = N/2
   (証明: x ↦ x+1 が 1 ∈ 符号で移る・wt(x)+wt(x+1) = N・
   両方 ≥ min = N/2)。K3289 OBS-E4-HAD ((4,4,4,4) 510 語
   wt 128) の完全な説明と一般化: (4,...,4) の重量分布は
   {0: 1, N/2: 2^dim − 2, N: 1}。

チェック:
- mixcfopt: 混合パリティバッテリー (k=2..6・次元 3..12・
  約 400 タプル) で閉形式が K3290 の有限最適化 m_star と
  完全一致 (min 値)。
- all4: (4,4), (4,4,4), (4,4,4,4), (4,4,4,4,4) の全語列挙で
  重量分布 {0: 1, N/2: 2^dim−2, N: 1} を直接検証
  (OBS-E4-HAD の再導出・一般化)。
- enumspot: 混合パリティ 14 案例の全語列挙 min == 閉形式。
- obsreg3: K3289 OBS-E4-HAD (4,4,4,4) の 510 語 wt 128 を
  COR-HAD から導出。
"""
import json
import os
import sys
import time
from itertools import combinations_with_replacement, product
from math import comb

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


def idx(coords, dims):
    n = 0
    for c, d in zip(coords, dims):
        n = n * d + c
    return n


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
    prev = 0
    yield 0
    for i in range(1, 1 << k):
        c = (i & -i).bit_length() - 1
        prev = prev ^ ech[c]
        yield prev


def a_set(d):
    out = []
    s = d if d % 2 == 0 else d - 1
    while s >= 0:
        out.append(d - 2 * s)
        s -= 2
    return out


def m_star(dims):
    """K3290 の有限最適化 (独立経路)。"""
    N = 1
    for d in dims:
        N *= d
    best = None
    for al in product(*[a_set(d) for d in dims]):
        p = 1
        for a in al:
            p *= a
        if p >= N:
            continue
        if best is None or p > best:
            best = p
    return best


def cf_mstar(dims):
    """THM-MIXMSTAR 閉形式。返り値: (M*, family)。"""
    N = 1
    for d in dims:
        N *= d
    k = len(dims)
    D = max(dims)
    odds = sorted([d for d in dims if d % 2 == 1], reverse=True)
    evens = sorted([d for d in dims if d % 2 == 0])
    # 候補: (M* 候補値, 分母, 族名)
    cands = []
    # A: 負因子 0 個
    if D >= 4:
        cands.append(((D - 4) * N, D, 'A'))
    # B1: 偶数 2 つ最下段 + 残り最大を 1 段下げ
    if len(evens) >= 2 and k >= 3:
        rest = sorted(dims)
        # 最小の偶数 2 軸を除外
        tmp = list(dims)
        for v in evens[:2]:
            tmp.remove(v)
        R = max(tmp)
        if R >= 4:
            cands.append(((R - 4) * N, R, 'B1'))
    # B2: 偶数 1 つ最下段 + 最大奇数最下段
    if evens and odds:
        O = odds[0]
        cands.append(((O - 2) * N, O, 'B2'))
    # B3: 奇数 2 つ最下段
    if len(odds) >= 2:
        O1, O2 = odds[0], odds[1]
        cands.append(((O1 - 2) * (O2 - 2) * N, O1 * O2, 'B3'))
    best = None
    fam = None
    for num, den, name in cands:
        # num/den が整数の M* 候補 (達成可能タプルの積なので割り切れる)
        if num % den != 0:
            # 割り切れない場合はそのタプルが不達成 → スキップ
            # (理論上起こらないはず・検証で捕捉)
            log('    WARN non-integer candidate %s %s' % (dims, name))
            continue
        v = num // den
        if best is None or v > best:
            best = v
            fam = name
    return best, fam


def enum_min(dims):
    ech = echelon(gen_basis(dims))
    minw = None
    for x in gray_words(ech):
        if x == 0:
            continue
        wt = bin(x).count('1')
        if minw is None or wt < minw:
            minw = wt
    return minw


def check_mixcfopt():
    battery = []
    for r in range(2, 7):
        pool = {2: [3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
                3: [3, 4, 5, 6, 7, 8, 9, 10],
                4: [3, 4, 5, 6, 8, 10],
                5: [3, 4, 5, 6, 8],
                6: [3, 4, 5, 6]}[r]
        battery.extend(combinations_with_replacement(pool, r))
    ok = True
    n = 0
    for dims in battery:
        M_opt = m_star(dims)
        M_cf, fam = cf_mstar(dims)
        N = 1
        for d in dims:
            N *= d
        match = (M_opt == M_cf)
        ok &= match
        n += 1
        if not match:
            log('  mixcfopt MISMATCH %s: opt=%d cf=%d(%s)'
                % (dims, M_opt, M_cf, fam))
    log('  mixcfopt: %d tuples %s' % (n, 'OK' if ok else 'FAIL'))
    return ok, {'n_tuples': n}


def check_all4():
    ok = True
    for k in range(2, 6):
        dims = tuple([4] * k)
        ech = echelon(gen_basis(dims))
        N = 4 ** k
        half = N // 2
        dim = 4 * k - k - (k - 1)
        dist = {0: 0, half: 0, N: 0}
        other = 0
        for x in gray_words(ech):
            wt = bin(x).count('1')
            if wt in dist:
                dist[wt] += 1
            else:
                other += 1
        expect = {0: 1, half: (1 << dim) - 2, N: 1}
        match = (dist == expect and other == 0)
        ok &= match
        log('  all4 k=%d: dist=%s expect=%s other=%d %s'
            % (k, dist, expect, other, 'OK' if match else 'MISMATCH'))
    log('  all4: 4 cases %s' % ('OK' if ok else 'FAIL'))
    return ok, {'n_cases': 4}


def check_enumspot():
    cases = [
        (3, 4), (5, 4), (3, 4, 4), (4, 6), (4, 4, 6), (6, 10, 3),
        (3, 6, 5), (4, 6, 8), (3, 5, 6, 8), (6, 6, 5), (5, 6, 5),
        (8, 6, 5), (3, 8, 5), (3, 10, 5),
    ]
    ok = True
    n_words = 0
    for dims in cases:
        ech = echelon(gen_basis(dims))
        minw = None
        for x in gray_words(ech):
            if x == 0:
                continue
            wt = bin(x).count('1')
            if minw is None or wt < minw:
                minw = wt
            n_words += 1
        M_cf, fam = cf_mstar(dims)
        N = 1
        for d in dims:
            N *= d
        pred = (N - M_cf) // 2
        match = (minw == pred)
        ok &= match
        log('  enumspot %s: enum=%d cf=%d family=%s %s'
            % (dims, minw, pred, fam, 'OK' if match else 'MISMATCH'))
    log('  enumspot: %d cases %d words %s'
        % (len(cases), n_words, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': len(cases), 'n_words': n_words}


def check_obsreg3():
    """K3289 OBS-E4-HAD: (4,4,4,4) 510 語 wt 128 を COR-HAD から導出。"""
    ok = True
    dims = (4, 4, 4, 4)
    M_cf, fam = cf_mstar(dims)
    N = 256
    match = (M_cf == 0 and fam == 'A')
    ok &= match
    log('  obsreg3 (4,4,4,4): M*=%d (expect 0, family A) %s'
        % (M_cf, 'OK' if match else 'MISMATCH'))
    # COR-HAD: min = N/2 = 128・非ゼロ語 511 個中 510 個が wt 128
    # (残り 1 個は x = 1, wt 256) — all4 チェックで分布検証済み
    min_cf = (N - M_cf) // 2
    match2 = (min_cf == 128)
    ok &= match2
    log('  obsreg3: min=%d (expect 128) %s'
        % (min_cf, 'OK' if match2 else 'MISMATCH'))
    log('  obsreg3: %s' % ('OK' if ok else 'FAIL'))
    return ok, {'n_cases': 2}


CHECKS = {
    'mixcfopt': check_mixcfopt,
    'all4': check_all4,
    'enumspot': check_enumspot,
    'obsreg3': check_obsreg3,
}


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    only = None
    if '--check' in sys.argv:
        only = sys.argv[sys.argv.index('--check') + 1]
    log('mixmstar verify start')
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
            'kit': 'mixmstar-2145z-20261225',
            'session': '2026-12-25 2145z fastlane',
            'k_numbers': ['K3292 (new)', 'K3291 (all-odd special case)',
                          'K3290 (optimization, cross-check)',
                          'K3289 (OBS-E4-HAD, explained)']}
    with open(os.path.join(outdir, 'verify_mixmstar.json'), 'w') as f:
        json.dump({'checks': results, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_mixmstar.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_ok else 'FAIL')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
