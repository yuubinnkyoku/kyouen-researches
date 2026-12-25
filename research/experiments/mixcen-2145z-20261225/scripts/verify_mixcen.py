#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_mixcen.py — K3293 MIXCEN 検証器 (stdlib のみ・決定的)

主張 (K3293・claim 2026-12-25 2145z):
**THM-MIXCEN** (全パリティ・一般 k ≥ 2・全称証明):
  #min(Π_{i=1..k} E_{d_i})
    = (1/2^{max(e−1,0)}) · Σ_{α-タプル: Πα = M*} Π_i C(d_i, s_i)
  (e = 偶数次元の個数・s_i = (d_i − α_i)/2・
   M* = max{Πα_i < N} (K3290 THM-GENMIN))。
証明:
  (1) カーネル (c_i) (c_i ∈ {0, 1_{d_i}}・d_i 偶のみ 1 可・
      #ones 偶) はベクトルタプル (u_i) に**自由**作用し、
      語 ↔ (u_i)/カーネル軌道 (軌道サイズ 2^{max(e−1,0)}・
      K3289 LEM-KDIM)。
  (2) Πα = N − 2·wt は **rep 不変** (K3290 THM-GENMIN の
      文字和積分解)。よって語の重量は全 rep で同値で、
      min 語 ⟺ 全 rep で Πα = M*。
  (3) よって「Πα = M* のベクトルタプル数」= #min 語 ×
      2^{max(e−1,0)}。ベクトルタプル数は α-タプルごとに
      Π C(d_i, s_i) (C(d_i, s_i) > 0 で全タプル達成可能)。
帰結:
  - e = 0 で K3290 THM-ODDCEN に帰着 (補正 1)。
  - 全 4 次元 (K3292 COR-HAD): M* = 0・
    #min = (8^k − 2^k)/2^{k−1} = 2^{2k+1} − 2^... 算術導出:
    k=4 では 4080/8 = 510 語 (K3289 OBS-E4-HAD の語数まで
    算術で出る)。
  - K3290 open「偶数因子を含む一般次元での min 語センサス
    (カーネル軌道の重複計数)」を解決。

チェック:
- mixcen: 混合パリティバッテリー (k=2..5) の全語列挙で
  min 値・min 語数が公式 (最適化 + センサス和 + kernel 補正)
  と完全一致。
- all4cen: (4,4), (4,4,4), (4,4,4,4) の min 語数 30/126/510
  を公式と全語列挙の両方で確認。
- oddreg: 全奇 12 案例で公式 (= K3290 oddcen) の回帰。
- obsreg4: (4,4,4,4) の 510 を算術のみで導出。
"""
import json
import os
import sys
import time
from itertools import product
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


def m_star_tuples(dims):
    """K3290 最適化: (M*, M*-αタプル一覧)。"""
    N = 1
    for d in dims:
        N *= d
    best = None
    tuples = []
    for al in product(*[a_set(d) for d in dims]):
        p = 1
        for a in al:
            p *= a
        if p >= N:
            continue
        if best is None or p > best:
            best = p
            tuples = [al]
        elif p == best:
            tuples.append(al)
    return best, tuples


def cen_formula(dims):
    """THM-MIXCEN: (min, #min, M*)。"""
    M, tuples = m_star_tuples(dims)
    N = 1
    for d in dims:
        N *= d
    e = sum(1 for d in dims if d % 2 == 0)
    kor = 2 ** max(e - 1, 0)
    total = 0
    for al in tuples:
        c = 1
        for d, a in zip(dims, al):
            c *= comb(d, (d - a) // 2)
        total += c
    assert total % kor == 0, (dims, total, kor)
    return (N - M) // 2, total // kor, M


def enum_min_count(dims):
    ech = echelon(gen_basis(dims))
    minw = None
    n_min = 0
    for x in gray_words(ech):
        if x == 0:
            continue
        wt = bin(x).count('1')
        if minw is None or wt < minw:
            minw = wt
            n_min = 1
        elif wt == minw:
            n_min += 1
    return minw, n_min


def check_mixcen():
    cases = [
        (3, 4), (5, 4), (3, 4, 4), (4, 6), (4, 4, 6), (6, 6, 3),
        (3, 6, 5), (4, 6, 8), (6, 6, 5), (5, 6, 5), (8, 6, 5),
        (3, 8, 5), (3, 10, 5), (6, 10, 3), (3, 3, 6), (3, 6, 7),
        (3, 5, 6, 8), (3, 3, 3, 6), (3, 3, 6, 6), (3, 3, 5, 6),
        (3, 5, 6, 10), (3, 3, 7, 6), (5, 5, 6, 8), (3, 3, 3, 4),
        (3, 3, 4, 4), (3, 4, 5, 6), (3, 7, 6, 6), (5, 5, 4, 6),
        (4, 4, 4, 6), (6, 6, 6, 3), (3, 4, 4, 4), (4, 4, 4, 4),
    ]
    ok = True
    n_words = 0
    for dims in cases:
        minw, n_min = enum_min_count(dims)
        pmin, pcnt, M = cen_formula(dims)
        match = (minw == pmin and n_min == pcnt)
        ok &= match
        n_words += 2 ** (sum(dims) - len(dims)
                          - max(sum(1 for d in dims if d % 2 == 0) - 1, 0))
        log('  mixcen %s: min=%d/%d words=%d/%d M*=%d %s'
            % (dims, minw, pmin, n_min, pcnt, M,
               'OK' if match else 'MISMATCH'))
    log('  mixcen: %d cases %d words %s'
        % (len(cases), n_words, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': len(cases), 'n_words': n_words}


def check_all4cen():
    ok = True
    expect = {(4, 4): (8, 30), (4, 4, 4): (32, 126),
              (4, 4, 4, 4): (128, 510)}
    for dims, (emin, ecnt) in expect.items():
        minw, n_min = enum_min_count(dims)
        pmin, pcnt, M = cen_formula(dims)
        match = (minw == pmin == emin and n_min == pcnt == ecnt)
        ok &= match
        log('  all4cen %s: min=%d/%d/%d words=%d/%d/%d %s'
            % (dims, minw, pmin, emin, n_min, pcnt, ecnt,
               'OK' if match else 'MISMATCH'))
    log('  all4cen: 3 cases %s' % ('OK' if ok else 'FAIL'))
    return ok, {'n_cases': 3}


def check_oddreg():
    cases = [
        (3, 3), (3, 5), (5, 5), (3, 3, 3), (3, 3, 5), (3, 5, 5),
        (3, 5, 7), (5, 5, 7), (3, 3, 3, 3), (3, 3, 3, 5),
        (3, 3, 5, 5), (3, 3, 3, 3, 3),
    ]
    ok = True
    for dims in cases:
        minw, n_min = enum_min_count(dims)
        pmin, pcnt, M = cen_formula(dims)
        match = (minw == pmin and n_min == pcnt)
        ok &= match
        log('  oddreg %s: min=%d/%d words=%d/%d %s'
            % (dims, minw, pmin, n_min, pcnt,
               'OK' if match else 'MISMATCH'))
    log('  oddreg: %d cases %s' % (len(cases), 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': len(cases)}


def check_obsreg4():
    """(4,4,4,4) の 510 語を算術のみで導出。"""
    dims = (4, 4, 4, 4)
    pmin, pcnt, M = cen_formula(dims)
    # 手計算: Σ = (8^4 − 2^4) = 4080・kernel 補正 2^3 = 8
    hand = (8 ** 4 - 2 ** 4) // 8
    match = (M == 0 and pmin == 128 and pcnt == 510 and hand == 510)
    log('  obsreg4 (4,4,4,4): M*=%d min=%d words=%d hand=%d %s'
        % (M, pmin, pcnt, hand, 'OK' if match else 'MISMATCH'))
    log('  obsreg4: %s' % ('OK' if match else 'MISMATCH'))
    return match, {'n_cases': 1}


CHECKS = {
    'mixcen': check_mixcen,
    'all4cen': check_all4cen,
    'oddreg': check_oddreg,
    'obsreg4': check_obsreg4,
}


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    only = None
    if '--check' in sys.argv:
        only = sys.argv[sys.argv.index('--check') + 1]
    log('mixcen verify start')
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
            'kit': 'mixcen-2145z-20261225',
            'session': '2026-12-25 2145z fastlane',
            'k_numbers': ['K3293 (new)', 'K3290 (GENMIN/ODDCEN, '
                          'generalized with kernel correction)',
                          'K3292 (COR-HAD, count derived)',
                          'K3289 (OBS-E4-HAD 510, derived)']}
    with open(os.path.join(outdir, 'verify_mixcen.json'), 'w') as f:
        json.dump({'checks': results, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_mixcen.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_ok else 'FAIL')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
