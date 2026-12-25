#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_e2agen.py — K3287 E2A-GEN 検証器 (stdlib のみ・決定的)

主張 (K3287・claim 2026-12-25 2115z):
1. THM-E2A (a ≥ 1・m,n ≥ 3・全称): E_2^a×E_m×E_n (積符号・2^a·mn 点・
   E_2^a = 反復符号 {0,1}) は 2^a 点細胞 {(i,j,k)} 上定数で、細胞正準性
   (全符号語等値類 = 細胞) より **Aut = S_{2^a} ≀ Aut(Q')**
   (Q' = ⟨1⟩+E_m×E_n = k=3/k=4 と同一の商)。|Aut| = ((2^a)!)^{mn}·|Aut(Q')|。
   a=1 は K3281 THM-E2MN・a=2 は K3286 THM-E2E2MN の回帰。
2. full 2^a·mn-cycle (下側 G・K3286 criterion): #full =
   (2^a−1)!·((2^a)!)^{mn−1}·ν (ν = Aut(Q') 内 mn-cycle 数)・
   類 ⟷ Aut(Q') の mn-cycle 類・C(c) = ⟨c⟩・cyclic ⟺ gcd(m,n) = 1。
   a ≥ 3 は K3284 WREATH-FULL (全称) の m = 2^a 適用。
3. COR-E2AN (a ≥ 1・n ≥ 3): E_2^a×E_n: 細胞符号 = ⟨1⟩+E_n
   (n 偶なら E_n・n 奇なら F_2^n)・Aut(Q') = S_n より
   **Aut = S_{2^a}≀S_n・#full = (2^a−1)!·((2^a)!)^{n−1}·(n−1)!
   = |Aut|/(2^a·n) 単一類・n ≥ 3 で常に cyclic**。
   a=1 = K3279 (E_2×E_n)・a=2 = K3283 (E_2×E_2×E_n) の回帰・
   a=3 が K3286 繰越境界 E_2×E_2×E_2×E_n の解決。
4. 退化境界: E_2^a×E_2 = E_2^{a+1} = 反復符号 {0,1} (dim 1):
   細胞融合 (等値類 = 全点) → Aut = S_{2^{a+1}}・#full = (2^{a+1}−1)!・cyclic。

検証: 細胞正準性・次元公式 (dim = m+n−1−[m 偶]−[n 偶] / k=1 は
n−[n 偶])・細胞符号同定・重量 hist[2^a·w] = hist_Q'[w] (全語列挙)・
Aut 生成元所属 (細胞内 S_{2^a}・行/列・m=n 転置)・退化境界の融合確認・
nc=1 センサス (S_m の full m-cycle = (m−1)!: m ∈ {2,4,8})・算術恒等式。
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


def proda_basis(a, m, n):
    """E_2^a×E_m×E_n (2^a·mn 点・k=2 なら m=1 扱いで E_2^a×E_n)。
    k=1 (E_n のみ) は m=1 で呼ばない: ここは k=2 (m,n ≥ 1) 用。
    点 index: (i*m + j)*n + k・i ∈ [2^a]。"""
    A = 1 << a
    N = A * m * n
    one = (1 << N) - 1
    basis = [one]
    for j in range(1, m):
        w = 0
        for jj in range(m):
            if jj in (0, j):
                for kk in range(n):
                    for ii in range(A):
                        w |= 1 << ((ii * m + jj) * n + kk)
        basis.append(w)
    for k in range(1, n):
        w = 0
        for kk in range(n):
            if kk in (0, k):
                for jj in range(m):
                    for ii in range(A):
                        w |= 1 << ((ii * m + jj) * n + kk)
        basis.append(w)
    return basis


def proda_k1_basis(a, n):
    """E_2^a×E_n (2^a·n 点)。点 index: i*n + k。"""
    A = 1 << a
    N = A * n
    one = (1 << N) - 1
    basis = [one]
    for k in range(1, n):
        w = 0
        for kk in range(n):
            if kk in (0, k):
                for ii in range(A):
                    w |= 1 << (ii * n + kk)
        basis.append(w)
    return basis


def eq_classes(ech, npts):
    sig = [0] * npts
    for bi, b in enumerate(ech):
        for p in range(npts):
            if (b >> p) & 1:
                sig[p] |= 1 << bi
    groups = {}
    for p in range(npts):
        groups.setdefault(sig[p], []).append(p)
    return sorted(sorted(g) for g in groups.values())


def cells_k2(a, m, n):
    A = 1 << a
    out = []
    for j in range(m):
        for k in range(n):
            out.append(sorted(((ii * m + j) * n + k) for ii in range(A)))
    return sorted(out)


def cells_k1(a, n):
    A = 1 << a
    out = []
    for k in range(n):
        out.append(sorted(ii * n + k for ii in range(A)))
    return sorted(out)


def qp_basis(m, n):
    """細胞符号 Q' の基底 (mn 点): [one, r_j, s_k]。k=1 は m=1。"""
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
    basis = []
    for aa in range(1, m):
        w = 0
        for kk in range(n):
            w |= 1 << (0 * n + kk)
            w |= 1 << (aa * n + kk)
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


def check_prod_k1():
    """E_2^a×E_n (a ∈ {1,2,3}・n ∈ 3..8): 次元・細胞正準性・細胞符号・重量。"""
    ok = True
    detail = {}
    for a in (1, 2, 3):
        A = 1 << a
        for n in range(3, 9):
            dim_exp = n - (1 if n % 2 == 0 else 0)
            b = proda_k1_basis(a, n)
            echb = echelon(b)
            dim = len(echb)
            cls = eq_classes(echb, A * n)
            cel = cells_k1(a, n)
            canon = (cls == cel)
            qp = qp_basis(1, n)
            eb = emn_basis(1, n)
            r_qp = rank_f2(qp)
            qp_ok = (r_qp == dim) and \
                (rank_f2(eb + [qp[0]]) == r_qp) and \
                (rank_f2(qp + eb) == r_qp)
            hA = gray_hist(echb, A * n)
            echq = echelon(qp)
            hq = gray_hist(echq, n)
            wt_ok = all(hA[A * w] == hq[w] for w in range(n + 1)) \
                and all(hA[t] == 0 for t in range(A * n + 1) if t % A)
            # Aut 生成元: 細胞内 S_{2^a} 隣接交換 (k=1 側)
            npts = A * n
            gens_ok = True

            def perm_apply_check(pi):
                for bb in echb:
                    w = 0
                    for p in range(npts):
                        if (bb >> p) & 1:
                            w |= 1 << pi[p]
                    if not in_span(echb, w):
                        return False
                return True

            for k in range(n):
                for t in range(a):
                    pi = list(range(npts))
                    for ii in range(A):
                        i2 = ii ^ (1 << t)
                        if i2 > ii:
                            p1 = ii * n + k
                            p2 = i2 * n + k
                            pi[p1] = p2
                            pi[p2] = p1
                    gens_ok &= perm_apply_check(pi)
            case_ok = (dim == dim_exp) and canon and qp_ok and wt_ok \
                and gens_ok
            ok &= case_ok
            detail['(a=%d,%d)' % (a, n)] = {
                'dim': dim, 'dim_expected': dim_exp,
                'cell_canonical': canon, 'cell_code_ok': qp_ok,
                'weight_ok': wt_ok, 'aut_gens_ok': gens_ok,
            }
            if not case_ok:
                log('  prod_k1 MISMATCH a=%d n=%d: dim=%d/%d canon=%s '
                    'qp=%s wt=%s gens=%s' % (a, n, dim, dim_exp, canon,
                                             qp_ok, wt_ok, gens_ok))
    log('  prod_k1: %d cases %s' % (len(detail), 'OK' if ok else 'FAIL'))
    return ok, detail


def check_prod_k2():
    """E_2^a×E_m×E_n (a ∈ {1,2,3}・(m,n) バッテリー) + Aut 生成元。"""
    ok = True
    detail = {}
    MN = [(3, 3), (3, 4), (3, 5), (4, 4), (4, 5), (5, 5)]
    for a in (1, 2, 3):
        A = 1 << a
        for (m, n) in MN:
            dim_exp = m + n - 1 - (1 if m % 2 == 0 else 0) \
                - (1 if n % 2 == 0 else 0)
            b = proda_basis(a, m, n)
            echb = echelon(b)
            dim = len(echb)
            cls = eq_classes(echb, A * m * n)
            cel = cells_k2(a, m, n)
            canon = (cls == cel)
            qp = qp_basis(m, n)
            r_qp = rank_f2(qp)
            qp_ok = (r_qp == dim)
            hA = gray_hist(echb, A * m * n)
            hq = gray_hist(echelon(qp), m * n)
            wt_ok = all(hA[A * w] == hq[w] for w in range(m * n + 1)) \
                and all(hA[t] == 0
                        for t in range(A * m * n + 1) if t % A)
            # Aut 生成元: 細胞内 S_{2^a} (隣接交換)・行/列隣接交換・転置
            npts = A * m * n
            gens_ok = True

            def perm_apply_check(pi):
                for bb in echb:
                    w = 0
                    for p in range(npts):
                        if (bb >> p) & 1:
                            w |= 1 << pi[p]
                    if not in_span(echb, w):
                        return False
                return True

            # 細胞内隣接交換 (全細胞)
            for j in range(m):
                for k in range(n):
                    for t in range(a):
                        # 隣接交換: i と i^(1<<t) — t は bit 位置
                        pi = list(range(npts))
                        for ii in range(A):
                            i2 = ii ^ (1 << t)
                            if i2 > ii:
                                p1 = (ii * m + j) * n + k
                                p2 = (i2 * m + j) * n + k
                                pi[p1] = p2
                                pi[p2] = p1
                        gens_ok &= perm_apply_check(pi)
            # 行隣接交換
            for j in range(m - 1):
                pi = list(range(npts))
                for ii in range(A):
                    for k in range(n):
                        p1 = (ii * m + j) * n + k
                        p2 = (ii * m + (j + 1)) * n + k
                        pi[p1] = p2
                        pi[p2] = p1
                gens_ok &= perm_apply_check(pi)
            # 列隣接交換
            for k in range(n - 1):
                pi = list(range(npts))
                for ii in range(A):
                    for jj in range(m):
                        p1 = (ii * m + jj) * n + k
                        p2 = (ii * m + jj) * n + (k + 1)
                        pi[p1] = p2
                        pi[p2] = p1
                gens_ok &= perm_apply_check(pi)
            # m = n 転置
            swap_ok = None
            if m == n:
                pi = list(range(npts))
                for ii in range(A):
                    for jj in range(m):
                        for kk in range(n):
                            p1 = (ii * m + jj) * n + kk
                            p2 = (ii * m + kk) * n + jj
                            pi[p1] = p2
                swap_ok = perm_apply_check(pi)
                gens_ok &= swap_ok
            case_ok = (dim == dim_exp) and canon and qp_ok and wt_ok \
                and gens_ok
            ok &= case_ok
            detail['(a=%d,%d,%d)' % (a, m, n)] = {
                'dim': dim, 'dim_expected': dim_exp,
                'cell_canonical': canon, 'cell_code_rank_ok': qp_ok,
                'weight_ok': wt_ok, 'aut_gens_ok': gens_ok,
                'transpose_swap': swap_ok,
            }
            if not case_ok:
                log('  prod_k2 MISMATCH a=%d (%d,%d)' % (a, m, n))
    log('  prod_k2: %d cases %s' % (len(detail), 'OK' if ok else 'FAIL'))
    return ok, detail


def check_degenerate():
    """E_2^b (b ∈ {2,3,4}): 反復符号 {0,1}・dim 1・細胞融合 (全点 1 類)。"""
    ok = True
    detail = {}
    for b in (2, 3, 4):
        N = 1 << b
        one = (1 << N) - 1
        echb = echelon([one])
        cls = eq_classes(echb, N)
        fused = (len(cls) == 1) and (len(cls[0]) == N)
        dim1 = (len(echb) == 1)
        case_ok = dim1 and fused
        ok &= case_ok
        detail['E2^%d' % b] = {'dim': len(echb), 'n_classes': len(cls),
                              'fused_single_class': fused,
                              'aut_claim': 'S_%d' % N,
                              'n_full_claim': '%d!' % (N - 1)}
    log('  degenerate: %d cases %s' % (len(detail), 'OK' if ok
                                       else 'FAIL'))
    return ok, detail


def check_nc1_census():
    """nc=1 センサス: S_m の full m-cycle = (m−1)! (m ∈ {2,4,8})。
    WREATH-FULL 公式 #full = (m−1)!·(m!)^{nc−1}·ν の nc=1 値
    (ν = 1: 自明群の 1-cycle)。"""
    ok = True
    detail = {}
    for m in (2, 4, 8):
        cnt = 0
        for p in permutations(range(m)):
            x = p[0]
            steps = 1
            while x != 0:
                x = p[x]
                steps += 1
            if steps == m:
                cnt += 1
        exp = 1
        for i in range(1, m):
            exp *= i
        case_ok = (cnt == exp)
        ok &= case_ok
        detail['S%d' % m] = {'n_full_cycles': cnt, 'expected': exp}
    log('  nc1_census: %s' % ('OK' if ok else 'FAIL'))
    return ok, detail


def check_arith():
    from math import factorial, gcd
    ok = True
    detail = {}
    # COR-E2AN: #full = (2^a−1)!·((2^a)!)^{n−1}·(n−1)! = |Aut|/(2^a n)
    for a in (1, 2, 3, 4):
        A = 1 << a
        fa = factorial(A)
        for n in range(3, 9):
            aut = fa ** n * factorial(n)
            nfull = factorial(A - 1) * fa ** (n - 1) * factorial(n - 1)
            case_ok = (aut == nfull * A * n)
            ok &= case_ok
            detail['(a=%d,n=%d)' % (a, n)] = {
                'aut_order': aut, 'n_full': nfull, 'identity': case_ok}
    # THM-E2A coprime (m≠n・4 ∉ {m,n}): #full·2^a·mn = |Aut|
    for a in (1, 2, 3):
        A = 1 << a
        fa = factorial(A)
        for m in range(3, 8):
            for n in range(m + 1, 8):
                if gcd(m, n) != 1 or 4 in (m, n):
                    continue
                aut = fa ** (m * n) * factorial(m) * factorial(n)
                nfull = factorial(A - 1) * fa ** (m * n - 1) \
                    * factorial(m - 1) * factorial(n - 1)
                case_ok = (aut == nfull * A * m * n)
                ok &= case_ok
                detail['(a=%d,%d,%d)' % (a, m, n)] = {
                    'aut_order': aut, 'n_full': nfull,
                    'identity': case_ok}
    log('  arith: %d cases %s' % (len(detail), 'OK' if ok else 'FAIL'))
    return ok, detail


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    log('e2agen verify start')
    checks = {}
    log('[1/5] prod_k1 (COR-E2AN 側)')
    ok, d = check_prod_k1()
    checks['prod_k1'] = {'pass': ok, 'detail': d}
    log('[2/5] prod_k2 (THM-E2A 側)')
    ok, d = check_prod_k2()
    checks['prod_k2'] = {'pass': ok, 'detail': d}
    log('[3/5] degenerate')
    ok, d = check_degenerate()
    checks['degenerate'] = {'pass': ok, 'detail': d}
    log('[4/5] nc1_census')
    ok, d = check_nc1_census()
    checks['nc1_census'] = {'pass': ok, 'detail': d}
    log('[5/5] arith')
    ok, d = check_arith()
    checks['arith'] = {'pass': ok, 'detail': d}
    all_pass = all(c['pass'] for c in checks.values())
    meta = {
        'all_pass': all_pass,
        'elapsed_sec': round(time.time() - T0, 2),
        'k_numbers': ['K3287 (new)', 'K3281 (a=1 regression)',
                      'K3286 (a=2 regression)', 'K3283 (a=2 k=1 regression)',
                      'K3279 (a=1 k=1 regression)', 'K3284 (cited)',
                      'K3223 (cited)', 'K3276 (cited)'],
        'kit': 'e2agen-2115z-20261225',
        'session': '2026-12-25 2100z fastlane',
    }
    with open(os.path.join(outdir, 'verify_e2agen.json'), 'w') as f:
        json.dump({'checks': checks, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'verify_e2agen.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_pass else 'FAIL')
    return 0 if all_pass else 1


if __name__ == '__main__':
    sys.exit(main())
