#!/usr/bin/env python3
# Build e10tenth.py from e9ninth.py (tenth-order extension).
# Key difference from build_e9.py: the 10th-order Taylor-composition
# coefficients (a10/b10/cos10 and X10/Y10/S) are GENERATED from a
# composition table (K2768 lesson: hand-transcribed partition
# coefficients caused the 1/36-vs-1/12 bug that two-path agreement
# could not catch).  Both the polynomial path and the closed-form path
# are emitted from the SAME generated table; independence is provided
# by dbg_a10.py (float64 truncated-series multiplication checker).
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e9ninth.py').read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, f'anchor x{src.count(old)}: {old[:70]!r}'
    src = src.replace(old, new)

def chain(n):
    return 'pmul(VAR, ' * (n - 2) + 'pmul(VAR, VAR)' + ')' * (n - 2)

# ---------- composition table ----------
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

def cos_terms(pfx, kind):
    """list of (coef Fraction incl sign, term) for the [cos X]_10 part (m even)."""
    out = []
    for m in (2, 4, 6, 8, 10):
        for ms in multisets(10, m):
            out.append((coef(ms) * sign_cos(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def sin_terms(pfx, kind):
    """list for the [sin X]_10 part (m odd), excluding the m=1 linear term."""
    out = []
    for m in (3, 5, 7, 9):
        for ms in multisets(10, m):
            out.append((coef(ms) * sign_sin(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def gen_ab(name, pfx, sT, cT):
    lines = [f'{name} = padd(']
    lines.append(f'    pscale({pfx}10, {cT}),   # [sin X]_10 m=1')
    for c, t in cos_terms(pfx, 'poly'):
        lines.append(f'    pscale({t}, {sT} * {frac_str(c)}),')
    for c, t in sin_terms(pfx, 'poly'):
        lines.append(f'    pscale({t}, {cT} * {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_cos10():
    lines = ['cos10 = padd(']
    lines.append('    r10,   # [sin R]_10 m=1')
    for c, t in cos_terms('r', 'poly'):
        lines.append(f'    pscale({t}, {frac_str(c)}),')
    for c, t in sin_terms('r', 'poly'):
        lines.append(f'    pscale({t}, {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_xy(name, pfx, sT, cT):
    lines = [f'    {name} = {sT} * (']
    for i, (c, t) in enumerate(cos_terms(pfx, 'val')):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(cos_terms(pfx, "val")) - 1 else ''))
    lines.append(f'        ) \\')
    lines.append(f'        + {cT} * (')
    lines.append(f'        {pfx}10v \\')
    st = sin_terms(pfx, 'val')
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

def gen_w10_val():
    lines = ['        (']
    ct = cos_terms('r', 'val')
    for i, (c, t) in enumerate(ct):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(ct) - 1 else ''))
    lines.append('        ) \\')
    lines.append('        + (')
    lines.append('        r10v \\')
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
# order-9 regression of the generator against published cos9 fingerprints
assert coef((1, 1, 7)) == Fraction(1, 2) and sign_sin(3) == -1
assert coef((1, 1, 1, 2, 2, 2)) == Fraction(1, 36) and sign_cos(6) == -1
print('composition selftest OK')

# ---------- 1) header ----------
rep('''# e9ninth.py - closed form of the ninth-order crossing constant e9 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d8/j^8 + O(j^-9),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e8/j^6 + e9/j^7 + O(j^-8)
# (K2767 next-task 1: e9 ~= -32.4509 measured at 9 points by the prec=90
#  probe; closed form derived and 60-digit verified here.)
# Extends e8eighth.py (K2767 kit: e8 closed form) to ninth order.
# Companion: e10probe.py (prec=90) extracts the tenth-order constant e10
# and validates e9 end-to-end (e10_j constancy).
# NOTE: L^(5)(c0) = 0 identically (L is a degree-4 polynomial in b),
# so the j^-9 equation has no L 5th-derivative term.''',
'''# e10tenth.py - closed form of the tenth-order crossing constant e10 in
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
#  independently by float64 truncated-series multiplication.''')

# ---------- 2) tenth-order block after R_poly ----------
tenth = '''
# ---------- tenth order (for e10) ----------
p10 = padd(pmul(pscale(VAR, TAU), ''' + chain(9) + '''),   # tau(b^10+2b^9)
          pscale(''' + chain(9) + ''', 2 * TAU))
q10 = padd(pmul(pscale(VAR, TAU), ''' + chain(9) + '''),   # tau(b^10+b^9/2)
          pscale(''' + chain(9) + ''', TAU * half))
r10 = pscale(''' + chain(9) + ''', 2 * TAU)        # 2 tau b^9
# additional named power polys (10th order needs p1^8, p1^10 and 5^2)
p1_8 = pmul(p1_7, p1); p1_10 = pmul(p1_9, p1); p5_2 = pmul(p5, p5)
q1_8 = pmul(q1_7, q1); q1_10 = pmul(q1_9, q1); q5_2 = pmul(q5, q5)
r1_8 = pmul(r1_7, r1); r1_10 = pmul(r1_9, r1); r5_2 = pmul(r5, r5)
# a10/b10/cos10 machine-generated from the composition table
# (multiset coefficient = perms/m!; [sin X]_10 = sum_{m odd}
# (-1)^((m-1)/2)[X^m]_10/m!, [cos X]_10 = sum_{m even} (-1)^(m/2)[X^m]_10/m!):
''' + gen_ab('a10', 'p', 'sinA', 'cosA') + '''
''' + gen_ab('b10', 'q', 'sinB', 'cosB') + '''
''' + gen_cos10() + '''
S_poly = padd(pscale(cos10, SQ2 * half),
              pscale(padd(pmul(const(sinA), b10), pmul(a1, b9),
                          pmul(a2, b8), pmul(a3, b7), pmul(a4, b6),
                          pmul(a5, b5), pmul(a6, b4), pmul(a7, b3),
                          pmul(a8, b2), pmul(a9, b1),
                          pscale(a10, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', tenth)

# ---------- 3) e10 computation after D8 = -E9 ----------
rep('''D8 = -E9

# K2764 published''',
'''D8 = -E9
# ---------- tenth order: e10 = -d9 (j^-10 coefficient comparison) ----------
#   G'd9 + H'd8 + H''(d1d7+d2d6+d3d5+d4^2/2)
#   + K'd7 + K''(d1d6+d2d5+d3d4) + K3rd(d1^2d5/2+d1d2d4+d1d3^2/2+d2^2d3/2)
#   + L'd6 + L''(d1d5+d2d4+d3^2/2) + L3rd(d1^2d4/2+d1d2d3+d2^3/6)
#   + L4th(d1^3d3/6+d1^2d2^2/4)
#   + M'd5 + M''(d1d4+d2d3) + M3rd(d1^2d3/2+d1d2^2/2) + M4th d1^3d2/6
#   + M5th d1^5/120
#   + N'd4 + N''(d1d3+d2^2/2) + N3rd d1^2d2/2 + N4th d1^4/24
#   + P'd3 + P'' d1d2 + P3rd d1^3/6
#   + Q'd2 + Q'' d1^2/2 + R'd1 + S0 = 0
#   (L^(5), L^(6) absent: L is degree 4 in b.  M^(5) alive for the
#   first time: M is degree 5 in b.)
S0 = peval(S_poly, B0)
Mbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(M_poly))))), B0)  # d5M/db5
Nbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(N_poly)))), B0)          # d4N/db4
Pbbb0 = peval(pderiv(pderiv(pderiv(P_poly))), B0)                   # d3P/db3
Qbb0 = peval(pderiv(pderiv(Q_poly)), B0)                             # d2Q/db2
Rb0 = peval(pderiv(R_poly), B0)                                      # dR/db
Mccccc0 = -Mbbbbb0 / (ALPHA ** 5)          # M5th(c0) = -M_bbbbb/alpha^5
Ncccc0 = Nbbbb0 / (ALPHA ** 4)             # N4th(c0)  = N_bbbb/alpha^4
Pccc0 = -Pbbb0 / (ALPHA * ALPHA * ALPHA)   # P3rd(c0)  = -P_bbb/alpha^3
Qcc0 = Qbb0 / (ALPHA * ALPHA)              # Q''(c0)   = Q_bb/alpha^2
Rc0 = Rb0 * (D(-1) / ALPHA)                 # R'(c0)    = -R_b/alpha
E10 = (Hc0 * D8
       + Hcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 * D4 * half)
       + Kc0 * D7 + Kcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Kccc0 * (D1 * D1 * D5 * half + D1 * D2 * D4
                  + D1 * D3 * D3 * half + D2 * D2 * D3 * half)
       + Lc0 * D6 + Lcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Lccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                  + D2 * D2 * D2 / 6)
       + Lcccc0 * (D1 * D1 * D1 * D3 / 6 + D1 * D1 * D2 * D2 / 4)
       + Mc0 * D5 + Mcc0 * (D1 * D4 + D2 * D3)
       + Mccc0 * (D1 * D1 * D3 * half + D1 * D2 * D2 * half)
       + Mcccc0 * D1 * D1 * D1 * D2 / 6
       + Mccccc0 * D1 ** 5 / 120
       + Nc0 * D4 + Ncc0 * (D1 * D3 + D2 * D2 * half)
       + Nccc0 * D1 * D1 * D2 * half + Ncccc0 * D1 ** 4 / 24
       + Pc0 * D3 + Pcc0 * D1 * D2 + Pccc0 * D1 * D1 * D1 / 6
       + Qc0 * D2 + Qcc0 * D1 * D1 * half
       + Rc0 * D1 + S0) / Gp
D9 = -E10

# K2764 published''')

# ---------- 4) K2768 regression constants ----------
rep('''K2767_E8 = D("17.3258085787445917024710473426541159195191519249943892")
''',
'''K2767_E8 = D("17.3258085787445917024710473426541159195191519249943892")
# K2768 published 60-digit regression targets (e9ninth kit output)
K2768_R0 = D("6.33117223537960476137602740807334010953319196555238853")
K2768_Mcccc0 = D("-0.1454608331492488622143036449467133857027545631514130")
K2768_Nccc0 = D("0.68217451615726763602365858801434744939297243020900308")
K2768_Pcc0 = D("-0.2318673469123754138873622260026732561308007544009426")
K2768_Qc0 = D("-2.7272333716754472542847428814932518213778328985488946")
K2768_E9 = D("-32.450494479133386159755167651777564972782722396265358")
''')

# ---------- 5) GHKLM closed path: add X10/Y10/S ----------
rep('''    return G, H, K, L, M, N, P, Q, R
''',
'''    p10v = TAU * (b ** 10 + 2 * b ** 9)
    q10v = TAU * (b ** 10 + b ** 9 * half)
    r10v = 2 * TAU * b ** 9
''' + gen_xy('X10', 'p', 'sinA', 'cosA') + '''
''' + gen_xy('Y10', 'q', 'sinB', 'cosB') + '''
    S = SQ2 * half * (
''' + gen_w10_val() + '''
        ) \\
        + 2 * (sinA * Y10 + X1 * Y9 + X2 * Y8 + X3 * Y7 + X4 * Y6
               + X5 * Y5 + X6 * Y4 + X7 * Y3 + X8 * Y2 + X9 * Y1
               + X10 * sinB)
    return G, H, K, L, M, N, P, Q, R, S
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf = GHKLM(b)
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
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E} |R reldiff|={rdiff(d9, Rf):.1E}")''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf = GHKLM(b)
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
          f" |S reldiff|={rdiff(d10, Sf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..R at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..S at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("P'(c0)", Pc0, K2767_Pc0), ("e8", E8, K2767_E8)]''',
'''           ("P'(c0)", Pc0, K2767_Pc0), ("e8", E8, K2767_E8),
           ("R(c0)", R0, K2768_R0), ("M4th(c0)", Mcccc0, K2768_Mcccc0),
           ("N3rd(c0)", Nccc0, K2768_Nccc0), ("P''(c0)", Pcc0, K2768_Pcc0),
           ("Q'(c0)", Qc0, K2768_Qc0), ("e9", E9, K2768_E9)]''')
rep('P("(2) regression vs K2764+K2765+K2766+K2767 published 60-digit values:")',
    'P("(2) regression vs K2764+K2765+K2766+K2767+K2768 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (4x) + R11 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv = GHKLM(b)''', 5)
rep('''            P(f"    j={j} c=c0{dc:+d}: R10 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R10 = {float(R):+.6e}")
    P("")
    P("(3f) tenth-order residual R11 = (T_lo - ... - S/j^10)*j^11 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)) * j ** 11
            P(f"    j={j} c=c0{dc:+d}: R11 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) e10 section after (4e) ----------
rep('''    P(f"    K2767 recorded: e9 ~= -32.4509 (9-point COMPUTED, prec=90 probe)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7:")''',
'''    P(f"    K2767 recorded: e9 ~= -32.4509 (9-point COMPUTED, prec=90 probe)")
    P("")
    P("(4f) closed-form e10:")
    P(f"    S(c0)    = {str(S0)[:55]}")
    P(f"    M5th(c0) = {str(Mccccc0)[:55]}   (= -M_bbbbb(b0)/alpha^5, first alive)")
    P(f"    N4th(c0) = {str(Ncccc0)[:55]}   (= N_bbbb(b0)/alpha^4)")
    P(f"    P3rd(c0) = {str(Pccc0)[:55]}   (= -P_bbb(b0)/alpha^3)")
    P(f"    Q''(c0)  = {str(Qcc0)[:55]}   (= Q_bb(b0)/alpha^2)")
    P(f"    R'(c0)   = {str(Rc0)[:55]}   (= -R_b(b0)/alpha)")
    P("    L5th(c0) = L6th(c0) = 0 identically (L is degree 4 in b)")
    P("    e10 = (-H'(c0)*e9 + H''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      " - K'(c0)*e8 + K''(c0)*(gamma*e7+delta*e6+e4*e5)"
      " + K3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      " - L'(c0)*e7 + L''(c0)*(gamma*e6+delta*e5+e4^2/2)"
      " + L3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      " + L4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4)"
      " - M'(c0)*e6 + M''(c0)*(gamma*e5+delta*e4)"
      " + M3rd(c0)*(-gamma^2*e4-gamma*delta^2)/2 + M4th(c0)*gamma^3*delta/6"
      " - M5th(c0)*gamma^5/120"
      " - N'(c0)*e5 + N''(c0)*(gamma*e4+delta^2/2) - N3rd(c0)*gamma^2*delta/2"
      " + N4th(c0)*gamma^4/24"
      " - P'(c0)*e4 + P''(c0)*gamma*delta - P3rd(c0)*gamma^3/6"
      " - Q'(c0)*delta + Q''(c0)*gamma^2/2 - R'(c0)*gamma"
      " + S(c0))/G'(c0)")
    P(f"       = {str(E10)[:55]}")
    P(f"       = {float(E10):.12f}")
    P(f"    K2768 recorded: e10 ~= +63 (e10_j = +61.94 @ j=52404, prec62)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8:")''')

# ---------- 10) Newton loop: e10_j (vs closed form) + e11_j ----------
rep('''        e10j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7)) * j ** 8
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e8_j = {float(e8j):+.4f}  e9_j = {float(e9j):+.4f}"
          f"  e10_j = {float(e10j):+.2f}")''',
'''        e10j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7)) * j ** 8
        e11j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8)) * j ** 9
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e9_j = {float(e9j):+.4f}  e10_j = {float(e10j):+.4f}"
          f"  e11_j = {float(e11j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e9 = {str(E9)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + O(j^-9),")
    P(f"  d8 = -e9 = {float(D8):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + O(j^-8)  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e10 = {str(E10)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + O(j^-10),")
    P(f"  d9 = -e10 = {float(D9):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + O(j^-9)  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e10tenth.py', 'w').write(src)
print('e10tenth.py written,', len(src), 'bytes')
