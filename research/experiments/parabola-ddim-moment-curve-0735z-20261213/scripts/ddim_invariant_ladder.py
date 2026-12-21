#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
不変量階梯（invariant ladder）の機械検証。

命題: 曲線 gamma_{d,q}(t) = (t, t^2, ..., t^{d-1}, t^d + q(t))（deg q <= d-2）上の
球面ゲームにおいて、2d 相異点が共球なるための必要十分条件は
（係数比較により）e_1 = 0 および e_k (2<=k<=d-1) が曲線パラメータで決まる値
と一致すること。すなわち次元 d の球面ゲームの禁止 2d 点組は d-1 個の
モーメント不変量で特徴づけられる:
  - d=2: e_1 = 0 のみ（放物線盤・零和4点組）
  - d=3: e_1 = 0, e_2 = 1+2a（固定ノルム族 G_3(s0,c)）
  - d=4: e_1 = 0, e_2 = 1+2q_2, e_3 = -2q_1（3不変量）
  - 純モーメント曲線 (q=0): e_2 = 1 が強制されるが e_1=0 は e_2<=0 を強制
    するため不可能（崩壊定理 K2240 定理A）

検証: p(t) = sum_{j=1}^{d-1} t^{2j} + (t^d+q(t))^2 + sum_i u_i x_i + w の
次数 > d の係数が、球面パラメータ (u_1..u_d, w) に依存せず
Pi(t-t_i) の係数 (-1)^k e_k と一致することを d=2..5 で記号展開により確認。
"""
from fractions import Fraction

def polymul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def polyadd(a, b):
    n = max(len(a), len(b))
    r = [Fraction(0)] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += x
    return r

def polyscale(a, s):
    return [x * s for x in a]

def sphere_polynomial(d, q):
    """p(t) = sum_{j=1}^{d-1} t^{2j} + (t^d+q(t))^2 を返す（昇冪係数列）。
    q: 係数リスト（q[j] = t^j の係数・deg q <= d-2・q[d-1]=q[d]=0 を仮定）。
    u_i x_i + w の項は次数 <= d なので次数 > d の係数に影響しない。"""
    # t^d + q(t) （昇冪）
    last = [Fraction(0)] * (d + 1)
    last[d] = Fraction(1)
    for j, c in enumerate(q):
        last[j] += Fraction(c)
    sq = polymul(last, last)
    p = [Fraction(0)] * (2 * d + 1)
    for j in range(1, d):
        p[2 * j] += Fraction(1)
    p = polyadd(p, sq)
    return p

def coeff_above_d(d, p):
    """次数 > d の係数 [(deg, coef), ...] を降次で返す"""
    out = []
    for deg in range(2 * d, d, -1):
        out.append((deg, p[deg] if deg < len(p) else Fraction(0)))
    return out

def check():
    fails = 0
    # d=2: q=() （放物線・純）: p = t^2 + t^4 -> t^4 係数 1 = e_2? いや d=2 は
    #   次数>2 は t^4, t^3: t^4 は leading (e_0 側), t^3 係数 0 = -e_1。
    #   実際 e_1=0 が唯一の不変量 ✓
    p = sphere_polynomial(2, [])
    ca = coeff_above_d(2, p)
    # t^4 は leading coeff 1（Pi の leading と一致・制約なし）
    assert ca[0] == (4, Fraction(1)), ca
    # t^3 = -e_1 = 0
    ok = ca[1] == (3, Fraction(0))
    print(f"d=2 pure: t^3 coeff (=-e_1) = {ca[1][1]} -> e_1=0 only invariant: {'OK' if ok else 'FAIL'}")
    fails += 0 if ok else 1

    # d=2 摂動 (t^2 + a1 t)? deg q <= 0 のみ許容（d-2=0）なので q=() のみ。
    #   放物線盤の自由度は球面中心 u_2 が t^2 係数を吸収することで与えられる。

    # d=3: q=(a,): (t^3 + a t)^2 = t^6 + 2a t^4 + a^2 t^2
    for a in [0, 1, -5, 11, Fraction(7, 3)]:
        p = sphere_polynomial(3, [0, a])
        ca = dict(coeff_above_d(3, p))
        # t^6: leading 1 / t^5: -e_1 = 0 / t^4: e_2 = 1 + 2a
        ok = ca[6] == 1 and ca[5] == 0 and ca[4] == 1 + 2 * Fraction(a)
        print(f"d=3 a={a}: t^5(=-e_1)={ca[5]}, t^4(=e_2)={ca[4]} (expect 0, {1+2*Fraction(a)}): {'OK' if ok else 'FAIL'}")
        fails += 0 if ok else 1

    # d=4: q=(b, al): (t^4 + al t^2 + b t)^2
    for (al, b) in [(0, 0), (1, 2), (-3, 5), (Fraction(1, 2), -7)]:
        p = sphere_polynomial(4, [0, b, al])
        ca = dict(coeff_above_d(4, p))
        # t^8: 1 / t^7: -e_1=0 / t^6: e_2 = 1+2al / t^5: -e_3 = 2b
        ok = (ca[8] == 1 and ca[7] == 0 and ca[6] == 1 + 2 * Fraction(al)
              and ca[5] == 2 * Fraction(b))
        print(f"d=4 q=({b},{al}): t^7={ca[7]}, t^6(e_2)={ca[6]}, t^5(-e_3)={ca[5]} "
              f"(expect 0, {1+2*Fraction(al)}, {2*Fraction(b)}): {'OK' if ok else 'FAIL'}")
        fails += 0 if ok else 1

    # d=5: 一般式で全係数（次数 > d）を検証
    import random
    random.seed(42)
    for d in [4, 5]:
        for _ in range(6):
            # q[j] = t^j の係数 (j=0..d-2)
            q = [random.randint(-6, 6) for _ in range(d - 1)]
            p = sphere_polynomial(d, q)
            ca = dict(coeff_above_d(d, p))
            ok = ca[2 * d] == 1  # leading
            detail = []
            for k in range(1, d):  # k = 1..d-1: t^{2d-k} 係数 = (-1)^k e_k
                deg = 2 * d - k
                # 期待値: [k 偶数: +1] + [2 q_{d-k}] + sum_{i+j=deg} q_i q_j
                exp = Fraction(1 if k % 2 == 0 else 0)
                if 0 <= d - k < len(q):
                    exp += 2 * Fraction(q[d - k])
                for i in range(len(q)):
                    j = deg - i
                    if 0 <= j < len(q):
                        exp += Fraction(q[i] * q[j])
                got = ca[deg]
                ok = ok and (got == exp)
                detail.append(f"e_{k}: got={got} exp={exp}")
            print(f"d={d} q={q}: {'OK' if ok else 'FAIL'} ({'; '.join(detail)})")
            fails += 0 if ok else 1

    print(f"# invariant_ladder: fails={fails} " + ("ALL PASS" if fails == 0 else "FAIL"))
    return fails

if __name__ == '__main__':
    check()
