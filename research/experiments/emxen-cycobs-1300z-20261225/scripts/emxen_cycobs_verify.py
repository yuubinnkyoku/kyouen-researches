#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emxen_cycobs_verify.py — E_m×E_n 積符号の cyclic 同値判定: 重量枚挙子妨害
CYC-OBS・次元妨害 DIM-OBS による Aut-free 全ケース掃引
高速レーン 2026-12-25 1300z・第3キット。stdlib のみ・決定的・単一ファイル。

目的:
  K3254 open「残りの gcd>1 積ケース（E_4×E_6・E_6×E_6・E_3×E_9 等）の
  cyclic 判定」と K3256 open「E_4×E_6 の cyclic 判定（full Aut 未知）」を、
  Aut を一切列挙せずに解決する。

原理 (すべて初等・紙):
  LEM-CYCEQ: Aut(C) が full N-cycle を含む ⟺ C がある点置換で cyclic 符号
  と同値。（⟸: cyclic 符号 D の shift を π で搬送。⟹: σ ∈ Aut が
  full cycle なら σ-軌道順の座標で C は ⟨σ⟩-不変 = cyclic。）
  CYC-OBS: C ≅ cyclic ⟹ W_C = W_D（重量枚挙子は置換不変）。
  長さ N・dim k の cyclic 符号は生成多項式 g | x^N+1・deg g = N−k と
  1対1対応する（F₂[x]/(x^N+1) のイデアルは g で一意決定）。
  ⟹ 候補 g を全部列挙して重量枚挙子が全不一致なら C は非 cyclic。
  DIM-OBS: deg g = N−k なる約数が存在しなければ候補なし ⟹ 非 cyclic。

  候補列挙の完備性: x^N+1 の既約因子分解を機械検証
  （各因子の既約性: x^(2^d) ≡ x mod f・gcd(f, x^(2^(d/p)) − x) = 1・
  全因子の積 = x^N+1）し、指数ベクトルの総当たりで約数を列挙。
  異なる g は異なる符号を生成することも全候補対で集合比較して検証。

結果 (computed・有限完全):
  正の制御 (cyclic 既知・witness つき):
    (2,4)  wreath 8-cycle σ ∈ Aut・relabel した符号 = ⟨(x+1)^5⟩
    (3,4)  CRT 12-cycle σ ∈ Aut・候補 2 個中ちょうど 1 個が W 一致
    (5,4)  CRT 20-cycle σ ∈ Aut・候補 1 個が W 一致
  負 (m,n ≥ 3・gcd > 1 → 全ケース非 cyclic):
    DIM-OBS: (3,3) (3,9) (5,10) (9,9)
    CYC-OBS: (4,4)* (3,6)* (4,6) (4,8) (6,6) (3,12) (6,8) (4,12)
             (4,10) (6,9) (8,8)
    (* は K3223/K3254 の Aut 列挙による既知判定の独立 Aut-free 再証明)
  特に (4,6): K3256 G-NO24 (G_6 に 24-cycle なし) を full Aut に強化。
"""
import json, sys, time

T0 = time.time()
RESULTS = {}
LOG = []

def log(msg):
    LOG.append(msg)

# ---------------- F₂ 多項式 (int・bit i = x^i の係数) ----------------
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
    while a and a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a

def pxmod(a, N):
    while a and a.bit_length() - 1 >= N:
        hi = a.bit_length() - 1
        a ^= 1 << hi
        a |= 1 << (hi - N)
    return a

def pdivmod(a, b):
    db = b.bit_length() - 1
    q = 0
    while a and a.bit_length() - 1 >= db:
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

# x^N+1 の既約因子分解 (機械検証される)。多重度 = 2^v2(N)。
FAC = {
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
    """wt = m|v| + n|u| − 2|u||v| の閉形式ヒストグラム (独立計算路)。"""
    h = {}
    ident = (m % 2 == 0) and (n % 2 == 0)  # (v,u) ~ (v+1,u+1) の 2 対 1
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
    words = {0}
    for b in basis:
        words = words | {w ^ b for w in words}
    return words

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
    """点 p を sigma-軌道順 (p=0 から) の位置で再ラベルした語集合。"""
    N = len(sigma)
    r = [0] * N
    cur = 0
    for t in range(N):
        r[cur] = t
        cur = sigma[cur]
    return {sum(1 << r[p] for p in range(N) if (w >> p) & 1) for w in C}

def sigma_crt(m, n):
    """対角シフト (i,j) → (i+1, j+1)。gcd(m,n)=1 なら full mn-cycle。"""
    return [((i + 1) % m) * n + ((j + 1) % n) for i in range(m) for j in range(n)]

def sigma_wreath2(n):
    """(2,n): 列巡回 + 巻き戻し時 copy 反転。full 2n-cycle・Aut(C(2,n)) 内。"""
    sig = []
    for i in range(2):
        for j in range(n):
            if j < n - 1:
                sig.append(i * n + (j + 1))
            else:
                sig.append((1 - i) * n + 0)
    return sig

# ============================ checks ============================
def check_fac():
    ok = True
    detail = {}
    for N, fac in sorted(FAC.items()):
        prod = 1
        irred_all = True
        for f, mu in fac:
            if not is_irred(f):
                irred_all = False
            for _ in range(mu):
                prod = pmul(prod, f)
        prod_ok = (prod == ((1 << N) | 1))
        case_ok = irred_all and prod_ok
        ok &= case_ok
        detail[N] = {'n_factors': len(fac), 'all_irreducible': irred_all,
                     'product_is_xN_plus_1': prod_ok}
        log(f"  fac N={N}: factors={len(fac)} irred={irred_all} prod={prod_ok}")
    return ok, detail

# ケース表: (m, n, mode, n_cands_expected)
#   mode 'pos': cyclic 既知・witness で候補一致を確認
#   mode 'neg-dim': 候補なし (DIM-OBS)
#   mode 'neg-enum': 候補あり・全不一致 (CYC-OBS)
CASES = [
    (2, 4, 'pos', 1),
    (3, 4, 'pos', 2),
    (5, 4, 'pos', 1),
    (3, 3, 'neg-dim', 0),
    (3, 9, 'neg-dim', 0),
    (5, 10, 'neg-dim', 0),
    (9, 9, 'neg-dim', 0),
    (4, 4, 'neg-enum', 1),
    (3, 6, 'neg-enum', 1),
    (4, 6, 'neg-enum', 4),
    (4, 8, 'neg-enum', 1),
    (6, 6, 'neg-enum', 4),
    (3, 12, 'neg-enum', 3),
    (6, 8, 'neg-enum', 6),
    (4, 12, 'neg-enum', 7),
    (4, 10, 'neg-enum', 2),
    (6, 9, 'neg-enum', 1),
    (8, 8, 'neg-enum', 1),
]

# 回帰アンカー (K3221/K3254/K3256 記録値)
ANCHOR_W = {
    (3, 3): {0: 1, 4: 9, 6: 6},
    (4, 4): {0: 1, 8: 30, 16: 1},
    (3, 6): {0: 1, 6: 18, 8: 45, 10: 45, 12: 18, 18: 1},
    (4, 6): {0: 1, 8: 15, 12: 96, 16: 15, 24: 1},
}

def run_case(m, n, mode, n_cands_exp):
    N = m * n
    C = code_words(m, n)
    k = len(C).bit_length() - 1
    assert len(C) == (1 << k)
    WC = whist(C)
    WF = wform_hist(m, n)
    form_ok = (WF == WC)
    exps = candidates(N, k)
    cands_ok = (len(exps) == n_cands_exp)
    # 候補ごとの語集合 (dim 健全性 + 相異性)
    sets = []
    dim_ok = True
    for e in exps:
        g = gen_from_exps(N, e)
        assert pdivmod((1 << N) | 1, g)[1] == 0
        ws = cyclic_words(g, N, k)
        if len(ws) != (1 << k):
            dim_ok = False
        sets.append(ws)
    distinct_ok = all(sets[i] != sets[j]
                      for i in range(len(sets)) for j in range(i + 1, len(sets)))
    matches = [i for i, ws in enumerate(sets) if whist(ws) == WC]
    d = {'N': N, 'dim': k, 'n_words': len(C), 'weight_hist': {str(a): b for a, b in sorted(WC.items())},
         'wform_matches_enum': form_ok, 'n_candidates': len(exps),
         'n_candidates_expected': n_cands_exp, 'candidates_dim_ok': dim_ok,
         'candidates_pairwise_distinct': distinct_ok,
         'n_w_matches': len(matches), 'mode': mode}
    ok = form_ok and cands_ok and dim_ok and distinct_ok
    if mode == 'pos':
        ok &= (len(matches) == 1)
    elif mode == 'neg-dim':
        ok &= (len(exps) == 0)
    else:  # neg-enum
        ok &= (len(exps) > 0 and len(matches) == 0)
    if (m, n) in ANCHOR_W:
        anchor_ok = (WC == ANCHOR_W[(m, n)])
        d['anchor_weight_hist_match'] = anchor_ok
        ok &= anchor_ok
    return ok, d, C, matches, sets, exps

def check_pos_witnesses():
    """(2,4) wreath・(3,4)/(5,4) CRT: σ ∈ Aut・full cycle・relabel = 一致候補。"""
    ok = True
    detail = {}
    for m, n, kind in [(2, 4, 'wreath'), (3, 4, 'crt'), (5, 4, 'crt')]:
        N = m * n
        C = code_words(m, n)
        k = len(C).bit_length() - 1
        WC = whist(C)
        if kind == 'wreath':
            sig = sigma_wreath2(n)
        else:
            sig = sigma_crt(m, n)
        full = is_full(sig)
        inv_ok = ({bapply(sig, w) for w in C} == C)
        exps = candidates(N, k)
        match_sets = [cyclic_words(gen_from_exps(N, e), N, k)
                      for e in exps]
        matches = [i for i, ws in enumerate(match_sets) if whist(ws) == WC]
        rl = relabel_set(C, sig)
        rl_is_cyclic = ({bapply([1] + [0] * (N - 1), w) if N == 1 else
                         _cyc_shift(w, N) for w in rl} == rl)
        equal_witness = any(rl == ws for ws in match_sets)
        case_ok = (full and inv_ok and len(matches) == 1 and rl_is_cyclic
                   and equal_witness)
        ok &= case_ok
        detail[f'({m},{n})'] = {
            'sigma_kind': kind, 'sigma_is_full_cycle': full,
            'sigma_preserves_code': inv_ok,
            'n_candidates': len(exps), 'n_w_matches': len(matches),
            'relabelled_set_is_shift_invariant': rl_is_cyclic,
            'relabelled_set_equals_matching_candidate': equal_witness}
        log(f"  pos ({m},{n}): full={full} preserves={inv_ok} "
            f"matches={len(matches)} relabel_witness={equal_witness}")
    return ok, detail

def _cyc_shift(w, N):
    """cyclic shift: 座標 i → i+1 mod N。"""
    out = 0
    for p in range(N):
        if (w >> p) & 1:
            out |= 1 << ((p + 1) % N)
    return out

def check_sweep():
    ok_all = True
    detail = {}
    for m, n, mode, nc in CASES:
        ok, d, C, matches, sets, exps = run_case(m, n, mode, nc)
        ok_all &= ok
        key = f'({m},{n})'
        detail[key] = d
        detail[key]['noncyclic_verdict'] = (mode != 'pos')
        gcd = _gcd(m, n)
        detail[key]['gcd'] = gcd
        if mode == 'pos':
            assert gcd == 1 or m == 2
        else:
            assert gcd > 1 and m >= 3 and n >= 3
        log(f"  ({m},{n}) N={d['N']} k={d['dim']} mode={mode} "
            f"cands={d['n_candidates']} matches={d['n_w_matches']} "
            f"{'PASS' if ok else 'FAIL'}")
    return ok_all, detail

def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# ============================ main ============================
def main():
    all_ok = True

    ok, d = check_fac()
    all_ok &= ok
    RESULTS['fac_verify'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] fac_verify")
    print(LOG[-1], flush=True)

    ok, d = check_sweep()
    all_ok &= ok
    RESULTS['cycobs_sweep'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] cycobs_sweep")
    print(LOG[-1], flush=True)

    ok, d = check_pos_witnesses()
    all_ok &= ok
    RESULTS['pos_witnesses'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] pos_witnesses")
    print(LOG[-1], flush=True)

    RESULTS['meta'] = {'kit': 'emxen-cycobs-1300z-20261225',
                       'k_numbers': ['K3263 (new)', 'K3256 (open resolved)',
                                     'K3254 (open resolved)'],
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok}, sort_keys=True), flush=True)
    return RESULTS, LOG, all_ok

if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else
              'outputs/emxen_cycobs_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else
             'outputs/emxen_cycobs_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
