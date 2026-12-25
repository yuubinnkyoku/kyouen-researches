#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_genmin.py — K3290 GENMIN/ODDCEN 検証器 (stdlib のみ・決定的)

主張 (K3290・claim 2026-12-25 2145z):
1. **THM-GENMIN** (一般 k・一般次元・全称証明):
   min(Π_{i=1..k} E_{d_i}) = (N − M*)/2、
   N = Πd_i・M* = max{Πα_i: α_i ∈ A_i, Πα_i < N}・
   A_i = {d_i − 2s: s 偶数, 0 ≤ s ≤ d_i}
       = (d_i 偶) {d_i, d_i−4, ..., −d_i}
       / (d_i 奇) {d_i, d_i−4, ..., 2−d_i}。
   証明 (2行): x(c) = Σ_i u_i(c_i) mod 2 の重量は
   wt = #{c: Σu_i(c_i) 奇} = (N − Π_i α_i)/2
   (α_i = Σ_{c_i}(−1)^{u_i(c_i)} = d_i − 2wt(u_i)、文字和の積分解)、
   語が非ゼロ ⟺ wt > 0 ⟺ Πα < N・ΠA_i の各タプルは達成可能
   (C(d_i, s_i) > 0)。よって min は純粋な算術最適化になる。
   K3288 LEM-E3MIN・K3289 LEM-E4MIN の min 値部分を算術に帰着し
   一般 k へ拡張。
2. **THM-ODDCEN** (全奇次元・全称): カーネル自明 (1_{d_i} が
   奇重量で E_{d_i} 外のため定数 rep は 0 のみ) で語 ↔ (u_i) が
   全単射。min 語の完全センサス:
   #min = Σ_{M*-タプル} Π_i C(d_i, s_i)、s_i = (d_i − α_i)/2、
   タプル分類 (スライス型 = 1 軸 s = 2 他 0 / 混合型) まで算術。
   K3288 観察 ((3,3,3) 27 語・(3,5,5) 25 語・(3,3,5)/(3,5,7)/
   (5,5,7) の extra 30/35/70) と K3289 OBS-E4-ODD ((3,3,3,3) 54 語)
   をすべて導出。

チェック:
- genmin: 小案例の全語列挙 min == (N−M*)/2 (k=2..5・偶奇混在)。
- xval: 混合パリティ k=3/k=4 バッテリー (K3288 E1/E2/E3 対象・
  K3289 LEM-E4MIN 対象次元を含む) で全語列挙 min と算術公式が
  独立経路で一致。
- oddcen: 全奇バッテリーで min 値・min 語数・タプル別センサス・
  スライス/混合分類が公式と完全一致 (全語列挙)。
- obsreg: K3288/K3289 観察案例の算術再導出
  (27/25/10+30/21+35/21+70/54)。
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
    word = 0
    yield 0
    prev = 0
    for i in range(1, 1 << k):
        c = (i & -i).bit_length() - 1
        word = prev ^ ech[c]
        prev = word
        yield word


def a_set(d):
    """A_i = {d − 2s: s 偶数, 0 ≤ s ≤ d}。"""
    out = []
    s = d if d % 2 == 0 else d - 1
    while s >= 0:
        out.append(d - 2 * s)
        s -= 2
    return out


def m_star(dims):
    """M* = max{Πα_i: α_i ∈ A_i, Πα_i < N} と M*-タプル一覧。"""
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


def enum_min(dims, count=False):
    """全語列挙で min 重量 (と min 語数) を実測。"""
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
    return (minw, n_min) if count else minw


def formula_min(dims):
    M, _ = m_star(dims)
    N = 1
    for d in dims:
        N *= d
    return (N - M) // 2


def check_genmin():
    ok = True
    n_cases = 0
    n_words = 0
    battery = [
        (3, 3), (3, 5), (5, 5), (3, 7), (5, 7),
        (3, 3, 3), (3, 3, 5), (3, 5, 5), (3, 5, 7), (5, 5, 7),
        (3, 3, 6), (3, 6, 5), (6, 8, 3), (3, 4, 5), (6, 6, 3),
        (3, 3, 3, 3), (3, 3, 3, 5), (3, 3, 5, 5), (3, 5, 5, 5),
        (3, 3, 3, 6), (3, 3, 6, 6), (3, 5, 6, 8),
        (3, 3, 3, 3, 3), (3, 3, 3, 3, 5),
    ]
    for dims in battery:
        ech = echelon(gen_basis(dims))
        minw = None
        for x in gray_words(ech):
            if x == 0:
                continue
            wt = bin(x).count('1')
            if minw is None or wt < minw:
                minw = wt
            n_words += 1
        pred = formula_min(dims)
        match = (minw == pred)
        ok &= match
        n_cases += 1
        log('  genmin %s: enum min=%d formula=%d %s'
            % (dims, minw, pred, 'OK' if match else 'MISMATCH'))
    log('  genmin: %d cases %d words %s'
        % (n_cases, n_words, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases, 'n_words': n_words}


def check_xval():
    """混合パリティバッテリー: 全語列挙 vs 算術公式 (独立経路)。"""
    ok = True
    n_cases = 0
    k3_cases = [(3, 6, 5), (6, 8, 3), (3, 4, 5), (6, 6, 3), (4, 6, 8),
                (3, 8, 5), (6, 10, 3), (3, 6, 7), (8, 6, 5), (3, 10, 5),
                (6, 6, 5), (3, 3, 6), (5, 6, 5), (10, 10, 3), (3, 6, 3)]
    k4_cases = [(3, 3, 3, 6), (3, 3, 5, 6), (3, 3, 6, 6), (3, 5, 6, 8),
                (3, 5, 6, 10), (3, 3, 7, 6), (5, 5, 6, 8), (3, 3, 3, 4),
                (3, 3, 4, 4), (3, 4, 5, 6), (3, 7, 6, 6), (5, 5, 4, 6)]
    for dims in k3_cases + k4_cases:
        minw = enum_min(dims)
        pred = formula_min(dims)
        M, _ = m_star(dims)
        match = (minw == pred)
        ok &= match
        n_cases += 1
        log('  xval %s: M*=%d enum=%d formula=%d %s'
            % (dims, M, minw, pred, 'OK' if match else 'MISMATCH'))
    log('  xval: %d cases %s' % (n_cases, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases}


def check_oddcen():
    """全奇バッテリー: min 値・min 語数・タプル別センサス・分類。"""
    ok = True
    n_cases = 0
    battery = [
        (3, 3), (3, 5), (5, 5), (3, 7), (5, 7), (7, 7),
        (3, 3, 3), (3, 3, 5), (3, 3, 7), (3, 5, 5), (3, 5, 7),
        (5, 5, 7), (3, 7, 7), (5, 5, 5), (3, 3, 9), (5, 7, 7),
        (3, 5, 9), (3, 3, 3, 3), (3, 3, 3, 5), (3, 3, 5, 5),
        (3, 5, 5, 5), (3, 3, 3, 7), (3, 3, 3, 3, 3),
        (3, 3, 3, 3, 5),
    ]
    for dims in battery:
        minw, n_min = enum_min(dims, count=True)
        M, tuples = m_star(dims)
        pred_min = formula_min(dims)
        census = 0
        n_slice_tuples = 0
        n_mixed_tuples = 0
        for al in tuples:
            c = 1
            for d, a in zip(dims, al):
                s = (d - a) // 2
                c *= comb(d, s)
            census += c
            ss = [(d - a) // 2 for d, a in zip(dims, al)]
            if sorted(ss) == [0] * (len(dims) - 1) + [2]:
                n_slice_tuples += 1
            else:
                n_mixed_tuples += 1
        match = (minw == pred_min and n_min == census)
        ok &= match
        n_cases += 1
        log('  oddcen %s: min=%d/%d words=%d/%d slice-tuples=%d '
            'mixed-tuples=%d %s'
            % (dims, minw, pred_min, n_min, census, n_slice_tuples,
               n_mixed_tuples, 'OK' if match else 'MISMATCH'))
    log('  oddcen: %d cases %s' % (n_cases, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': n_cases}


def check_obsreg():
    """K3288/K3289 観察案例の算術再導出。"""
    ok = True
    # (dims, 期待: min, 総min語数, スライス語数, 混合語数)
    expected = [
        ((3, 3, 3), 12, 27, 0, 27),
        ((3, 5, 5), 24, 25, 0, 25),
        ((3, 3, 5), 18, 40, 10, 30),
        ((3, 5, 7), 30, 56, 21, 35),
        ((5, 5, 7), 50, 91, 21, 70),
        ((3, 3, 3, 3), 36, 54, 0, 54),
    ]
    for dims, emin, etot, eslice, emixed in expected:
        M, tuples = m_star(dims)
        pmin = formula_min(dims)
        tot = 0
        nsl = 0
        nmx = 0
        for al in tuples:
            c = 1
            for d, a in zip(dims, al):
                c *= comb(d, (d - a) // 2)
            tot += c
            ss = [(d - a) // 2 for d, a in zip(dims, al)]
            if sorted(ss) == [0] * (len(dims) - 1) + [2]:
                nsl += c
            else:
                nmx += c
        match = (pmin == emin and tot == etot and nsl == eslice
                 and nmx == emixed)
        ok &= match
        log('  obsreg %s: min=%d/%d tot=%d/%d slice=%d/%d '
            'mixed=%d/%d %s'
            % (dims, pmin, emin, tot, etot, nsl, eslice, nmx,
               emixed, 'OK' if match else 'MISMATCH'))
    log('  obsreg: %d cases %s' % (len(expected), 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': len(expected)}


CHECKS = {
    'genmin': check_genmin,
    'xval': check_xval,
    'oddcen': check_oddcen,
    'obsreg': check_obsreg,
}


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    only = None
    if '--check' in sys.argv:
        only = sys.argv[sys.argv.index('--check') + 1]
    log('genmin verify start')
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
            'kit': 'genmin-2145z-20261225',
            'session': '2026-12-25 2145z fastlane',
            'k_numbers': ['K3290 (new)', 'K3289 (LEM-KWP, cited)',
                          'K3288 (LEM-E3MIN observations, derived)',
                          'K3235 (all-odd regime, derived)']}
    with open(os.path.join(outdir, 'verify_genmin.json'), 'w') as f:
        json.dump({'checks': results, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_genmin.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_ok else 'FAIL')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
