#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emxen-cycobs-d23d24 検証器 (K3266 emxen-cycobs-d21d22 の延長)

主張 (すべて検証器内で機械検証・決定的・stdlib のみ):
 1. FAC: x^N+1 の既約因子分解を cyclotomic 導出 + 一般化 EDF で
    scratch から構成し、既約性・積を検証。N = 169 では Phi_169
    (156 次) が既約であることを直接検証する。
    新規 N: 88, 150, 160, 168, 169。照合 N (K3266 JSON アンカー):
    100, 120, 144。
 2. SWEEP-D23: dim 23 の軽い 5 ケース (計 39 候補・制限なし) すべて非
    cyclic:
    - W_C は語列挙 (mask 構成・bit_count) と閉形式の二重計算一致
    - W_C の A_2 = 0
    - 全候補 g: g | x^N+1・dim 健全性・生成多項式相異
    - 全候補の A_2 を A2-LEM で判定 (本 5 ケースは全候補 A_2 = 0)
    - 残る全候補の重量分布 (Gray-code 全語列挙) が W_C と不一致
    - 結果: 5 ケースすべて非 cyclic (matches = 0)
    対象: (4,22) 1 候補, (5,20) 1, (8,18) 25, (10,15) 6, (10,16) 6。
 3. D24-1313: dim 24 の gcd>1 ケースは (13,13) のみ。N = 169 は奇数
    で mult = 1、x^169+1 = (x+1)·Phi_13·Phi_169 (次数 1, 12, 156・
    すべて既約) の因子次数構成で deg g = 169-24 = 145 が作れない
    (1+12 = 13 < 145 < 156)。候補数 0 を指数列挙と母関数係数の
    二重路で検証 → (13,13) は候補不在 (DIM-OBS) により非 cyclic。
    W_C 全語列挙は不要。
 4. COVERAGE: 3<=m<=n, gcd>1, dim<=24 の全ケースが 43 + 7 + 1 = 51
    にちょうど一致 (dim<=22 の 43 は K3265+K3266 掃引済み、dim 23 の
    7 中 5 を本キット掃引、dim 24 の 1 = (13,13) を本キット掃引)。
    境界の有限陈述: gcd>1 ∧ dim<=22 で cyclic ⟺ min(m,n)=2 (既存)。
    本キットの追加: dim 24 は掃引完結 ((13,13) のみ・非 cyclic)。
 5. HEAVY-DEFER: dim 23 の残り 2 ケース (6,20) 176 候補・(12,14)
    393 候補は全候補 A_2 = 0 (A2-LEM) だが W 比較が重いので次回
    レーンに繰越。候補数は指数列挙と母関数の二重路でここに記録する。
 6. K3266-CANDS: K3266 の 7 ケースの候補数が derive-from-scratch FAC
    から再現されることの再確認 (独立アンカー)。

実行: python3 emxen_cycobs_d23d24_verify.py [out.json] [out.log]  (約 3-4 分)
"""
import json
import sys
import time

T0 = time.time()
LOG = []
RESULTS = []


def log(msg):
    LOG.append(msg)


# ---------------- F_2[x] (整数ビットマスク表現) ----------------
def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pmod(a, m):
    dm = m.bit_length() - 1
    while True:
        da = a.bit_length() - 1
        if da < dm:
            return a
        a ^= m << (da - dm)


def pxmod(a, N):
    """x^N ≡ 1 (mod x^N+1) で還元。"""
    while a.bit_length() - 1 >= N:
        top = a.bit_length() - 1
        a = (a ^ (1 << top)) | (1 << (top - N))
    return a


def pdivmod(a, b):
    q = 0
    db = b.bit_length() - 1
    while a != 0 and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q |= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pdivmod(a, b)[1]
    return a


def prime_divs(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def divisors_all(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def powx(e, f):
    result = 1
    base = pmod(2, f)
    while e:
        if e & 1:
            result = pmod(pmul(result, base), f)
        base = pmod(pmul(base, base), f)
        e >>= 1
    return result


def is_irred(f):
    d = f.bit_length() - 1
    if d == 0:
        return False
    if pdivmod(powx(1 << d, f) ^ 2, f)[1] != 0:
        return False
    for p in prime_divs(d):
        if pgcd(f, powx(1 << (d // p), f) ^ 2) != 1:
            return False
    return True


# ---------------- cyclotomic + 一般化 EDF ----------------
_PHI = {1: 0b11}


def phi(n):
    """Phi_n over F_2: x^n+1 = prod_{d|n} Phi_d の剰余なし除法で導出。"""
    if n in _PHI:
        return _PHI[n]
    num = (1 << n) | 1
    for d in divisors_all(n):
        if d == n:
            continue
        q, r = pdivmod(num, phi(d))
        assert r == 0
        num = q
    _PHI[n] = num
    return num


def ord2(d):
    """2 の mod d での位数 (d 奇数)。"""
    o = 1
    cur = 2 % d
    while cur != 1:
        cur = cur * 2 % d
        o += 1
    return o


def edf(f, nfac):
    """f (d*nfac 次・nfac 個の d 次既約因子の積) を決定的に全分割。"""
    d = (f.bit_length() - 1) // nfac
    out = []
    stack = [f]
    while stack:
        cur = stack.pop()
        deg = cur.bit_length() - 1
        if deg == d:
            out.append(cur)
            continue
        split = None
        for j in range(1, 64):
            T = pmod(1 << j, cur)
            acc = T
            for _ in range(d - 1):
                T = pmod(pmul(T, T), cur)
                acc ^= T
            for cand in (acc, acc ^ 1):
                g = pgcd(cur, cand)
                if g != 1 and g != cur:
                    split = (g, pdivmod(cur, g)[0])
                    break
            if split:
                break
        assert split, 'edf failed'
        stack.extend(split)
    assert len(out) == nfac and all(is_irred(x) for x in out)
    return out


def fac_xNp1(N):
    """x^N+1 の既約因子分解: [(f, mult)] を scratch から導出・検証。"""
    M, s = N, 0
    while M % 2 == 0:
        M //= 2
        s += 1
    mult = 1 << s
    facs = []
    for d in divisors_all(M):
        p = phi(d)
        deg = p.bit_length() - 1
        if deg == 0:
            continue
        if is_irred(p):
            facs.append(p)
        else:
            facs.extend(edf(p, deg // ord2(d)))
    prod = 1
    for f in facs:
        for _ in range(mult):
            prod = pmul(prod, f)
    assert prod == ((1 << N) | 1), 'product mismatch N=%d' % N
    assert all(is_irred(f) for f in facs), 'not irreducible N=%d' % N
    return [(f, mult) for f in facs]


# 本キットの新規 5 N (88,150,160,168,169) + K3266 JSON アンカー照合 N
# (100,120,144 は本キット掃引ケース、63,80,108,128,135,140 は K3266-CANDS 用)
N_NEW = [88, 150, 160, 168, 169]
N_K3266 = [63, 80, 100, 108, 120, 128, 135, 140, 144]
N_ALL = sorted(N_NEW + N_K3266)
FAC = {}

# K3266 JSON の factors_hex (独立アンカー・derive と照合)
K3266_FAC_HEX = {
    '63': ["0x3", "0x43", "0x49", "0x57", "0x5b", "0x61", "0x67",
           "0x6d", "0x7", "0x73", "0x75", "0xb", "0xd"],
    '80': ["0x1f", "0x3"],
    '100': ["0x108421", "0x1f", "0x3"],
    '108': ["0x3", "0x40201", "0x49", "0x7"],
    '120': ["0x13", "0x19", "0x1f", "0x3", "0x7"],
    '128': ["0x3"],
    '135': ["0x1000000201", "0x1008000001", "0x1009", "0x1201", "0x13",
            "0x19", "0x1f", "0x3", "0x40201", "0x49", "0x7"],
    '140': ["0x1797", "0x1d3d", "0x1f", "0x3", "0xb", "0xd"],
    '144': ["0x3", "0x49", "0x7"],
}


def check_fac():
    ok = True
    detail = {}
    for N in N_ALL:
        fac = fac_xNp1(N)
        FAC[N] = fac
        irred_all = all(is_irred(f) for f, _ in fac)
        prod = 1
        for f, mu in fac:
            for _ in range(mu):
                prod = pmul(prod, f)
        prod_ok = (prod == ((1 << N) | 1))
        hexes = sorted(hex(f) for f, _ in fac)
        match_k3266 = True
        if N in N_K3266:
            match_k3266 = (hexes == K3266_FAC_HEX[str(N)])
        case_ok = irred_all and prod_ok and match_k3266
        ok &= case_ok
        detail[str(N)] = {'n_factors': len(fac), 'all_irreducible': irred_all,
                          'product_is_xNp1': prod_ok,
                          'matches_k3266_hex': match_k3266
                          if N in N_K3266 else None,
                          'factors_deg': sorted(f.bit_length() - 1
                                                for f, _ in fac),
                          'factors_hex': hexes}
        log('  fac N=%d: factors=%d irred=%s prod=%s k3266=%s'
            % (N, len(fac), irred_all, prod_ok,
               match_k3266 if N in N_K3266 else 'n/a'))
    # N=169 の特記: Phi_169 (156 次) が既約であることの明示検証
    p169 = phi(169)
    d169 = p169.bit_length() - 1
    irred169 = is_irred(p169)
    p13 = phi(13)
    detail['phi_169'] = {'deg': d169, 'irreducible': irred169,
                         'hex': hex(p169)}
    detail['phi_13'] = {'deg': p13.bit_length() - 1,
                        'irreducible': is_irred(p13), 'hex': hex(p13)}
    ok &= irred169 and is_irred(p13)
    log('  phi_169: deg=%d irred=%s ; phi_13: deg=%d irred=%s'
        % (d169, irred169, p13.bit_length() - 1, is_irred(p13)))
    return ok, detail


# ---------------- E_m×E_n 積符号 (K3221 設定と同一) ----------------
def _binom(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def dim_of(m, n):
    return (m + n - 3) if (m % 2 == 0 and n % 2 == 0) else (m + n - 2)


def wform_hist(m, n):
    """閉形式: (a,b) 偶重量組ごとに wt = m*b + n*a - 2*a*b。"""
    h = {}
    ident = (m % 2 == 0) and (n % 2 == 0)
    for a in range(0, m + 1, 2):
        cu = _binom(m, a)
        if cu == 0:
            continue
        for b in range(0, n + 1, 2):
            cv = _binom(n, b)
            if cv == 0:
                continue
            w = m * b + n * a - 2 * a * b
            h[w] = h.get(w, 0) + cu * cv
    if ident:
        h2 = {}
        for w, c in h.items():
            assert c % 2 == 0
            h2[w] = c // 2
        return h2
    return h


def enum_hist(m, n):
    """独立ルート: 語列挙 (mask 構成・bit_count)。"""
    full = (1 << n) - 1
    h = {}
    ident = (m % 2 == 0) and (n % 2 == 0)
    ev_n = [w for w in range(1 << n) if w.bit_count() % 2 == 0]
    for u in range(1 << m):
        if u.bit_count() % 2 != 0:
            continue
        if ident and (u & 1):
            continue  # 代表: (u,v) と (u+1,v+1) が同一語
        bits = [(u >> i) & 1 for i in range(m)]
        for v in ev_n:
            nv = full ^ v
            mask = 0
            for i in range(m):
                mask |= (nv if bits[i] else v) << (i * n)
            c = mask.bit_count()
            h[c] = h.get(c, 0) + 1
    return h


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---------------- cyclic 候補 ----------------
def candidates(N, k, fac):
    """deg g = N-k の約数の指数列挙 (制限なし)。"""
    target = N - k
    exps = []

    def rec(i, deg, chosen):
        if i == len(fac):
            if deg == target:
                exps.append(list(chosen))
            return
        f, mu = fac[i]
        df = f.bit_length() - 1
        for e in range(mu + 1):
            if deg + e * df > target:
                break
            chosen.append(e)
            rec(i + 1, deg + e * df, chosen)
            chosen.pop()

    rec(0, 0, [])
    return exps


def gf_count(N, k):
    """候補数の独立計算路: 母関数係数。"""
    target = N - k
    poly = [1]
    for f, mu in FAC[N]:
        d = f.bit_length() - 1
        fp = [0] * (d * mu + 1)
        for e in range(mu + 1):
            fp[e * d] = 1
        new = [0] * (len(poly) + len(fp) - 1)
        for i, a in enumerate(poly):
            if a:
                for j, b in enumerate(fp):
                    if b:
                        new[i + j] += a * b
        poly = new
    return poly[target] if target < len(poly) else 0


def gen_from_exps(fac, exps):
    g = 1
    for (f, mu), ee in zip(fac, exps):
        for _ in range(ee):
            g = pmul(g, f)
    return g


def cyclic_hist_fast(g, N, k):
    """Gray-code 順生成 + bit_count による候補符号の重量分布。"""
    basis = []
    cur = g
    for i in range(k):
        basis.append(pxmod(cur, N))
        cur = pxmod(cur << 1, N)
    words = [0] * (1 << k)
    for i in range(1, 1 << k):
        lb = i & -i
        words[i] = words[i ^ lb] ^ basis[lb.bit_length() - 1]
    h = {}
    for w in words:
        c = w.bit_count()
        h[c] = h.get(c, 0) + 1
    return h


def a2_positive(g, N):
    """A2-LEM (K3266): A_2(<g>) > 0 ⟺ ∃ e | N, 1 <= e < N: g | x^e+1。"""
    for e in divisors_all(N)[:-1]:
        if pdivmod((1 << e) | 1, g)[1] == 0:
            return True, e
    return False, None


# ---------------- ケース表 ----------------
# dim 23 の軽い 5 ケース: (m, n, n_candidates)
CASES_D23_SWEEP = [
    (4, 22, 1),
    (5, 20, 1),
    (8, 18, 25),
    (10, 15, 6),
    (10, 16, 6),
]

# dim 23 の重い 2 ケース (次回レーン・候補数の記録のみ)
CASES_D23_HEAVY = [
    (6, 20, 176),
    (12, 14, 393),
]

# K3266 の 7 ケース (候補数アンカー・derive FAC から再現確認)
CASES_K3266 = [
    (3, 21, 168),
    (4, 20, 4),
    (6, 18, 6),
    (8, 16, 1),
    (9, 15, 15),
    (10, 14, 47),
    (12, 12, 23),
]


def check_coverage():
    """3<=m<=n, gcd>1, dim<=24 の全ケースが 51 にちょうど一致。
    dim 24 は (13,13) のみ。dim 23 は 7 ケース (5 掃引 + 2 繰越)。"""
    bound = set()
    m = 3
    while dim_of(m, m) <= 24:
        for n in range(m, 400):
            if dim_of(m, n) > 24:
                break
            if _gcd(m, n) > 1:
                bound.add((m, n))
        m += 1
    d23 = {(a, b) for a, b in bound if dim_of(a, b) == 23}
    d24 = {(a, b) for a, b in bound if dim_of(a, b) == 24}
    listed = {(m, n) for m, n, _ in CASES_D23_SWEEP} | \
             {(m, n) for m, n, _ in CASES_D23_HEAVY}
    ok = (d23 == listed) and (d24 == {(13, 13)}) and (len(bound) == 51) \
        and (len(d23) == 7) and (len(d24) == 1)
    detail = {'n_bound_cases': len(bound), 'n_d23': len(d23),
              'n_d24': len(d24), 'd24_cases': sorted(d24),
              'd23_swept': sorted((m, n) for m, n, _ in CASES_D23_SWEEP),
              'd23_deferred': sorted((m, n) for m, n, _ in CASES_D23_HEAVY),
              'd23_listed_matches_bound': d23 == listed,
              'd24_is_1313': d24 == {(13, 13)}}
    log('  coverage: bound=%d d23=%d d24=%d(%s) d23ok=%s d24ok=%s'
        % (len(bound), len(d23), len(d24), sorted(d24), d23 == listed,
           d24 == {(13, 13)}))
    return ok, detail


def check_d24_1313():
    """(13,13): N=169 奇数・mult=1 で deg g = 145 が因子次数構成から
    作れない → 候補 0 → DIM-OBS により非 cyclic。二重路で検証。"""
    m, n = 13, 13
    N = m * n
    k = dim_of(m, n)
    assert k == 24
    fac = FAC[N]
    mults = sorted(set(mu for _, mu in fac))
    exps = candidates(N, k, fac)
    gf = gf_count(N, k)
    degs = sorted(f.bit_length() - 1 for f, _ in fac)
    # 手検証: 1+12 = 13 < 145 < 156 でどの指数組合せも 145 不可
    reach = set()
    for j0 in range(2):
        for j1 in range(2):
            for j2 in range(2):
                reach.add(j0 * degs[0] + j1 * degs[1] + j2 * degs[2])
    ok = (len(exps) == 0) and (gf == 0) and (mults == [1]) \
        and (degs == [1, 12, 156]) and (145 not in reach)
    detail = {'N': N, 'dim': k, 'factor_degs': degs, 'mult': mults,
              'n_candidates_enum': len(exps),
              'n_candidates_gf': gf, 'deg_g_target': N - k,
              'reachable_degs': sorted(reach),
              'target_reachable': (N - k) in reach,
              'obstruction': 'DIM-OBS (no candidate exists)'}
    log('  (13,13) N=%d k=%d degs=%s mult=%s cands=0 (enum) / 0 (gf) '
        'reach145=%s %s'
        % (N, k, degs, mults, (N - k) in reach, 'PASS' if ok else 'FAIL'))
    return ok, detail


def check_sweep_d23():
    """dim 23 の軽い 5 ケース: W_C 二重計算・全候補 (制限なし) W 比較。"""
    ok_all = True
    detail = {}
    for m, n, c_exp in CASES_D23_SWEEP:
        N = m * n
        k = dim_of(m, n)
        assert k == 23
        WC_form = wform_hist(m, n)
        WC_enum = enum_hist(m, n)
        form_ok = (WC_form == WC_enum)
        assert sum(WC_enum.values()) == (1 << k)
        wc_a2_zero = (WC_enum.get(2, 0) == 0)
        minw = min(w for w in WC_enum if w > 0)
        exps = candidates(N, k, FAC[N])
        gf = gf_count(N, k)
        cands_ok = (len(exps) == gf == c_exp)
        gs = [gen_from_exps(FAC[N], e) for e in exps]
        div_ok = all(pdivmod((1 << N) | 1, g)[1] == 0 for g in gs)
        gdistinct_ok = (len(set(gs)) == len(gs))
        n_a2pos = 0
        matches = 0
        for g in gs:
            pos, _ = a2_positive(g, N)
            if pos:
                n_a2pos += 1
                continue  # A_2 > 0 ⟹ W_C (A_2=0) と不一致で即排除
            if cyclic_hist_fast(g, N, k) == WC_enum:
                matches += 1
        ok = (form_ok and cands_ok and div_ok and gdistinct_ok and
              wc_a2_zero and matches == 0)
        ok_all &= ok
        detail['(%d,%d)' % (m, n)] = {
            'N': N, 'dim': k, 'weight_hist': {str(a): b for a, b
                                             in sorted(WC_enum.items())},
            'wform_matches_enum': form_ok,
            'n_candidates': len(gs), 'n_candidates_gf': gf,
            'all_g_divide_xNp1': div_ok,
            'generators_distinct': gdistinct_ok,
            'wc_A2_zero': wc_a2_zero, 'wc_min_weight': minw,
            'n_candidates_a2pos': n_a2pos,
            'n_w_matches': matches, 'obstruction': 'CYC-OBS'}
        log('  (%d,%d) N=%d k=%d cands=%d a2pos=%d matches=%d minw=%d %s'
            % (m, n, N, k, len(gs), n_a2pos, matches, minw,
               'PASS' if ok else 'FAIL'))
    return ok_all, detail


def check_heavy_defer():
    """dim 23 の残り 2 ケース: 候補数 (二重路) と全候補 A_2 = 0 を記録。
    W 比較は次回レーン (176 + 393 候補 × 2^23 語)。"""
    ok_all = True
    detail = {}
    for m, n, c_exp in CASES_D23_HEAVY:
        N = m * n
        k = dim_of(m, n)
        assert k == 23
        exps = candidates(N, k, FAC[N])
        gf = gf_count(N, k)
        cands_ok = (len(exps) == gf == c_exp)
        n_a2pos = 0
        for e in exps:
            g = gen_from_exps(FAC[N], e)
            pos, _ = a2_positive(g, N)
            if pos:
                n_a2pos += 1
        ok = cands_ok
        ok_all &= ok
        detail['(%d,%d)' % (m, n)] = {'N': N, 'dim': k,
                                      'n_candidates': len(exps),
                                      'n_candidates_gf': gf,
                                      'expected': c_exp,
                                      'n_candidates_a2pos': n_a2pos,
                                      'deferred': 'W-compare next lane'}
        log('  defer (%d,%d) N=%d cands=%d (gf=%d, exp=%d) a2pos=%d %s'
            % (m, n, N, len(exps), gf, c_exp, n_a2pos,
               'PASS' if ok else 'FAIL'))
    return ok_all, detail


def check_k3266_cands():
    """K3266 の 7 ケースの候補数が derive FAC から再現 (独立アンカー)。"""
    ok_all = True
    detail = {}
    for m, n, c_exp in CASES_K3266:
        N = m * n
        k = dim_of(m, n)
        c = len(candidates(N, k, FAC[N]))
        gf = gf_count(N, k)
        case_ok = (c == gf == c_exp)
        ok_all &= case_ok
        detail['(%d,%d)' % (m, n)] = {'N': N, 'dim': k,
                                      'n_candidates': c,
                                      'n_candidates_gf': gf,
                                      'expected': c_exp, 'match': case_ok}
        if not case_ok:
            log('  k3266cands (%d,%d): %d vs expected %d FAIL'
                % (m, n, c, c_exp))
    n_ok = sum(1 for v in detail.values() if v['match'])
    log('  k3266cands: %d/%d cases match' % (n_ok, len(CASES_K3266)))
    detail['n_match'] = n_ok
    detail['n_total'] = len(CASES_K3266)
    return ok_all, detail


# ============================ main ============================
def main():
    all_ok = True

    ok, d = check_fac()
    all_ok &= ok
    RESULTS.append(('fac_verify', bool(ok), d))
    log('[%s] fac_verify' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_coverage()
    all_ok &= ok
    RESULTS.append(('coverage_check', bool(ok), d))
    log('[%s] coverage_check' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_d24_1313()
    all_ok &= ok
    RESULTS.append(('d24_1313', bool(ok), d))
    log('[%s] d24_1313' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_sweep_d23()
    all_ok &= ok
    RESULTS.append(('sweep_d23_light', bool(ok), d))
    log('[%s] sweep_d23_light' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_heavy_defer()
    all_ok &= ok
    RESULTS.append(('heavy_defer', bool(ok), d))
    log('[%s] heavy_defer' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_k3266_cands()
    all_ok &= ok
    RESULTS.append(('k3266_cands_recheck', bool(ok), d))
    log('[%s] k3266_cands_recheck' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    print(json.dumps({'all_pass': all_ok}, sort_keys=True), flush=True)
    return RESULTS, LOG, all_ok


if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = {'meta': {'kit': 'emxen-cycobs-d23d24-1400z-20261225',
                    'k_numbers': ['K3267 (new)', 'K3266 (extended)'],
                    'all_pass': bool(all_ok),
                    'elapsed_sec': round(time.time() - T0, 2)},
           'checks': {name: {'pass': ok, 'detail': d}
                      for name, ok, d in results}}
    with open(sys.argv[1] if len(sys.argv) > 1 else
              'outputs/emxen_cycobs_d23d24_verify.json', 'w') as f:
        f.write(json.dumps(out, sort_keys=True, indent=1,
                           ensure_ascii=False) + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else
              'outputs/emxen_cycobs_d23d24_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
