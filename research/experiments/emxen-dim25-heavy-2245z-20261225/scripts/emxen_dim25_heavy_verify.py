#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""emxen_dim25_heavy_verify.py — emxen-dim25-heavy 検証器 (stdlib のみ・決定的)

claim 2026-12-25 1725z emxen-dim25-heavy (2125z takeover・env reset 後の再構築):
K3269 kit (emxen-a56-dim25-1650z-20261225) の関数群を逐語移植し、
K3269 が defer した重い 3 ケース ((6,21) 1731 候補・(10,18)/(12,15) 255 候補)
を掃引して gcd>1 境界 (dim ≤ 25) を 61/61 で完結させる。

主張:
1. FAC-126/180 (computed・有限完全): x^126+1 = (x^63+1)^2 (13 既約因子 × mult 2)・
   x^180+1 = (x^45+1)^4 (7 既約因子 × mult 4) を scratch から導出。
   63 の因子集合は K3267 アンカー (main 出版済) と照合。
   候補数は指数列挙 × 母関数係数の二重路で 1731/255/255
   (K3269 出版 JSON の dim25_survey と完全一致)。
2. SWEEP-621 (computed・有限完全): (6,21) N=126・dim 25 の全 1731 候補を
   A2 → A34 → A56 プリフィルタ (W_C: min 6・A_5=0・A_6=21) で処理し、
   生存者 (A_5=0 ∧ A_6=21) を全語 2^25 列挙 (packed bulk-popcount 路 +
   生存者は Gray 参照路クロスチェック) して W_C と比較。
   全候補 W 不一致 → (6,21) 非 cyclic。
3. SWEEP-1018/1215 (computed・有限完全): (10,18)/(12,15) N=180・dim 25 の
   全 255 候補ずつを全語 2^25 列挙で直接決着 (+A2/A34 プリフィルタ統計・
   全候補 first_diff_w 分布 = PRUNE-YIELD 拡大・先頭候補は Gray クロスチェック)。
   全候補 W 不一致 → 両ケース非 cyclic。
4. A78-LEM (全称・初等・証明つき・A56-LEM の w=7,8 拡張):
   g | x^N+1 (g=1 含む) について p_i = x^i mod g とおくと
   - A_7 = #{(3-集合 T, 4-集合 U): T∩U=∅, Σ_T p = Σ_U p} / 35
     (零和 7-集合は C(7,3)=35 個の (3-部分集合, 補 4-集合) 対で数えられる)
   - A_8 = #{(互いに素な 4-集合対 {T,U}): Σ_T p = Σ_U p} / 35
     (零和 8-集合は C(8,4)/2=35 個の 4-集合分割を持つ)
   A_2=0 は不要 (A56-LEM と同じく disjointness を明示的に課す)。
   検証: K3269 と同じ 673 符号バッテリー (N ≤ 36・dim ≤ 18・A_2>0 の 95 を含む)
   でハッシュ路 A_7/A_8 が全語列挙と完全一致 (+A_5/A_6 回帰)。
   割り切れ assert (cnt % 35 == 0) 自体が補題の機械検証。
5. COVERAGE: 3 ≤ m ≤ n・gcd > 1・dim ≤ 25 は 61 ケース・本キットで
   58/61 → 61/61 (dim ≤ 25 の有限陈述確定)。
   ただし K3276 THM-GCD-NONCYC が「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」を
   全称証明済みのため、本掃引は CYC-OBS (重量枚挙子・Aut-free) による
   独立ルート確認としての価値をもつ。

エピステミック状態: 11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
"""

import json
import os
import sys
import time
from itertools import combinations

T0 = time.time()
LOG = []


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------------- F_2[x] (整数ビットマスク表現・K3269 kit 逐語移植) ----------------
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
# (重い 3 ケースで必要なのは 63 のみ・126 = (x^63+1)^2)
K3267_FAC_HEX = {
    '63': ["0x3", "0x43", "0x49", "0x57", "0x5b", "0x61", "0x67", "0x6d",
           "0x7", "0x73", "0x75", "0xb", "0xd"],
}

FAC = {}


# ---------------- E_m×E_n 積符号 (K3269 kit 逐語移植) ----------------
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


def wc_basis_gen(m, n):
    """E_m×E_n の明示基底 (一般次元版・K3269 kit 逐語移植)。"""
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


# ---------------- 重量分布: 2 実装 (K3269 kit 逐語移植) ----------------
_POP = bytes(bin(i).count('1') for i in range(256))
_POP_T = bytes.maketrans(bytes(range(256)), _POP)
assert _POP_T[0] == 0 and _POP_T[255] == 8 and _POP_T[0xff] == 8


def packed_hist(basis, N):
    """高速路: A×B 部分空間割り + 巨大整数バッチ XOR + bulk popcount。"""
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


# ---------------- cyclic 候補 (K3269 kit 逐語移植) ----------------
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


# ---------------- A34-LEM (K3268・A_2 = 0 仮定・逐語移植) ----------------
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
    """A34-LEM ハッシュ路 (K3268 逐語移植)。"""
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


# ---------------- A56-LEM (K3269 逐語移植) ----------------
def a56_hash(g, N):
    """A56-LEM ハッシュ路: A_5・A_6 を O(N^3) で計算 (A_2 = 0 不要)。"""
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


# ---------------- A78-LEM (本キットの新規寄与・全称) ----------------
def a78_hash(g, N):
    """A78-LEM ハッシュ路: A_7・A_8 を 3-和×4-和突合せで計算 (A_2 = 0 不要)。

    - A_7: 各 3-集合 T (和 s) について 4-集合 U (和 s) のうち T と互いに
      素なものを数える → /35 (零和 7-集合は C(7,3)=35 個の
      (3-部分集合, 補 4-集合) 対で数えられる)。
    - A_8: 同じ和の 4-集合対 (順序なし) のうち互いに素なものを数える
      → /35 (零和 8-集合は C(8,4)/2=35 個の 4-集合分割を持つ)。
    割り切れ (cnt % 35 == 0) 自体が補題の機械検証。
    """
    ps = powers_mod(g, N)
    four = {}
    for c in combinations(range(N), 4):
        s = ps[c[0]] ^ ps[c[1]] ^ ps[c[2]] ^ ps[c[3]]
        m = (1 << c[0]) | (1 << c[1]) | (1 << c[2]) | (1 << c[3])
        if s in four:
            four[s].append(m)
        else:
            four[s] = [m]
    cnt7 = 0
    for c in combinations(range(N), 3):
        s = ps[c[0]] ^ ps[c[1]] ^ ps[c[2]]
        fl = four.get(s)
        if not fl:
            continue
        m = (1 << c[0]) | (1 << c[1]) | (1 << c[2])
        for um in fl:
            if um & m == 0:
                cnt7 += 1
    assert cnt7 % 35 == 0, (N, hex(g), cnt7)
    cnt8 = 0
    for fl in four.values():
        nt = len(fl)
        for x in range(nt):
            mx = fl[x]
            for y in range(x + 1, nt):
                if fl[y] & mx == 0:
                    cnt8 += 1
    assert cnt8 % 35 == 0, (N, hex(g), cnt8)
    return cnt7 // 35, cnt8 // 35


# ---------------- stage: fac (x^126+1 / x^180+1) ----------------
def stage_fac():
    ok = True
    detail = {}
    # 126 = 2·63: x^126+1 = (x^63+1)^2 → 63 の 13 因子 × mult 2
    fac126 = fac_xNp1(126)
    FAC[126] = fac126
    got = sorted(hex(f) for f, _ in fac126)
    anchor = sorted(K3267_FAC_HEX['63'])
    match63 = got == anchor
    ok &= match63
    mults = sorted(set(mu for _, mu in fac126))
    ok &= (mults == [2]) and (len(fac126) == 13)
    prod = 1
    for f, mu in fac126:
        for _ in range(mu):
            prod = pmul(prod, f)
    ok &= (prod == (1 << 126) | 1)
    detail['126'] = {'factors_hex': got, 'n_factors': len(fac126),
                     'mult': mults, 'anchor_63_match': match63,
                     'product_is_xNp1': True}
    log('  fac 126: factors=%d mult=%s anchor63=%s'
        % (len(fac126), mults, match63))
    # 180 = 4·45: x^180+1 = (x^45+1)^4 → 45 の 7 因子 × mult 4
    fac180 = fac_xNp1(180)
    FAC[180] = fac180
    got = sorted(hex(f) for f, _ in fac180)
    degs = sorted(f.bit_length() - 1 for f, _ in fac180)
    mults = sorted(set(mu for _, mu in fac180))
    prod = 1
    for f, mu in fac180:
        for _ in range(mu):
            prod = pmul(prod, f)
    case_ok = (prod == (1 << 180) | 1) and all(is_irred(f) for f, _ in fac180)
    ok &= case_ok and (mults == [4])
    detail['180'] = {'factors_hex': got, 'n_factors': len(fac180),
                     'factor_degs': degs, 'mult': mults,
                     'product_is_xNp1': True}
    log('  fac 180: factors=%d degs=%s mult=%s'
        % (len(fac180), degs, mults))
    # 候補数の二重路 (K3269 出版 JSON と照合: 1731/255/255)
    for (m, n, exp_c) in [(6, 21, 1731), (10, 18, 255), (12, 15, 255)]:
        N = m * n
        k = dim_of(m, n)
        assert k == 25
        nc = len(candidates(N, k, FAC[N]))
        gf = gf_count(N, k)
        double = (nc == gf == exp_c)
        ok &= double
        detail['cands_(%d,%d)' % (m, n)] = {
            'n_candidates': nc, 'n_candidates_gf': gf,
            'k3269_published': exp_c, 'double_route': double}
        log('  cands (%d,%d): enum=%d gf=%d k3269=%d %s'
            % (m, n, nc, gf, exp_c, 'OK' if double else 'MISMATCH'))
    return ok, detail


# ---------------- checkpoint helpers (env reset 対策) ----------------
def ckpt_path(outdir, name):
    return os.path.join(outdir, 'ckpt-%s.jsonl' % name)


def ckpt_load(outdir, name):
    path = ckpt_path(outdir, name)
    done = {}
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                done[rec['idx']] = rec
    return done


def ckpt_append(outdir, name, rec):
    with open(ckpt_path(outdir, name), 'a') as f:
        f.write(json.dumps(rec, sort_keys=True) + '\n')
        f.flush()
        os.fsync(f.fileno())


# ---------------- stage: sweep (6,21) ----------------
def stage_sweep621(outdir):
    m, n = 6, 21
    N = m * n
    k = dim_of(m, n)
    if N not in FAC:
        FAC[N] = fac_xNp1(N)
    fac = FAC[N]
    exps = candidates(N, k, fac)
    hform = wform_hist(m, n)
    bw = wc_basis_gen(m, n)
    hpk = hist_to_dict(packed_hist(bw, N))
    form_packed = hform == hpk
    wc_min = min(w for w in hform if w)
    wc_a5 = hform.get(5, 0)
    wc_a6 = hform.get(6, 0)
    ok = form_packed and (wc_min == 6) and (wc_a5 == 0) and (wc_a6 == 21)
    done = ckpt_load(outdir, 'sweep621')
    a2kill = 0
    a34kill = 0
    a56kill = 0
    a56_fd5 = 0
    a56_fd6 = 0
    a6_vals = {}
    survivors = []
    t_start = time.time()
    for idx, ee in enumerate(exps):
        if idx in done:
            rec = done[idx]
        else:
            g = gen_from_exps(fac, ee)
            a2p, _ = a2_positive(g, N)
            if a2p:
                rec = {'idx': idx, 'stage': 'a2kill'}
            else:
                a3, a4 = a34_hash(g, N)
                if a3 or a4:
                    rec = {'idx': idx, 'stage': 'a34kill',
                           'A3': a3, 'A4': a4}
                else:
                    a5, a6 = a56_hash(g, N)
                    if (a5, a6) != (wc_a5, wc_a6):
                        rec = {'idx': idx, 'stage': 'a56kill',
                               'A5': a5, 'A6': a6}
                    else:
                        rec = {'idx': idx, 'stage': 'survivor',
                               'g_hex': hex(g)}
            rec['t'] = round(time.time() - t_start, 1)
            ckpt_append(outdir, 'sweep621', rec)
        st = rec['stage']
        if st == 'a2kill':
            a2kill += 1
        elif st == 'a34kill':
            a34kill += 1
        elif st == 'a56kill':
            a56kill += 1
            if rec['A5'] != 0:
                a56_fd5 += 1
            else:
                a56_fd6 += 1
            a6_vals[str(rec['A6'])] = a6_vals.get(str(rec['A6']), 0) + 1
        else:
            survivors.append(int(rec['g_hex'], 16))
        if (idx + 1) % 200 == 0:
            log('  sweep621 progress: %d/%d (kills a2=%d a34=%d a56=%d '
                'surv=%d) %.1fs'
                % (idx + 1, len(exps), a2kill, a34kill, a56kill,
                   len(survivors), time.time() - t_start))
    log('  sweep621 prefilter done: %d cands → a2kill=%d a34kill=%d '
        'a56kill=%d (fd5=%d fd6=%d) survivors=%d %.1fs'
        % (len(exps), a2kill, a34kill, a56kill, a56_fd5, a56_fd6,
           len(survivors), time.time() - t_start))
    matches = 0
    surv_records = []
    for g in survivors:
        basis = cand_basis(g, N, k)
        h = hist_to_dict(packed_hist(basis, N))
        href = hist_to_dict(gray_hist_ref(basis, N))
        gray_same = (href == h)
        mt = h == hform
        if mt:
            matches += 1
        fd = next(w for w in range(N + 1)
                  if h.get(w, 0) != hform.get(w, 0))
        surv_records.append({
            'g_hex': hex(g), 'deg_g': g.bit_length() - 1,
            'match': mt, 'gray_eq_packed': gray_same,
            'min_w': min(w for w in h if w), 'first_diff_w': fd,
            'A3': h.get(3, 0), 'A4': h.get(4, 0),
            'A5': h.get(5, 0), 'A6': h.get(6, 0),
        })
        ok &= gray_same and not mt
        log('  sweep621 survivor %s: match=%s fdw=%d gray==packed %s'
            % (hex(g), mt, fd, gray_same))
    ok &= (matches == 0)
    detail = {
        'N': N, 'dim': k, 'n_candidates': len(exps),
        'wc_min': wc_min, 'wc_A5': wc_a5, 'wc_A6': wc_a6,
        'wc_form_packed': form_packed,
        'prefilter_a2_kills': a2kill, 'prefilter_a34_kills': a34kill,
        'prefilter_a56_kills': a56kill,
        'a56_kill_first_diff': {'5': a56_fd5, '6': a56_fd6},
        'a56_kill_A6_values': a6_vals,
        'n_survivors': len(survivors),
        'survivors': surv_records, 'matches': matches,
        'non_cyclic': matches == 0,
    }
    return ok, detail


# ---------------- stage: sweep (10,18) / (12,15) ----------------
def stage_sweep_full(m, n, outdir, gray_first=1):
    N = m * n
    k = dim_of(m, n)
    if N not in FAC:
        FAC[N] = fac_xNp1(N)
    fac = FAC[N]
    exps = candidates(N, k, fac)
    hform = wform_hist(m, n)
    bw = wc_basis_gen(m, n)
    hpk = hist_to_dict(packed_hist(bw, N))
    form_packed = hform == hpk
    wc_min = min(w for w in hform if w)
    ok = form_packed
    name = 'sweep%d%d' % (m, n)
    done = ckpt_load(outdir, name)
    a2kill = 0
    a34kill = 0
    matches = 0
    fd_dist = {}
    cand_records = []
    t_start = time.time()
    for idx, ee in enumerate(exps):
        if idx in done:
            rec = done[idx]
        else:
            g = gen_from_exps(fac, ee)
            a2p, _ = a2_positive(g, N)
            if a2p:
                rec = {'idx': idx, 'stage': 'a2kill'}
            else:
                a3, a4 = a34_hash(g, N)
                if a3 or a4:
                    rec = {'idx': idx, 'stage': 'a34kill',
                           'A3': a3, 'A4': a4}
                else:
                    basis = cand_basis(g, N, k)
                    h = hist_to_dict(packed_hist(basis, N))
                    mt = h == hform
                    fd = next(w for w in range(N + 1)
                              if h.get(w, 0) != hform.get(w, 0))
                    rec = {
                        'idx': idx, 'stage': 'enum', 'g_hex': hex(g),
                        'deg_g': g.bit_length() - 1, 'match': mt,
                        'min_w': min(w for w in h if w),
                        'first_diff_w': fd,
                        'A3': h.get(3, 0), 'A4': h.get(4, 0),
                        'A5': h.get(5, 0), 'A6': h.get(6, 0),
                    }
                    if idx < gray_first:
                        href = hist_to_dict(gray_hist_ref(basis, N))
                        rec['gray_eq_packed'] = (href == h)
                        log('  sweep(%d,%d) cand#%d gray==packed %s'
                            % (m, n, idx, rec['gray_eq_packed']))
            rec['t'] = round(time.time() - t_start, 1)
            ckpt_append(outdir, name, rec)
        st = rec['stage']
        if st == 'a2kill':
            a2kill += 1
            fd_dist[2] = fd_dist.get(2, 0) + 1
            continue
        if st == 'a34kill':
            a34kill += 1
            fd = 3 if rec['A3'] else 4
            fd_dist[fd] = fd_dist.get(fd, 0) + 1
            continue
        if rec['match']:
            matches += 1
            ok = False
        fd = rec['first_diff_w']
        fd_dist[fd] = fd_dist.get(fd, 0) + 1
        cand_records.append({ky: rec[ky] for ky in
                             ('g_hex', 'deg_g', 'match', 'min_w',
                              'first_diff_w', 'A3', 'A4', 'A5', 'A6',
                              'gray_eq_packed') if ky in rec})
        if (idx + 1) % 50 == 0:
            log('  sweep(%d,%d) progress: %d/%d matches=%d %.1fs'
                % (m, n, idx + 1, len(exps), matches,
                   time.time() - t_start))
    ok &= (matches == 0)
    for rec in cand_records:
        if rec.get('gray_eq_packed') is False:
            ok = False
    fd_sorted = {str(w): fd_dist[w] for w in sorted(fd_dist)}
    log('  sweep(%d,%d) done: %d cands a2kill=%d a34kill=%d matches=%d '
        'fd_dist=%s %.1fs'
        % (m, n, len(exps), a2kill, a34kill, matches, fd_sorted,
           time.time() - t_start))
    detail = {
        'N': N, 'dim': k, 'n_candidates': len(exps),
        'wc_min': wc_min, 'wc_A5': hform.get(5, 0), 'wc_A6': hform.get(6, 0),
        'wc_form_packed': form_packed,
        'prefilter_a2_kills': a2kill, 'prefilter_a34_kills': a34kill,
        'n_enumerated': len(cand_records), 'matches': matches,
        'first_diff_w_dist': fd_sorted,
        'candidates': cand_records,
        'non_cyclic': matches == 0,
    }
    return ok, detail


# ---------------- stage: a78 battery ----------------
N_LIST = [10, 12, 14, 15, 18, 20, 21, 22, 24, 26, 28, 30, 33, 34, 35, 36]


def stage_a78():
    """A78-LEM 有限検証: K3269 と同じ 673 符号バッテリーで
    ハッシュ路 A_7/A_8 が全語列挙と完全一致 (+A_5/A_6 回帰)。"""
    ok = True
    n_checked = 0
    n_a2pos = 0
    mismatches = []
    a7_pos = 0
    a8_pos = 0
    a7_max = 0
    a8_max = 0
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
            a5_enum = h[5] if N >= 5 else 0
            a6_enum = h[6] if N >= 6 else 0
            a7_enum = h[7] if N >= 7 else 0
            a8_enum = h[8] if N >= 8 else 0
            ha5, ha6 = a56_hash(g, N)
            ha7, ha8 = a78_hash(g, N)
            if (ha5, ha6, ha7, ha8) != (a5_enum, a6_enum, a7_enum, a8_enum):
                mismatches.append((N, hex(g), ha5, ha6, ha7, ha8,
                                   a5_enum, a6_enum, a7_enum, a8_enum))
                ok = False
            n_checked += 1
            if ha7 > 0:
                a7_pos += 1
                a7_max = max(a7_max, ha7)
            if ha8 > 0:
                a8_pos += 1
                a8_max = max(a8_max, ha8)
            a2p, _ = a2_positive(g, N)
            if a2p:
                n_a2pos += 1
            cnt_ok += 1
        per_N[str(N)] = cnt_ok
        log('  a78 N=%d: %d codes done (total %d)' % (N, cnt_ok, n_checked))
    ok = ok and (n_checked == 673) and (n_a2pos == 95)
    log('  a78 battery: checked=%d (a2pos=%d) mismatches=%d '
        'A7>0=%d (max %d) A8>0=%d (max %d)'
        % (n_checked, n_a2pos, len(mismatches), a7_pos, a7_max,
           a8_pos, a8_max))
    return ok, {'n_checked': n_checked, 'n_a2pos': n_a2pos,
                'n_mismatches': len(mismatches),
                'mismatches': mismatches[:5],
                'a7_positive_codes': a7_pos, 'a7_max': a7_max,
                'a8_positive_codes': a8_pos, 'a8_max': a8_max,
                'per_N': per_N}


# ---------------- stage: coverage ----------------
def stage_coverage(swept_all):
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
    ok = (len(cases_all) == 61) and (len(d24) == 51) and (len(d25) == 10)
    swept = len(d24) + (10 if swept_all else 7)
    ok &= (swept == 61) if swept_all else (swept == 58)
    log('  coverage: dim<=25 cases=%d (d24=%d d25=%d) swept=%d'
        % (len(cases_all), len(d24), len(d25), swept))
    return ok, {
        'n_bound_cases': len(cases_all), 'n_dim24': len(d24),
        'n_dim25': len(d25), 'n_swept': swept,
        'finite_statement':
            'gcd>1 ∧ dim ≤ 25 ⟹ non-cyclic (61/61・CYC-OBS 独立ルート)'
            if swept_all else
            'gcd>1 ∧ dim ≤ 24 ⟹ non-cyclic (51/51) + dim 25: 7/10',
    }


def main():
    stages = sys.argv[1].split(',') if len(sys.argv) > 1 else ['all']
    outdir = sys.argv[2] if len(sys.argv) > 2 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    log('emxen-dim25-heavy verify start (stages: %s)' % ','.join(stages))
    checks = {}
    if 'all' in stages or 'fac' in stages:
        log('[fac] x^126+1 / x^180+1')
        ok, d = stage_fac()
        checks['fac'] = {'pass': ok, 'detail': d}
    if 'all' in stages or 'sweep621' in stages:
        log('[sweep621] (6,21) N=126 1731 cands')
        ok, d = stage_sweep621(outdir)
        checks['sweep621'] = {'pass': ok, 'detail': d}
    if 'all' in stages or 'sweep1018' in stages:
        log('[sweep1018] (10,18) N=180 255 cands')
        ok, d = stage_sweep_full(10, 18, outdir)
        checks['sweep1018'] = {'pass': ok, 'detail': d}
    if 'all' in stages or 'sweep1215' in stages:
        log('[sweep1215] (12,15) N=180 255 cands')
        ok, d = stage_sweep_full(12, 15, outdir)
        checks['sweep1215'] = {'pass': ok, 'detail': d}
    if 'all' in stages or 'a78' in stages:
        log('[a78] A78-LEM battery (673 codes)')
        ok, d = stage_a78()
        checks['a78_battery'] = {'pass': ok, 'detail': d}
    if 'all' in stages or 'coverage' in stages:
        log('[coverage]')
        swept_all = all(
            checks.get(s, {}).get('pass', False)
            for s in ['sweep621', 'sweep1018', 'sweep1215'])
        ok, d = stage_coverage(swept_all)
        checks['coverage'] = {'pass': ok, 'detail': d}
    all_pass = all(c['pass'] for c in checks.values())
    suffix = '-'.join(sorted(checks.keys())) or 'none'
    meta = {
        'all_pass': all_pass,
        'elapsed_sec': round(time.time() - T0, 2),
        'k_numbers': ['K3319 (new, provisional)'],
        'kit': 'emxen-dim25-heavy-2245z-20261225',
        'session': '2026-12-25 2245z fastlane',
        'stages_run': sorted(checks.keys()),
    }
    out_json = os.path.join(outdir, 'out-%s.json' % suffix)
    out_log = os.path.join(outdir, 'out-%s.log' % suffix)
    with open(out_json, 'w') as f:
        json.dump({'checks': checks, 'meta': meta}, f, indent=1,
                  sort_keys=True)
    with open(out_log, 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    log('ALL PASS' if all_pass else 'FAIL')
    return 0 if all_pass else 1


if __name__ == '__main__':
    sys.exit(main())
