#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_wtdist.py — K3294 WTDIST 検証器 (stdlib のみ・決定的)

主張 (K3294・claim 2026-12-25 2145z):
**THM-WTDIST** (全パリティ・一般 k ≥ 2・全称証明):
Π E_{d_i} の完全重量分布は純粋な算術で決まる:
  各 α-タプル (α_i ∈ A_i) に語重量 wt = (N − Πα)/2 と
  重複度 Π_i C(d_i, s_i) を対応させ (s_i = (d_i−α_i)/2)、
  各重量のカウントを 2^{max(e−1,0)} で割る
  (e = 偶数次元の個数・カーネルの自由作用)。
  Σ_α Π C(d_i, s_i) = 2^{dim}·2^{max(e−1,0)} が総計で成立。
証明: K3293 THM-MIXCEN と同一 (カーネル自由作用 + Πα の
rep 不変性)。min シェルだけでなく全シェルに適用。
帰結: 積符号の重量 enumerator は A_i 上の算術の関数。
K3293 (min シェル)・K3292 COR-HAD (全 4 の 3 値分布
{0: 1, N/2: 2^dim−2, N: 1}) はいずれも特例。

チェック:
- wtdist: 小・中案例 (k=2..4・全パリティ) の全語列挙の
  重量分布が算術公式と完全一致 (分布全体・語数総計)。
- totals: Σ_α Π C = 2^{dim}·2^{max(e−1,0)} の恒等式を
  バッテリーで確認。
- all4dist: (4,4), (4,4,4), (4,4,4,4) の 3 値分布を公式から
  再導出 (K3292 COR-HAD の分布版)。
- obsreg5: (3,3,3) の分布 {0:1, 12:27, 14:27, 18:9} を
  両経路で確認。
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


def formula_dist(dims):
    """THM-WTDIST: {wt: count} と Σ_α ΠC の総計。"""
    N = 1
    for d in dims:
        N *= d
    e = sum(1 for d in dims if d % 2 == 0)
    kor = 2 ** max(e - 1, 0)
    dist = {}
    total = 0
    for al in product(*[a_set(d) for d in dims]):
        p = 1
        for a in al:
            p *= a
        c = 1
        for d, a in zip(dims, al):
            c *= comb(d, (d - a) // 2)
        wt = (N - p) // 2
        dist[wt] = dist.get(wt, 0) + c
        total += c
    for wt in dist:
        assert dist[wt] % kor == 0, (dims, wt)
        dist[wt] //= kor
    return dist, total


def enum_dist(dims):
    ech = echelon(gen_basis(dims))
    dist = {}
    for x in gray_words(ech):
        wt = bin(x).count('1')
        dist[wt] = dist.get(wt, 0) + 1
    return dist


def check_wtdist():
    cases = [
        (3, 3), (3, 5), (5, 5), (3, 7), (3, 3, 3), (3, 3, 5),
        (3, 5, 5), (3, 5, 7), (5, 5, 7), (3, 3, 3, 3),
        (3, 4), (5, 4), (4, 6), (3, 6, 5), (6, 6, 3), (4, 6, 8),
        (3, 4, 4), (3, 3, 6), (3, 3, 3, 6), (3, 3, 6, 6),
    ]
    ok = True
    n_words = 0
    for dims in cases:
        ed = enum_dist(dims)
        fd, total = formula_dist(dims)
        e = sum(1 for d in dims if d % 2 == 0)
        dim = sum(dims) - len(dims) - max(e - 1, 0)
        tot_ok = (total == (1 << dim) * 2 ** max(e - 1, 0))
        match = (ed == fd and tot_ok)
        ok &= match
        n_words += sum(ed.values())
        log('  wtdist %s: enum-dist=%s %s'
            % (dims, sorted(ed.items()),
               'OK' if match else 'MISMATCH formula=%s' % sorted(fd.items())))
    log('  wtdist: %d cases %d words %s'
        % (len(cases), n_words, 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': len(cases), 'n_words': n_words}


def check_totals():
    cases = [
        (3, 3, 3, 3, 3), (3, 5, 7, 9), (5, 5, 5, 5), (3, 6, 5),
        (6, 8, 10, 3), (4, 6, 8, 10), (3, 3, 6, 6, 6),
        (5, 6, 7, 8, 9), (4, 4, 4, 4, 4), (3, 4, 5, 6, 8),
    ]
    ok = True
    for dims in cases:
        _, total = formula_dist(dims)
        e = sum(1 for d in dims if d % 2 == 0)
        dim = sum(dims) - len(dims) - max(e - 1, 0)
        match = (total == (1 << dim) * 2 ** max(e - 1, 0))
        ok &= match
        log('  totals %s: sum-alpha=%d expect=%d %s'
            % (dims, total, (1 << dim) * 2 ** max(e - 1, 0),
               'OK' if match else 'MISMATCH'))
    log('  totals: %d cases %s' % (len(cases), 'OK' if ok else 'FAIL'))
    return ok, {'n_cases': len(cases)}


def check_all4dist():
    ok = True
    for k in (2, 3, 4):
        dims = tuple([4] * k)
        fd, _ = formula_dist(dims)
        N = 4 ** k
        e = k
        dim = 4 * k - k - (k - 1)
        expect = {0: 1, N // 2: (1 << dim) - 2, N: 1}
        match = (fd == expect)
        ok &= match
        log('  all4dist k=%d: %s %s'
            % (k, sorted(fd.items()), 'OK' if match else 'MISMATCH'))
    log('  all4dist: 3 cases %s' % ('OK' if ok else 'FAIL'))
    return ok, {'n_cases': 3}


def check_obsreg5():
    dims = (3, 3, 3)
    ed = enum_dist(dims)
    fd, _ = formula_dist(dims)
    expect = {0: 1, 12: 27, 14: 27, 18: 9}
    match = (ed == fd == expect)
    log('  obsreg5 (3,3,3): %s %s'
        % (sorted(ed.items()), 'OK' if match else 'MISMATCH'))
    log('  obsreg5: %s' % ('OK' if match else 'FAIL'))
    return match, {'n_cases': 1}


CHECKS = {
    'wtdist': check_wtdist,
    'totals': check_totals,
    'all4dist': check_all4dist,
    'obsreg5': check_obsreg5,
}


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    only = None
    if '--check' in sys.argv:
        only = sys.argv[sys.argv.index('--check') + 1]
    log('wtdist verify start')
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
            'kit': 'wtdist-2145z-20261225',
            'session': '2026-12-25 2145z fastlane',
            'k_numbers': ['K3294 (new)', 'K3293 (MIXCEN, all-shell '
                          'extension)', 'K3292 (COR-HAD, distribution '
                          'special case)', 'K3290 (GENMIN, foundation)']}
    with open(os.path.join(outdir, 'verify_wtdist.json'), 'w') as f:
        json.dump({'checks': results, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_wtdist.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_ok else 'FAIL')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
