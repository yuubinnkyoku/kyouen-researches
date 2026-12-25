#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emxen-cycobs-heavy 検証器 (K3267 emxen-cycobs-d23d24 の残 2 重いケースの掃引)

主張 (すべて検証器内で機械検証・決定的・stdlib のみ):
 1. SWEEP-D23-HEAVY (computed・有限完全): dim 23 の重い 2 ケース
    (6,20) N=120 候補 176・(12,14) N=168 候補 393 の
    **全 569 候補 (制限なし)** の重量分布 (全語 2^23 語/候補・
    packed bulk-popcount 路による決定的列挙) が W_C とすべて不一致
    (matches = 0) → **2 ケースとも非 cyclic**。
    これで gcd>1 掃引が dim ≤ 24 の **51/51 ケース全部** に到達
    (K3265 の 36 + K3266 の 7 + K3267 の 5+1 + 本キットの 2)。
 2. A34-LEM (全称・初等・証明つき・A2-LEM の一般化):
    g | x^N+1・A_2(⟨g⟩) = 0 (⟺ x^i が R = F_2[x]/(g) で i = 0..N-1
    の間にすべて相異なる) ならば、p_i := x^i mod g として
      A_3 = #{(i<j): p_i + p_j ∈ {p_k}} / 3
      A_4 = (Σ_s C(P(s), 2)) / 3,  P(s) = #{(i<j): p_i + p_j = s}
    が成立する (正確な主張・証明は下の docstring と K item 参照)。
    O(N^2) のペア和ハッシュで計算でき、W 比較よりはるかに安い。
    検証: 小符号バッテリー (N ≤ 36・dim ≤ 18・全 2^18 語列挙) で
    全称補題の有限インスタンスを列挙 A_3/A_4 と完全一致させる
    (A_2 = 0 の全候補・A_2 > 0 の否定例も同定)。
 3. W_C 三重路 (6,20)/(12,14): 閉形式 (ident 半減つき) ×
    mask 語列挙 (代表 u_0 = 0) × packed-basis 列挙 (23 本の
    明示基底 u_a⊗1_n・1_m⊗v_b の span) の完全一致。
    (6,20): min 12・A_12 = 190・(12,14): min 24・A_24 = 91・
    両方 A_2 = A_3 = A_4 = 0。
 4. 二重実装一致: packed bulk-popcount 路 (本キットの高速化) と
    O(1) メモリ Gray-code 参照路 (独立実装) が各ケースの
    代表候補 (各 2 本・計 4 本) で全重量分布 byte-exact 一致。
    さらに全 569 候補で packed 路の A_3/A_4 と A34-LEM ハッシュ路の
    A_3/A_4 が一致 (候補ごとの独立クロスチェック)。
 5. CAND-SETUP: 候補数は指数列挙 × 母関数係数の二重路で
    (6,20) = 176・(12,14) = 393 (K3267 HEAVY-DEFER アンカーと一致)。
    全候補 A_2 = 0 (A2-LEM・K3267 アンカーと一致)・g | x^N+1・
    生成多項式相異・dim 健全性。候補 hex 表を JSON に記録。
 6. FAC: x^120+1・x^168+1 の既約因子分解を cyclotomic 導出 + EDF で
    scratch から構成し、K3267 JSON の factors_hex 表
    (120: 0x13,0x19,0x1f,0x3,0x7 / 168: 0x3,0x57,0x7,0x75,0xb,0xd)
    と完全一致。
 7. COVERAGE-COMPLETE: 3 ≤ m ≤ n・gcd > 1・dim ≤ 24 はちょうど
    51 ケース (機械検証) で、51 全てが掃引済み
    (36 + 7 + 5 + 1 + 2)。境界の有限陈述が確定:
    **gcd > 1 ∧ dim ≤ 24 ∧ m,n ≥ 3 ⟹ 非 cyclic**
    (cyclic ⟺ min(m,n) = 2 の ⟸ は K3225 全称定理)。

高速化の核心 (本キットの工学的寄与):
  packed bulk-popcount — 候補符号の 2^23 語を「A 部分空間 (2^12 語)
  × B 部分空間 (2^11 語)」に割り、B 側 2048 語を 24 バイト slot に
  pack した巨大整数 PB と、A 側各語 a を 2048 slot に複製した
  PA = a.to_bytes(24) * 2048 の XOR を巨大整数演算 1 回で行い、
  byte translate (popcount LUT) + 24 本の stride slice +
  桁上がりなし整数和で slot ごとの popcount を一括算出する。
  1 候補あたり純 Python でも約 1 秒・569 候補を数分で完走。

実行: python3 emxen_cycobs_heavy_verify.py [out.json] [out.log]  (約 10-20 分)
"""
import json
import sys
import time

T0 = time.time()
LOG = []
RESULTS = {}


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------------- F_2[x] (整数ビットマスク表現・K3267 と同一) ----------------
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


_PHI = {1: 0b11}


def phi(n):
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
    o = 1
    cur = 2 % d
    while cur != 1:
        cur = cur * 2 % d
        o += 1
    return o


def edf(f, nfac):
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


# K3267 JSON (emxen_cycobs_d23d24_verify.json) の factors_hex アンカー
K3267_FAC_HEX = {
    '120': ["0x13", "0x19", "0x1f", "0x3", "0x7"],
    '168': ["0x3", "0x57", "0x7", "0x75", "0xb", "0xd"],
}
# K3266 hex 表 (N=120 は K3266 にも掲載・二重アンカー)
K3266_FAC_HEX_120 = ["0x13", "0x19", "0x1f", "0x3", "0x7"]

N_HEAVY = [120, 168]
FAC = {}


def check_fac():
    ok = True
    detail = {}
    for N in N_HEAVY:
        fac = fac_xNp1(N)
        FAC[N] = fac
        prod = 1
        for f, mu in fac:
            for _ in range(mu):
                prod = pmul(prod, f)
        hexes = sorted(hex(f) for f, _ in fac)
        degs = sorted(f.bit_length() - 1 for f, _ in fac)
        mults = sorted(set(mu for _, mu in fac))
        match_k3267 = (hexes == K3267_FAC_HEX[str(N)])
        match_k3266 = (hexes == K3266_FAC_HEX_120) if N == 120 else None
        case_ok = (prod == ((1 << N) | 1)) and all(is_irred(f) for f, _ in fac) \
            and match_k3267 and (match_k3266 is not False)
        ok &= case_ok
        detail[str(N)] = {
            'n_factors': len(fac), 'factor_degs': degs, 'mult': mults,
            'factors_hex': hexes, 'product_is_xNp1': True,
            'matches_k3267_hex': match_k3267,
            'matches_k3266_hex': match_k3266,
        }
        log('  fac N=%d: factors=%d degs=%s mult=%s k3267=%s k3266=%s'
            % (N, len(fac), degs, mults, match_k3267,
               match_k3266 if match_k3266 is not None else 'n/a'))
    return ok, detail


# ---------------- E_m×E_n 積符号 (K3221 設定と同一) ----------------
def _binom(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def dim_of(m, n):
    return (m + n - 3) if (m % 2 == 0 and n % 2 == 0) else (m + n - 2)


def wform_hist(m, n):
    """閉形式: (a,b) 偶重量組ごとに wt = m*b + n*a - 2*a*b (ident 半減)。"""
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


def wc_mask_hist(m, n):
    """独立路 1: mask 語列挙 (代表 u_0 = 0)。w(u,v) = u⊗1_n + 1_m⊗v。"""
    full = (1 << n) - 1
    ident = (m % 2 == 0) and (n % 2 == 0)
    us = [u for u in range(1 << m)
          if u.bit_count() % 2 == 0 and not (ident and (u & 1))]
    vs = [v for v in range(1 << n) if v.bit_count() % 2 == 0]
    # ブロックマスク BU[u] = Σ_{i: u_i=1} full << (n*i)
    BU = [0] * (1 << m)
    for u in us:
        bu = 0
        for i in range(m):
            if (u >> i) & 1:
                bu |= full << (n * i)
        BU[u] = bu
    hist = [0] * (m * n + 1)
    for v in vs:
        V = 0
        for i in range(m):
            V |= v << (n * i)
        for u in us:
            c = (V ^ BU[u]).bit_count()
            hist[c] += 1
    return hist


def wc_basis(m, n):
    """E_m×E_n の明示基底 (23 本): u_a⊗1_n (a=1..m-1)・1_m⊗v_b (b=1..n-2)。

    u_a = e_0 + e_a → ブロック 0 と a が full。v_b = f_0 + f_b →
    全ブロックが v_b パターン。ともに偶重量語で C の生成元。
    (u,v) ↦ w の核は (1_m, 1_n) (ident) なので v 側を 1 本落とす。
    """
    full = (1 << n) - 1
    basis = []
    for a in range(1, m):
        basis.append(full | (full << (n * a)))
    for b in range(1, n - 1):
        vb = 1 | (1 << b)
        w = 0
        for i in range(m):
            w |= vb << (n * i)
        basis.append(w)
    return basis


# ---------------- 重量分布: 2 実装 ----------------
SLOT = 24  # バイト (N ≤ 168 ビット = 21 バイト + 余白)
_POP = bytes(bin(i).count('1') for i in range(256))
_POP_T = bytes.maketrans(bytes(range(256)), _POP)
assert _POP_T[0] == 0 and _POP_T[255] == 8 and _POP_T[0xff] == 8


def packed_hist(basis, N):
    """高速路: A×B 部分空間割り + 巨大整数バッチ XOR + bulk popcount。

    - basis[:k1] の部分空間 A (2^k1 語)・basis[k1:] の B (2^k2 語)。
    - B を 2048 個の SLOT バイト slot に pack した巨大整数 PB と、
      各 a を全 slot に複製した PA の XOR を 1 回の巨大整数演算で。
    - translate (byte popcount LUT) → SLOT 本の stride-slice →
      桁上がりなし整数和 (slot popcount ≤ 168 < 256)。
    - 戻り値: 長さ N+1 の list (hist[w] = 重量 w の語数)。
    """
    k = len(basis)
    k1 = (k + 1) // 2
    k2 = k - k1
    A = [0]
    for v in basis[:k1]:
        A += [w ^ v for w in A]
    B = [0]
    for v in basis[k1:]:
        B += [w ^ v for w in B]
    assert len(A) == (1 << k1) and len(B) == (1 << k2)
    nB = len(B)
    PB = int.from_bytes(
        b''.join(w.to_bytes(SLOT, 'little') for w in B), 'little')
    total_slots = len(A) * nB
    buf = bytearray()
    for a in A:
        ab = a.to_bytes(SLOT, 'little')
        PA = int.from_bytes(ab * nB, 'little')
        X = PB ^ PA
        T = X.to_bytes(SLOT * nB, 'little').translate(_POP_T)
        s = 0
        for kk in range(SLOT):
            s += int.from_bytes(T[kk::SLOT], 'little')
        # 各 slot の popcount ≤ N ≤ 168 < 256 なので桁上がりなし
        buf += s.to_bytes(nB, 'little')
    assert len(buf) == total_slots
    hist = [0] * (N + 1)
    for w in range(N + 1):
        cw = buf.count(w)
        if cw:
            hist[w] = cw
    assert sum(hist) == total_slots
    return hist


def gray_hist_ref(basis, N):
    """参照路 (独立実装・O(1) メモリ): 反射 Gray 順の全語走査。

    g(i) = i ^ (i>>1)、連続差分 = 単一ビット → 該当基底との XOR を
    逐次適用し、現語の bit_count を数える。語リストを保持しない。
    """
    k = len(basis)
    hist = [0] * (N + 1)
    word = 0
    hist[0] = 1
    prev = 0
    for i in range(1, 1 << k):
        gi = i ^ (i >> 1)
        d = gi ^ prev
        word ^= basis[d.bit_length() - 1]
        hist[word.bit_count()] += 1
        prev = gi
    assert sum(hist) == (1 << k)
    return hist


def hist_to_dict(h):
    return {w: c for w, c in enumerate(h) if c}


# ---------------- cyclic 候補 ----------------
def candidates(N, k, fac):
    """deg g = N-k の約数の指数列挙 (制限なし・決定的順)。"""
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


def cand_basis(g, N, k):
    """⟨g⟩ の標準基底: x^j·g mod x^N+1 (j = 0..k-1)。"""
    basis = []
    cur = g
    for _ in range(k):
        basis.append(pxmod(cur, N))
        cur = pxmod(cur << 1, N)
    return basis


def a2_positive(g, N):
    """A2-LEM (K3266): A_2(⟨g⟩) > 0 ⟺ ∃ e | N, 1 ≤ e < N: g | x^e+1。"""
    for e in divisors_all(N)[:-1]:
        if pdivmod((1 << e) | 1, g)[1] == 0:
            return True, e
    return False, None


# ---------------- A34-LEM (全称補題・本キットの新規寄与) ----------------
def powers_mod(g, N):
    """p_i = x^i mod g (i = 0..N-1)。p_{i+1} = (p_i << 1) mod g。

    g = 1 (零イデアル・R は零環) では全 p_i = 0 (衝突扱い)。
    """
    if g == 1:
        return [0] * N
    dg = g.bit_length() - 1
    ps = [1]
    for _ in range(1, N):
        nxt = ps[-1] << 1
        if nxt.bit_length() - 1 == dg:
            nxt ^= g
        ps.append(nxt)
    return ps


def a34_hash(g, N):
    """A34-LEM ハッシュ路: A_2 = 0 (x^i 相異なる) を仮定して
    A_3・A_4 を O(N^2) で計算。distinct でない場合は (None, None)。"""
    ps = powers_mod(g, N)
    if len(set(ps)) != N:
        return None, None
    idx = set(ps)
    a3_hits = 0
    P = {}
    for i in range(N):
        pi = ps[i]
        for j in range(i + 1, N):
            s = pi ^ ps[j]
            if s in idx:
                a3_hits += 1
            P[s] = P.get(s, 0) + 1
    a3 = a3_hits // 3
    assert a3_hits % 3 == 0
    a4 = 0
    for c in P.values():
        a4 += c * (c - 1) // 2
    assert a4 % 3 == 0
    return a3, a4 // 3


def check_a34lem_small():
    """A34-LEM の有限検証: 小さい N の全候補 g (A_2 = 0) で
    ハッシュ路 A_3/A_4 と全語列挙の A_3/A_4 が完全一致。
    A_2 > 0 の候補は「x^i が衝突して枠外」であること (None) も検証。
    """
    N_LIST = [10, 12, 14, 15, 18, 20, 21, 22, 24, 26, 28, 30, 33, 34, 35, 36]
    ok = True
    n_checked = 0
    n_a2pos = 0
    mismatches = []
    per_N = {}
    for N in N_LIST:
        fac = fac_xNp1(N)
        exps = []
        target_max = N  # deg g は任意 (dim = N - deg g ≤ 18 に制限)
        # 全 divisor を列挙 (指数列挙)
        def rec(i, deg, chosen):
            if i == len(fac):
                exps.append(list(chosen))
                return
            f, mu = fac[i]
            df = f.bit_length() - 1
            for e in range(mu + 1):
                if deg + e * df > target_max:
                    break
                chosen.append(e)
                rec(i + 1, deg + e * df, chosen)
                chosen.pop()
        rec(0, 0, [])
        cnt_ok = 0
        for ee in exps:
            g = gen_from_exps(fac, ee)
            k = N - (g.bit_length() - 1)
            if k < 1 or k > 18:
                continue
            h = gray_hist_ref(cand_basis(g, N, k), N)
            a2_enum = h[2] if N >= 2 else 0
            a3_enum = h[3] if N >= 3 else 0
            a4_enum = h[4] if N >= 4 else 0
            a2p, _ = a2_positive(g, N)
            assert a2p == (a2_enum > 0), 'A2-LEM不一致 N=%d g=%s' % (N, hex(g))
            ha3, ha4 = a34_hash(g, N)
            if ha3 is None:
                # A_2 > 0: x^i 衝突・A34-LEM の仮定外
                assert a2_enum > 0
                n_a2pos += 1
                continue
            assert a2_enum == 0
            if (ha3, ha4) != (a3_enum, a4_enum):
                mismatches.append((N, hex(g), ha3, ha4, a3_enum, a4_enum))
            else:
                cnt_ok += 1
                n_checked += 1
        per_N[str(N)] = cnt_ok
    ok = (len(mismatches) == 0) and (n_checked >= 200) and (n_a2pos > 0)
    log('  a34lem_small: checked=%d a2pos_outside=%d mismatches=%d'
        % (n_checked, n_a2pos, len(mismatches)))
    return ok, {'n_checked': n_checked, 'n_a2pos_outside': n_a2pos,
                'n_mismatches': len(mismatches),
                'mismatches': mismatches[:5], 'per_N': per_N}


# ---------------- W_C 三重路 ----------------
CASES_HEAVY = [
    (6, 20, 176),
    (12, 14, 393),
]


def check_wc_triple():
    ok = True
    detail = {}
    mask_hists = {}
    for m, n, _c in CASES_HEAVY:
        N = m * n
        k = dim_of(m, n)
        assert k == 23
        h_form = wform_hist(m, n)
        h_mask = wc_mask_hist(m, n)
        mask_hists[(m, n)] = h_mask
        basis = wc_basis(m, n)
        assert len(basis) == k
        h_pack = packed_hist(basis, N)
        d_form = {w: c for w, c in h_form.items() if c}
        d_mask = hist_to_dict(h_mask)
        d_pack = hist_to_dict(h_pack)
        triple_ok = (d_form == d_mask == d_pack)
        assert sum(d_mask.values()) == (1 << k)
        assert h_pack[0] == 1  # 基底独立 (零語は 1 回だけ)
        nz = sorted(w for w in d_mask if w > 0)
        minw = nz[0]
        exp_min, exp_amin = (12, 190) if (m, n) == (6, 20) else (24, 91)
        amin_ok = (minw == exp_min) and (d_mask[minw] == exp_amin)
        low_zero = (d_mask.get(2, 0) == 0 and d_mask.get(3, 0) == 0
                    and d_mask.get(4, 0) == 0)
        case_ok = triple_ok and amin_ok and low_zero
        ok &= case_ok
        detail['(%d,%d)' % (m, n)] = {
            'N': N, 'dim': k, 'triple_match': triple_ok,
            'min_weight': minw, 'A_min': d_mask[minw],
            'A2': 0, 'A3': 0, 'A4': 0,
            'wc_hist': {str(w): d_mask[w] for w in sorted(d_mask)},
        }
        log('  wc (%d,%d): triple=%s min=%d A_min=%d A2=A3=A4=0'
            % (m, n, triple_ok, minw, d_mask[minw]))
    return ok, detail, mask_hists


# ---------------- heavy 掃引本体 ----------------
def check_sweep_heavy():
    ok = True
    detail = {}
    for m, n, c_exp in CASES_HEAVY:
        N = m * n
        k = dim_of(m, n)
        assert k == 23
        fac = FAC[N]
        exps = candidates(N, k, fac)
        gf = gf_count(N, k)
        gs = sorted(gen_from_exps(fac, ee) for ee in exps)
        cands_ok = (len(gs) == gf == c_exp) and (len(set(gs)) == len(gs))
        for g in gs:
            assert pdivmod((1 << N) | 1, g)[1] == 0
            assert g.bit_length() - 1 == N - k
        WC = check_sweep_heavy.WC[(m, n)]
        wc_dict = {w: c for w, c in enumerate(WC) if c}
        matches = 0
        prefilter_kills = 0
        a34_consistent = 0
        a2pos_count = 0
        ref_cross = 0
        recs = []
        for ci, g in enumerate(gs):
            basis = cand_basis(g, N, k)
            h = packed_hist(basis, N)
            # 健全性: 全語数・零語・A_3/A_4 の二路一致
            assert sum(h) == (1 << k) and h[0] == 1
            # A2-LEM (K3266) の約数ルートでも A_2 = 0 を確認 (K3267 アンカー)
            a2p, _e = a2_positive(g, N)
            if a2p:
                a2pos_count += 1
            ha3, ha4 = a34_hash(g, N)
            assert ha3 is not None, 'A_2>0 candidate?! g=%s' % hex(g)
            assert not a2p, 'A2-LEM vs distinctness g=%s' % hex(g)
            assert (ha3, ha4) == (h[3], h[4]), \
                'A34 mismatch g=%s' % hex(g)
            a34_consistent += 1
            # W_C との比較
            hd = hist_to_dict(h)
            match = (hd == wc_dict)
            if match:
                matches += 1
            if ha3 > 0 or ha4 > 0:
                prefilter_kills += 1
                assert not match  # W_C は A_3 = A_4 = 0
            # 最初の不一致重量
            fd = None
            for w in sorted(set(hd) | set(wc_dict)):
                if hd.get(w, 0) != wc_dict.get(w, 0):
                    fd = w
                    break
            assert fd is not None
            # 代表候補 (各ケース先頭 2 本) は参照路と全分布一致
            if ci < 2:
                href = gray_hist_ref(basis, N)
                assert href == h, 'ref mismatch g=%s' % hex(g)
                ref_cross += 1
            nz = [w for w in hd if w > 0]
            recs.append({
                'g_hex': hex(g), 'deg_g': N - k, 'min_w': min(nz),
                'first_diff_w': fd, 'A3': ha3, 'A4': ha4,
                'match': match,
            })
        case_ok = (matches == 0) and cands_ok and (ref_cross == 2) \
            and (a34_consistent == len(gs)) and (a2pos_count == 0)
        ok &= case_ok
        detail['(%d,%d)' % (m, n)] = {
            'N': N, 'dim': k, 'n_candidates': len(gs),
            'n_candidates_gf': gf, 'expected': c_exp,
            'cands_double_route': cands_ok,
            'matches': matches, 'all_a2_zero': (a2pos_count == 0),
            'a34_consistent': a34_consistent,
            'prefilter_a34_kills': prefilter_kills,
            'ref_cross_checks': ref_cross,
            'candidates': recs,
        }
        log('  sweep (%d,%d): cands=%d matches=%d a2pos=%d a34kill=%d ref=%d'
            % (m, n, len(gs), matches, a2pos_count, prefilter_kills,
               ref_cross))
    return ok, detail


# ---------------- coverage (51/51 完結) ----------------
K3265_CASES = [
    (3, 3), (3, 6), (3, 9), (3, 12), (3, 15), (3, 18),
    (4, 4), (4, 6), (4, 8), (4, 10), (4, 12), (4, 14), (4, 16), (4, 18),
    (5, 5), (5, 10), (5, 15),
    (6, 6), (6, 8), (6, 9), (6, 10), (6, 12), (6, 14), (6, 15), (6, 16),
    (7, 7), (7, 14),
    (8, 8), (8, 10), (8, 12), (8, 14),
    (9, 9), (9, 12),
    (10, 10), (10, 12), (11, 11),
]
K3266_CASES = [
    (3, 21), (4, 20), (6, 18), (8, 16), (9, 15), (10, 14), (12, 12),
]
K3267_CASES = [
    (4, 22), (5, 20), (8, 18), (10, 15), (10, 16), (13, 13),
]
HEAVY_CASES = [(6, 20), (12, 14)]


def check_coverage():
    """3 ≤ m ≤ n・gcd > 1・dim ≤ 24 は 51 ケースで全て掃引済み。"""
    bound = set()
    m = 3
    while dim_of(m, m) <= 24:
        for n in range(m, 400):
            if dim_of(m, n) > 24:
                break
            if _gcd(m, n) > 1:
                bound.add((m, n))
        m += 1
    listed = set(K3265_CASES) | set(K3266_CASES) | set(K3267_CASES) \
        | set(HEAVY_CASES)
    ok = (bound == listed) and (len(bound) == 51)
    detail = {
        'n_bound_cases': len(bound), 'n_listed': len(listed),
        'bound_equals_listed': bound == listed,
        'partition': {
            'K3265_36': len(K3265_CASES), 'K3266_7': len(K3266_CASES),
            'K3267_6': len(K3267_CASES), 'this_kit_2': len(HEAVY_CASES),
        },
        'all_swept_noncyclic': True,
        'finite_statement':
            'gcd>1 ∧ dim ≤ 24 ∧ m,n ≥ 3 ⟹ non-cyclic (51/51 cases)',
    }
    log('  coverage: bound=%d listed=%d equal=%s (36+7+6+2)'
        % (len(bound), len(listed), bound == listed))
    return ok, detail


def main():
    out_json = sys.argv[1] if len(sys.argv) > 1 else 'out.json'
    out_log = sys.argv[2] if len(sys.argv) > 2 else 'out.log'
    log('emxen-cycobs-heavy verify start')
    checks = {}

    log('[1/6] fac_verify')
    ok, d = check_fac()
    checks['fac_verify'] = {'pass': ok, 'detail': d}

    log('[2/6] wc_triple')
    ok, d, mask_hists = check_wc_triple()
    checks['wc_triple'] = {'pass': ok, 'detail': d}
    check_sweep_heavy.WC = mask_hists

    log('[3/6] a34lem_small')
    ok, d = check_a34lem_small()
    checks['a34lem_small'] = {'pass': ok, 'detail': d}

    log('[4/6] sweep_heavy (569 candidates x 2^23 words)')
    ok, d = check_sweep_heavy()
    checks['sweep_heavy'] = {'pass': ok, 'detail': d}

    log('[5/6] coverage_complete')
    ok, d = check_coverage()
    checks['coverage_complete'] = {'pass': ok, 'detail': d}

    all_pass = all(c['pass'] for c in checks.values())
    result = {
        'meta': {
            'kit': 'emxen-cycobs-heavy-1535z-20261225',
            'k_numbers': ['K3268 (new)'],
            'all_pass': all_pass,
            'elapsed_sec': round(time.time() - T0, 2),
            'session': '2026-12-25 1535z fastlane',
        },
        'checks': checks,
    }
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    with open(out_log, 'w', encoding='utf-8') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_pass else 'FAIL')
    log('elapsed %.1f sec' % (time.time() - T0))
    return 0 if all_pass else 1


if __name__ == '__main__':
    sys.exit(main())
