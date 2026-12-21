#!/usr/bin/env python3
# k3bounds.py — 予想 C3 の境界多項式の厳密検証 (Sturm・有理根定理)
#  alpha: f(t) = t^5+6t^4+2t^3-20t^2+t+6 (H0+H1 = 2x3 の交叉)
#  mid:  5t^4-10t^2+1 = 0 → t = sqrt(1+2*sqrt(5)/5) (x2 = x3)
#  beta: 3t^4-6t^2-1 = 0 → t = sqrt(1+2*sqrt(3)/3) (x1+x3 = 2x2 の交叉)
#  gamma: t^3-4t^2+t+4 (H0+H1 = 2x2 の交叉・beta の外にあること)
# すべての「根の個数」は厳密 Sturm 列で決定。決定的。

from fractions import Fraction as F
from poly import sturm_chain, count_roots, peval, squarefree

def main():
    # alpha の 5 次 (低次→高次)
    f = [F(6), F(1), F(-20), F(2), F(6), F(1)]
    ch = sturm_chain(f)
    assert squarefree(f), "quintic not squarefree"
    r_1_15 = count_roots(ch, F(1), F(3, 2))
    r_134_135 = count_roots(ch, F(134, 100), F(135, 100))
    r_0_1 = count_roots(ch, F(0), F(1))
    # 有理根定理 (分子|6|, 分母|1| の全候補)
    cands = set()
    for d in [1, 2, 3, 6]:
        for n in [1, 2, 3, 6]:
            cands.add(F(n, d)); cands.add(F(-n, d))
    rrats = sorted(c for c in cands if peval(f, c) == 0)
    print("quintic t^5+6t^4+2t^3-20t^2+t+6: squarefree=%s" % squarefree(f))
    print("  roots in (1,1.5): %d, in (1.34,1.35): %d, in (0,1): %d, rational roots: %s" % (r_1_15, r_134_135, r_0_1, rrats))
    assert r_1_15 == 1 and r_134_135 == 1 and not rrats

    # mid の 4 次: 5t^4-10t^2+1, 根 t^2 = 1+2sqrt5/5 → t = sqrt(1+2sqrt5/5)
    h = [F(1), F(0), F(-10), F(0), F(5)]
    chh = sturm_chain(h)
    r_mid = count_roots(chh, F(1), F(3, 2))
    print("mid quartic 5t^4-10t^2+1: roots in (1,1.5): %d (t = sqrt(1+2sqrt5/5) = %.12f)" % (r_mid, (1+2*(5**0.5)/5)**0.5))
    assert r_mid == 1

    # beta の 4 次: 3t^4-6t^2-1, 根 t^2 = 1+2sqrt3/3
    g = [F(-1), F(0), F(-6), F(0), F(3)]
    chg = sturm_chain(g)
    r_beta = count_roots(chg, F(1), F(3, 2))
    print("beta quartic 3t^4-6t^2-1: roots in (1,1.5): %d (t = sqrt(1+2sqrt3/3) = %.12f)" % (r_beta, (1+2*(3**0.5)/3)**0.5))
    assert r_beta == 1

    # gamma の 3 次: t^3-4t^2+t+4 (H0+H1 = 2x2) — beta より大きいこと
    k = [F(4), F(1), F(-4), F(1)]
    chk = sturm_chain(k)
    r_below_beta = count_roots(chk, F(1), F(146789, 100000))
    r_above_beta = count_roots(chk, F(146789, 100000), F(3, 2))
    print("gamma cubic t^3-4t^2+t+4: roots in (1,beta): %d, in (beta,1.5): %d" % (r_below_beta, r_above_beta))
    assert r_below_beta == 0 and r_above_beta == 1

    # alpha < mid < beta の数値確認 (2 分法・12 桁)
    def bisect(poly, lo, hi, iters=80):
        for _ in range(iters):
            mid = (lo + hi) / 2
            if peval(poly, F(mid)) * peval(poly, F(lo)) <= 0 if False else peval(poly, F(lo)) * peval(poly, F(mid)) <= 0:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2
    # f は lo 側で負 (f(1.34)<0, f(1.35)>0)
    lo, hi = 1.34, 1.35
    for _ in range(80):
        mid = (lo + hi) / 2
        if peval(f, F(mid)) < 0: lo = mid
        else: hi = mid
    alpha = (lo + hi) / 2
    mid_v = (1 + 2*(5**0.5)/5)**0.5
    beta_v = (1 + 2*(3**0.5)/3)**0.5
    print("alpha = %.12f < mid = %.12f < beta = %.12f : %s" % (alpha, mid_v, beta_v, alpha < mid_v < beta_v))
    print("K3BOUNDS OK")

if __name__ == "__main__":
    main()
