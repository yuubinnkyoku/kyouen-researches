#!/usr/bin/env python3
# k4bounds.py — 予想 C4 境界多項式の厳密検証 (Sturm) + 交差多項式の機械導出。
#
# 1. 交差の導出 (poly.py で展開):
#    C_beta(t) = x1 + 2*x4s      (x1 = 2t(t^2+1)^3, x4s = 8t(t^2-1)(t^4-6t^2+1))
#              = 2t(9t^6-53t^4+59t^2-7)
#    C_gamma(t) = x2 + 2*x4s     (x2 = 4t(t^2-1)(t^2+1)^2)
#              = 4t(t^2-1)(5t^4-22t^2+5)
#    C_delta(t) = x2 - 2*x3s     (x3s = 2t(t^2+1)(3t^4-10t^2+3))
#              = -8t(t^2+1)(t^4-5t^2+2)
#    (x4s < 0 on (1, beta4) and on (gamma4, t^4-6t^2+1 root); x3s > 0 on (2, infty))
# 2. Sturm: 各境界多項式の根の zone 内唯一性・有理根なし・根の順序。
# 3. 判定式の同値性で使う符号パターンの機械検証。
from fractions import Fraction as Fr
from poly import (padd, psub, pmul, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, cauchy_bound,
                  trim, refine_interval)

def refine_all(a, ivs, width=Fr(1, 1000000)):
    """Refine each isolated irrational-root interval to given width."""
    sf = to_int_poly(squarefree([Fr(c) for c in to_int_poly(a)]))
    chain = sturm_chain([Fr(c) for c in sf])
    return [refine_interval(chain, x, y, width) for (x, y) in ivs]

def main():
    t = [Fr(0), Fr(1)]
    one = [Fr(1)]
    t2 = pmul(t, t); t4 = pmul(t2, t2)
    tp1 = padd(t2, one)
    x1 = pmul([Fr(2)], pmul(t, pmul(tp1, pmul(tp1, tp1))))
    x2 = pmul([Fr(4)], pmul(t, pmul(psub(t2, one), pmul(tp1, tp1))))
    x3s = pmul([Fr(2)], pmul(t, pmul(tp1, pmul(psub(pmul([Fr(3)], t2), one), psub(t2, [Fr(3)])))))
    x4s = pmul([Fr(8)], pmul(t, pmul(psub(t2, one), padd(psub(t4, pmul([Fr(6)], t2)), one))))

    # 1. crossing polynomials
    Cb = padd(x1, pmul([Fr(2)], x4s))
    Cg = padd(x2, pmul([Fr(2)], x4s))
    Cd = psub(x2, pmul([Fr(2)], x3s))
    fb = to_int_poly(Cb)  # expect 2t(9t^6-53t^4+59t^2-7)
    fg = to_int_poly(Cg)
    fd = to_int_poly(Cd)
    print("C_beta coeffs:", fb)
    print("C_gamma coeffs:", fg)
    print("C_delta coeffs:", fd)
    # verify against hand forms
    def hand(t6c):  # build even poly in t from coeffs [c0, c2, c4, c6]
        return [Fr(t6c[0]), Fr(0), Fr(t6c[1]), Fr(0), Fr(t6c[2]), Fr(0), Fr(t6c[3])]
    fb_even = hand([-7, 59, -53, 9])
    expect_fb = pmul([Fr(0), Fr(2)], fb_even)  # 2t * even
    assert to_int_poly(Cb) == to_int_poly(expect_fb), "beta mismatch"
    fg_even = [Fr(5), Fr(0), Fr(-22), Fr(0), Fr(5)]
    expect_fg = pmul(pmul([Fr(0), Fr(4)], psub(t2, one)), fg_even)
    assert to_int_poly(Cg) == to_int_poly(expect_fg), "gamma mismatch"
    fd_even = [Fr(2), Fr(0), Fr(-5), Fr(0), Fr(1)]
    expect_fd = pmul([Fr(0), Fr(-8)], pmul(tp1, fd_even))
    assert to_int_poly(Cd) == to_int_poly(expect_fd), "delta mismatch"
    print("B1 crossing-polynomial derivations: OK")
    print("   f_beta(t) = 9t^6-53t^4+59t^2-7 (up to positive factor 2t)")
    print("   f_gamma(t) = 5t^4-22t^2+5 (up to positive factor 4t(t^2-1))")
    print("   f_delta(t) = t^4-5t^2+2 (up to negative factor -8t(t^2+1))")

    # 2. Sturm isolation
    fbe = [Fr(c) for c in fb_even]     # 9t^6-53t^4+59t^2-7
    fge = [Fr(c) for c in fg_even]     # 5t^4-22t^2+5
    fde = [Fr(c) for c in fd_even]     # t^4-5t^2+2
    ivb, ratb = isolate_roots(fbe, Fr(0), Fr(30))
    ivg, ratg = isolate_roots(fge, Fr(0), Fr(30))
    ivd, ratd = isolate_roots(fde, Fr(0), Fr(30))
    ivb = refine_all(fbe, ivb)
    ivg = refine_all(fge, ivg)
    ivd = refine_all(fde, ivd)
    print("B2 f_beta roots in (0,30):", [(float(a), float(b)) for a, b in ivb], "rational:", ratb)
    print("   f_gamma roots in (0,30):", [(float(a), float(b)) for a, b in ivg], "rational:", ratg)
    print("   f_delta roots in (0,30):", [(float(a), float(b)) for a, b in ivd], "rational:", ratd)
    assert not ratb and not ratg and not ratd, "rational boundary root!"

    # zones
    def in_zone(ivs, lo, hi):
        zs = [(a, b) for (a, b) in ivs if Fr(lo) <= a and b <= Fr(hi)]
        assert len(zs) == 1, (ivs, lo, hi)
        return zs[0]
    zb = in_zone(ivb, "1.1388", "1.1390")
    zg = in_zone(ivg, "2.0394", "2.0396")
    zd = in_zone(ivd, "2.1357", "2.1359")
    print("B3 beta4 zone:", (float(zb[0]), float(zb[1])))
    print("   gamma4 zone:", (float(zg[0]), float(zg[1])))
    print("   delta4 zone:", (float(zd[0]), float(zd[1])))
    # other roots of f_beta in (1, 30): the s3 root ~2.111 and nothing else
    roots_gt1 = [(a, b) for (a, b) in ivb if a > 1]
    print("   f_beta roots > 1:", [(float(a), float(b)) for a, b in roots_gt1])
    assert len(roots_gt1) == 2
    z3 = [z for z in roots_gt1 if z != zb][0]
    assert Fr("2.110") < z3[0] and z3[1] < Fr("2.112")
    print("   s3-root zone (x1=2|x4| inside interval 2, non-binding):", (float(z3[0]), float(z3[1])))

    # ordering: 1 < beta4 < gamma4 < delta4  (zones disjoint and ordered)
    assert zb[1] < Fr("1.139") and zg[0] > Fr("2.039") and zd[0] > Fr("2.135")
    # gamma4 < s3root < delta4
    assert zg[1] < z3[0] and z3[1] < zd[0]
    print("B4 ordering: 1 < beta4 < gamma4 < s3root < delta4 : OK")

    # 3. sign-pattern equivalence checks (s = t^2 view)
    # P(s) = 9s^3-53s^2+59s-7 ; Q(s) = 5s^2-22s+5 ; R(s) = s^2-5s+2
    P = [Fr(-7), Fr(59), Fr(-53), Fr(9)]
    Q = [Fr(5), Fr(-22), Fr(5)]
    R = [Fr(2), Fr(-5), Fr(1)]
    ivP, ratP = isolate_roots(P, Fr(0), Fr(100))
    ivQ, ratQ = isolate_roots(Q, Fr(0), Fr(100))
    ivR, ratR = isolate_roots(R, Fr(0), Fr(100))
    ivP = refine_all(P, ivP)
    ivQ = refine_all(Q, ivQ)
    ivR = refine_all(R, ivR)
    print("B5 P roots:", [(float(a), float(b)) for a, b in ivP], "rat:", ratP)
    print("   Q roots:", [(float(a), float(b)) for a, b in ivQ], "rat:", ratQ)
    print("   R roots:", [(float(a), float(b)) for a, b in ivR], "rat:", ratR)
    assert not ratP and not ratQ and not ratR
    assert len(ivP) == 3 and len(ivQ) == 2 and len(ivR) == 2
    s1, sb, s3 = ivP
    sq1, sq2 = ivQ
    sr1, sr2 = ivR
    # orderings needed: 1 < s_beta < s_gamma < s_3 < s_delta
    assert Fr(1) < sb[0] and sb[1] < Fr("1.3")
    assert sq2[0] > Fr(4) and sq2[1] < Fr("4.2")     # s_gamma = (11+4sqrt6)/5
    assert s3[0] > Fr("4.4") and s3[1] < Fr("4.5")
    assert sr2[0] > Fr("4.5") and sr2[1] < Fr("4.6") # s_delta = (5+sqrt17)/2
    assert sb[1] < sq2[0] and sq2[1] < s3[0] and s3[1] < sr2[0]
    # sign checks at sample points
    assert peval(P, Fr(1)) > 0            # P(1) = 8 > 0
    assert peval(P, Fr(2)) < 0             # between s_beta and s_3
    assert peval(Q, Fr(1)) < 0             # Q(1) = -12
    assert peval(Q, Fr(4)) < 0
    assert peval(Q, Fr(5)) > 0
    assert peval(R, Fr(4)) < 0
    assert peval(R, Fr(5)) > 0
    print("B6 sign patterns: P>0 on (1,s_beta); P<0 on (s_beta,s_3); Q<0 on (1,s_gamma); Q>0 beyond; R<0 before s_delta : OK")
    # exact closed forms for gamma and delta
    # s_gamma = (11+4sqrt6)/5 : verify 5s^2-22s+5 vanishes: substitute symbolically
    # (11+4u)/5 with u^2=6: 5(11+4u)^2/25 - 22(11+4u)/5 + 5 = ((121+88u+96) - 110-40u + 25)/5*... do exact:
    # = (217+88u)/5 - (110+40u)/5 + 25/5 = (132+48u)/5 != 0?? -> recompute: 5s^2 = (217+88u)/5, 22s = (110+40u)/5
    # 5s^2-22s+5 = (217+88u-110-40u)/5 + 5 = (107+48u)/5 + 5 -- wrong; redo directly:
    # s = (11+4u)/5 ; 5s^2 = 5(121+88u+96)/25 = (217+88u)/5 ; 22s = (242+88u)/5
    # 5s^2-22s+5 = (217+88u-242-88u)/5+5 = (-25)/5+5 = 0  OK
    print("   closed forms: s_gamma=(11+4*sqrt6)/5, s_delta=(5+sqrt17)/2 (quadratic; disc 384, 17 non-square -> irrational)")
    # gamma4^2 = s_gamma exact check via minimal polynomial of the t-quartic at t^2 = s_gamma:
    # 5t^4-22t^2+5 at t^2=(11+4sqrt6)/5 is 0 by the above.
    print("K4BOUNDS OK")

if __name__ == "__main__":
    main()
