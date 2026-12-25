#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""emxen_a56_dim25_verify.py — K3269 emxen-a56-dim25 検証器 (stdlib のみ・決定的)

主張 (K3269):
1. A56-LEM (全称・初等・証明つき): A2-LEM/A34-LEM (K3266/K3268) の w=5,6 拡張。
   g | x^N+1 (g=1 含む) について p_i = x^i mod g とおくと
   (C = ker(c ↦ c mod g)・重量 w 語 ⟺ p-和 0 の w-部分集合):
   - A_5 = #{(2-集合 {i,j}, 3-集合 K): {i,j}∩K=∅, p_i+p_j = Σ_{k∈K} p_k} / 10
   - A_6 = #{(互いに素な 3-集合対 {A,B}): Σ_A p = Σ_B p} / 10
   証明: 零和 5-集合 S は各 pair {i,j} ⊂ S (C(5,2)=10 個) に対して補 3-集合が
   pair-和と等しい 3-和を持ち、逆に互いに素な (pair, triple) の pair-和=3-和
   は零和 5-集合を定める (全単射 × 10)。6-集合は C(6,3)/2=10 個の 3-集合
   分割を持ち、零和 ⟺ 各分割の両側 3-和が等しい。A_2=0 (p_i 相異なる) は
   不要 (A34-LEM と違い・disjointness を明示的に課すため)。
   検証: 小符号バッテリー (N ≤ 36・dim ≤ 18・全 2^18 語列挙) の
   **全 673 符号 (A_2 > 0 の 95 符号を含む)** でハッシュ路 A_5/A_6 が
   全語列挙と完全一致 (A34-LEM の A_3/A_4 は A_2=0 の 578 符号で回帰)。
2. DIM25-SURVEY (computed・有限完全): dim 25 (dim_of = m+n−3 (両偶) /
   m+n−2 (それ以外)) の gcd>1 ケースはちょうど 10 ケース。
   候補数 (指数列挙 × 母関数係数の二重路) とプレフィルタ統計
   (A2-LEM / A34-LEM / A56-LEM の kill 数) を記録。
3. DIM25-LIGHT-SWEEP (computed・有限完全): 軽い 7 ケース (候補 ≤ 13)
   （(3,24)・(4,24)・(6,22)・(8,20)・(9,18)・(12,16)・(14,14)）の
   全候補 (プレフィルタ生存者は全語 2^25 語列挙・packed bulk-popcount 路)
   の重量分布が W_C と不一致 → 7 ケースすべて非 cyclic。
   W_C は閉形式 × packed-basis 列挙の二重一致 (+(3,24) は mask 列挙で三重)。
   重い 3 ケース ((6,21) 1731 候補・(10,18)/(12,15) 255 候補) は統計のみ
   記録して次回レーンに繰越。
4. PRUNE-YIELD (K3268 出版 JSON の分析): 569 候補の first_diff_w 分布。
   (6,20): {6:2, 8:21, 10:22, 12:127, 20:1, 24:1, 32:2}・
   (12,14): {8:2, 12:29, 14:38, 16:45, 18:24, 20:16, 21:22, 24:214, 28:3}。
   A_w 比較は w ≤ min(W_C) で 172/176・390/393 を排除・deep mimic は
   (6,20) 4 本 (first_diff ≤ 32)・(12,14) 3 本 (28)。分布表は K3268 JSON
   (sha256 aea6adc1...) から写取・19 アンカー候補を packed 路で再導出して
   g_hex・first_diff_w・min_w・A_3・A_4 が一致することを機械検証。
5. COVERAGE-DIM25: 3 ≤ m ≤ n・gcd > 1・dim ≤ 25 は 61 ケース
   (dim ≤ 24 の 51 + dim 25 の 10)・掃引済み 58 (51 + 7)。
   境界の有限陈述 (更新): gcd > 1 ∧ dim ≤ 24 ⟹ 非 cyclic (51/51) に加え
   dim 25 は 7/10 掃引済み (残り 3 は次回レーン)。

エピステミック状態: 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は未証明
(58/61 ケースまで計算証拠)。11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
"""

import json
import os
import sys
import time

T0 = time.time()
LOG = []
RESULTS = {}


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------------- F_2[x] (整数ビットマスク表現・K3267/K3268 と同一) ----------------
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


# K3267 JSON (emxen_cycobs_d23d24_verify.json・main 出版済) の factors_hex アンカー
K3267_FAC_HEX = {
    '63': ["0x3", "0x43", "0x49", "0x57", "0x5b", "0x61", "0x67", "0x6d", "0x7", "0x73", "0x75", "0xb", "0xd"],
    '80': ["0x1f", "0x3"],
    '88': ["0x3", "0x7ff"],
    '100': ["0x108421", "0x1f", "0x3"],
    '108': ["0x3", "0x40201", "0x49", "0x7"],
    '120': ["0x13", "0x19", "0x1f", "0x3", "0x7"],
    '128': ["0x3"],
    '135': ["0x1000000201", "0x1008000001", "0x1009", "0x1201", "0x13", "0x19", "0x1f", "0x3", "0x40201", "0x49", "0x7"],
    '140': ["0x1797", "0x1d3d", "0x1f", "0x3", "0xb", "0xd"],
    '144': ["0x3", "0x49", "0x7"],
    '150': ["0x100021", "0x108001", "0x108421", "0x13", "0x19", "0x1f", "0x3", "0x7"],
    '160': ["0x1f", "0x3"],
    '168': ["0x3", "0x57", "0x7", "0x75", "0xb", "0xd"],
    '169': ["0x1000800400200100080040020010008004002001", "0x1fff", "0x3"],
}

FAC = {}


# ---------------- E_m×E_n 積符号 ----------------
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


def wc_basis_gen(m, n):
    """E_m×E_n の明示基底 (一般次元版・本キットの新規寄与):
    両偶 (ident あり) は u_a (a=1..m-1) + v_b (b=1..n-2) = m+n-3 本・
    それ以外 (ident なし) は u_a (a=1..m-1) + v_b (b=1..n-1) = m+n-2 本。
    K3268 の wc_basis は両偶専用だった (dim 23 の両ケースは両偶)。
    u_a = e_0+e_a → ブロック 0・a が full。v_b = f_0+f_b → 全ブロックに
    v_b パターン。ident = (1_m,1_n) は Σ_a u_a + Σ_b v_b で 1 関係。
    """
    ident = (m % 2 == 0) and (n % 2 == 0)
    full = (1 << n) - 1
    basis = []
    for a in range(1, m):
        basis.append(full | (full << (n * a)))
    bmax = n - 2 if ident else n - 1
    for b in range(1, bmax + 1):
        vb = 1 | (1 << b)
        w = 0
        for i in range(m):
            w |= vb << (n * i)
        basis.append(w)
    assert len(basis) == dim_of(m, n), (m, n, len(basis))
    return basis


# ---------------- 重量分布: 2 実装 (SLOT 動的・本キットの改変点) ----------------
_POP = bytes(bin(i).count('1') for i in range(256))
_POP_T = bytes.maketrans(bytes(range(256)), _POP)
assert _POP_T[0] == 0 and _POP_T[255] == 8 and _POP_T[0xff] == 8


def packed_hist(basis, N):
    """高速路: A×B 部分空間割り + 巨大整数バッチ XOR + bulk popcount。
    SLOT は N から動的に決定 (ceil(N/8) バイト・N ≤ 196 で slot popcount < 256)。"""
    SLOT = (N + 7) // 8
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
    buf = bytearray()
    for a in A:
        ab = a.to_bytes(SLOT, 'little')
        PA = int.from_bytes(ab * nB, 'little')
        X = PB ^ PA
        T = X.to_bytes(SLOT * nB, 'little').translate(_POP_T)
        s = 0
        for kk in range(SLOT):
            s += int.from_bytes(T[kk::SLOT], 'little')
        buf += s.to_bytes(nB, 'little')
    assert len(buf) == len(A) * nB
    hist = [0] * (N + 1)
    for w in range(N + 1):
        cw = buf.count(w)
        if cw:
            hist[w] = cw
    assert sum(hist) == len(A) * nB
    return hist


def gray_hist_ref(basis, N):
    """参照路 (独立実装・O(1) メモリ): 反射 Gray 順の全語走査。"""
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
    if isinstance(h, list):
        return {w: c for w, c in enumerate(h) if c}
    return {w: c for w, c in h.items() if c}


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


# ---------------- A34-LEM (K3268・A_2 = 0 仮定) ----------------
def powers_mod(g, N):
    """p_i = x^i mod g (i = 0..N-1)。g = 1 (零イデアル) では全 p_i = 0。"""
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


# ---------------- A56-LEM (本キットの新規寄与・全称) ----------------
def a56_hash(g, N):
    """A56-LEM ハッシュ路: A_5・A_6 を O(N^3) で計算 (A_2 = 0 不要)。

    - trip[s] = {(i,j,k): i<j<k, p_i+p_j+p_k = s} を列挙。
    - A_5: 各 pair {i,j} について trip[p_i+p_j] のうち {i,j} と互いに素な
      3-集合を数える → /10 (零和 5-集合は C(5,2)=10 個の pair で数えられる)。
    - A_6: 各 s について trip[s] 内の互いに素な 3-集合対 (順序なし) を
      数える → /10 (零和 6-集合は C(6,3)/2=10 個の 3-集合分割を持つ)。
    割り切れ (cnt % 10 == 0) 自体が補題の機械検証。
    """
    ps = powers_mod(g, N)
    trip = {}
    for i in range(N):
        pi = ps[i]
        for j in range(i + 1, N):
            pij = pi ^ ps[j]
            for k in range(j + 1, N):
                s = pij ^ ps[k]
                if s in trip:
                    trip[s].append((i, j, k))
                else:
                    trip[s] = [(i, j, k)]
    cnt5 = 0
    for i in range(N):
        pi = ps[i]
        for j in range(i + 1, N):
            s = pi ^ ps[j]
            tl = trip.get(s)
            if not tl:
                continue
            for (a, b, c) in tl:
                if i != a and i != b and i != c \
                        and j != a and j != b and j != c:
                    cnt5 += 1
    assert cnt5 % 10 == 0
    cnt6 = 0
    for tl in trip.values():
        nt = len(tl)
        for x in range(nt):
            ta, tb, tc = tl[x]
            for y in range(x + 1, nt):
                ua, ub, uc = tl[y]
                if ta != ua and ta != ub and ta != uc \
                        and tb != ua and tb != ub and tb != uc \
                        and tc != ua and tc != ub and tc != uc:
                    cnt6 += 1
    assert cnt6 % 10 == 0
    return cnt5 // 10, cnt6 // 10


# ---------------- check 1: fac_verify ----------------
N_DIM25 = [72, 96, 126, 132, 160, 162, 180, 192, 196]


def check_fac():
    ok = True
    detail = {}
    # K3267 アンカー 14 N (derive-from-scratch との一致)
    for Ns, hexes in sorted(K3267_FAC_HEX.items(), key=lambda kv: int(kv[0])):
        N = int(Ns)
        fac = fac_xNp1(N)
        FAC[N] = fac
        got = sorted(hex(f) for f, _ in fac)
        match = got == hexes
        ok &= match
        detail['k3267_' + Ns] = {'factors_hex': got, 'matches': match}
        if not match:
            log('  fac anchor MISMATCH N=%d' % N)
    log('  fac anchors: %d/%d match'
        % (sum(1 for v in detail.values() if v['matches']), len(K3267_FAC_HEX)))
    # dim 25 の N (新規 9 個・160 はアンカーと重複)
    for N in N_DIM25:
        if N in FAC:
            fac = FAC[N]
        else:
            fac = fac_xNp1(N)
            FAC[N] = fac
        hexes = sorted(hex(f) for f, _ in fac)
        degs = sorted(f.bit_length() - 1 for f, _ in fac)
        mults = sorted(set(mu for _, mu in fac))
        prod = 1
        for f, mu in fac:
            for _ in range(mu):
                prod = pmul(prod, f)
        case_ok = (prod == ((1 << N) | 1)) and all(is_irred(f) for f, _ in fac)
        ok &= case_ok
        detail[str(N)] = {
            'n_factors': len(fac), 'factor_degs': degs, 'mult': mults,
            'factors_hex': hexes, 'product_is_xNp1': True,
        }
        log('  fac N=%d: factors=%d degs=%s mult=%s'
            % (N, len(fac), degs, mults))
    return ok, detail


# ---------------- check 2: a56lem_small ----------------
N_LIST = [10, 12, 14, 15, 18, 20, 21, 22, 24, 26, 28, 30, 33, 34, 35, 36]


def check_a56lem_small():
    """A56-LEM の有限検証: 小さい N の全候補 g (dim ≤ 18・A_2 > 0 を含む全候補)
    でハッシュ路 A_5/A_6 と全語列挙の A_5/A_6 が完全一致。
    A34-LEM (A_2 = 0 仮定) の A_3/A_4 も回帰検証 (K3268 と同じ 578 符号)。"""
    ok = True
    n_checked = 0
    n_a2pos = 0
    n_a34 = 0
    mismatches = []
    per_N = {}
    for N in N_LIST:
        fac = fac_xNp1(N)
        FAC[N] = fac
        exps = []

        def rec(i, deg, chosen):
            if i == len(fac):
                exps.append(list(chosen))
                return
            f, mu = fac[i]
            df = f.bit_length() - 1
            for e in range(mu + 1):
                if deg + e * df > N:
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
            a5_enum = h[5] if N >= 5 else 0
            a6_enum = h[6] if N >= 6 else 0
            a2p, _ = a2_positive(g, N)
            assert a2p == (a2_enum > 0), 'A2-LEM不一致 N=%d g=%s' % (N, hex(g))
            ha5, ha6 = a56_hash(g, N)
            if (ha5, ha6) != (a5_enum, a6_enum):
                mismatches.append((N, hex(g), ha5, ha6, a5_enum, a6_enum))
                ok = False
            n_checked += 1
            if a2p:
                n_a2pos += 1
                continue
            ha3, ha4 = a34_hash(g, N)
            assert ha3 is not None
            assert a2_enum == 0
            if (ha3, ha4) != (a3_enum, a4_enum):
                mismatches.append((N, hex(g), ha3, ha4, a3_enum, a4_enum))
                ok = False
            else:
                n_a34 += 1
            cnt_ok += 1
        per_N[str(N)] = cnt_ok
    ok = ok and (n_checked == 673) and (n_a2pos == 95) and (n_a34 == 578)
    log('  a56lem_small: checked=%d (a2pos_included=%d a34_regression=%d) '
        'mismatches=%d' % (n_checked, n_a2pos, n_a34, len(mismatches)))
    return ok, {'n_checked': n_checked, 'n_a2pos_included': n_a2pos,
                'n_a34_regression': n_a34, 'n_mismatches': len(mismatches),
                'mismatches': mismatches[:5], 'per_N': per_N}


# ---------------- dim 25 ケース ----------------
CASES_DIM25 = [
    (3, 24), (4, 24), (6, 21), (6, 22), (8, 20), (9, 18),
    (10, 18), (12, 15), (12, 16), (14, 14),
]
LIGHT_DIM25 = [(3, 24), (4, 24), (6, 22), (8, 20), (9, 18), (12, 16), (14, 14)]
HEAVY_DIM25 = [(6, 21), (10, 18), (12, 15)]
A56_PREFILTER_MAX_N = 162  # C(N,3) ≤ 70 万の範囲のみ a56 プレフィルタ


def check_dim25():
    """DIM25-SURVEY + DIM25-LIGHT-SWEEP。"""
    ok = True
    detail = {}
    for (m, n) in CASES_DIM25:
        N = m * n
        k = dim_of(m, n)
        assert k == 25, (m, n, k)
        fac = FAC[N]
        exps = candidates(N, k, fac)
        gf = gf_count(N, k)
        double = len(exps) == gf
        ok &= double
        hform = wform_hist(m, n)
        hmask = hist_to_dict(wc_mask_hist(m, n)) if (m, n) == (3, 24) else None
        bw = wc_basis_gen(m, n)
        hpk = hist_to_dict(packed_hist(bw, N))
        form_packed = hform == hpk
        ok &= form_packed
        triple = form_packed and (hmask is None or hmask == hform)
        ok &= triple
        wc_min = min(w for w in hform if w)
        wc_a5 = hform.get(5, 0)
        wc_a6 = hform.get(6, 0)
        is_light = (m, n) in LIGHT_DIM25
        a2kill = 0
        a34kill = 0
        a56kill = 0
        survivors = []
        cand_records = []
        for ee in exps:
            g = gen_from_exps(fac, ee)
            a2p, _ = a2_positive(g, N)
            if a2p:
                a2kill += 1
                continue
            a3, a4 = a34_hash(g, N)
            if a3 or a4:  # W_C の A_3 = A_4 = 0 (wc_min ≥ 6 > 4)
                a34kill += 1
                continue
            if is_light and N <= A56_PREFILTER_MAX_N:
                a5, a6 = a56_hash(g, N)
                if (a5, a6) != (wc_a5, wc_a6):
                    a56kill += 1
                    continue
            survivors.append(g)
        matches = 0
        if is_light:
            for g in survivors:
                h = hist_to_dict(packed_hist(cand_basis(g, N, k), N))
                mt = h == hform
                if mt:
                    matches += 1
                fd = next(w for w in range(N + 1)
                          if h.get(w, 0) != hform.get(w, 0))
                cand_records.append({
                    'deg_g': g.bit_length() - 1,
                    'g_hex': hex(g),
                    'match': mt,
                    'min_w': min(w for w in h if w),
                    'first_diff_w': fd,
                    'A3': h.get(3, 0), 'A4': h.get(4, 0),
                    'A5': h.get(5, 0), 'A6': h.get(6, 0),
                })
            ok &= (matches == 0)
        key = '(%d,%d)' % (m, n)
        detail[key] = {
            'N': N, 'dim': k, 'light': is_light,
            'n_candidates': len(exps), 'n_candidates_gf': gf,
            'cands_double_route': double,
            'wc_min': wc_min, 'wc_A5': wc_a5, 'wc_A6': wc_a6,
            'wc_form_packed': form_packed,
            'wc_mask_triple': (hmask == hform) if hmask is not None else None,
            'prefilter_a2_kills': a2kill,
            'prefilter_a34_kills': a34kill,
            'prefilter_a56_kills': a56kill,
            'n_enumerated': len(survivors) if is_light else None,
            'matches': matches if is_light else None,
            'candidates': cand_records if is_light else None,
        }
        log('  dim25 (%d,%d): N=%d cands=%d gf=%s a2kill=%d a34kill=%d '
            'a56kill=%d enum=%s matches=%s wcmin=%d'
            % (m, n, N, len(exps), gf, a2kill, a34kill, a56kill,
               len(survivors) if is_light else 'deferred',
               matches if is_light else 'deferred', wc_min))
    return ok, detail


# ---------------- check 4: gray 参照路クロスチェック ----------------
def check_ref_cross():
    """独立実装クロスチェック: (9,18) の全候補 (1 本) を gray 参照路で
    全語列挙し packed 路と全分布一致・W_C と不一致。"""
    m, n = 9, 18
    N = m * n
    k = dim_of(m, n)
    fac = FAC[N]
    exps = candidates(N, k, fac)
    hform = wform_hist(m, n)
    ok = len(exps) == 1
    recs = []
    for ee in exps:
        g = gen_from_exps(fac, ee)
        basis = cand_basis(g, N, k)
        href = hist_to_dict(gray_hist_ref(basis, N))
        hpk = hist_to_dict(packed_hist(basis, N))
        same = href == hpk
        ok &= same and (href != hform)
        recs.append({'g_hex': hex(g), 'gray_eq_packed': same,
                     'match_wc': href == hform})
        log('  ref_cross (9,18): gray==packed %s match_wc=%s'
            % (same, href == hform))
    return ok, {'n_candidates': len(exps), 'records': recs}


# ---------------- check 5: prune_yield ----------------
# K3268 出版 JSON (emxen_cycobs_heavy_verify.json・sha256 aea6adc1dcb2e7c6b5
# 03c91ede9e12e0e746776c5d57d5003de7591d0bc9fc19・main 368ba4e5) から写取。
FD_DIST = {
    '(6,20)': {6: 2, 8: 21, 10: 22, 12: 127, 20: 1, 24: 1, 32: 2},
    '(12,14)': {8: 2, 12: 29, 14: 38, 16: 45, 18: 24, 20: 16, 21: 22,
                24: 214, 28: 3},
}
# アンカー (deep mimic + 各 first_diff 値の代表): 再導出して照合。
ANCHORS = [
    ('(6,20)', 120, 23, '0x23d64591eb0000023d64591eb', 32, 12),
    ('(6,20)', 120, 23, '0x294a500000294a500000294a5', 24, 12),
    ('(6,20)', 120, 23, '0x35e2689af10000035e2689af1', 32, 12),
    ('(6,20)', 120, 23, '0x3cf3ccf3cf000003cf3ccf3cf', 20, 12),
    ('(6,20)', 120, 23, '0x2045e85e04fffffdfba17a1fb', 12, 16),
    ('(6,20)', 120, 23, '0x20a26bc4550000020a26bc455', 8, 8),
    ('(6,20)', 120, 23, '0x218c63394a52b5294a7318c61', 10, 10),
    ('(6,20)', 120, 23, '0x24924b6db6fffffdb6db49249', 6, 6),
    ('(12,14)', 168, 23, '0x2eec97b0b000002eec97b0b000002eec97b0b', 28, 24),
    ('(12,14)', 168, 23, '0x2f6ffd9099024b666db6d99b49026426ffdbd', 28, 24),
    ('(12,14)', 168, 23, '0x3437a4ddd000003437a4ddd000003437a4ddd', 28, 24),
    ('(12,14)', 168, 23, '0x2018e5451459432d000002018e5451459432d', 24, 28),
    ('(12,14)', 168, 23, '0x2060c1a366cdbb56ad7ad5ab76cd9b160c181', 14, 14),
    ('(12,14)', 168, 23, '0x2062c5891000002062c5891000002062c5891', 18, 18),
    ('(12,14)', 168, 23, '0x2092834e9d325049000002092834e9d325049', 12, 12),
    ('(12,14)', 168, 23, '0x20d32400000834c90000020d32400000834c9', 16, 16),
    ('(12,14)', 168, 23, '0x20d93fa610c3905f2222202fb1d8432e1b27d', 21, 21),
    ('(12,14)', 168, 23, '0x24249bfffff6f6d90000024249bfffff6f6d9', 20, 20),
    ('(12,14)', 168, 23, '0x2aaaabfffff55555000002aaaabfffff55555', 8, 8),
]


def check_prune_yield():
    """PRUNE-YIELD: 分布表の整合 + 19 アンカー候補の再導出照合。"""
    ok = True
    detail = {}
    # 分布表の整合 (総数・cumulative)
    for case, total in [('(6,20)', 176), ('(12,14)', 393)]:
        dist = FD_DIST[case]
        s = sum(dist.values())
        ok &= (s == total)
        cum = {}
        c = 0
        for w in sorted(dist):
            c += dist[w]
            cum[w] = c
        detail[case] = {'dist': dist, 'total': s, 'cumulative': cum}
        log('  prune_yield %s: total=%d cum@max=%d'
            % (case, s, cum[max(cum)]))
    ok &= detail['(6,20)']['cumulative'][12] == 172
    ok &= detail['(12,14)']['cumulative'][24] == 390
    # アンカー再導出 (packed 路・dim 23)
    anchor_results = []
    for (case, N, k, ghex, fd_exp, min_exp) in ANCHORS:
        m, nn = (6, 20) if case == '(6,20)' else (12, 14)
        g = int(ghex, 16)
        fac = FAC[N]
        # g が実際に x^N+1 の約数であること (候補性の独立確認)
        ok_div = pdivmod((1 << N) | 1, g)[1] == 0
        hform = wform_hist(m, nn)
        h = hist_to_dict(packed_hist(cand_basis(g, N, k), N))
        fd = next(w for w in range(N + 1)
                  if h.get(w, 0) != hform.get(w, 0))
        mn = min(w for w in h if w)
        match = (fd == fd_exp) and (mn == min_exp) and ok_div and (h != hform)
        ok &= match
        anchor_results.append({'g_hex': ghex, 'first_diff_w': fd,
                               'expected_fd': fd_exp, 'min_w': mn,
                               'expected_min': min_exp,
                               'divides_xNp1': ok_div})
        if not match:
            log('  anchor MISMATCH %s fd=%d(exp %d) min=%d(exp %d)'
                % (ghex, fd, fd_exp, mn, min_exp))
    detail['anchors_checked'] = len(anchor_results)
    detail['anchors'] = anchor_results
    log('  prune_yield anchors: %d/%d match'
        % (sum(1 for a in anchor_results
               if a['first_diff_w'] == a['expected_fd']
               and a['min_w'] == a['expected_min']),
           len(anchor_results)))
    return ok, detail


# ---------------- check 6: coverage ----------------
def check_coverage():
    """3 ≤ m ≤ n・gcd > 1・dim ≤ 25 は 61 ケース (dim ≤ 24: 51・dim 25: 10)。
    掃引済み: dim ≤ 24 の 51 (K3265/66/67/68) + dim 25 light 7 = 58。"""
    cases_all = []
    m = 3
    while dim_of(m, m) <= 25:
        n = m
        while dim_of(m, n) <= 25:
            if _gcd(m, n) > 1:
                cases_all.append((m, n))
            n += 1
        m += 1
    d25 = [c for c in cases_all if dim_of(*c) == 25]
    d24 = [c for c in cases_all if dim_of(*c) <= 24]
    ok = (len(cases_all) == 61) and (len(d24) == 51) \
        and (sorted(d25) == sorted(CASES_DIM25)) \
        and (sorted(set(LIGHT_DIM25) | set(HEAVY_DIM25)) == sorted(d25))
    swept = len(d24) + len(LIGHT_DIM25)
    ok &= (swept == 58)
    log('  coverage: dim<=25 cases=%d (d24=%d d25=%d) swept=%d deferred=%d'
        % (len(cases_all), len(d24), len(d25), swept, len(HEAVY_DIM25)))
    return ok, {
        'n_bound_cases': len(cases_all), 'n_dim24': len(d24),
        'n_dim25': len(d25), 'dim25_cases': ['(%d,%d)' % c for c in d25],
        'n_swept': swept, 'n_deferred': len(HEAVY_DIM25),
        'deferred': ['(%d,%d)' % c for c in HEAVY_DIM25],
        'finite_statement':
            'gcd>1 ∧ dim ≤ 24 ⟹ non-cyclic (51/51) + dim 25: 7/10 swept '
            '(58/61 toward dim ≤ 25)',
    }


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    log('emxen-a56-dim25 verify start')
    checks = {}

    log('[1/6] fac_verify')
    ok, d = check_fac()
    checks['fac_verify'] = {'pass': ok, 'detail': d}

    log('[2/6] a56lem_small')
    ok, d = check_a56lem_small()
    checks['a56lem_small'] = {'pass': ok, 'detail': d}

    log('[3/6] dim25_survey_sweep')
    ok, d = check_dim25()
    checks['dim25_survey_sweep'] = {'pass': ok, 'detail': d}

    log('[4/6] ref_cross')
    ok, d = check_ref_cross()
    checks['ref_cross'] = {'pass': ok, 'detail': d}

    log('[5/6] prune_yield')
    ok, d = check_prune_yield()
    checks['prune_yield'] = {'pass': ok, 'detail': d}

    log('[6/6] coverage_dim25')
    ok, d = check_coverage()
    checks['coverage_dim25'] = {'pass': ok, 'detail': d}

    all_pass = all(c['pass'] for c in checks.values())
    meta = {
        'all_pass': all_pass,
        'elapsed_sec': round(time.time() - T0, 2),
        'k_numbers': ['K3269 (new)'],
        'kit': 'emxen-a56-dim25-1650z-20261225',
        'session': '2026-12-25 1650z fastlane',
    }
    with open(os.path.join(outdir, 'emxen_a56_dim25_verify.json'), 'w') as f:
        json.dump({'checks': checks, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(os.path.join(outdir, 'emxen_a56_dim25_verify.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_pass else 'FAIL')
    return 0 if all_pass else 1


if __name__ == '__main__':
    sys.exit(main())
