#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""emxen_awlem_verify.py — emxen-awlem 検証器 (stdlib のみ・決定的)

claim 2026-12-26 0230z fastlane emxen-awlem (K3323 open_questions の
w=11,12 拡張 + t-ルート独立性):

主張:
1. AW-LEM (全称・初等・証明つき・一般形): g | x^N+1 (g=1 含む) について
   p_i = x^i mod g とおくと、任意の w ≥ 2 と 1 ≤ t < w に対して
     A_w = #{(T,U): T∩U=∅, |T|=t, |U|=w-t, Σ_T p = Σ_U p} / C(w,t)
   (順序つき対・T と U は区別される)。t = w/2 のとき順序つき対数は
   順序なし対数の 2 倍 (K3323 の A_10 = 順序なし/126 と整合:
   順序つき/252 = 順序なし/126)。
   証明: (T,U) ⟼ (S=T∪U, T) は全単射 (Σ_S = Σ_T + Σ_U = 0 in char 2・
   逆像で Σ_U = Σ_S - Σ_T = Σ_T)。零和 w-集合 S は C(w,t) 個の
   t-部分集合を持つ。∎
   A2/A34/A56/A78/A910-LEM (K3266..K3323) はすべて t=1..5 のインスタンス。
2. 新インスタンスの機械検証 (computed・有限完全):
   - A_11 = (5,6)-対 / C(11,5)=462
   - A_12 = (6,6)-対 / C(12,6)=924
   - A_10 は t=4 ((4,6)/C(10,4)=210) と t=5 ((5,5)/252) の 2 ルート
   - A_8 は t=3 ((3,5)/C(8,3)=56) と t=4 ((4,4)/70) の 2 ルート
   を K3319/K3323 と同じ 673 符号バッテリー (N ≤ 36・dim ≤ 18・
   A_2>0 の 95 を含む) で全語列挙 (Gray 参照路) と完全一致させる。
   t-ルート間の一致 (A_8: t3==t4・A_10: t4==t5) が一般形 AW-LEM の
   ルート独立性の機械検証。
   割り切れ assert (cnt % C(w,t) == 0) 自体が補題の機械検証。
3. 実装 2 路 (両方とも「順序つき互いに素対」を数える・faithful):
   - bucket 路 (deg g ≥ 9): 3..6-和ハッシュ表 + バケット内/クロス
     disjointness 走査 (K3323 a910_hash の直接拡張)。
   - dp 路 (deg g ≤ 8): x mod g の位数 r による値類 DP
     (状態 (a,b,diff)・遷移重み C(m,ca)·C(m-ca,cb)・disjointness を
     重みで厳密に課す)。6 ≤ d ≤ 8 では両路を二重計算して一致確認
     (route_dual)。
   O(N^6) (C(36,6)=1,947,792 の 6-和ハッシュ・実行可能圏)。
   a78/a910 同様、N ≥ 147 の大 N 掃引には適用外 (全語列挙が決着)。

エピステミック状態: 11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
"""

import json
import os
import sys
import time
from itertools import combinations
from math import comb

T0 = time.time()
LOG = []


def log(msg):
    LOG.append(msg)
    print(msg, flush=True)


# ---------------- F_2[x] (整数ビットマスク表現・K3323 kit 逐語移植) ----------------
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


FAC = {}


# ---------------- 符号・全語列挙 (K3323 kit 逐語移植) ----------------
def pxmod(a, N):
    while a.bit_length() - 1 >= N:
        top = a.bit_length() - 1
        a = (a ^ (1 << top)) | (1 << (top - N))
    return a


def cand_basis(g, N, k):
    """⟨g⟩ の標準基底: x^j·g mod x^N+1 (j = 0..k-1)。"""
    basis = []
    cur = g
    for _ in range(k):
        basis.append(pxmod(cur, N))
        cur = pxmod(cur << 1, N)
    return basis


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


def gen_from_exps(fac, exps):
    g = 1
    for (f, mu), ee in zip(fac, exps):
        for _ in range(ee):
            g = pmul(g, f)
    return g


N_LIST = [10, 12, 14, 15, 18, 20, 21, 22, 24, 26, 28, 30, 33, 34, 35, 36]


def battery_codes():
    """K3319/K3323 と同じ 673 符号バッテリー (N ∈ N_LIST・dim 1..18・全候補)。"""
    out = []
    for N in N_LIST:
        if N not in FAC:
            FAC[N] = fac_xNp1(N)
        fac = FAC[N]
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
        for ee in exps:
            g = gen_from_exps(fac, ee)
            k = N - (g.bit_length() - 1)
            if 1 <= k <= 18:
                out.append((N, g, k))
    return out


# ---------------- checkpoint helpers (K3323 kit 逐語移植) ----------------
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


# ---------------- AW-LEM: bucket 路 (deg g ≥ 9) ----------------
# 計算する順序つき対 (t, w-t) と割る数:
ROUTES = {
    'a8_t3':  (3, 5, comb(8, 3)),    # 56
    'a8_t4':  (4, 4, comb(8, 4)),    # 70
    'a10_t4': (4, 6, comb(10, 4)),   # 210
    'a10_t5': (5, 5, comb(10, 5)),   # 252
    'a11_t5': (5, 6, comb(11, 5)),   # 462
    'a12_t6': (6, 6, comb(12, 6)),   # 924
}


def _sum_table(ps, N, r):
    """r-和ハッシュ表: sum → mask リスト (決定的順)。"""
    tab = {}
    for c in combinations(range(N), r):
        s = 0
        m = 0
        for i in c:
            s ^= ps[i]
            m |= 1 << i
        if s in tab:
            tab[s].append(m)
        else:
            tab[s] = [m]
    return tab


def awlem_bucket(g, N):
    """bucket 路: 3..6-和表から 6 ルートすべての順序つき互いに素対数を計算。
    (t,t) 対はバケット内順序なし走査 ×2 で順序つきに変換。"""
    ps = powers_mod(g, N)
    three = _sum_table(ps, N, 3)
    four = _sum_table(ps, N, 4)
    five = _sum_table(ps, N, 5)
    six = _sum_table(ps, N, 6)
    cnt = {k: 0 for k in ROUTES}
    # クロス (t1,t2) ルート: T 側表の各 mask に対し U 側バケットを走査
    for name, t1, t2, _div in ((k, v[0], v[1], v[2]) for k, v in ROUTES.items()):
        if t1 == t2:
            continue
        tabT = {3: three, 4: four, 5: five}[t1]
        tabU = {3: three, 4: four, 5: five, 6: six}[t2]
        c = 0
        for s, fl in tabT.items():
            ul = tabU.get(s)
            if not ul:
                continue
            for m in fl:
                for um in ul:
                    if um & m == 0:
                        c += 1
        cnt[name] = c
    # (t,t) ルート: バケット内順序なし対 ×2
    for name, t1, t2, _div in ((k, v[0], v[1], v[2]) for k, v in ROUTES.items()):
        if t1 != t2:
            continue
        tab = {4: four, 5: five, 6: six}[t1]
        c = 0
        for fl in tab.values():
            nt = len(fl)
            for x in range(nt):
                mx = fl[x]
                for y in range(x + 1, nt):
                    if fl[y] & mx == 0:
                        c += 1
        cnt[name] = 2 * c
    work = sum(len(t) for t in three.values()) \
        + sum(len(t) for t in four.values()) \
        + sum(len(t) for t in five.values()) \
        + sum(len(t) for t in six.values())
    return cnt, work


# ---------------- AW-LEM: dp 路 (deg g ≤ 8) ----------------
def x_classes(g, N):
    """x mod g の位数 r による値類分解: [(値, 重複度)]。
    g=1 は全 p_i = 0 (類 (0, N))。"""
    if g == 1:
        return [(0, N)]
    ps = powers_mod(g, N)
    r = None
    for t in range(1, N):
        if ps[t] == ps[0]:
            r = t
            break
    if r is None:
        # ord(x) = N (x^N ≡ 1・ps[0..N-1] はすべて相異なる可能性を検証)
        r = N
    assert N % r == 0, (N, hex(g))
    vals = ps[:r]
    assert len(set(vals)) == r
    assert all(ps[i] == vals[i % r] for i in range(N))
    m = N // r
    return [(v, m) for v in vals]


def awlem_dp(g, N):
    """値類 DP 路: 状態 (a=|T|, b=|U|, diff=Σ_T p XOR Σ_U p)。
    類 j (値 v・重複 m_j) から T に ca 個・U に cb 個 (互いに素・
    重み C(m,ca)·C(m-ca,cb))。6 ルートすべての順序つき対数を一度に計算。"""
    classes = x_classes(g, N)
    states = {(0, 0, 0): 1}
    for v, m in classes:
        new = {}
        for (a, b, d), cnt in states.items():
            for ca in range(0, min(m, 6 - a) + 1):
                wa = comb(m, ca)
                for cb in range(0, min(m - ca, 6 - b) + 1):
                    na = a + ca
                    nb = b + cb
                    nd = d ^ (v if (ca + cb) & 1 else 0)
                    w = cnt * wa * comb(m - ca, cb)
                    key = (na, nb, nd)
                    if key in new:
                        new[key] += w
                    else:
                        new[key] = w
        states = new
    cnt = {}
    for name, (t1, t2, _div) in ROUTES.items():
        cnt[name] = states.get((t1, t2, 0), 0)
    work = len(classes)
    return cnt, work


def awlem_routes(g, N):
    """deg g でルート選択。6 ≤ d ≤ 8 は両路二重計算 (route_dual)。
    d ≤ 5 は bucket 路の作業量が爆発するため dp 路のみ
    (dp 路の検証は d=6..8 の二重計算と全語列挙合致で担保)。"""
    d = 0 if g == 1 else g.bit_length() - 1
    if d >= 9:
        cnt, work = awlem_bucket(g, N)
        return cnt, 'bucket', None, work
    cnt_dp, _ = awlem_dp(g, N)
    if d >= 6:
        cnt_b, work = awlem_bucket(g, N)
        assert cnt_b == cnt_dp, (N, hex(g), 'dual route mismatch')
        return cnt_dp, 'dp', 'bucket-dual', work
    return cnt_dp, 'dp', None, len(x_classes(g, N))


# ---------------- stage: awlem battery ----------------
def _enum_hist(g, N, k):
    return gray_hist_ref(cand_basis(g, N, k), N)


def run_codes(codes, outdir, tag, progress_every=50):
    ok = True
    n_checked = 0
    mismatches = []
    route_cnt = {'dp': 0, 'bucket': 0, 'dp+dual': 0}
    a11_pos = 0
    a11_max = 0
    a12_pos = 0
    a12_max = 0
    route_agree = {'a8_t3_vs_t4': 0, 'a10_t4_vs_t5': 0}
    done = ckpt_load(outdir, tag)
    t_start = time.time()
    for idx, (N, g, k) in enumerate(codes):
        if idx in done:
            rec = done[idx]
        else:
            h = _enum_hist(g, N, k)
            a8_enum = h[8] if N >= 8 else 0
            a10_enum = h[10] if N >= 10 else 0
            a11_enum = h[11] if N >= 11 else 0
            a12_enum = h[12] if N >= 12 else 0
            cnt, route, dual, work = awlem_routes(g, N)
            # 割り切れ assert (補題の機械検証)
            vals = {}
            for name, (t1, t2, div) in ROUTES.items():
                c = cnt[name]
                assert c % div == 0, (N, hex(g), name, c, div)
                vals[name] = c // div
            match = (vals['a8_t3'] == a8_enum
                     and vals['a8_t4'] == a8_enum
                     and vals['a10_t4'] == a10_enum
                     and vals['a10_t5'] == a10_enum
                     and vals['a11_t5'] == a11_enum
                     and vals['a12_t6'] == a12_enum)
            rec = {'idx': idx, 'N': N, 'g_hex': hex(g), 'dim': k,
                   'deg_g': 0 if g == 1 else g.bit_length() - 1,
                   'route': route, 'dual': dual, 'work': work,
                   'match': match,
                   'enum': [a8_enum, a10_enum, a11_enum, a12_enum],
                   'routes': vals}
            rec['t'] = round(time.time() - t_start, 1)
            ckpt_append(outdir, tag, rec)
        if not rec['match']:
            mismatches.append(rec)
            ok = False
        n_checked += 1
        r = rec['route']
        if rec.get('dual'):
            route_cnt['dp+dual'] += 1
        else:
            route_cnt[r] += 1
        v = rec['routes']
        if v['a11_t5'] > 0:
            a11_pos += 1
            a11_max = max(a11_max, v['a11_t5'])
        if v['a12_t6'] > 0:
            a12_pos += 1
            a12_max = max(a12_max, v['a12_t6'])
        if v['a8_t3'] == v['a8_t4']:
            route_agree['a8_t3_vs_t4'] += 1
        if v['a10_t4'] == v['a10_t5']:
            route_agree['a10_t4_vs_t5'] += 1
        if (idx + 1) % progress_every == 0:
            log('  %s progress: %d/%d (%.1fs)'
                % (tag, idx + 1, len(codes), time.time() - t_start))
    log('  %s: checked=%d mismatches=%d routes=%s '
        'A11>0=%d (max %d) A12>0=%d (max %d) agree=%s %.1fs'
        % (tag, n_checked, len(mismatches), route_cnt,
           a11_pos, a11_max, a12_pos, a12_max, route_agree,
           time.time() - t_start))
    return ok, {'n_checked': n_checked,
                'n_mismatches': len(mismatches),
                'mismatches': mismatches[:5],
                'route_counts': route_cnt,
                'a11_positive_codes': a11_pos, 'a11_max': a11_max,
                'a12_positive_codes': a12_pos, 'a12_max': a12_max,
                'route_agreement': route_agree}


def stage_smoke(outdir):
    """smoke: N=10 全 8 符号 + d=0/6/12/18 の代表各 1 → 12 符号で両路を試験。"""
    codes = battery_codes()
    sel = []
    for i, (N, g, k) in enumerate(codes):
        if N == 10:
            sel.append(i)
    seen_d = set()
    for i, (N, g, k) in enumerate(codes):
        d = 0 if g == 1 else g.bit_length() - 1
        if N > 10 and d in (0, 6, 12, 18) and d not in seen_d:
            sel.append(i)
            seen_d.add(d)
    sel = sorted(set(sel))
    sub = [(codes[i][0], codes[i][1], codes[i][2]) for i in sel]
    log('  smoke: %d codes (dims %s)'
        % (len(sub), sorted(set(c[2] for c in sub))))
    return run_codes(sub, outdir, 'smoke')


def stage_awlem(outdir):
    """AW-LEM battery: 673 符号・6 ルート × 全語列挙合致。"""
    codes = battery_codes()
    assert len(codes) == 673, len(codes)
    return run_codes(codes, outdir, 'awlem')


def main():
    stages = sys.argv[1].split(',') if len(sys.argv) > 1 else ['all']
    outdir = sys.argv[2] if len(sys.argv) > 2 else 'outputs'
    os.makedirs(outdir, exist_ok=True)
    log('emxen-awlem verify start (stages: %s)' % ','.join(stages))
    checks = {}
    if 'smoke' in stages:
        log('[smoke] representative codes')
        ok, d = stage_smoke(outdir)
        checks['smoke'] = {'pass': ok, 'detail': d}
    if 'all' in stages or 'awlem' in stages:
        log('[awlem] AW-LEM battery (673 codes)')
        ok, d = stage_awlem(outdir)
        checks['awlem_battery'] = {'pass': ok, 'detail': d}
    all_pass = all(c['pass'] for c in checks.values())
    suffix = '-'.join(sorted(checks.keys())) or 'none'
    meta = {
        'all_pass': all_pass,
        'elapsed_sec': round(time.time() - T0, 2),
        'k_numbers': ['K3326 (new, provisional)'],
        'kit': 'emxen-awlem-0230z-20261226',
        'session': '2026-12-26 0230z fastlane',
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
