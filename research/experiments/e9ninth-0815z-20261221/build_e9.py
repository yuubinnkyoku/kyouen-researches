#!/usr/bin/env python3
# Build e9ninth.py from e8eighth.py (ninth-order extension).
src = open('/home/user/work/e5kit/e8eighth.py').read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, f'anchor x{src.count(old)}: {old[:70]!r}'
    src = src.replace(old, new)

def chain(n):
    return 'pmul(VAR, ' * (n - 2) + 'pmul(VAR, VAR)' + ')' * (n - 2)

# ---- 1) header ----
rep('''# e8eighth.py - closed form of the eighth-order crossing constant e8 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d7/j^7 + O(j^-8),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e7/j^5 + e8/j^6 + O(j^-7)
# (K2766 next-task 1: e8 ~= +17.3258 measured at 10 points by the prec=90
#  probe; closed form derived and 60-digit verified here.)
# Extends e7seventh.py (K2766 kit: e7 closed form) to eighth order.
# Companion: e9probe.py (prec=90) extracts the ninth-order constant e9
# and validates e8 end-to-end (e9_j constancy).''',
'''# e9ninth.py - closed form of the ninth-order crossing constant e9 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d8/j^8 + O(j^-9),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e8/j^6 + e9/j^7 + O(j^-8)
# (K2767 next-task 1: e9 ~= -32.4509 measured at 9 points by the prec=90
#  probe; closed form derived and 60-digit verified here.)
# Extends e8eighth.py (K2767 kit: e8 closed form) to ninth order.
# Companion: e10probe.py (prec=90) extracts the tenth-order constant e10
# and validates e9 end-to-end (e10_j constancy).
# NOTE: L^(5)(c0) = 0 identically (L is a degree-4 polynomial in b),
# so the j^-9 equation has no L 5th-derivative term.''')

# ---- 2) ninth-order block after Q_poly ----
rep('''Q_poly = padd(pscale(cos8, SQ2 * half),
              pscale(padd(pmul(const(sinA), b8), pmul(a1, b7),
                          pmul(a2, b6), pmul(a3, b5), pmul(a4, b4),
                          pmul(a5, b3), pmul(a6, b2), pmul(a7, b1),
                          pscale(a8, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)''',
'''Q_poly = padd(pscale(cos8, SQ2 * half),
              pscale(padd(pmul(const(sinA), b8), pmul(a1, b7),
                          pmul(a2, b6), pmul(a3, b5), pmul(a4, b4),
                          pmul(a5, b3), pmul(a6, b2), pmul(a7, b1),
                          pscale(a8, sinB)), 2))

# ---------- ninth order (for e9) ----------
p9 = padd(pmul(pscale(VAR, TAU), ''' + chain(8) + '''),   # tau(b^9+2b^8)
          pscale(''' + chain(8) + ''', 2 * TAU))
q9 = padd(pmul(pscale(VAR, TAU), ''' + chain(8) + '''),   # tau(b^9+b^8/2)
          pscale(''' + chain(8) + ''', TAU * half))
r9 = pscale(''' + chain(8) + ''', 2 * TAU)        # 2 tau b^8
# additional named power polys
p1_7 = pmul(p1_6, p1); p1_9 = pmul(p1_5, p1_4)
p2_5 = pmul(p2_4, p2); p3_3 = pmul(p3_2, p3); p4_2 = pmul(p4, p4)
q1_7 = pmul(q1_6, q1); q1_9 = pmul(q1_5, q1_4)
q2_5 = pmul(q2_4, q2); q3_3 = pmul(q3_2, q3); q4_2 = pmul(q4, q4)
r1_7 = pmul(r1_6, r1); r1_9 = pmul(r1_5, r1_4)
r2_5 = pmul(r2_4, r2); r3_3 = pmul(r3_2, r3); r4_2 = pmul(r4, r4)
# a9 = sA[-(p1p8+p2p7+p3p6+p4p5) + p1^3p6/6 + p1^2p2p5/2 + p1^2p3p4/2
#          + p1p2^2p4/2 + p1p2p3^2/2 + p2^3p3/6 - p1^5p4/120
#          - p1^4p2p3/24 - p1^3p2^3/36 + p1^7p2/5040]
#      + cA[p9 - p1^2p7/2 - p1p2p6 - p1p3p5 - p1p4^2/2 - p2^2p5/2
#            - p2p3p4 - p3^3/6 + p1^4p5/24 + p1^3p2p4/6 + p1^3p3^2/12
#            + p1^2p2^2p3/4 + p1p2^4/24 - p1^6p3/720 - p1^5p2^2/240
#            + p1^9/362880]
a9 = padd(
    pscale(p9, cosA),
    pscale(pmul(p1, p8), -sinA),
    pscale(pmul(p2, p7), -sinA),
    pscale(pmul(p3, p6), -sinA),
    pscale(pmul(p4, p5), -sinA),
    pscale(pmul(p1_3, p6), sinA / 6),
    pscale(pmul(p1_2, pmul(p2, p5)), sinA * half),
    pscale(pmul(p1_2, pmul(p3, p4)), sinA * half),
    pscale(pmul(p1, pmul(p2_2, p4)), sinA * half),
    pscale(pmul(p1, pmul(p2, p3_2)), sinA * half),
    pscale(pmul(p2_3, p3), sinA / 6),
    pscale(pmul(p1_5, p4), -sinA / 120),
    pscale(pmul(p1_4, pmul(p2, p3)), -sinA / 24),
    pscale(pmul(p1_3, p2_3), -sinA / 36),
    pscale(pmul(p1_7, p2), sinA / 5040),
    pscale(pmul(p1_2, p7), -cosA * half),
    pscale(pmul(pmul(p1, p2), p6), -cosA),
    pscale(pmul(pmul(p1, p3), p5), -cosA),
    pscale(pmul(p1, p4_2), -cosA * half),
    pscale(pmul(p2_2, p5), -cosA * half),
    pscale(pmul(pmul(p2, p3), p4), -cosA),
    pscale(p3_3, -cosA / 6),
    pscale(pmul(p1_4, p5), cosA / 24),
    pscale(pmul(p1_3, pmul(p2, p4)), cosA / 6),
    pscale(pmul(p1_3, p3_2), cosA / 12),
    pscale(pmul(p1_2, pmul(p2_2, p3)), cosA / 4),
    pscale(pmul(p1, p2_4), cosA / 24),
    pscale(pmul(p1_6, p3), -cosA / 720),
    pscale(pmul(p1_5, p2_2), -cosA / 240),
    pscale(p1_9, cosA / 362880))
b9 = padd(
    pscale(q9, cosB),
    pscale(pmul(q1, q8), -sinB),
    pscale(pmul(q2, q7), -sinB),
    pscale(pmul(q3, q6), -sinB),
    pscale(pmul(q4, q5), -sinB),
    pscale(pmul(q1_3, q6), sinB / 6),
    pscale(pmul(q1_2, pmul(q2, q5)), sinB * half),
    pscale(pmul(q1_2, pmul(q3, q4)), sinB * half),
    pscale(pmul(q1, pmul(q2_2, q4)), sinB * half),
    pscale(pmul(q1, pmul(q2, q3_2)), sinB * half),
    pscale(pmul(q2_3, q3), sinB / 6),
    pscale(pmul(q1_5, q4), -sinB / 120),
    pscale(pmul(q1_4, pmul(q2, q3)), -sinB / 24),
    pscale(pmul(q1_3, q2_3), -sinB / 36),
    pscale(pmul(q1_7, q2), sinB / 5040),
    pscale(pmul(q1_2, q7), -cosB * half),
    pscale(pmul(pmul(q1, q2), q6), -cosB),
    pscale(pmul(pmul(q1, q3), q5), -cosB),
    pscale(pmul(q1, q4_2), -cosB * half),
    pscale(pmul(q2_2, q5), -cosB * half),
    pscale(pmul(pmul(q2, q3), q4), -cosB),
    pscale(q3_3, -cosB / 6),
    pscale(pmul(q1_4, q5), cosB / 24),
    pscale(pmul(q1_3, pmul(q2, q4)), cosB / 6),
    pscale(pmul(q1_3, q3_2), cosB / 12),
    pscale(pmul(q1_2, pmul(q2_2, q3)), cosB / 4),
    pscale(pmul(q1, q2_4), cosB / 24),
    pscale(pmul(q1_6, q3), -cosB / 720),
    pscale(pmul(q1_5, q2_2), -cosB / 240),
    pscale(q1_9, cosB / 362880))
# cos(2u-pi/4) j^-9 coeff = [cos R + sin R]_9:
#   r9 - r1r8 - r2r7 - r3r6 - r4r5 - r1^2r7/2 - r1r2r6 - r1r3r5
#   - r1r4^2/2 - r2^2r5/2 - r2r3r4 - r3^3/6 + r1^3r6/6
#   + r1^2r2r5/2 + r1^2r3r4/2 + r1r2^2r4/2 + r1r2r3^2/2 + r2^3r3/6
#   + r1^4r5/24 + r1^3r2r4/6 + r1^3r3^2/12 + r1^2r2^2r3/4 + r1r2^4/24
#   - r1^5r4/120 - r1^4r2r3/24 - r1^3r2^3/36 - r1^6r3/720
#   - r1^5r2^2/240 + r1^7r2/5040 + r1^9/362880
cos9 = padd(
    r9,
    pscale(pmul(r1, r8), -1),
    pscale(pmul(r2, r7), -1),
    pscale(pmul(r3, r6), -1),
    pscale(pmul(r4, r5), -1),
    pscale(pmul(r1_2, r7), -half),
    pscale(pmul(pmul(r1, r2), r6), -1),
    pscale(pmul(pmul(r1, r3), r5), -1),
    pscale(pmul(r1, r4_2), -half),
    pscale(pmul(r2_2, r5), -half),
    pscale(pmul(pmul(r2, r3), r4), -1),
    pscale(r3_3, -D(1) / 6),
    pscale(pmul(r1_3, r6), D(1) / 6),
    pscale(pmul(r1_2, pmul(r2, r5)), half),
    pscale(pmul(r1_2, pmul(r3, r4)), half),
    pscale(pmul(r1, pmul(r2_2, r4)), half),
    pscale(pmul(r1, pmul(r2, r3_2)), half),
    pscale(pmul(r2_3, r3), D(1) / 6),
    pscale(pmul(r1_4, r5), D(1) / 24),
    pscale(pmul(r1_3, pmul(r2, r4)), D(1) / 6),
    pscale(pmul(r1_3, r3_2), D(1) / 12),
    pscale(pmul(r1_2, pmul(r2_2, r3)), D(1) / 4),
    pscale(pmul(r1, r2_4), D(1) / 24),
    pscale(pmul(r1_5, r4), -D(1) / 120),
    pscale(pmul(r1_4, pmul(r2, r3)), -D(1) / 24),
    pscale(pmul(r1_3, r2_3), -D(1) / 36),
    pscale(pmul(r1_6, r3), -D(1) / 720),
    pscale(pmul(r1_5, r2_2), -D(1) / 240),
    pscale(pmul(r1_7, r2), D(1) / 5040),
    pscale(r1_9, D(1) / 362880))
R_poly = padd(pscale(cos9, SQ2 * half),
              pscale(padd(pmul(const(sinA), b9), pmul(a1, b8),
                          pmul(a2, b7), pmul(a3, b6), pmul(a4, b5),
                          pmul(a5, b4), pmul(a6, b3), pmul(a7, b2),
                          pmul(a8, b1), pscale(a9, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)''')

# ---- 3) e9 computation after D7 = -E8 ----
rep('''      + Pc0 * D1 + Q0) / Gp
D7 = -E8
''',
'''      + Pc0 * D1 + Q0) / Gp
D7 = -E8
# ---------- ninth order: e9 = -d8 (j^-9 coefficient comparison) ----------
#   G'd8 + H'd7 + H''(d1d6+d2d5+d3d4) + K'd6 + K''(d1d5+d2d4+d3^2/2)
#   + K3rd(d1^2d4/2+d1d2d3+d2^3/6) + L'd5 + L''(d1d4+d2d3)
#   + L3rd(d1^2d3+d1d2^2)/2 + L4th d1^3d2/6 + M'd4 + M''(d1d3+d2^2/2)
#   + M3rd d1^2d2/2 + M4th d1^4/24 + N'd3 + N''d1d2 + N3rd d1^3/6
#   + P'd2 + P''d1^2/2 + Q'd1 + R0 = 0
#   (L^(5) term is absent: L is degree 4 in b, so L^(5) = 0 identically)
R0 = peval(R_poly, B0)
Mbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(M_poly)))), B0)  # d4M/db4 at b0
Nbbb0 = peval(pderiv(pderiv(pderiv(N_poly))), B0)          # d3N/db3 at b0
Pbb0 = peval(pderiv(pderiv(P_poly)), B0)                   # d2P/db2 at b0
Qb0 = peval(pderiv(Q_poly), B0)                            # dQ/db at b0
Mcccc0 = Mbbbb0 / (ALPHA ** 4)                             # M4th(c0) = M_bbbb/alpha^4
Nccc0 = -Nbbb0 / (ALPHA * ALPHA * ALPHA)                   # N3rd(c0)
Pcc0 = Pbb0 / (ALPHA * ALPHA)                              # P''(c0)
Qc0 = Qb0 * (D(-1) / ALPHA)                                # Q'(c0)
E9 = (Hc0 * D7 + Hcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
      + Kc0 * D6 + Kcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
      + Kccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                 + D2 * D2 * D2 / 6)
      + Lc0 * D5 + Lcc0 * (D1 * D4 + D2 * D3)
      + Lccc0 * (D1 * D1 * D3 + D1 * D2 * D2) * half
      + Lcccc0 * D1 * D1 * D1 * D2 / 6
      + Mc0 * D4 + Mcc0 * (D1 * D3 + D2 * D2 * half)
      + Mccc0 * D1 * D1 * D2 * half
      + Mcccc0 * D1 * D1 * D1 * D1 / 24
      + Nc0 * D3 + Ncc0 * D1 * D2 + Nccc0 * D1 * D1 * D1 / 6
      + Pc0 * D2 + Pcc0 * D1 * D1 * half
      + Qc0 * D1 + R0) / Gp
D8 = -E9
''')

# ---- 4) K2767 regression constants ----
rep('''K2766_E7 = D("-9.4721275002799825549678590604182858140600946926051242")
''',
'''K2766_E7 = D("-9.4721275002799825549678590604182858140600946926051242")
# K2767 published 60-digit regression targets (outputs/e8eighth-run1.txt)
K2767_Q0 = D("-3.9403035055279107996743394813511484931381374485503005")
K2767_Lcccc0 = D("0.02499893549435634396925982792781542416661088799164149")
K2767_Mccc0 = D("-0.3192282414072648767644707382445369729600998400675991")
K2767_Ncc0 = D("0.40442150076835645166116007868179036512288240917836083")
K2767_Pc0 = D("1.18466494102686741322357835706309674612850283233600726")
K2767_E8 = D("17.3258085787445917024710473426541159195191519249943892")
''')

# ---- 5) GHKLM closed path: add X9/Y9/R ----
rep('''    return G, H, K, L, M, N, P, Q
''',
'''    p9v = TAU * (b ** 9 + 2 * b ** 8)
    q9v = TAU * (b ** 9 + b ** 8 * half)
    r9v = 2 * TAU * b ** 8
    X9 = sinA * (-(p1v * p8v + p2v * p7v + p3v * p6v + p4v * p5v)
                 + p1v ** 3 * p6v / 6 + p1v ** 2 * p2v * p5v / 2
                 + p1v ** 2 * p3v * p4v / 2 + p1v * p2v ** 2 * p4v / 2
                 + p1v * p2v * p3v ** 2 / 2 + p2v ** 3 * p3v / 6
                 - p1v ** 5 * p4v / 120 - p1v ** 4 * p2v * p3v / 24
                 - p1v ** 3 * p2v ** 3 / 36 + p1v ** 7 * p2v / 5040) \\
        + cosA * (p9v - p1v ** 2 * p7v / 2 - p1v * p2v * p6v
                  - p1v * p3v * p5v - p1v * p4v ** 2 / 2
                  - p2v ** 2 * p5v / 2 - p2v * p3v * p4v
                  - p3v ** 3 / 6 + p1v ** 4 * p5v / 24
                  + p1v ** 3 * p2v * p4v / 6 + p1v ** 3 * p3v ** 2 / 12
                  + p1v ** 2 * p2v ** 2 * p3v / 4 + p1v * p2v ** 4 / 24
                  - p1v ** 6 * p3v / 720 - p1v ** 5 * p2v ** 2 / 240
                  + p1v ** 9 / 362880)
    Y9 = sinB * (-(q1v * q8v + q2v * q7v + q3v * q6v + q4v * q5v)
                 + q1v ** 3 * q6v / 6 + q1v ** 2 * q2v * q5v / 2
                 + q1v ** 2 * q3v * q4v / 2 + q1v * q2v ** 2 * q4v / 2
                 + q1v * q2v * q3v ** 2 / 2 + q2v ** 3 * q3v / 6
                 - q1v ** 5 * q4v / 120 - q1v ** 4 * q2v * q3v / 24
                 - q1v ** 3 * q2v ** 3 / 36 + q1v ** 7 * q2v / 5040) \\
        + cosB * (q9v - q1v ** 2 * q7v / 2 - q1v * q2v * q6v
                  - q1v * q3v * q5v - q1v * q4v ** 2 / 2
                  - q2v ** 2 * q5v / 2 - q2v * q3v * q4v
                  - q3v ** 3 / 6 + q1v ** 4 * q5v / 24
                  + q1v ** 3 * q2v * q4v / 6 + q1v ** 3 * q3v ** 2 / 12
                  + q1v ** 2 * q2v ** 2 * q3v / 4 + q1v * q2v ** 4 / 24
                  - q1v ** 6 * q3v / 720 - q1v ** 5 * q2v ** 2 / 240
                  + q1v ** 9 / 362880)
    R = SQ2 * half * (r9v - r1v * r8v - r2v * r7v - r3v * r6v
                      - r4v * r5v - r1v ** 2 * r7v / 2 - r1v * r2v * r6v
                      - r1v * r3v * r5v - r1v * r4v ** 2 / 2
                      - r2v ** 2 * r5v / 2 - r2v * r3v * r4v
                      - r3v ** 3 / 6 + r1v ** 3 * r6v / 6
                      + r1v ** 2 * r2v * r5v / 2 + r1v ** 2 * r3v * r4v / 2
                      + r1v * r2v ** 2 * r4v / 2 + r1v * r2v * r3v ** 2 / 2
                      + r2v ** 3 * r3v / 6 + r1v ** 4 * r5v / 24
                      + r1v ** 3 * r2v * r4v / 6 + r1v ** 3 * r3v ** 2 / 12
                      + r1v ** 2 * r2v ** 2 * r3v / 4 + r1v * r2v ** 4 / 24
                      - r1v ** 5 * r4v / 120 - r1v ** 4 * r2v * r3v / 24
                      - r1v ** 3 * r2v ** 3 / 36 - r1v ** 6 * r3v / 720
                      - r1v ** 5 * r2v ** 2 / 240 + r1v ** 7 * r2v / 5040
                      + r1v ** 9 / 362880) \\
        + 2 * (sinA * Y9 + X1 * Y8 + X2 * Y7 + X3 * Y6 + X4 * Y5
               + X5 * Y4 + X6 * Y3 + X7 * Y2 + X8 * Y1 + X9 * sinB)
    return G, H, K, L, M, N, P, Q, R
''')

# ---- 6) two-path call site ----
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b))
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        d4 = abs(Lf - Lp_)
        d5 = abs(Mf - Mp_)
        d6 = abs(Nf - Np_)
        d7 = abs(Pf - Pp_)
        d8 = abs(Qf - Qp_)
        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}"
          f" |L diff|={d4:.1E} |M diff|={d5:.1E} |N diff|={d6:.1E}"
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E}")''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b))
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        d4 = abs(Lf - Lp_)
        d5 = abs(Mf - Mp_)
        d6 = abs(Nf - Np_)
        d7 = abs(Pf - Pp_)
        d8 = abs(Qf - Qp_)
        d9 = abs(Rf - Rp_)
        # relative two-path: 9th-order coeff values reach O(200) at b0-1,
        # so absolute prec-62 roundoff ~4e-58 there; compare relative.
        def rdiff(dv, cv):
            m = abs(cv)
            if m > 1:
                return dv / m
            return dv
        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf)) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}"
          f" |L diff|={d4:.1E} |M diff|={d5:.1E} |N diff|={d6:.1E}"
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E} |R reldiff|={rdiff(d9, Rf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..Q at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..R at b0, b0+-1):")')

# ---- 7) regression list ----
rep('''           ("P(c0)", P0, K2766_P0), ("L3rd(c0)", Lccc0, K2766_Lccc0),
           ("M''(c0)", Mcc0, K2766_Mcc0), ("N'(c0)", Nc0, K2766_Nc0),
           ("e7", E7, K2766_E7)]''',
'''           ("P(c0)", P0, K2766_P0), ("L3rd(c0)", Lccc0, K2766_Lccc0),
           ("M''(c0)", Mcc0, K2766_Mcc0), ("N'(c0)", Nc0, K2766_Nc0),
           ("e7", E7, K2766_E7),
           ("Q(c0)", Q0, K2767_Q0), ("L4th(c0)", Lcccc0, K2767_Lcccc0),
           ("M3rd(c0)", Mccc0, K2767_Mccc0), ("N''(c0)", Ncc0, K2767_Ncc0),
           ("P'(c0)", Pc0, K2767_Pc0), ("e8", E8, K2767_E8)]''')
rep('P("(2) regression vs K2764+K2765+K2766 published 60-digit values:")',
    'P("(2) regression vs K2764+K2765+K2766+K2767 published 60-digit values:")')
rep("P(f\"    K2764+K2765+K2766 regression: {'PASS' if allok else 'FAIL'}\")",
    "P(f\"    K2764+K2765+K2766+K2767 regression: {'PASS' if allok else 'FAIL'}\")")

# ---- 8) residual call sites (3x) + R10 ----
rep('''            G, H, K, L, M, N, Pv, Qv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5)) * j ** 6''',
'''            G, H, K, L, M, N, Pv, Qv, Rv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5)) * j ** 6''')
rep('''            G, H, K, L, M, N, Pv, Qv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6)) * j ** 7''',
'''            G, H, K, L, M, N, Pv, Qv, Rv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6)) * j ** 7''')
rep('''            G, H, K, L, M, N, Pv, Qv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)) * j ** 8''',
'''            G, H, K, L, M, N, Pv, Qv, Rv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)) * j ** 8''')
rep('''            G, H, K, L, M, N, Pv, Qv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8)) * j ** 9''',
'''            G, H, K, L, M, N, Pv, Qv, Rv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8)) * j ** 9''')

rep('''            P(f"    j={j} c=c0{dc:+d}: R9 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R9 = {float(R):+.6e}")
    P("")
    P("(3e) ninth-order residual R10 = (T_lo - ... - R/j^9)*j^10 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9)) * j ** 10
            P(f"    j={j} c=c0{dc:+d}: R10 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---- 9) e9 section after (4d) ----
rep('''    P(f"    K2766 recorded: e8 ~= +17.3258 (10-point COMPUTED, prec=90 probe)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6:")''',
'''    P(f"    K2766 recorded: e8 ~= +17.3258 (10-point COMPUTED, prec=90 probe)")
    P("")
    P("(4e) closed-form e9:")
    P(f"    R(c0)    = {str(R0)[:55]}")
    P(f"    M4th(c0) = {str(Mcccc0)[:55]}   (= M_bbbb(b0)/alpha^4)")
    P(f"    N3rd(c0) = {str(Nccc0)[:55]}   (= -N_bbb(b0)/alpha^3)")
    P(f"    P''(c0)  = {str(Pcc0)[:55]}   (= P_bb(b0)/alpha^2)")
    P(f"    Q'(c0)   = {str(Qc0)[:55]}   (= -Q_b(b0)/alpha)")
    P("    L5th(c0) = 0 identically (L is degree 4 in b)")
    P("    e9 = (-H'(c0)*e8 + H''(c0)*(gamma*e7+delta*e6+e4*e5) - K'(c0)*e7"
      " + K''(c0)*(gamma*e6+delta*e5+e4^2/2) + K3rd(c0)*(-gamma^2*e5/2"
      " - gamma*delta*e4 - delta^3/6) - L'(c0)*e6 + L''(c0)*(gamma*e5+delta*e4)"
      " + L3rd(c0)*(-gamma^2*e4-gamma*delta^2)/2 + L4th(c0)*gamma^3*delta/6"
      " - M'(c0)*e5 + M''(c0)*(gamma*e4+delta^2/2) - M3rd(c0)*gamma^2*delta/2"
      " + M4th(c0)*gamma^4/24 - N'(c0)*e4 + N''(c0)*gamma*delta"
      " - N3rd(c0)*gamma^3/6 - P'(c0)*delta + P''(c0)*gamma^2/2"
      " - Q'(c0)*gamma + R(c0))/G'(c0)")
    P(f"       = {str(E9)[:55]}")
    P(f"       = {float(E9):.12f}")
    P(f"    K2767 recorded: e9 ~= -32.4509 (9-point COMPUTED, prec=90 probe)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7:")''')

# ---- 10) Newton loop: e9_j (vs closed form) + e10_j ----
rep('''        e9j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
               - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)) * j ** 7
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e7_j = {float(e7j):+.4f}  e8_j = {float(e8j):+.4f}"
          f"  e9_j = {float(e9j):+.2f}")''',
'''        e9j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
               - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)) * j ** 7
        e10j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7)) * j ** 8
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e8_j = {float(e8j):+.4f}  e9_j = {float(e9j):+.4f}"
          f"  e10_j = {float(e10j):+.2f}")''')

# ---- 11) SUMMARY ----
rep('''    P(f"SUMMARY: e8 = {str(E8)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + O(j^-8),")
    P(f"  d7 = -e8 = {float(D7):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + O(j^-7)  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e9 = {str(E9)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + O(j^-9),")
    P(f"  d8 = -e9 = {float(D8):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + O(j^-8)  [PROVED-level derivation, 60-digit]")''')

# ---- 10) doc-only corrigendum inherited from e8eighth.py print string ----
# The K2767 corrigendum (commit e744b3188d) fixed the doc typo in the K item,
# but e8eighth.py's *print string* for the e8 formula still shows
# (-gamma^2*e4+gamma*delta^2)/2; the correct expansion is
# (-gamma^2*e4-gamma*delta^2)/2 (d1*d2^2 = (-gamma)(-delta)^2 = -gamma*delta^2).
# The E8 *computation* was always correct (all values verified).  Patch the
# generated e9ninth.py so its output shows the corrected formula text.
rep('''+ K3rd(c0)*(-gamma^2*e4+gamma*delta^2)/2''',
    '''+ K3rd(c0)*(-gamma^2*e4-gamma*delta^2)/2''')

open('/home/user/work/e5kit/e9ninth.py', 'w').write(src)
print('e9ninth.py written,', len(src), 'bytes')
