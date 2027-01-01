#!/usr/bin/env python3
"""census_perm.py - per-M sharp-chain census for M >= 3 (computation, NOT proof).
(0130z fast lane addendum, 2027-01-01. Informs the rho(M) proof program of K8373.)

Chain bounds (validity: rb_ux is an upper bound on tau_u only where delta_u >= 1;
the exact reformulation W2*(Br2/Br1)*(1-tau2)/(1-tau1) > M+3 <=> s2 > (M+3)s1
is exact everywhere - verified in verify_rawstep2_m2.py G6 ref-id):
  m0 = Wb*(1-rb2x)/(M+3)          [rb1-less: uses tau1 >= 0]
  m1 = Wb*(1-rb2x)/((1-rb1x)*(M+3))  [heuristic 'sharp' variant: uses the
                                      rb1x formula in the denominator - NOT a
                                      proven lower bound direction; recorded to
                                      gauge tightness only]
Wb = F0*Fv^v, F0=(N1-3)/(c+v+2), Fv=(N1-3+v)/(c+2v+2), N1=(M+2)(v+1), c=v-r.
rb_ux = L_u*(1/4)*(2+(M+u)(M+u+1)/d_u), d_u=(u+1)v-M-r (0 if d_u < 1),
L_u = prod_{i=0}^{M+u}(d_u+i)/(tv_u-3+i), tv_u=(M+1+u)v.

FINDINGS (grids: M in [3,60] x v in [2,30] all r; wide check v <= 80 for
M in {3,4,5,6,10,20,40}; closed form checked M in [6,200)):
  (F1) The m1-chain worst point is (v,M,r) = (2,M,0) for EVERY M >= 3 tested.
  (F2) M = 3 is the only slice where m0 < 1 (6811/6864); m1(2,3,0) =
       47677/47476 ~ 1.0042. M = 4: 824585/512512 ~ 1.609 (m0, rb1 inactive).
       M = 5: 1259555/537472 ~ 2.343 (m0). M >= 6: pure Wb, closed form
       m0(2,M,0) = (M+1)(3M+5)^2/(128(M+3))  [exact match M in [6,200)],
       increasing in M, = 3703/1152 ~ 3.214 at M = 6.
  (F3) EXACT ratios s2/((M+3)s1) at (2,M,0) are far above 1: M=3: 2.2777,
       M=4: 3.2510, M=20: 40.3513 (~M^2/10 growth). tau1, tau2 <= 0.011
       throughout; corr2 < 0 for M >= 7 at (2,M,0) (so 1-tau2 > 1 there).
       => the bound chain's tightness at M=3 is an artifact of simultaneous
       looseness (Wb telescope + ratio >= 1 + rb bounds), not near-failure.
  (F4) m1(v,M,0) is increasing in v for v in [2,24] (M in {3,4,5,8,15}).
  Next-session proof obligations for RAW-STEP-2 at M >= 3:
    (a) worst-point lemma: chain minimized at (2,M,0) (r- and v-monotonicity
        certificates; Wb is provably increasing in r, F0 increasing in v).
    (b) delta_u <= 0 region: exact corr_u treatment (t5 = 0 at delta = 0,
        corr = t6 > 0 tiny; corr < 0 for delta <= -1 at (2,M,0) - sign
        structure needs a lemma).
    (c) three exact endpoint evaluations (M = 3,4,5) + the 1-D closed form
        for M >= 6 with a growth certificate.
    (d) m1's rb1-division needs a tau1 LOWER bound to be a valid chain;
        alternatively prove M = 3 via exact closed forms at v = 2 (small-v
        closed forms) or a different decomposition.
All arithmetic exact (fractions.Fraction). stdlib only. Deterministic.
"""
from fractions import Fraction as F

def chain_bounds(v, M, r):
    """(m0, m1) bound-chain values at (v, M, r)."""
    c = v - r
    N1 = (M + 2) * (v + 1)
    F0 = F(N1 - 3, c + v + 2)
    Fv = F(N1 - 3 + v, c + 2 * v + 2)
    Wb = F0 * Fv ** v
    def rb(u):
        d = (u + 1) * v - M - r
        if d < 1:
            return F(0)
        tv = (M + 1 + u) * v
        num = den = 1
        for i in range(M + 1 + u):
            num *= d + i
            den *= tv - 3 + i
        return F(num, den) * F(1, 4) * (2 + F((M + u) * (M + u + 1), d))
    rb1, rb2 = rb(1), rb(2)
    m0 = Wb * (1 - rb2) / (M + 3)
    m1 = Wb * (1 - rb2) / ((1 - rb1) * (M + 3)) if rb1 < 1 else m0
    return m0, m1

def main():
    # (F1)/(F2): per-M worst over v in [2,30], all r
    print("M  worst_m1  worst(v,r)  worst_m0  m0(2,M,0)  closed_form(M>=6)")
    for M in range(3, 61):
        best = best0 = None
        bv = br = b0v = b0r = 0
        for v in range(2, 31):
            for r in range(0, v + 1):
                m0, m1 = chain_bounds(v, M, r)
                if best is None or m1 < best:
                    best, bv, br = m1, v, r
                if best0 is None or m0 < best0:
                    best0, b0v, b0r = m0, v, r
        m0a = chain_bounds(2, M, 0)[0]
        cf = F((M + 1) * (3 * M + 5) ** 2, 128 * (M + 3)) if M >= 6 else None
        cfm = "MATCH" if (cf is not None and cf == m0a) else "-"
        print(f"{M}  {float(best):.6f}  (v={bv},r={br})  {float(best0):.6f}"
              f"(v={b0v},r={b0r})  {float(m0a):.6f}  {cfm}")
    # (F3): exact ratios at (2,M,0) via the kit engine
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from verify_rawstep2_m2 import geom, svals
    print("exact at (2,M,0): M  s2/((M+3)s1)  tau1  tau2  corr2sign")
    for M in range(3, 21):
        a = M * 3 + 1
        Mg, rg, c, s0, s1, s2 = svals(a, 2)
        assert Mg == M and rg == 0
        g1, g2 = geom(a, 1, 2), geom(a, 2, 2)
        tau1 = F(2 * g1["t5"] + g1["t6"], g1["P"] * g1["Br"])
        tau2 = F(2 * g2["t5"] + g2["t6"], g2["P"] * g2["Br"])
        sgn = "+" if 2 * g2["t5"] + g2["t6"] > 0 else "-"
        print(f"{M}  {float(F(s2, (M + 3) * s1)):.4f}  {float(tau1):.6f}"
              f"  {float(tau2):.6f}  {sgn}")

if __name__ == "__main__":
    main()
