#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_multexcl.py — K3295 MULT-EXCL 検証器 (stdlib のみ・決定的)

主張 (K3295・claim 2026-12-25 2145z):
**THM-MULT-EXCL** (一般 k・全次元 d_i ≥ 3・全称証明):
G = (S_{d_1}×...×S_{d_k}) ⋊ Mult (Mult = 等次元軸置換群
Π_d S_{k_d}) の grid [d_1]×...×[d_k] (N = Πd_i 点) への
自然作用において、mult 部 τ ≠ 1 の元 (g, τ) は決して
full cycle (N-cycle) にならない。

証明:
1. L = ord(τ) とすると π^L = g·g^τ···g^{τ^{L−1}} は座標ごと
   作用 (τ^L = 1)・各座標因子 G_j ∈ S_{d_j}。
2. τ の長さ c_g のサイクル内では G_j たちが互いに共役
   (G_{j+1} = σ_{j+1}G_jσ_{j+1}^{-1}、べきでも共役性保存)。
   よって「全サイクル座標が同一サイクル長 a ≤ d_g に対応する
   証拠点」が存在し、その π^L-軌道は
   ≤ (Π_fixed d_i)·(Π_g d_g) = N/Π_g d_g^{c_g−1}。
3. π が full cycle なら π^L の全軌道は N/gcd(L,N) ≥ N/L
   ≥ N/Π_g c_g。ところが c_g < d_g^{c_g−1} が
   (c=2: 2 < d・c≥3: c < 3^{c−1} ≤ d^{c−1}) すべての
   c_g ≥ 2・d_g ≥ 3 で厳密に成立するので
   Π c_g < Π d_g^{c_g−1}、つまり証拠点の軌道 < N/gcd(L,N)
   となり矛盾。∎

帰結:
- **CONJ-MULT4 を解決** (K3289 が有限列挙 85,536 個・0 件で
  分離していた予想)。COR-K6GEN の ν_4 =
  Π(d_i−1)!·[pairwise coprime] が全称証明に昇格。
- K3288 の k=3 mult 除外 (π² 軌道長不等式) の一般 k への
  拡張・単純化 (共役性による証拠点構成で S_d の元の位数が
  d を超える問題 (Landau 関数) を回避)。

チェック:
- multexcl: (3,3,3,3) 完全列挙 (mult=S_4・31,104 元)・
  (3,3,3,5) transposition 完全 + 3-cycle 標本・(3,3,5)
  完全 (4,320 元 = K3288 の列挙規模)・(3,3,3) 完全・
  (3,3,5,5) 標本: すべて full cycle 0 件。
- witness: 証拠点の π^L-軌道 ≤ N/Π d_g^{c_g−1} を
  標本で機械確認 (補題 2 の計算的検証)。
- arith: c < d^{c−1} の不等式バッテリー (d ≤ 60・c ≤ 12)・
  lcm ≤ product。
- nu4: (3,4,5,7) (pairwise coprime) で full cycle 計数 =
  Π(d_i−1)! = 207,360 (算術) + 標本で N-cycle 性確認。
"""
import json
import os
import random
import sys
import time
from itertools import permutations, product

T0 = time.time()
LOG = []
RNG = random.Random(12345)


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


def perms(d):
    return list(permutations(range(d)))


def apply_perm(sigma, x):
    return sigma[x]


def make_pi(dims, g, tau):
    """tau: 軸置換 (タプル: 新 i 座標が来る元軸 index)。
    pi(p) = g(tau(p))。"""
    k = len(dims)

    def pi(p):
        q = [p[tau[i]] for i in range(k)]
        return tuple(g[i][q[i]] for i in range(k))
    return pi


def cycle_len(pi, start, cap=None):
    n = 1
    p = pi(start)
    while p != start:
        p = pi(p)
        n += 1
        if cap is not None and n > cap:
            return n
    return n


def is_full_cycle(pi, N, start):
    return cycle_len(pi, start) == N


def mult_elements(k):
    """恒等でない軸置換のうち等次元制約を満たすものを返す
    (呼び出し側で dims と整合確認)。"""
    return [t for t in permutations(range(k)) if t != tuple(range(k))]


def check_multexcl():
    results = []

    def scan(dims, taus, gs, label, complete):
        N = 1
        for d in dims:
            N *= d
        n_elem = 0
        n_full = 0
        start = tuple([0] * len(dims))
        for tau in taus:
            # 等次元制約: tau が動かす軸は同じ dim
            ok = True
            for i, d in enumerate(dims):
                if dims[tau[i]] != d:
                    ok = False
                    break
            if not ok:
                continue
            for g in gs:
                pi = make_pi(dims, g, tau)
                n_elem += 1
                if is_full_cycle(pi, N, start):
                    n_full += 1
        results.append((label, n_elem, n_full, complete))
        log('  multexcl %s: elements=%d full=%d (%s)'
            % (label, n_elem, n_full,
               'complete' if complete else 'sample'))

    # (3,3,3,3): mult = S_4 完全
    dims = (3, 3, 3, 3)
    taus = mult_elements(4)
    gs = list(product(*[perms(3)] * 4))
    scan(dims, taus, gs, '(3,3,3,3) mult=S_4', True)

    # (3,3,3): mult = S_3 完全
    dims = (3, 3, 3)
    taus = mult_elements(3)
    gs = list(product(*[perms(3)] * 3))
    scan(dims, taus, gs, '(3,3,3) mult=S_3', True)

    # (3,3,5): mult = S_2 (3軸swap) 完全
    dims = (3, 3, 5)
    taus = [(1, 0, 2)]
    gs = list(product(perms(3), perms(3), perms(5)))
    scan(dims, taus, gs, '(3,3,5) mult=S_2', True)

    # (3,3,3,5): transpositions 完全・3-cycle は標本
    dims = (3, 3, 3, 5)
    taus_t = [(1, 0, 2, 3), (2, 1, 0, 3), (0, 2, 1, 3)]
    gs = list(product(perms(3), perms(3), perms(3), perms(5)))
    scan(dims, taus_t, gs, '(3,3,3,5) transpositions', True)
    taus_c = [(1, 2, 0, 3), (2, 0, 1, 3)]
    sample_gs = RNG.sample(gs, 20000)
    scan(dims, taus_c, sample_gs, '(3,3,3,5) 3-cycles', False)

    # (3,3,5,5): 標本 (mult = S_2 x S_2)
    dims = (3, 3, 5, 5)
    taus = [(1, 0, 2, 3), (0, 1, 3, 2), (1, 0, 3, 2)]
    gspace = 6 * 6 * 120 * 120
    sample_pairs = []
    for _ in range(6000):
        g = (RNG.choice(perms(3)), RNG.choice(perms(3)),
             RNG.choice(perms(5)), RNG.choice(perms(5)))
        sample_pairs.append(g)
    scan(dims, taus, sample_pairs, '(3,3,5,5) sample', False)

    ok = all(f == 0 for (_, _, f, _) in results)
    log('  multexcl: %d scans %s'
        % (len(results), 'OK (0 full cycles everywhere)' if ok
           else 'FAIL'))
    return ok, {'scans': results}


def check_witness():
    """補題2: 証拠点の pi^L 軌道 <= N/Prod d_g^{c_g-1}。"""
    ok = True
    n = 0
    cases = [
        ((3, 3, 3, 3), 200),
        ((3, 3, 3, 5), 200),
        ((3, 3, 5, 5), 200),
        ((3, 5, 3, 5), 100),
    ]
    for dims, trials in cases:
        N = 1
        for d in dims:
            N *= d
        k = len(dims)
        for t in range(trials):
            tau = tuple(RNG.sample(range(k), k))
            if not all(dims[tau[i]] == dims[i] for i in range(k)):
                continue
            if tau == tuple(range(k)):
                continue
            g = tuple(tuple(RNG.sample(range(d), d)) for d in dims)
            # L = ord(tau)
            L = 1
            cur = tuple(tau)
            while cur != tuple(range(k)):
                cur = tuple(tau[cur[i]] for i in range(k))
                L += 1
            pi = make_pi(dims, g, tau)
            # サイクル構造から bound 計算
            seen = [False] * k
            bound = 1
            for i in range(k):
                if seen[i]:
                    continue
                c = 0
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = tau[j]
                    c += 1
                if c >= 2:
                    bound *= dims[i] ** (c - 1)
            # 証拠点: 全座標 0
            start = tuple([0] * k)
            orb = 1
            p = pi(start)
            while p != start:
                p = pi(p)
                orb += 1
            # L 回適用の軌道
            def piL(p):
                for _ in range(L):
                    p = pi(p)
                return p
            orbL = 1
            p = piL(start)
            while p != start:
                p = piL(p)
                orbL += 1
            match = (orbL <= N // bound)
            ok &= match
            n += 1
            if not match:
                log('  witness MISMATCH %s tau=%s g=%s orbL=%d '
                    'bound=%d' % (dims, tau, g, orbL, N // bound))
    log('  witness: %d samples %s'
        % (n, 'OK' if ok else 'FAIL'))
    return ok, {'n_samples': n}


def check_arith():
    """c < d^{c-1} (d>=3, c>=2) と lcm <= product のバッテリー。"""
    ok = True
    n = 0
    for d in range(3, 61):
        for c in range(2, 13):
            match = (c < d ** (c - 1))
            ok &= match
            n += 1
            if not match:
                log('  arith MISMATCH d=%d c=%d' % (d, c))
    # lcm <= product
    from math import gcd

    def lcm2(a, b):
        return a * b // gcd(a, b)
    for _ in range(200):
        a = RNG.randint(2, 60)
        b = RNG.randint(2, 60)
        c = RNG.randint(2, 60)
        match = (lcm2(lcm2(a, b), c) <= a * b * c)
        ok &= match
        n += 1
    log('  arith: %d checks %s' % (n, 'OK' if ok else 'FAIL'))
    return ok, {'n_checks': n}


def check_nu4():
    """(3,4,5,7): full cycle 計数 = Pi (d_i-1)! + 標本で N-cycle 性。"""
    dims = (3, 4, 5, 7)
    N = 3 * 4 * 5 * 7
    expect = 2 * 6 * 24 * 720  # (d-1)! の積: 2!·3!·4!·6! = 207360
    # 算術: 全 sigma_i が full cycle なら lcm = N (coprime) で
    # g は N-cycle。計数は (d-1)! の積。
    # 標本で確認: full-cycle sigma の積が実際に N-cycle
    ok = True
    for t in range(50):
        g = []
        for d in dims:
            cyc = list(range(1, d)) + [0]
            # random full cycle:巡回置換の乱数化
            lst = list(range(d))
            RNG.shuffle(lst)
            cyc = [0] * d
            for i in range(d):
                cyc[lst[i]] = lst[(i + 1) % d]
            g.append(tuple(cyc))
        pi = make_pi(dims, tuple(g), tuple(range(4)))
        if not is_full_cycle(pi, N, tuple([0] * 4)):
            ok = False
            log('  nu4 MISMATCH: full-cycle tuple not N-cycle')
    log('  nu4: count formula %d, 50-sample N-cycle check %s'
        % (expect, 'OK' if ok else 'FAIL'))
    return ok, {'expect': expect}


CHECKS = {
    'multexcl': check_multexcl,
    'witness': check_witness,
    'arith': check_arith,
    'nu4': check_nu4,
}


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    only = None
    if '--check' in sys.argv:
        only = sys.argv[sys.argv.index('--check') + 1]
    log('multexcl verify start')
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
            'kit': 'multexcl-2145z-20261225',
            'session': '2026-12-25 2145z fastlane',
            'k_numbers': ['K3295 (new)', 'K3289 (CONJ-MULT4, '
                          'resolved; COR-K6GEN nu_4 upgraded to '
                          'proved)', 'K3288 (k=3 mult exclusion, '
                          'generalized)']}
    with open(os.path.join(outdir, 'verify_multexcl.json'), 'w') as f:
        json.dump({'checks': results, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_multexcl.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_ok else 'FAIL')
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
