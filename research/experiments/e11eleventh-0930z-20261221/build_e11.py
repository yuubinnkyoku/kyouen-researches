#!/usr/bin/env python3
# Build e11eleventh.py from e10tenth.py (eleventh-order extension).
# Same composition-table discipline as build_e10.py (K2768 lesson):
# a11/b11/cos11/X11/Y11/T_poly are machine-generated from ONE table
# (n = 11, p(11) = 56 partitions); independence via dbg_a11.py float64
# truncated-series multiplication (no partition table) and dbg_eq11.py
# prec130 rest method + Newton end-to-end.
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e10tenth.py').read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, f'anchor x{src.count(old)}: {old[:70]!r}'
    src = src.replace(old, new)

def chain(n):
    return 'pmul(VAR, ' * (n - 2) + 'pmul(VAR, VAR)' + ')' * (n - 2)

# ---------- composition table (n = 11) ----------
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

N_ORDER = 11

def cos_terms(pfx, kind):
    """list of (coef Fraction incl sign, term) for the [cos X]_11 part (m even)."""
    out = []
    for m in (2, 4, 6, 8, 10):
        for ms in multisets(N_ORDER, m):
            out.append((coef(ms) * sign_cos(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def sin_terms(pfx, kind):
    """list for the [sin X]_11 part (m odd), excluding the m=1 linear term."""
    out = []
    for m in (3, 5, 7, 9, 11):
        for ms in multisets(N_ORDER, m):
            out.append((coef(ms) * sign_sin(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def gen_ab(name, pfx, sT, cT):
    lines = [f'{name} = padd(']
    lines.append(f'    pscale({pfx}{N_ORDER}, {cT}),   # [sin X]_11 m=1')
    for c, t in cos_terms(pfx, 'poly'):
        lines.append(f'    pscale({t}, {sT} * {frac_str(c)}),')
    for c, t in sin_terms(pfx, 'poly'):
        lines.append(f'    pscale({t}, {cT} * {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_cos11():
    lines = ['cos11 = padd(']
    lines.append('    r11,   # [sin R]_11 m=1')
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

def gen_w11_val():
    lines = ['        (']
    ct = cos_terms('r', 'val')
    for i, (c, t) in enumerate(ct):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(ct) - 1 else ''))
    lines.append('        ) \\')
    lines.append('        + (')
    lines.append('        r11v \\')
    st = sin_terms('r', 'val')
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

# selftest: composition table must reproduce known fingerprints
assert coef((1, 1, 1, 2, 2, 2)) == Fraction(1, 36)   # K2768 lesson
assert coef((1, 2, 2, 2)) == Fraction(1, 6)
assert coef((1, 1, 4)) == Fraction(1, 2)
assert coef((5, 5)) == Fraction(1, 2)
assert coef((1,) * 10) == Fraction(1, 3628800)
assert coef((1, 1, 2, 2, 2, 2)) == Fraction(1, 48)
assert sum(len(multisets(10, m)) for m in range(1, 11)) == 42  # p(10)
# n = 11 fingerprints
assert sum(len(multisets(11, m)) for m in range(1, 12)) == 56  # p(11)
assert coef((1,) * 11) == Fraction(1, 39916800)                 # 1/11!
assert coef((1,) * 9 + (2,)) == Fraction(10, 3628800)          # 10/10!
assert coef((1, 1, 1, 2, 2, 2, 2)) == Fraction(1, 144)         # 7!/3!4! / 7!
assert coef((1,) * 6 + (5,)) == Fraction(7, 5040)              # 7!/6! / 7!
# order-10 regression of the generator against K2769 kit fingerprints
assert coef((1, 1, 7)) == Fraction(1, 2) and sign_sin(3) == -1
assert sign_cos(6) == -1 and sign_sin(11) == -1 and sign_cos(10) == -1
print('composition selftest OK (n=11, p(11)=56)')

# ---------- 1) header ----------
rep('''# e10tenth.py - closed form of the tenth-order crossing constant e10 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d9/j^9 + O(j^-10),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e9/j^7 + e10/j^8 + O(j^-9)
# (K2768 next-task 1: e10 ~= +63 (e10_j = +61.94 at j=52404, prec62);
#  closed form derived and 60-digit verified here.)
# Extends e9ninth.py (K2768 kit: e9 closed form) to tenth order.
# NOTE 1: L^(5)(c0) = L^(6)(c0) = 0 identically (L is degree 4 in b),
#  so the j^-10 equation has no L 5th/6th-derivative term even though
#  n - pos = 6 would allow r up to 6.
# NOTE 2: M^(5)(c0) is ALIVE for the first time (M is degree 5 in b;
#  n - pos = 5 allows r = 5: M^(5)(c0) d1^5/120).
# NOTE 3: the 10th-order Taylor-composition coefficients (a10/b10/cos10,
#  X10/Y10/S) are machine-generated from a composition table by
#  build_e10.py (K2768 1/36-vs-1/12 lesson); dbg_a10.py re-derives them
#  independently by float64 truncated-series multiplication.''',
'''# e11eleventh.py - closed form of the eleventh-order crossing constant e11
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
#  independently by float64 truncated-series multiplication.''')

# ---------- 2) eleventh-order block before B0 ----------
eleventh = '''
# ---------- eleventh order (for e11) ----------
p11 = padd(pmul(pscale(VAR, TAU), ''' + chain(10) + '''),   # tau(b^11+2b^10)
          pscale(''' + chain(10) + ''', 2 * TAU))
q11 = padd(pmul(pscale(VAR, TAU), ''' + chain(10) + '''),   # tau(b^11+b^10/2)
          pscale(''' + chain(10) + ''', TAU * half))
r11 = pscale(''' + chain(10) + ''', 2 * TAU)        # 2 tau b^10
# additional named power polys (11th order needs only p1^11; all other
# groups p2..p10, p2_2..p2_5, p3_2, p3_3, p4_2, p5_2 already exist)
p1_11 = pmul(p1_10, p1); q1_11 = pmul(q1_10, q1); r1_11 = pmul(r1_10, r1)
# a11/b11/cos11 machine-generated from the composition table
# (multiset coefficient = perms/m!; [sin X]_11 = sum_{m odd}
# (-1)^((m-1)/2)[X^m]_11/m!, [cos X]_11 = sum_{m even} (-1)^(m/2)[X^m]_11/m!):
''' + gen_ab('a11', 'p', 'sinA', 'cosA') + '''
''' + gen_ab('b11', 'q', 'sinB', 'cosB') + '''
''' + gen_cos11() + '''
T_poly = padd(pscale(cos11, SQ2 * half),
              pscale(padd(pmul(const(sinA), b11), pmul(a1, b10),
                          pmul(a2, b9), pmul(a3, b8), pmul(a4, b7),
                          pmul(a5, b6), pmul(a6, b5), pmul(a7, b4),
                          pmul(a8, b3), pmul(a9, b2), pmul(a10, b1),
                          pscale(a11, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', eleventh)

# ---------- 3) e11 computation after D9 = -E10 ----------
rep('''D9 = -E10

# K2764 published''',
'''D9 = -E10
# ---------- eleventh order: e11 = -d10 (j^-11 coefficient comparison) ----------
#   G'd10
#   + H'd9 + H''(d1d8+d2d7+d3d6+d4d5)
#   + K'd8 + K''(d1d7+d2d6+d3d5+d4^2/2)
#   + K3rd(d1^2d6/2+d1d2d5+d1d3d4+d2^2d4/2+d2d3^2/2)
#   + L'd7 + L''(d1d6+d2d5+d3d4)
#   + L3rd(d1^2d5/2+d1d2d4+d1d3^2/2+d2^2d3/2)
#   + L4th(d1^3d4/6+d1^2d2d3/2+d1d2^3/6)
#   + M'd6 + M''(d1d5+d2d4+d3^2/2)
#   + M3rd(d1^2d4/2+d1d2d3+d2^3/6)
#   + M4th(d1^3d3/6+d1^2d2^2/4) + M5th d1^4d2/24
#   + N'd5 + N''(d1d4+d2d3) + N3rd(d1^2d3/2+d1d2^2/2)
#   + N4th d1^3d2/6 + N5th d1^5/120
#   + P'd4 + P''(d1d3+d2^2/2) + P3rd d1^2d2/2 + P4th d1^4/24
#   + Q'd3 + Q'' d1d2 + Q3rd d1^3/6
#   + R'd2 + R'' d1^2/2 + S'd1 + T0 = 0
#   (M^(6) absent: M is degree 5 in b.  N^(5) alive for the first time:
#    N is degree 6 in b, n - pos = 5 at pos = 6 allows r = 5.)
Nbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(N_poly))))), B0)  # d5N/db5
Pbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(P_poly)))), B0)          # d4P/db4
Qbbb0 = peval(pderiv(pderiv(pderiv(Q_poly))), B0)                   # d3Q/db3
Rbb0 = peval(pderiv(pderiv(R_poly)), B0)                             # d2R/db2
Sb0 = peval(pderiv(S_poly), B0)                                      # dS/db
T0 = peval(T_poly, B0)
Nccccc0 = -Nbbbbb0 / (ALPHA ** 5)         # N5th(c0) = -N_bbbbb/alpha^5
Pcccc0 = Pbbbb0 / (ALPHA ** 4)            # P4th(c0) = P_bbbb/alpha^4
Qccc0 = -Qbbb0 / (ALPHA * ALPHA * ALPHA)  # Q3rd(c0) = -Q_bbb/alpha^3
Rcc0 = Rbb0 / (ALPHA * ALPHA)             # R''(c0)  = R_bb/alpha^2
Sc0 = Sb0 * (D(-1) / ALPHA)                # S'(c0)   = -S_b/alpha
E11 = (Hc0 * D9
       + Hcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Kc0 * D8 + Kcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 * D4 * half)
       + Kccc0 * (D1 * D1 * D6 * half + D1 * D2 * D5
                  + D1 * D3 * D4 + D2 * D2 * D4 * half
                  + D2 * D3 * D3 * half)
       + Lc0 * D7 + Lcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Lccc0 * (D1 * D1 * D5 * half + D1 * D2 * D4
                  + D1 * D3 * D3 * half + D2 * D2 * D3 * half)
       + Lcccc0 * (D1 * D1 * D1 * D4 / 6 + D1 * D1 * D2 * D3 / 2
                   + D1 * D2 * D2 * D2 / 6)
       + Mc0 * D6 + Mcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Mccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                  + D2 * D2 * D2 / 6)
       + Mcccc0 * (D1 * D1 * D1 * D3 / 6 + D1 * D1 * D2 * D2 / 4)
       + Mccccc0 * D1 ** 4 * D2 / 24
       + Nc0 * D5 + Ncc0 * (D1 * D4 + D2 * D3)
       + Nccc0 * (D1 * D1 * D3 * half + D1 * D2 * D2 * half)
       + Ncccc0 * D1 * D1 * D1 * D2 / 6
       + Nccccc0 * D1 ** 5 / 120
       + Pc0 * D4 + Pcc0 * (D1 * D3 + D2 * D2 * half)
       + Pccc0 * D1 * D1 * D2 * half + Pcccc0 * D1 ** 4 / 24
       + Qc0 * D3 + Qcc0 * D1 * D2 + Qccc0 * D1 * D1 * D1 / 6
       + Rc0 * D2 + Rcc0 * D1 * D1 * half
       + Sc0 * D1 + T0) / Gp
D10 = -E11

# K2764 published''')

# ---------- 4) K2769 regression constants ----------
rep('''K2768_E9 = D("-32.450494479133386159755167651777564972782722396265358")
''',
'''K2768_E9 = D("-32.450494479133386159755167651777564972782722396265358")
# K2769 published 60-digit regression targets (e10tenth kit output)
K2769_S0 = D("-9.9915117967707354243384170570163832323338968452622312")
K2769_Mccccc0 = D("-0.0288721065813126278104346580358403921730323878390741")
K2769_Ncccc0 = D("0.50569672258688399040590791520719087873929942313658004")
K2769_Pccc0 = D("-1.1957193543439807387320408727435900302452599575957971")
K2769_Qcc0 = D("-0.5718704713902530969331169846463070061478520013372541")
K2769_Rc0 = D("5.58202733038034544605660961253552194215804343211574585")
K2769_E10 = D("61.9392982226351660779724101262132391415282797619140187")
''')

# ---------- 5) GHKLM closed path: add X11/Y11/T ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S
''',
'''    p11v = TAU * (b ** 11 + 2 * b ** 10)
    q11v = TAU * (b ** 11 + b ** 10 * half)
    r11v = 2 * TAU * b ** 10
''' + gen_xy('X11', 'p', 'sinA', 'cosA') + '''
''' + gen_xy('Y11', 'q', 'sinB', 'cosB') + '''
    T = SQ2 * half * (
''' + gen_w11_val() + '''
        ) \\
        + 2 * (sinA * Y11 + X1 * Y10 + X2 * Y9 + X3 * Y8 + X4 * Y7
               + X5 * Y6 + X6 * Y5 + X7 * Y4 + X8 * Y3 + X9 * Y2
               + X10 * Y1 + X11 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b))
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
        # relative two-path: 9th/10th-order coeff values reach O(200)/O(1e3)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; compare relative.
        def rdiff(dv, cv):
            m = abs(cv)
            if m > 1:
                return dv / m
            return dv
        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf)) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}"
          f" |L diff|={d4:.1E} |M diff|={d5:.1E} |N diff|={d6:.1E}"
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E} |R reldiff|={rdiff(d9, Rf):.1E}"
          f" |S reldiff|={rdiff(d10, Sf):.1E}")''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf = GHKLM(b)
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
          f" |S reldiff|={rdiff(d10, Sf):.1E} |T reldiff|={rdiff(d11, Tf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..S at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..T at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("Q'(c0)", Qc0, K2768_Qc0), ("e9", E9, K2768_E9)]''',
'''           ("Q'(c0)", Qc0, K2768_Qc0), ("e9", E9, K2768_E9),
           ("S(c0)", S0, K2769_S0), ("M5th(c0)", Mccccc0, K2769_Mccccc0),
           ("N4th(c0)", Ncccc0, K2769_Ncccc0), ("P3rd(c0)", Pccc0, K2769_Pccc0),
           ("Q''(c0)", Qcc0, K2769_Qcc0), ("R'(c0)", Rc0, K2769_Rc0),
           ("e10", E10, K2769_E10)]''')
rep('P("(2) regression vs K2764+K2765+K2766+K2767+K2768 published 60-digit values:")',
    'P("(2) regression vs K2764+K2765+K2766+K2767+K2768+K2769 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (6x) + R12 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv = GHKLM(b)''', 6)
rep('''            P(f"    j={j} c=c0{dc:+d}: R11 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R11 = {float(R):+.6e}")
    P("")
    P("(3g) eleventh-order residual R12 = (T_lo - ... - T/j^11)*j^12 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11)) * j ** 12
            P(f"    j={j} c=c0{dc:+d}: R12 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) (4g) e11 section after (4f) ----------
rep('''    P(f"    K2768 recorded: e10 ~= +63 (e10_j = +61.94 @ j=52404, prec62)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8:")''',
'''    P(f"    K2768 recorded: e10 ~= +63 (e10_j = +61.94 @ j=52404, prec62)")
    P("")
    P("(4g) closed-form e11:")
    P(f"    T(c0)    = {str(T0)[:55]}")
    P(f"    N5th(c0) = {str(Nccccc0)[:55]}   (= -N_bbbbb(b0)/alpha^5, first alive)")
    P(f"    P4th(c0) = {str(Pcccc0)[:55]}   (= P_bbbb(b0)/alpha^4)")
    P(f"    Q3rd(c0) = {str(Qccc0)[:55]}   (= -Q_bbb(b0)/alpha^3)")
    P(f"    R''(c0)  = {str(Rcc0)[:55]}   (= R_bb(b0)/alpha^2)")
    P(f"    S'(c0)   = {str(Sc0)[:55]}   (= -S_b(b0)/alpha)")
    P("    M6th(c0) = 0 identically (M is degree 5 in b)")
    P("    e11 = (-H'(c0)*e10 + H''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      " - K'(c0)*e9 + K''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      " + K3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5"
      " -delta^2*e5/2-delta*e4^2/2)"
      " - L'(c0)*e8 + L''(c0)*(gamma*e7+delta*e6+e4*e5)"
      " + L3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      " + L4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      " - M'(c0)*e7 + M''(c0)*(gamma*e6+delta*e5+e4^2/2)"
      " + M3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      " + M4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4)"
      " - M5th(c0)*gamma^4*delta/24"
      " - N'(c0)*e6 + N''(c0)*(gamma*e5+delta*e4)"
      " - N3rd(c0)*(gamma^2*e4+gamma*delta^2)/2 + N4th(c0)*gamma^3*delta/6"
      " - N5th(c0)*gamma^5/120"
      " - P'(c0)*e5 + P''(c0)*(gamma*e4+delta^2/2) - P3rd(c0)*gamma^2*delta/2"
      " + P4th(c0)*gamma^4/24"
      " - Q'(c0)*e4 + Q''(c0)*gamma*delta - Q3rd(c0)*gamma^3/6"
      " - R'(c0)*delta + R''(c0)*gamma^2/2 - S'(c0)*gamma"
      " + T(c0))/G'(c0)")
    P(f"       = {str(E11)[:55]}")
    P(f"       = {float(E11):.12f}")
    P(f"    K2769 recorded: e11 ~= -120.0647 (prec130 3-point flat;"
      " K2770 Newton -120.06473(4))")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9:")''')

# ---------- 10) Newton loop: add e12_j ----------
rep('''        e11j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8)) * j ** 9
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e9_j = {float(e9j):+.4f}  e10_j = {float(e10j):+.4f}"
          f"  e11_j = {float(e11j):+.2f}")''',
'''        e11j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8)) * j ** 9
        e12j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)) * j ** 10
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e10_j = {float(e10j):+.4f}  e11_j = {float(e11j):+.4f}"
          f"  e12_j = {float(e12j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e10 = {str(E10)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + O(j^-10),")
    P(f"  d9 = -e10 = {float(D9):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + O(j^-9)  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e11 = {str(E11)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + O(j^-11),")
    P(f"  d10 = -e11 = {float(D10):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + O(j^-10)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e11eleventh.py', 'w').write(src)
print('e11eleventh.py written,', len(src), 'bytes')
