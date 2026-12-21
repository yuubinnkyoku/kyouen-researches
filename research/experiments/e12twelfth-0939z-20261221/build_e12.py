#!/usr/bin/env python3
# Build e12twelfth.py from e11eleventh.py (twelfth-order extension).
# Same composition-table discipline (K2768 lesson); n = 12, p(12) = 77.
# K2771 lesson applied: the DISPLAY formula sign is machine-checkable via
# the (-1)^r rule (r = number of D factors); dbg_eq12 keeps the literal
# re-code mandatory (it caught the M5 sign bug at e11).
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e11eleventh.py').read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, f'anchor x{src.count(old)}: {old[:70]!r}'
    src = src.replace(old, new)

def chain(n):
    return 'pmul(VAR, ' * (n - 2) + 'pmul(VAR, VAR)' + ')' * (n - 2)

# ---------- composition table (n = 12) ----------
def multisets(n, m):
    out = []
    def rec(start, remaining, parts):
        if len(parts) == m - 1:
            if remaining >= start:
                out.append(tuple(parts) + (remaining,))
            return
        hi = remaining // (m - len(parts))
        for p in range(start, hi + 1):
            rec(p, remaining - p, parts + [p])
    rec(1, n, [])
    return out

def perm_count(ms):
    c = 1
    for v in set(ms):
        c *= factorial(ms.count(v))
    return factorial(len(ms)) // c

def coef(ms):
    return Fraction(perm_count(ms), factorial(len(ms)))

def groups_of(ms):
    g = {}
    for v in ms:
        g[v] = g.get(v, 0) + 1
    return sorted(g.items())

def term_poly(ms, pfx):
    names = [f'{pfx}{v}' if c == 1 else f'{pfx}{v}_{c}' for v, c in groups_of(ms)]
    expr = names[-1]
    for nm in reversed(names[:-1]):
        expr = f'pmul({nm}, {expr})'
    return expr

def term_val(ms, pfx):
    return ' * '.join(f'{pfx}{v}v' if c == 1 else f'{pfx}{v}v ** {c}'
                      for v, c in groups_of(ms))

def frac_str(fr):
    if fr.denominator == 1:
        return f'D({fr.numerator})'
    return f'D({fr.numerator}) / D({fr.denominator})'

def sign_cos(m):   # (-1)^(m/2) for even m
    return -1 if (m // 2) % 2 == 1 else 1

def sign_sin(m):    # (-1)^((m-1)/2) for odd m
    return -1 if ((m - 1) // 2) % 2 == 1 else 1

N_ORDER = 12

def cos_terms(pfx, kind):
    """list of (coef Fraction incl sign, term) for the [cos X]_12 part (m even)."""
    out = []
    for m in (2, 4, 6, 8, 10, 12):
        for ms in multisets(N_ORDER, m):
            out.append((coef(ms) * sign_cos(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def sin_terms(pfx, kind):
    """list for the [sin X]_12 part (m odd), excluding the m=1 linear term."""
    out = []
    for m in (3, 5, 7, 9, 11):
        for ms in multisets(N_ORDER, m):
            out.append((coef(ms) * sign_sin(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def gen_ab(name, pfx, sT, cT):
    lines = [f'{name} = padd(']
    lines.append(f'    pscale({pfx}{N_ORDER}, {cT}),   # [sin X]_12 m=1')
    for c, t in cos_terms(pfx, 'poly'):
        lines.append(f'    pscale({t}, {sT} * {frac_str(c)}),')
    for c, t in sin_terms(pfx, 'poly'):
        lines.append(f'    pscale({t}, {cT} * {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_cos12():
    lines = ['cos12 = padd(']
    lines.append('    r12,   # [sin R]_12 m=1')
    for c, t in cos_terms('r', 'poly'):
        lines.append(f'    pscale({t}, {frac_str(c)}),')
    for c, t in sin_terms('r', 'poly'):
        lines.append(f'    pscale({t}, {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_xy(name, pfx, sT, cT):
    lines = [f'    {name} = {sT} * (']
    ct = cos_terms(pfx, 'val')
    for i, (c, t) in enumerate(ct):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(ct) - 1 else ''))
    lines.append(f'        ) \\')
    lines.append(f'        + {cT} * (')
    lines.append(f'        {pfx}{N_ORDER}v \\')
    st = sin_terms(pfx, 'val')
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

def gen_w12_val():
    lines = ['        (']
    ct = cos_terms('r', 'val')
    for i, (c, t) in enumerate(ct):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(ct) - 1 else ''))
    lines.append('        ) \\')
    lines.append('        + (')
    lines.append('        r12v \\')
    st = sin_terms('r', 'val')
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

# selftest: composition table must reproduce known fingerprints
assert coef((1, 1, 1, 2, 2, 2)) == Fraction(1, 36)   # K2768 lesson
assert coef((1,) * 10) == Fraction(1, 3628800)
assert coef((1,) * 11) == Fraction(1, 39916800)
assert sum(len(multisets(11, m)) for m in range(1, 12)) == 56  # p(11)
# n = 12 fingerprints
assert sum(len(multisets(12, m)) for m in range(1, 13)) == 77  # p(12)
assert coef((1,) * 12) == Fraction(1, 479001600)               # 1/12!
assert coef((2,) * 6) == Fraction(1, 720)                      # (2^6): 1/6!
assert coef((6, 6)) == Fraction(1, 2)
assert coef((3, 3, 3, 3)) == Fraction(1, 24)
assert coef((4, 4, 4)) == Fraction(1, 6)
assert coef((1,) * 10 + (2,)) == Fraction(11, 39916800)         # 11/11!
assert sign_cos(12) == 1 and sign_sin(11) == -1 and sign_cos(10) == -1
print('composition selftest OK (n=12, p(12)=77)')

# ---------- 1) header ----------
rep('''# e11eleventh.py - closed form of the eleventh-order crossing constant e11
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d10/j^10 + O(j^-11),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e10/j^8 + e11/j^9 + O(j^-10)
# (K2769 next-task 1: e11 ~= -120.0647 (prec130 3-point flat; K2770
#  Newton-extracted -120.06473(4)); closed form derived and 60-digit
#  verified here.)
# Extends e10tenth.py (K2769 kit: e10 closed form) to eleventh order.
# NOTE 1: M^(6)(c0) = 0 identically (M is degree 5 in b), so the j^-11
#  equation has no M 6th-derivative term even though n - pos = 6 at
#  pos = 5 would allow r = 6.
# NOTE 2: N^(5)(c0) is ALIVE for the first time (N is degree 6 in b;
#  n - pos = 5 at pos = 6 allows r = 5: N^(5)(c0) d1^5/120).
# NOTE 3: the 11th-order Taylor-composition coefficients (a11/b11/cos11,
#  X11/Y11/T) are machine-generated from a composition table by
#  build_e11.py (K2768 1/36-vs-1/12 lesson); dbg_a11.py re-derives them
#  independently by float64 truncated-series multiplication.''',
'''# e12twelfth.py - closed form of the twelfth-order crossing constant e12
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d11/j^11 + O(j^-12),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e11/j^9 + e12/j^10 + O(j^-11)
# (K2771 next-task 1: e12 ~= +235.7400 (prec130 4-point flat e12_j);
#  closed form derived and 60-digit verified here.)
# Extends e11eleventh.py (K2771 kit: e11 closed form) to twelfth order.
# NOTE 1: N^(6)(c0) is ALIVE for the first time (N is degree 6 in b;
#  n - pos = 6 at pos = 6 allows r = 6: N^(6)(c0) d1^6/720).
# NOTE 2: P^(5)(c0) is also first-alive (P degree 7, n - pos = 5 at
#  pos = 7); Q4th, R3rd, S'', T' all alive per the degree rule.
# NOTE 3: the 12th-order Taylor-composition coefficients (a12/b12/cos12,
#  X12/Y12/U) are machine-generated from a composition table by
#  build_e12.py (K2768 1/36-vs-1/12 lesson); dbg_a12.py re-derives them
#  independently by float64 truncated-series multiplication.''')

# ---------- 2) twelfth-order block before B0 ----------
twelfth = '''
# ---------- twelfth order (for e12) ----------
p12 = padd(pmul(pscale(VAR, TAU), ''' + chain(11) + '''),   # tau(b^12+2b^11)
          pscale(''' + chain(11) + ''', 2 * TAU))
q12 = padd(pmul(pscale(VAR, TAU), ''' + chain(11) + '''),   # tau(b^12+b^11/2)
          pscale(''' + chain(11) + ''', TAU * half))
r12 = pscale(''' + chain(11) + ''', 2 * TAU)        # 2 tau b^11
# additional named power polys (12th order needs p6^2, p4^3, p3^4, p2^6,
# p1^12; all others already exist)
p6_2 = pmul(p6, p6); p4_3 = pmul(p4_2, p4); p3_4 = pmul(p3_3, p3)
p2_6 = pmul(p2_5, p2); p1_12 = pmul(p1_11, p1)
q6_2 = pmul(q6, q6); q4_3 = pmul(q4_2, q4); q3_4 = pmul(q3_3, q3)
q2_6 = pmul(q2_5, q2); q1_12 = pmul(q1_11, q1)
r6_2 = pmul(r6, r6); r4_3 = pmul(r4_2, r4); r3_4 = pmul(r3_3, r3)
r2_6 = pmul(r2_5, r2); r1_12 = pmul(r1_11, r1)
# a12/b12/cos12 machine-generated from the composition table
# (multiset coefficient = perms/m!; [sin X]_12 = sum_{m odd}
# (-1)^((m-1)/2)[X^m]_12/m!, [cos X]_12 = sum_{m even} (-1)^(m/2)[X^m]_12/m!):
''' + gen_ab('a12', 'p', 'sinA', 'cosA') + '''
''' + gen_ab('b12', 'q', 'sinB', 'cosB') + '''
''' + gen_cos12() + '''
U_poly = padd(pscale(cos12, SQ2 * half),
              pscale(padd(pmul(const(sinA), b12), pmul(a1, b11),
                          pmul(a2, b10), pmul(a3, b9), pmul(a4, b8),
                          pmul(a5, b7), pmul(a6, b6), pmul(a7, b5),
                          pmul(a8, b4), pmul(a9, b3), pmul(a10, b2),
                          pmul(a11, b1),
                          pscale(a12, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', twelfth)

# ---------- 3) e12 computation after D10 = -E11 ----------
rep('''D10 = -E11

# K2764 published''',
'''D10 = -E11
# ---------- twelfth order: e12 = -d11 (j^-12 coefficient comparison) ----------
#   G'd11
#   + H'd10 + H''(d1d9+d2d8+d3d7+d4d6+d5^2/2)
#   + K'd9 + K''(d1d8+d2d7+d3d6+d4d5)
#   + K3rd(d1^2d7/2+d1d2d6+d1d3d5+d1d4^2/2+d2^2d5+d2d3d4+d3^3/6)
#   + L'd8 + L''(d1d7+d2d6+d3d5+d4^2/2)
#   + L3rd(d1^2d6/2+d1d2d5+d1d3d4+d2^2d4/2+d2d3^2/2)
#   + L4th(d1^3d5/6+d1^2d2d4/2+d1^2d3^2/4+d1d2^2d3/2+d2^4/24)
#   + M'd7 + M''(d1d6+d2d5+d3d4)
#   + M3rd(d1^2d5/2+d1d2d4+d1d3^2/2+d2^2d3/2)
#   + M4th(d1^3d4/6+d1^2d2d3/2+d1d2^3/6)
#   + M5th(d1^4d3/24+d1^3d2^2/12)
#   + N'd6 + N''(d1d5+d2d4+d3^2/2) + N3rd(d1^2d4/2+d1d2d3+d2^3/6)
#   + N4th(d1^3d3/6+d1^2d2^2/4) + N5th d1^4d2/24 + N6th d1^6/720
#   + P'd5 + P''(d1d4+d2d3) + P3rd(d1^2d3/2+d1d2^2/2)
#   + P4th d1^3d2/6 + P5th d1^5/120
#   + Q'd4 + Q''(d1d3+d2^2/2) + Q3rd d1^2d2/2 + Q4th d1^4/24
#   + R'd3 + R'' d1d2 + R3rd d1^3/6
#   + S'd2 + S'' d1^2/2 + T'd1 + U0 = 0
#   (N^(6) alive for the first time: N is degree 6 in b, n - pos = 6 at
#    pos = 6 allows r = 6.  P^(5) also first-alive: P degree 7.)
Tb0 = peval(pderiv(T_poly), B0)                                      # dT/db
Sbb0 = peval(pderiv(pderiv(S_poly)), B0)                             # d2S/db2
Rbbb0 = peval(pderiv(pderiv(pderiv(R_poly))), B0)                    # d3R/db3
Qbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(Q_poly)))), B0)          # d4Q/db4
Pbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(P_poly))))), B0)  # d5P/db5
Nbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(N_poly)))))), B0)  # d6N/db6
U0 = peval(U_poly, B0)
Tc0 = Tb0 * (D(-1) / ALPHA)                # T'(c0)   = -T_b/alpha
Scc0 = Sbb0 / (ALPHA * ALPHA)              # S''(c0)  = S_bb/alpha^2
Rccc0 = -Rbbb0 / (ALPHA * ALPHA * ALPHA)   # R3rd(c0) = -R_bbb/alpha^3
Qcccc0 = Qbbbb0 / (ALPHA ** 4)            # Q4th(c0) = Q_bbbb/alpha^4
Pccccc0 = -Pbbbbb0 / (ALPHA ** 5)          # P5th(c0) = -P_bbbbb/alpha^5
Ncccccc0 = Nbbbbbb0 / (ALPHA ** 6)         # N6th(c0) = N_bbbbbb/alpha^6
E12 = (Hc0 * D10
       + Hcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 * D5 * half)
       + Kc0 * D9 + Kcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Kccc0 * (D1 * D1 * D7 * half + D1 * D2 * D6
                  + D1 * D3 * D5 + D1 * D4 * D4 * half
                  + D2 * D2 * D5 * half + D2 * D3 * D4 + D3 * D3 * D3 / 6)
       + Lc0 * D8 + Lcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 * D4 * half)
       + Lccc0 * (D1 * D1 * D6 * half + D1 * D2 * D5
                  + D1 * D3 * D4 + D2 * D2 * D4 * half
                  + D2 * D3 * D3 * half)
       + Lcccc0 * (D1 * D1 * D1 * D5 / 6 + D1 * D1 * D2 * D4 / 2
                   + D1 * D1 * D3 * D3 / 4 + D1 * D2 * D2 * D3 / 2
                   + D2 * D2 * D2 * D2 / 24)
       + Mc0 * D7 + Mcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Mccc0 * (D1 * D1 * D5 * half + D1 * D2 * D4
                  + D1 * D3 * D3 * half + D2 * D2 * D3 * half)
       + Mcccc0 * (D1 * D1 * D1 * D4 / 6 + D1 * D1 * D2 * D3 / 2
                   + D1 * D2 * D2 * D2 / 6)
       + Mccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 * D2 / 12)
       + Nc0 * D6 + Ncc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Nccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                  + D2 * D2 * D2 / 6)
       + Ncccc0 * (D1 * D1 * D1 * D3 / 6 + D1 * D1 * D2 * D2 / 4)
       + Nccccc0 * D1 ** 4 * D2 / 24
       + Ncccccc0 * D1 ** 6 / 720
       + Pc0 * D5 + Pcc0 * (D1 * D4 + D2 * D3)
       + Pccc0 * (D1 * D1 * D3 * half + D1 * D2 * D2 * half)
       + Pcccc0 * D1 * D1 * D1 * D2 / 6
       + Pccccc0 * D1 ** 5 / 120
       + Qc0 * D4 + Qcc0 * (D1 * D3 + D2 * D2 * half)
       + Qccc0 * D1 * D1 * D2 * half + Qcccc0 * D1 ** 4 / 24
       + Rc0 * D3 + Rcc0 * D1 * D2 + Rccc0 * D1 * D1 * D1 / 6
       + Sc0 * D2 + Scc0 * D1 * D1 * half
       + Tc0 * D1 + U0) / Gp
D11 = -E12

# K2764 published''')

# ---------- 4) K2771 regression constants ----------
rep('''K2769_E10 = D("61.9392982226351660779724101262132391415282797619140187")
''',
'''K2769_E10 = D("61.9392982226351660779724101262132391415282797619140187")
# K2771 published 60-digit regression targets (e11eleventh kit output)
K2771_T0 = D("15.5367360038642821971467887646997645001445579510324797")
K2771_Nccccc0 = D("0.20915500025962792669653086877535881106775636155198043")
K2771_Pcccc0 = D("-1.3401432559125737147069169221513649288421595439487125")
K2771_Qccc0 = D("1.66775135627528292170488010045783500490046583428885868")
K2771_Rcc0 = D("2.78815812818732204357156670852228873140357121563343486")
K2771_Sc0 = D("-10.649513607029547180160331206365616909036107776407910")
K2771_E11 = D("-120.06473735121168551858538816266609730416048102406263")
''')

# ---------- 5) GHKLM closed path: add X12/Y12/U ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T
''',
'''    p12v = TAU * (b ** 12 + 2 * b ** 11)
    q12v = TAU * (b ** 12 + b ** 11 * half)
    r12v = 2 * TAU * b ** 11
''' + gen_xy('X12', 'p', 'sinA', 'cosA') + '''
''' + gen_xy('Y12', 'q', 'sinB', 'cosB') + '''
    U = SQ2 * half * (
''' + gen_w12_val() + '''
        ) \\
        + 2 * (sinA * Y12 + X1 * Y11 + X2 * Y10 + X3 * Y9 + X4 * Y8
               + X5 * Y7 + X6 * Y6 + X7 * Y5 + X8 * Y4 + X9 * Y3
               + X10 * Y2 + X11 * Y1 + X12 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b))
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        d4 = abs(Lf - Lp_)
        d5 = abs(Mf - Mp_)
        d6 = abs(Nf - Np_)
        d7 = abs(Pf - Pp_)
        d8 = abs(Qf - Qp_)
        d9 = abs(Rf - Rp_)
        d10 = abs(Sf - Sp_)
        d11 = abs(Tf - Tp_)
        # relative two-path: 9th/10th/11th-order coeff values reach
        # O(200)/O(1e3)/O(2e4) at b0-1, so absolute prec-62 roundoff
        # ~4e-58 there; compare relative.
        def rdiff(dv, cv):
            m = abs(cv)
            if m > 1:
                return dv / m
            return dv
        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf)) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}"
          f" |L diff|={d4:.1E} |M diff|={d5:.1E} |N diff|={d6:.1E}"
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E} |R reldiff|={rdiff(d9, Rf):.1E}"
          f" |S reldiff|={rdiff(d10, Sf):.1E} |T reldiff|={rdiff(d11, Tf):.1E}")''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b))
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        d4 = abs(Lf - Lp_)
        d5 = abs(Mf - Mp_)
        d6 = abs(Nf - Np_)
        d7 = abs(Pf - Pp_)
        d8 = abs(Qf - Qp_)
        d9 = abs(Rf - Rp_)
        d10 = abs(Sf - Sp_)
        d11 = abs(Tf - Tp_)
        d12 = abs(Uf - Up_)
        # relative two-path: 9th..12th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5) at b0-1, so absolute prec-62
        # roundoff ~4e-58 there; compare relative.
        def rdiff(dv, cv):
            m = abs(cv)
            if m > 1:
                return dv / m
            return dv
        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf)) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}"
          f" |L diff|={d4:.1E} |M diff|={d5:.1E} |N diff|={d6:.1E}"
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E} |R reldiff|={rdiff(d9, Rf):.1E}"
          f" |S reldiff|={rdiff(d10, Sf):.1E} |T reldiff|={rdiff(d11, Tf):.1E}"
          f" |U reldiff|={rdiff(d12, Uf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..T at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..U at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("e10", E10, K2769_E10)]''',
'''           ("e10", E10, K2769_E10),
           ("T(c0)", T0, K2771_T0), ("N5th(c0)", Nccccc0, K2771_Nccccc0),
           ("P4th(c0)", Pcccc0, K2771_Pcccc0), ("Q3rd(c0)", Qccc0, K2771_Qccc0),
           ("R''(c0)", Rcc0, K2771_Rcc0), ("S'(c0)", Sc0, K2771_Sc0),
           ("e11", E11, K2771_E11)]''')
rep('P("(2) regression vs K2764+K2765+K2766+K2767+K2768+K2769 published 60-digit values:")',
    'P("(2) regression vs K2764..K2771 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (7x) + R13 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv = GHKLM(b)''', 7)
rep('''            P(f"    j={j} c=c0{dc:+d}: R12 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R12 = {float(R):+.6e}")
    P("")
    P("(3h) twelfth-order residual R13 = (T_lo - ... - U/j^12)*j^13 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12)) * j ** 13
            P(f"    j={j} c=c0{dc:+d}: R13 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) (4h) e12 section after (4g) ----------
rep('''    P(f"    K2769 recorded: e11 ~= -120.0647 (prec130 3-point flat;"
      " K2770 Newton -120.06473(4))")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9:")''',
'''    P(f"    K2769 recorded: e11 ~= -120.0647 (prec130 3-point flat;"
      " K2770 Newton -120.06473(4))")
    P("")
    P("(4h) closed-form e12:")
    P(f"    U(c0)    = {str(U0)[:55]}")
    P(f"    N6th(c0) = {str(Ncccccc0)[:55]}   (= N_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    P5th(c0) = {str(Pccccc0)[:55]}   (= -P_bbbbb(b0)/alpha^5)")
    P(f"    Q4th(c0) = {str(Qcccc0)[:55]}   (= Q_bbbb(b0)/alpha^4)")
    P(f"    R3rd(c0) = {str(Rccc0)[:55]}   (= -R_bbb(b0)/alpha^3)")
    P(f"    S''(c0)  = {str(Scc0)[:55]}   (= S_bb(b0)/alpha^2)")
    P(f"    T'(c0)   = {str(Tc0)[:55]}   (= -T_b(b0)/alpha)")
    P("    e12 = (-H'(c0)*e11 + H''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      " - K'(c0)*e10 + K''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      " + K3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2"
      " -delta^2*e6/2-delta*e4*e5-e4^3/6)"
      " - L'(c0)*e9 + L''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      " + L3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5"
      " -delta^2*e5/2-delta*e4^2/2)"
      " + L4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4"
      " +gamma*delta^2*e4/2+delta^4/24)"
      " - M'(c0)*e8 + M''(c0)*(gamma*e7+delta*e6+e4*e5)"
      " + M3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      " + M4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      " + M5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12)"
      " - N'(c0)*e7 + N''(c0)*(gamma*e6+delta*e5+e4^2/2)"
      " + N3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      " + N4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4)"
      " - N5th(c0)*gamma^4*delta/24 + N6th(c0)*gamma^6/720"
      " - P'(c0)*e6 + P''(c0)*(gamma*e5+delta*e4)"
      " - P3rd(c0)*(gamma^2*e4+gamma*delta^2)/2 + P4th(c0)*gamma^3*delta/6"
      " - P5th(c0)*gamma^5/120"
      " - Q'(c0)*e5 + Q''(c0)*(gamma*e4+delta^2/2) - Q3rd(c0)*gamma^2*delta/2"
      " + Q4th(c0)*gamma^4/24"
      " - R'(c0)*e4 + R''(c0)*gamma*delta - R3rd(c0)*gamma^3/6"
      " - S'(c0)*delta + S''(c0)*gamma^2/2 - T'(c0)*gamma"
      " + U(c0))/G'(c0)")
    P(f"       = {str(E12)[:55]}")
    P(f"       = {float(E12):.12f}")
    P(f"    K2771 recorded: e12 ~= +235.7400 (prec130 4-point flat e12_j)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10:")''')

# ---------- 10) Newton loop: add e13_j ----------
rep('''        e12j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)) * j ** 10
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e10_j = {float(e10j):+.4f}  e11_j = {float(e11j):+.4f}"
          f"  e12_j = {float(e12j):+.2f}")''',
'''        e12j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)) * j ** 10
        e13j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10)) * j ** 11
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e11_j = {float(e11j):+.4f}  e12_j = {float(e12j):+.4f}"
          f"  e13_j = {float(e13j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e11 = {str(E11)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + O(j^-11),")
    P(f"  d10 = -e11 = {float(D10):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + O(j^-10)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e12 = {str(E12)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11 + O(j^-12),")
    P(f"  d11 = -e12 = {float(D11):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + O(j^-11)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e12twelfth.py', 'w').write(src)
print('e12twelfth.py written,', len(src), 'bytes')
