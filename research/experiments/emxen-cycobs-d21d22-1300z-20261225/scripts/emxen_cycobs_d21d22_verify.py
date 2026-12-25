#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emxen-cycobs-d21d22 検証器 (K3265 emxen-cycobs-ext の延長・dim<=22 掃引)

主張 (すべて検証器内で機械検証・決定的・stdlib のみ):
 1. FAC: x^N+1 の既約因子分解を cyclotomic 導出 + 一般化 EDF
    (trace による反復分割・Phi_63 の 6 分割を含む) で scratch から
    構成し、既約性・積・K3265 JSON の factors_hex 表 (35 N) と照合。
    新規 N: 63, 128, 135, 140, 144。
 2. A2-LEM (全称・初等): g | x^N+1 なる cyclic 候補について
    A_2(<g>) > 0 ⟺ ∃ e | N, 1 <= e < N: g | x^e+1。
    証明: 重量 2 語は x^i(1+x^d) (1<=d<=N-1) 型。c ∈ <g> ⟺ g | c
    (g | x^N-1 よりイデアル一致)。g | x^i(x^d+1) ⟺ g | x^d+1 (x は
    g と素)。g | x^d+1 と g | x^N+1 (= x^N-1) より
    g | gcd(x^d+1, x^N-1) = x^gcd(d,N)+1 = x^e+1 (e = gcd(d,N) | N)。
    e = N は d ∈ [1,N-1] で不可。■
    機械検証: A_2 > 0 / = 0 の両方向の代表 (N,g) ペアで
    a2_positive 判定と全語列挙 A_2 の一致。
 3. COVERAGE: 3 <= m <= n, gcd > 1, dim <= 22 の全ケースが
    43 ケース (K3265 の 36 + 本キットの 7) にちょうど一致。
 4. SWEEP-D21-22: dim 21/22 の 7 ケース (計 264 候補・制限なし)
    すべて非 cyclic:
    - W_C は語列挙 (mask 構成・bit_count) と閉形式の二重計算一致
    - W_C の A_2 = 0 (最小重量 >= 4 > 2)
    - 全候補 g: g | x^N+1・dim 健全性・生成多項式相異
    - 全候補の A_2 を A2-LEM で判定 (本 7 ケースは全候補 A_2 = 0)
    - A_2 > 0 の候補は W 不一致で即排除 (今回は該当なし)
    - 残る全候補の重量分布 (Gray-code 全語列挙) が W_C と不一致
    - 結果: 7 ケースすべて非 cyclic (matches = 0)
 5. K3265-CANDS: K3265 の 36 ケースの候補数が derive-from-scratch
    FAC から再現されることの再確認 (独立アンカー)。

訂正の記録: 当キット作成中に「(x+1) | g ⟹ A_2 > 0」という補題
(LEM-W2) を一旦立てたが、これは偽 (g の他の既約因子が x^i(x+1) を
割れない) ことが多項式除算の直接検査で発覚し、A2-LEM に訂正した。
候補削減の主張は撤回し、全候補の W 比較を実施する。

実行: python3 emxen_cycobs_d21d22_verify.py [out.json] [out.log]  (約 4-5 分)
"""
import json
import sys
import time

T0 = time.time()
LOG = []
RESULTS = {}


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


# N: K3265 の 35 N (照合用) + 本キットの新規 5 N (63,128,135,140,144)
N_K3265 = [4, 8, 9, 12, 16, 18, 20, 24, 25, 27, 28, 32, 36, 40, 45, 48, 49,
           50, 54, 56, 60, 64, 72, 75, 80, 81, 84, 90, 96, 98, 100, 108,
           112, 120, 121]
N_NEW = [63, 128, 135, 140, 144]
N_ALL = sorted(set(N_K3265 + N_NEW))
FAC = {}

# K3265 JSON の factors_hex (独立アンカー・derive と照合)
K3265_FAC_HEX = {
    '4': ["0x3"], '8': ["0x3"], '9': ["0x3", "0x49", "0x7"],
    '12': ["0x3", "0x7"], '16': ["0x3"], '18': ["0x3", "0x49", "0x7"],
    '20': ["0x1f", "0x3"], '24': ["0x3", "0x7"],
    '25': ["0x108421", "0x1f", "0x3"],
    '27': ["0x3", "0x40201", "0x49", "0x7"],
    '28': ["0x3", "0xb", "0xd"],
    '32': ["0x3"], '36': ["0x3", "0x49", "0x7"],
    '40': ["0x1f", "0x3"],
    '45': ["0x1009", "0x1201", "0x13", "0x19", "0x1f", "0x3", "0x49", "0x7"],
    '48': ["0x3", "0x7"],
    '49': ["0x200081", "0x204001", "0x3", "0xb", "0xd"],
    '50': ["0x108421", "0x1f", "0x3"],
    '54': ["0x3", "0x40201", "0x49", "0x7"],
    '56': ["0x3", "0xb", "0xd"],
    '60': ["0x13", "0x19", "0x1f", "0x3", "0x7"],
    '64': ["0x3"], '72': ["0x3", "0x49", "0x7"],
    '75': ["0x100021", "0x108001", "0x108421", "0x13", "0x19", "0x1f",
           "0x3", "0x7"],
    '80': ["0x1f", "0x3"],
    '81': ["0x3", "0x40000008000001", "0x40201", "0x49", "0x7"],
    '84': ["0x3", "0x57", "0x7", "0x75", "0xb", "0xd"],
    '90': ["0x1009", "0x1201", "0x13", "0x19", "0x1f", "0x3", "0x49", "0x7"],
    '96': ["0x3", "0x7"],
    '98': ["0x200081", "0x204001", "0x3", "0xb", "0xd"],
    '100': ["0x108421", "0x1f", "0x3"],
    '108': ["0x3", "0x40201", "0x49", "0x7"],
    '112': ["0x3", "0xb", "0xd"],
    '120': ["0x13", "0x19", "0x1f", "0x3", "0x7"],
    '121': ["0x3", "0x4008010020040080100200400801", "0x7ff"],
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
        match_k3265 = True
        if N in N_K3265:
            match_k3265 = (hexes == K3265_FAC_HEX[str(N)])
        case_ok = irred_all and prod_ok and match_k3265
        ok &= case_ok
        detail[str(N)] = {'n_factors': len(fac), 'all_irreducible': irred_all,
                          'product_is_xNp1': prod_ok,
                          'matches_k3265_hex': match_k3265 if N in N_K3265
                          else None,
                          'factors_deg': sorted(f.bit_length() - 1
                                                for f, _ in fac),
                          'factors_hex': hexes}
        log('  fac N=%d: factors=%d irred=%s prod=%s k3265=%s'
            % (N, len(fac), irred_all, prod_ok,
               match_k3265 if N in N_K3265 else 'n/a'))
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
    """A2-LEM: A_2(<g>) > 0 ⟺ ∃ e | N, 1 <= e < N: g | x^e+1。"""
    for e in divisors_all(N)[:-1]:
        if pdivmod((1 << e) | 1, g)[1] == 0:
            return True, e
    return False, None


# ---------------- ケース表 ----------------
# dim 21/22 の 7 ケース: (m, n, n_candidates)
CASES_D21_22 = [
    (3, 21, 168),
    (4, 20, 4),
    (6, 18, 6),
    (8, 16, 1),
    (9, 15, 15),
    (10, 14, 47),
    (12, 12, 23),
]

# K3265 の 36 ケース (候補数アンカー・derive FAC から再現確認)
CASES_K3265 = [
    (3, 3, 0), (3, 9, 0), (5, 10, 0), (9, 9, 0), (4, 4, 1), (3, 6, 1),
    (4, 6, 4), (4, 8, 1), (6, 6, 4), (3, 12, 3), (6, 8, 6), (4, 12, 7),
    (4, 10, 2), (6, 9, 1), (8, 8, 1), (5, 5, 0), (7, 7, 0), (3, 15, 9),
    (3, 18, 1), (4, 14, 15), (4, 16, 1), (4, 18, 12), (5, 15, 0),
    (6, 10, 28), (6, 12, 10), (6, 14, 93), (6, 15, 30), (6, 16, 10),
    (7, 14, 0), (8, 10, 4), (8, 12, 9), (8, 14, 27), (9, 12, 4),
    (10, 10, 1), (10, 12, 109), (11, 11, 0),
]

# A2-LEM の機械検証セット: (N, g, k, expected_A2_positive)
# g は hex。a2_positive 判定と全語列挙 A_2 の一致を確認する。
A2LEM_TESTS = [
    (12, 0x11, 8, True),    # (x+1)^4 = x^4+1: e=4 (x^4+1 = (x+1)^4)
    (16, 0x101, 8, True),   # (x+1)^8 = x^8+1: e=8
    (16, 0xF0F, 5, False),  # (x+1)^11 (K3263 (4,4) の候補): A_2=0
    (9, 0x9, 6, True),      # x^3+1 = (x+1)(x^2+x+1): e=3
    (9, 0x49, 3, False),    # Phi_9 = x^6+x^3+1 (K3263 (3,3) の候補): A_2=0
    (10, 0x5, 8, True),     # x^2+1 = (x+1)^2: e=2
]


def check_coverage():
    """3<=m<=n, gcd>1, dim<=22 の全ケースが 36+7=43 とちょうど一致。"""
    bound = set()
    m = 3
    while dim_of(m, m) <= 22:
        for n in range(m, 200):
            if dim_of(m, n) > 22:
                break
            if _gcd(m, n) > 1:
                bound.add((m, n))
        m += 1
    listed = {(m, n) for m, n, _ in CASES_D21_22} | \
             {(m, n) for m, n, _ in CASES_K3265}
    d21_22 = {(m, n) for m, n, _ in CASES_D21_22}
    ok = (bound == listed) and (len(bound) == 43) and (len(d21_22) == 7)
    detail = {'n_bound_cases': len(bound), 'n_listed': len(listed),
              'n_d21_22': len(d21_22), 'n_k3265': len(CASES_K3265),
              'missing_from_list': sorted(bound - listed),
              'extra_in_list': sorted(listed - bound)}
    log('  coverage: bound=%d listed=%d d21_22=%d k3265=%d equal=%s'
        % (len(bound), len(listed), len(d21_22), len(CASES_K3265), ok))
    return ok, detail


def check_a2lem():
    """A2-LEM の機械検証: 判定と全語列挙 A_2 の一致 (両方向)。"""
    ok_all = True
    detail = {}
    for N, g, k, expected in A2LEM_TESTS:
        assert pdivmod((1 << N) | 1, g)[1] == 0, 'g must divide x^N+1'
        assert g.bit_length() - 1 == N - k, 'deg mismatch'
        pos, e = a2_positive(g, N)
        hist = cyclic_hist_fast(g, N, k)
        assert sum(hist.values()) == (1 << k)
        enum_a2 = hist.get(2, 0)
        lem_ok = (pos == expected) and ((enum_a2 > 0) == expected)
        ok_all &= lem_ok
        detail['N=%d,g=%s' % (N, hex(g))] = {
            'a2_positive_lem': pos, 'witness_e': e,
            'a2_positive_enum': enum_a2 > 0, 'A2_enum': enum_a2,
            'expected': expected, 'match': lem_ok}
        log('  a2lem N=%d g=%s: lem=%s (e=%s) enum_A2=%d expected=%s %s'
            % (N, hex(g), pos, e, enum_a2, expected,
               'PASS' if lem_ok else 'FAIL'))
    return ok_all, detail


def check_sweep():
    """dim 21/22 の 7 ケース: W_C 二重計算・全候補 (制限なし) W 比較。"""
    ok_all = True
    detail = {}
    for m, n, c_exp in CASES_D21_22:
        N = m * n
        k = dim_of(m, n)
        WC_form = wform_hist(m, n)
        WC_enum = enum_hist(m, n)
        form_ok = (WC_form == WC_enum)
        assert sum(WC_enum.values()) == (1 << k)
        wc_a2_zero = (WC_enum.get(2, 0) == 0)
        minw = min(w for w in WC_enum if w > 0)
        wc_minw_ok = (minw >= 4)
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
              wc_a2_zero and wc_minw_ok and matches == 0)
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


def check_k3265_cands():
    """K3265 の 36 ケースの候補数が derive FAC から再現 (独立アンカー)。"""
    ok_all = True
    detail = {}
    for m, n, c_exp in CASES_K3265:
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
            log('  k3265cands (%d,%d): %d vs expected %d FAIL'
                % (m, n, c, c_exp))
    n_ok = sum(1 for v in detail.values() if v['match'])
    log('  k3265cands: %d/%d cases match' % (n_ok, len(CASES_K3265)))
    detail['n_match'] = n_ok
    detail['n_total'] = len(CASES_K3265)
    return ok_all, detail


# ============================ main ============================
def main():
    all_ok = True

    ok, d = check_fac()
    all_ok &= ok
    RESULTS['fac_verify'] = {'pass': bool(ok), 'detail': d}
    log('[%s] fac_verify' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_coverage()
    all_ok &= ok
    RESULTS['coverage_check'] = {'pass': bool(ok), 'detail': d}
    log('[%s] coverage_check' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_a2lem()
    all_ok &= ok
    RESULTS['a2lem_check'] = {'pass': bool(ok), 'detail': d}
    log('[%s] a2lem_check' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_sweep()
    all_ok &= ok
    RESULTS['sweep_d21_22'] = {'pass': bool(ok), 'detail': d}
    log('[%s] sweep_d21_22' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_k3265_cands()
    all_ok &= ok
    RESULTS['k3265_cands_recheck'] = {'pass': bool(ok), 'detail': d}
    log('[%s] k3265_cands_recheck' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    RESULTS['meta'] = {'kit': 'emxen-cycobs-d21d22-1300z-20261225',
                       'k_numbers': ['K3266 (new)', 'K3265 (extended)',
                                     'K3263 (sweep extended)'],
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok}, sort_keys=True), flush=True)
    return RESULTS, LOG, all_ok


if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else
              'outputs/emxen_cycobs_d21d22_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else
              'outputs/emxen_cycobs_d21d22_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
