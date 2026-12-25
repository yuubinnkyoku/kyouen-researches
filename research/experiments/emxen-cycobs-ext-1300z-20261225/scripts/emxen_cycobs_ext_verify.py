#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emxen-cycobs-ext 検証器 (K3263 emxen-cycobs の延長・dim<=20 完全掃引)

主張 (すべて検証器内で機械検証・決定的・stdlib のみ):
 1. FAC-EXT: x^N+1 の既約因子分解を cyclotomic 多項式の導出 + EDF
    (trace による 2 分割) で scratch から構成し、既約性・積・
    K3263 のハードコード表との一致を機械検証。
 2. COVERAGE: 3 <= m <= n, gcd(m,n) > 1, dim <= 20 の全ケースが
    36 ケース (K3263 の 15 + 本キットの 21) にちょうど一致。
 3. SWEEP-36: 全 36 ケースで CYC-OBS/DIM-OBS (K3263 の手法) を適用:
    - W_C は語列挙と閉形式 wt = m|v|+n|u|-2|u||v| の二重計算で一致
    - 候補数は指数列挙と母関数係数の二重計算で一致 (回帰アンカー)
    - 全候補 g: g | x^N+1・dim 健全性 (ちょうど 2^k 語)・
      生成多項式の相異・W_D != W_C
    - 結論: 36 ケースすべて非 cyclic (うち 15 は K3263 の独立再検証)
 4. M2-WREATH: E_2×E_n (n = 2,4,...,20) の wreath 全 cycle sigma が
    Aut 内にあり、relabel 像が K3225 の予測生成多項式
    g = (x+1)(x^n+1) の cyclic 符号と集合一致することを独立パイプ
    ライン (CYC-OBS 候補中の W 一致がちょうど 1 でそれが予測 g) で
    再検証。

実行: python3 emxen_cycobs_ext_verify.py [out.json] [out.log]  (約 2 分)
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


# ---------------- cyclotomic + EDF ----------------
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


def trace_split(f, d):
    """f = g1*g2 (どちらも d 次既約) を trace による決定的探索で分割。"""
    for j in range(1, 16):
        T = pmod(1 << j, f)
        acc = T
        for _ in range(d - 1):
            T = pmod(pmul(T, T), f)
            acc ^= T
        for cand in (acc, acc ^ 1):
            g = pgcd(f, cand)
            if g != 1 and g != f and g.bit_length() - 1 == d:
                g2 = pdivmod(f, g)[0]
                if is_irred(g) and is_irred(g2) and pmul(g, g2) == f \
                        and g != g2:
                    return g, g2
    raise RuntimeError('trace_split failed')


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
            # Phi(d) は ord_d(2) 次の同次数既約因子 phi(d)/ord_d(2) 個に
            # 分割される。本キットで必要な d はすべて 2 分割
            # (phi(d) = 2*ord_d(2)): d = 7, 15, 45, 49, 75。
            assert deg % 2 == 0
            g1, g2 = trace_split(p, deg // 2)
            facs.append(g1)
            facs.append(g2)
    prod = 1
    for f in facs:
        for _ in range(mult):
            prod = pmul(prod, f)
    assert prod == ((1 << N) | 1), 'product mismatch N=%d' % N
    assert all(is_irred(f) for f in facs), 'not irreducible N=%d' % N
    return [(f, mult) for f in facs]


# K3263 のハードコード因子分解表 (独立アンカー・derive と照合)
ORIG_FAC = {
    8:  [(0b11, 8)],
    9:  [(0b11, 1), (0b111, 1), (0b1001001, 1)],
    12: [(0b11, 4), (0b111, 4)],
    16: [(0b11, 16)],
    18: [(0b11, 2), (0b111, 2), (0b1001001, 2)],
    20: [(0b11, 4), (0b11111, 4)],
    24: [(0b11, 8), (0b111, 8)],
    27: [(0b11, 1), (0b111, 1), (0b1001001, 1), (1 << 18 | 1 << 9 | 1, 1)],
    32: [(0b11, 32)],
    36: [(0b11, 4), (0b111, 4), (0b1001001, 4)],
    40: [(0b11, 8), (0b11111, 8)],
    48: [(0b11, 16), (0b111, 16)],
    50: [(0b11, 2), (0b11111, 2), (1 << 20 | 1 << 15 | 1 << 10 | 1 << 5 | 1, 2)],
    54: [(0b11, 2), (0b111, 2), (0b1001001, 2), (1 << 18 | 1 << 9 | 1, 2)],
    64: [(0b11, 64)],
    81: [(0b11, 1), (0b111, 1), (0b1001001, 1), (1 << 18 | 1 << 9 | 1, 1),
         (1 << 54 | 1 << 27 | 1, 1)],
}

N_ALL = sorted(set(list(ORIG_FAC.keys()) +
                   [4, 25, 28, 45, 49, 56, 60, 72, 75, 80, 84, 90, 96, 98,
                    100, 108, 112, 120, 121]))
FAC = {}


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
        match_orig = True
        if N in ORIG_FAC:
            match_orig = (sorted(fac) == sorted(ORIG_FAC[N]))
        case_ok = irred_all and prod_ok and match_orig
        ok &= case_ok
        detail[str(N)] = {'n_factors': len(fac), 'all_irreducible': irred_all,
                          'product_is_xNp1': prod_ok,
                          'matches_k3263_table': match_orig,
                          'factors_deg': sorted(f.bit_length() - 1
                                                for f, _ in fac),
                          'factors_hex': sorted(hex(f) for f, _ in fac)}
        log('  fac N=%d: factors=%d irred=%s prod=%s orig=%s'
            % (N, len(fac), irred_all, prod_ok, match_orig))
    return ok, detail


# ---------------- E_m×E_n 積符号 (K3221 設定と同一) ----------------
def code_words(m, n):
    full = (1 << n) - 1
    cw = set()
    ev_n = [w for w in range(1 << n) if bin(w).count('1') % 2 == 0]
    for u in range(1 << m):
        if bin(u).count('1') % 2 != 0:
            continue
        bits = [(u >> i) & 1 for i in range(m)]
        for v in ev_n:
            nv = full ^ v
            mask = 0
            for i in range(m):
                mask |= (nv if bits[i] else v) << (i * n)
            cw.add(mask)
    return cw


def whist(words):
    h = {}
    for w in words:
        c = bin(w).count('1')
        h[c] = h.get(c, 0) + 1
    return h


def wform_hist(m, n):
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


def _binom(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def dim_of(m, n):
    return (m + n - 3) if (m % 2 == 0 and n % 2 == 0) else (m + n - 2)


# ---------------- cyclic 候補 ----------------
def candidates(N, k):
    fac = FAC[N]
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


def gen_from_exps(N, e):
    g = 1
    for (f, mu), ee in zip(FAC[N], e):
        for _ in range(ee):
            g = pmul(g, f)
    return g


def cyclic_words(g, N, k):
    basis = []
    cur = g
    for i in range(k):
        basis.append(pxmod(cur, N))
        cur = pxmod(cur << 1, N)
    words = [0]
    for b in basis:
        words = words + [w ^ b for w in words]
    assert len(words) == (1 << k)
    return words


def cyclic_hist(g, N, k):
    words = cyclic_words(g, N, k)
    h = {}
    for w in words:
        c = bin(w).count('1')
        h[c] = h.get(c, 0) + 1
    return h


# ---------------- 置換ユーティリティ ----------------
def is_full(p):
    n = len(p)
    x = p[0]
    l = 1
    while x != 0:
        x = p[x]
        l += 1
    return l == n


def bapply(perm, w):
    out = 0
    for p in range(len(perm)):
        if (w >> p) & 1:
            out |= 1 << perm[p]
    return out


def relabel_set(C, sigma):
    N = len(sigma)
    r = [0] * N
    cur = 0
    for t in range(N):
        r[cur] = t
        cur = sigma[cur]
    return {sum(1 << r[p] for p in range(N) if (w >> p) & 1) for w in C}


def sigma_wreath2(n):
    """(2,n): 列巡回 + 巻き戻し時行切替。full 2n-cycle。"""
    sig = []
    for i in range(2):
        for j in range(n):
            if j < n - 1:
                sig.append(i * n + (j + 1))
            else:
                sig.append((1 - i) * n + 0)
    return sig


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---------------- ケース表 ----------------
# (m, n, origin, n_cands_expected)
#   origin 'k3263': K3263 の 15 ケース (本キットで独立再検証)
#   origin 'ext'  : 本キットの 19 新ケース
CASES = [
    (3, 3, 'k3263', 0),
    (3, 9, 'k3263', 0),
    (5, 10, 'k3263', 0),
    (9, 9, 'k3263', 0),
    (4, 4, 'k3263', 1),
    (3, 6, 'k3263', 1),
    (4, 6, 'k3263', 4),
    (4, 8, 'k3263', 1),
    (6, 6, 'k3263', 4),
    (3, 12, 'k3263', 3),
    (6, 8, 'k3263', 6),
    (4, 12, 'k3263', 7),
    (4, 10, 'k3263', 2),
    (6, 9, 'k3263', 1),
    (8, 8, 'k3263', 1),
    (5, 5, 'ext', 0),
    (7, 7, 'ext', 0),
    (3, 15, 'ext', 9),
    (3, 18, 'ext', 1),
    (4, 14, 'ext', 15),
    (4, 16, 'ext', 1),
    (4, 18, 'ext', 12),
    (5, 15, 'ext', 0),
    (6, 10, 'ext', 28),
    (6, 12, 'ext', 10),
    (6, 14, 'ext', 93),
    (6, 15, 'ext', 30),
    (6, 16, 'ext', 10),
    (7, 14, 'ext', 0),
    (8, 10, 'ext', 4),
    (8, 12, 'ext', 9),
    (8, 14, 'ext', 27),
    (9, 12, 'ext', 4),
    (10, 10, 'ext', 1),
    (10, 12, 'ext', 109),
    (11, 11, 'ext', 0),
]

# 回帰アンカー (K3221/K3254/K3256 記録値・K3263 検証器と同一)
ANCHOR_W = {
    (3, 3): {0: 1, 4: 9, 6: 6},
    (4, 4): {0: 1, 8: 30, 16: 1},
    (3, 6): {0: 1, 6: 18, 8: 45, 10: 45, 12: 18, 18: 1},
    (4, 6): {0: 1, 8: 15, 12: 96, 16: 15, 24: 1},
}


def check_coverage():
    """3<=m<=n, gcd>1, dim<=20 の全ケースが CASES とちょうど一致。"""
    bound = set()
    m = 3
    while dim_of(m, m) <= 20:
        for n in range(m, 200):
            if dim_of(m, n) > 20:
                break
            if _gcd(m, n) > 1:
                bound.add((m, n))
        m += 1
    listed = {(m, n) for m, n, _, _ in CASES}
    ok = (bound == listed)
    detail = {'n_bound_cases': len(bound), 'n_listed': len(listed),
              'missing_from_list': sorted(bound - listed),
              'extra_in_list': sorted(listed - bound),
              'n_k3263': sum(1 for c in CASES if c[2] == 'k3263'),
              'n_ext': sum(1 for c in CASES if c[2] == 'ext')}
    log('  coverage: bound=%d listed=%d k3263=%d ext=%d equal=%s'
        % (len(bound), len(listed), detail['n_k3263'], detail['n_ext'], ok))
    return ok, detail


def run_case(m, n, origin, n_cands_exp):
    N = m * n
    C = code_words(m, n)
    k = len(C).bit_length() - 1
    assert len(C) == (1 << k)
    assert k == dim_of(m, n), (m, n, k)
    WC = whist(C)
    form_ok = (wform_hist(m, n) == WC)
    exps = candidates(N, k)
    gf = gf_count(N, k)
    cands_ok = (len(exps) == gf == n_cands_exp)
    gs = [gen_from_exps(N, e) for e in exps]
    div_ok = all(pdivmod((1 << N) | 1, g)[1] == 0 for g in gs)
    gdistinct_ok = (len(set(gs)) == len(gs))
    matches = 0
    for g in gs:
        if cyclic_hist(g, N, k) == WC:
            matches += 1
    d = {'N': N, 'dim': k, 'origin': origin,
         'weight_hist': {str(a): b for a, b in sorted(WC.items())},
         'wform_matches_enum': form_ok,
         'n_candidates': len(exps), 'n_candidates_gf': gf,
         'n_candidates_expected': n_cands_exp,
         'all_g_divide_xNp1': div_ok,
         'generators_distinct': gdistinct_ok,
         'n_w_matches': matches,
         'obstruction': 'DIM-OBS' if len(exps) == 0 else 'CYC-OBS'}
    ok = form_ok and cands_ok and div_ok and gdistinct_ok and (matches == 0)
    if (m, n) in ANCHOR_W:
        anchor_ok = (WC == ANCHOR_W[(m, n)])
        d['anchor_weight_hist_match'] = anchor_ok
        ok &= anchor_ok
    return ok, d


def check_sweep():
    ok_all = True
    detail = {}
    for m, n, origin, nc in CASES:
        ok, d = run_case(m, n, origin, nc)
        ok_all &= ok
        key = '(%d,%d)' % (m, n)
        detail[key] = d
        log('  (%d,%d) N=%d k=%d %s cands=%d matches=%d %s'
            % (m, n, d['N'], d['dim'], origin, d['n_candidates'],
               d['n_w_matches'], 'PASS' if ok else 'FAIL'))
    return ok_all, detail


def check_m2_wreath():
    """E_2×E_n (n 偶 2..20): wreath sigma と K3225 予測 g の再検証。"""
    ok_all = True
    detail = {}
    for n in range(2, 21, 2):
        m = 2
        N = m * n
        C = code_words(m, n)
        k = len(C).bit_length() - 1
        WC = whist(C)
        sig = sigma_wreath2(n)
        full = is_full(sig)
        inv_ok = ({bapply(sig, w) for w in C} == C)
        # K3225 予測生成多項式 (n 偶): g = (x^n+1)(x+1)
        g_pred = pmul((1 << n) | 1, 0b11)
        assert pdivmod((1 << N) | 1, g_pred)[1] == 0
        assert g_pred.bit_length() - 1 == N - k
        pred_set = set(cyclic_words(g_pred, N, k))
        rl = relabel_set(C, sig)
        rl_equals_pred = (rl == pred_set)
        exps = candidates(N, k)
        match_gs = [gen_from_exps(N, e) for e in exps
                    if cyclic_hist(gen_from_exps(N, e), N, k) == WC]
        unique_match_is_pred = (len(match_gs) == 1 and
                                match_gs[0] == g_pred)
        case_ok = (full and inv_ok and rl_equals_pred and
                   unique_match_is_pred)
        ok_all &= case_ok
        detail['(2,%d)' % n] = {
            'sigma_is_full_cycle': full, 'sigma_preserves_code': inv_ok,
            'relabel_equals_predicted_cyclic': rl_equals_pred,
            'unique_wmatch_is_predicted_g': unique_match_is_pred,
            'predicted_g_hex': hex(g_pred)}
        log('  m2 (%d,%d): full=%s preserves=%s relabel=pred=%s '
            'wmatch=pred=%s' % (m, n, full, inv_ok, rl_equals_pred,
                                unique_match_is_pred))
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

    ok, d = check_sweep()
    all_ok &= ok
    RESULTS['sweep_36'] = {'pass': bool(ok), 'detail': d}
    log('[%s] sweep_36' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    ok, d = check_m2_wreath()
    all_ok &= ok
    RESULTS['m2_wreath_recheck'] = {'pass': bool(ok), 'detail': d}
    log('[%s] m2_wreath_recheck' % ('PASS' if ok else 'FAIL'))
    print(LOG[-1], flush=True)

    RESULTS['meta'] = {'kit': 'emxen-cycobs-ext-1300z-20261225',
                       'k_numbers': ['K3265 (new)', 'K3263 (open resolved)',
                                     'K3225 (independent recheck)'],
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok}, sort_keys=True), flush=True)
    return RESULTS, LOG, all_ok


if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else
              'outputs/emxen_cycobs_ext_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else
             'outputs/emxen_cycobs_ext_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
