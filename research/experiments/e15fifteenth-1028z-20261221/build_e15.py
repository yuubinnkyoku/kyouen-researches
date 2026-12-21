#!/usr/bin/env python3
# build_e15.py - generate e15fifteenth.py from e14fourteenth.py (K2775 kit).
#
# Same machine-generated-equation policy as build_e13/e14 (K2773/K2774):
# the 175-term e15 equation is generated from the d-multiset table
# (letter positions, degree rule r <= min(pos, 15-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=14 must reproduce the
#       published (K2774, byte-published) E14 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq15.py.
# Composition table (a15/b15/cos15) machinery is shared with build_e14.py.
# n=15 needs the new named power polys p5^3, p3^5, p1^15 (15 = 5+5+5 =
# 3+3+3+3+3 = 1*15 uniform partitions; 15 = 3*5 is not prime).
# New letter at position 15 is X (degree-15 poly in b); identifier X does
# not collide with the a_k value variables X1..X15 (verified by grep).

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e14fourteenth.py').read()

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

def sign_cos(m):
    return -1 if (m // 2) % 2 == 1 else 1

def sign_sin(m):
    return -1 if ((m - 1) // 2) % 2 == 1 else 1

def cos_terms(pfx, kind, n):
    out = []
    for m in range(2, n + 1, 2):
        for ms in multisets(n, m):
            out.append((coef(ms) * sign_cos(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def sin_terms(pfx, kind, n):
    out = []
    for m in range(3, n + 1, 2):
        for ms in multisets(n, m):
            out.append((coef(ms) * sign_sin(m),
                        term_poly(ms, pfx) if kind == 'poly' else term_val(ms, pfx)))
    return out

def gen_ab(name, pfx, sT, cT, n):
    lines = [f'{name} = padd(']
    lines.append(f'    pscale({pfx}{n}, {cT}),   # [sin X]_{n} m=1')
    for c, t in cos_terms(pfx, 'poly', n):
        lines.append(f'    pscale({t}, {sT} * {frac_str(c)}),')
    for c, t in sin_terms(pfx, 'poly', n):
        lines.append(f'    pscale({t}, {cT} * {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_cosN(n):
    lines = [f'cos{n} = padd(']
    lines.append(f'    r{n},   # [sin R]_{n} m=1')
    for c, t in cos_terms('r', 'poly', n):
        lines.append(f'    pscale({t}, {frac_str(c)}),')
    for c, t in sin_terms('r', 'poly', n):
        lines.append(f'    pscale({t}, {frac_str(c)}),')
    lines.append(')')
    return '\n'.join(lines)

def gen_xy(name, pfx, sT, cT, n):
    lines = [f'    {name} = {sT} * (']
    ct = cos_terms(pfx, 'val', n)
    for i, (c, t) in enumerate(ct):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(ct) - 1 else ''))
    lines.append(f'        ) \\')
    lines.append(f'        + {cT} * (')
    lines.append(f'        {pfx}{n}v \\')
    st = sin_terms(pfx, 'val', n)
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

def gen_wN_val(n):
    lines = ['        (']
    ct = cos_terms('r', 'val', n)
    for i, (c, t) in enumerate(ct):
        lines.append(f'        {"+ " if i else ""}({frac_str(c)}) * {t}' + (' \\' if i < len(ct) - 1 else ''))
    lines.append(f'        ) \\')
    lines.append('        + (')
    lines.append(f'        r{n}v \\')
    st = sin_terms('r', 'val', n)
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

# selftest: composition table fingerprints
assert sum(len(multisets(14, m)) for m in range(1, 15)) == 135  # p(14)
assert sum(len(multisets(15, m)) for m in range(1, 16)) == 176  # p(15)
assert coef((1,) * 15) == Fraction(1, 1307674368000)           # 1/15!
assert coef((1,) * 13 + (2,)) == Fraction(14, factorial(14))     # 14/14!
assert coef((5, 5, 5)) == Fraction(1, 6)
assert coef((3,) * 5) == Fraction(1, factorial(5))              # 1/120
assert coef((1, 1, 1, 2, 2, 2)) == Fraction(1, 36)      # K2768 lesson
assert sign_cos(14) == -1 and sign_sin(15) == -1 and sign_cos(12) == 1
print('composition selftest OK (n=15, p(15)=176)')

# ---------- e15 equation generator (degree rule r <= min(pos, n-pos)) ----------
N_E = 15
LSEQ = '?GHKLMNPQRSTUVWX'         # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. W0 / X0

def const_disp(letter, r):
    if r == 0:
        return f'{letter}(c0)'
    if r == 1:
        return f"{letter}'(c0)"
    if r == 2:
        return f"{letter}''(c0)"
    return f'{letter}{SUF[r]}(c0)'

def eq_groups(n):
    """[(pos, r, [multisets])] for positions 2..n; r=0 (constant) at pos=n."""
    out = []
    for p in range(2, n + 1):
        if p == n:
            out.append((p, 0, [()]))
        else:
            for r in range(1, min(p, n - p) + 1):
                out.append((p, r, multisets(n - p, r)))
    return out

def ms_den(ms):
    den = 1
    for v, c in groups_of(ms):
        den *= factorial(c)
    return den

def dterm(ms):
    """D-form product text for one d-multiset (coefficient 1/prod(cnt!))."""
    if not ms:
        return '1'
    parts = [f'D{v}' if c == 1 else f'D{v} ** {c}' for v, c in groups_of(ms)]
    core = ' * '.join(parts)
    den = ms_den(ms)
    if den == 1:
        return core
    return core + f' / {den}'

SUB = {1: 'gamma', 2: 'delta'}
def subn(k):
    return SUB.get(k, f'e{k + 1}')

def eterm(ms):
    """display (e-notation) product text, sign NOT included."""
    parts = []
    for v, c in groups_of(ms):
        nm = subn(v)
        parts.append(nm if c == 1 else f'{nm}^{c}')
    core = '*'.join(parts)
    den = ms_den(ms)
    if den == 1:
        return core
    return core + f'/{den}'

def gen_dform(n):
    """inner expression text for E<n> = ( ... ) / Gp (without wrapper)."""
    items = []
    for p, r, mss in eq_groups(n):
        cn = const_name(LSEQ[p], r)
        if r == 0:
            items.append(cn)
        elif r == 1:
            items.append(f'{cn} * {dterm(mss[0])}')
        else:
            inner = ' + '.join(dterm(ms) for ms in mss)
            items.append(f'{cn} * ({inner})')
    lines = [items[0]]
    for it in items[1:]:
        lines.append(f'       + {it}')
    return '\n'.join(lines)

def gen_display(n):
    """display string 'e<n> = (...)/G\\''(c0)' in the e13 print style."""
    items = []
    for p, r, mss in eq_groups(n):
        cd = const_disp(LSEQ[p], r)
        if r == 0:
            items.append(f'+ {cd}')
        elif r == 1:
            items.append(f'- {cd}*{subn(n - p)}')
        elif r % 2 == 0:
            items.append(f'+ {cd}*({"+".join(eterm(ms) for ms in mss)})')
        else:
            items.append(f'+ {cd}*(-{"-".join(eterm(ms) for ms in mss)})')
    s = ' '.join(items)
    s = f'e{n} = ({s})/G\'(c0)'
    return s.replace(f'e{n} = (- ', f'e{n} = (-', 1)

# ---------- build-time wall (a): n=14 generator must reproduce published E14 ----------
m = re.search(r'\n(E14 = \(.*?)\nD13 = -E14', src, re.S)
assert m, 'E14 expression not found in e14fourteenth.py'
pub_e14 = m.group(1)
gen_e14_expr = 'E14 = (' + gen_dform(14) + ') / Gp'

names = set()
for nm in ['Hc0', 'Hcc0', 'Kc0', 'Kcc0', 'Kccc0', 'Lc0', 'Lcc0', 'Lccc0',
           'Lcccc0', 'Mc0', 'Mcc0', 'Mccc0', 'Mcccc0', 'Mccccc0', 'Nc0',
           'Ncc0', 'Nccc0', 'Ncccc0', 'Nccccc0', 'Ncccccc0', 'Pc0', 'Pcc0',
           'Pccc0', 'Pcccc0', 'Pccccc0', 'Pcccccc0', 'Pccccccc0', 'Qc0',
           'Qcc0', 'Qccc0', 'Qcccc0', 'Qccccc0', 'Qcccccc0', 'Rc0', 'Rcc0',
           'Rccc0', 'Rcccc0', 'Rccccc0', 'Sc0', 'Scc0', 'Sccc0', 'Scccc0',
           'Tc0', 'Tcc0', 'Tccc0', 'Uc0', 'Ucc0', 'Vc0', 'W0', 'Gp',
           'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10',
           'D11', 'D12', 'D13']:
    names.add(nm)
rng = 12345
def rv():
    global rng
    rng = (rng * 1103515245 + 12345) % (2 ** 31)
    v = Fraction(rng % 97 - 48, rng % 13 + 1)
    return v if v != 0 else Fraction(1, 3)   # never 0 (Gp is a divisor)
ns = {nm: rv() for nm in names}
v1 = eval(pub_e14.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e14_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=14 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e14.split('=', 1)[1], {}, dict(ns2)) == eval(gen_e14_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=14 generator reproduces published E14 exactly (2 Fraction rounds)')

# n=15 structural selftest
g15 = eq_groups(15)
cnts = {p: sum(len(mss) for _, r, mss in
               [(pp, rr, mm) for pp, rr, mm in g15 if pp == p]) for p, _, _ in g15}
expect = {2: 7, 3: 19, 4: 27, 5: 30, 6: 26, 7: 21, 8: 15, 9: 11, 10: 7,
          11: 5, 12: 3, 13: 2, 14: 1, 15: 1}
assert cnts == expect, cnts
assert sum(expect.values()) == 175
assert dterm((1,) * 7) == 'D1 ** 7 / 5040'
assert dterm((1,) * 6 + (2,)) == 'D1 ** 6 * D2 / 720'
assert dterm((1, 1, 6)) == 'D1 ** 2 * D6 / 2'
assert eterm((1,) * 7) == 'gamma^7/5040'
assert eterm((1,) * 6 + (2,)) == 'gamma^6*delta/720'
print('n=15 equation selftest OK (175 terms, survival table', expect, ')')

E15_DFORM = gen_dform(15)
E15_DISPLAY = gen_display(15)

# wrap display into P("...") chunks: split at sign boundaries that sit at
# depth 1 (directly inside the outer parens), not inside group parens
def wrap_display(disp):
    tokens = []
    depth = 0
    cur = ''
    for i, ch in enumerate(disp):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if (depth == 1 and ch in '+-' and i > 0 and disp[i - 1] == ' '
                and disp[i - 2] != ""):
            tokens.append(cur)
            cur = ch
            continue
        cur += ch
    tokens.append(cur)
    tokens = [t.strip() for t in tokens]
    lines = [tokens[0]]
    for tk in tokens[1:]:
        if len(lines[-1]) + len(tk) + 1 > 105:
            lines.append(tk)
        else:
            lines[-1] = lines[-1] + ' ' + tk
    out = '    P("    ' + lines[0] + '"'
    for ln in lines[1:]:
        out += '\n      "' + ln + '"'
    out += ')'
    return out

DISPLAY_P = wrap_display(E15_DISPLAY)

# ---------- 1) header ----------
rep('''# e14fourteenth.py - closed form of the fourteenth-order crossing constant e14
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d13/j^13 + O(j^-14),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e13/j^11 + e14/j^12 + O(j^-13)
# (K2773 next-task 1: e14 ~= +937.295 (prec130 e14_j 2-point flat);
#  closed form derived and 60-digit verified here.)
# Extends e13thirteenth.py (K2773 kit: e13 closed form) to fourteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b; the
#  degree rule r <= min(pos, 14-pos) would allow r=7 at pos=6 but the
#  polynomial degree kills it).
# NOTE 2: P^(7)(c0) is ALIVE for the first time -- the TOP derivative of
#  P (degree 7 in b) enters at n=14 (r <= min(7, 14-7) = 7).  Also first
#  alive: Q^(6) (Q degree 8), R5th, S4th, T3rd, U'', V'; W(c0) is the new
#  constant (position 14, degree-14 poly in b).
# NOTE 3: the 14th-order Taylor-composition coefficients (a14/b14/cos14,
#  X14/Y14/W) AND the full 134-term e14 equation are machine-generated
#  from composition/multiset tables by build_e14.py; the generator
#  reproduces the published E13 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a14.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq14.py re-derives the e14 equation by per-letter Decimal
#  convolution of the d-array (route (b)).''',
'''# e15fifteenth.py - closed form of the fifteenth-order crossing constant e15
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d14/j^14 + O(j^-15),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e14/j^12 + e15/j^13 + O(j^-14)
# (K2774 next-task 1: e15 ~= -1892.667 (prec130 e15_j 2-point flat);
#  closed form derived and 60-digit verified here.)
# Extends e14fourteenth.py (K2774 kit: e14 closed form) to fifteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY enters (P is degree 7 in b; the degree rule
#  r <= min(7, 15-7) = 7 kills r=8 at pos=7).
# NOTE 2: Q^(7)(c0) is ALIVE for the first time (Q is degree 8 in b;
#  r <= min(8, 15-8) = 7 at pos=8 -- CAREFUL: Q^(8) = 0 identically).
#  Also first alive: R6th, S5th, T4th, U3rd, V'', W'; X(c0) is the new
#  constant (position 15, degree-15 poly in b; identifier X does not
#  collide with the a_k value variables X1..X15).
# NOTE 3: the 15th-order Taylor-composition coefficients (a15/b15/cos15,
#  X15/Y15/X) AND the full 175-term e15 equation are machine-generated
#  from composition/multiset tables by build_e15.py; the generator
#  reproduces the published E14 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a15.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq15.py re-derives the e15 equation by per-letter Decimal
#  convolution of the d-array (route (b)).''')

# ---------- 2) fifteenth-order block before B0 ----------
fifteenth = '''
# ---------- fifteenth order (for e15) ----------
p15 = padd(pmul(pscale(VAR, TAU), ''' + chain(14) + '''),   # tau(b^15+2b^14)
          pscale(''' + chain(14) + ''', 2 * TAU))
q15 = padd(pmul(pscale(VAR, TAU), ''' + chain(14) + '''),   # tau(b^15+b^14/2)
          pscale(''' + chain(14) + ''', TAU * half))
r15 = pscale(''' + chain(14) + ''', 2 * TAU)        # 2 tau b^14
# additional named power polys (15th order needs p5^3, p3^5, p1^15;
# 15 = 5+5+5 = 3+3+3+3+3 = 1*15 uniform partitions, 15 = 3*5)
p5_3 = pmul(p5_2, p5); p3_5 = pmul(p3_4, p3); p1_15 = pmul(p1_14, p1)
q5_3 = pmul(q5_2, q5); q3_5 = pmul(q3_4, q3); q1_15 = pmul(q1_14, q1)
r5_3 = pmul(r5_2, r5); r3_5 = pmul(r3_4, r3); r1_15 = pmul(r1_14, r1)
# a15/b15/cos15 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_15 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_15/m!, [cos X]_15 likewise m even):
''' + gen_ab('a15', 'p', 'sinA', 'cosA', 15) + '''
''' + gen_ab('b15', 'q', 'sinB', 'cosB', 15) + '''
''' + gen_cosN(15) + '''
X_poly = padd(pscale(cos15, SQ2 * half),
              pscale(padd(pmul(const(sinA), b15), pmul(a1, b14),
                          pmul(a2, b13), pmul(a3, b12), pmul(a4, b11),
                          pmul(a5, b10), pmul(a6, b9), pmul(a7, b8),
                          pmul(a8, b7), pmul(a9, b6), pmul(a10, b5),
                          pmul(a11, b4), pmul(a12, b3), pmul(a13, b2),
                          pmul(a14, b1), pscale(a15, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', fifteenth)

# ---------- 3) e15 computation after D13 = -E14 ----------
e15block = '''D13 = -E14
# ---------- fifteenth order: e15 = -d14 (j^-15 coefficient comparison) ----------
# Degree rule r <= min(pos, 15-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 15-pos):
#   H(pos2): H'd13 + H''(pairs13)                                  [7 terms]
#   K(pos3): K'd12 + K''(pairs12) + K3rd(triples12)                [19]
#   L(pos4): L'd11 + L''..L4th(quads11)                            [27]
#   M(pos5): M'd10 + M''..M5th(quints10)                           [30]
#   N(pos6): N'd9 + N''..N6th(sixts9) -- N7th = 0 IDENTICALLY      [26]
#   P(pos7): P'd8 + .. + P7th d1^6*d2/720 -- P8th = 0 IDENTICALLY [21]
#   Q(pos8): Q'd7 + .. + Q7th d1^7/5040 FIRST ALIVE (Q deg 8)     [15]
#   R(pos9): R'd6 + .. + R6th d1^6/720 FIRST ALIVE                [11]
#   S(pos10): S'd5 + .. + S5th d1^5/120 FIRST ALIVE                [7]
#   T(pos11): T'd4 + T''(1,3)+(2,2) + T3rd + T4th d1^4/24 ALIVE    [5]
#   U(pos12): U'd3 + U''(1,2) + U3rd d1^3/6 FIRST ALIVE            [3]
#   V(pos13): V'd2 + V'' d1^2/2 FIRST ALIVE                         [2]
#   W(pos14): W'd1 FIRST ALIVE                                      [1]
#   X(pos15): X(c0)                                                 [1]
#   (175 terms; G'd14 on the unknown side, d14 = -e15)
Wb0 = peval(pderiv(W_poly), B0)                                      # dW/db
Vbb0 = peval(pderiv(pderiv(V_poly)), B0)                             # d2V/db2
Ubbb0 = peval(pderiv(pderiv(pderiv(U_poly))), B0)                   # d3U/db3
Tbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(T_poly)))), B0)          # d4T/db4
Sbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly))))), B0)  # d5S/db5
Rbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly)))))), B0)  # d6R/db6
Qbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly))))))), B0)  # d7Q/db7
X0 = peval(X_poly, B0)
Wc0 = Wb0 * (D(-1) / ALPHA)                # W'(c0)   = -W_b/alpha
Vcc0 = Vbb0 / (ALPHA * ALPHA)              # V''(c0)  = V_bb/alpha^2
Uccc0 = -Ubbb0 / (ALPHA ** 3)              # U3rd(c0) = -U_bbb/alpha^3
Tcccc0 = Tbbbb0 / (ALPHA ** 4)             # T4th(c0) = T_bbbb/alpha^4
Sccccc0 = -Sbbbbb0 / (ALPHA ** 5)          # S5th(c0) = -S_bbbbb/alpha^5
Rcccccc0 = Rbbbbbb0 / (ALPHA ** 6)         # R6th(c0) = R_bbbbbb/alpha^6
Qccccccc0 = -Qbbbbbbb0 / (ALPHA ** 7)      # Q7th(c0) = -Q_bbbbbbb/alpha^7
E15 = (''' + E15_DFORM + ''') / Gp
D14 = -E15

# K2764 published'''
rep('''D13 = -E14

# K2764 published''', e15block)

# ---------- 4) K2774 regression constants ----------
K2774_FULL = {
    'W0': '-54.49838791014612985994234136543508524324350425225033304904570479420356394791378359237080972885524115776659046688250997054819213946',
    'Vc0': '58.05068912910403950654490625013487362464139818065623282758274212098719181838067040744477910730033194878651920304458574949788391923',
    'Ucc0': '-39.45807415916295024601143719194333685620534720916588930023615323458283953572254308781902898418773391920480290090949897654463930240',
    'Tccc0': '9.693703879514469062810518349483497255897462499120320350151473055696473637602713988760195995495863924475817287353165311667254943802',
    'Scccc0': '7.992549414422653328655141211542781976773634961472123651576745689520048429493829573013739337039745119132938148136035463125633258781',
    'Rccccc0': '-7.091009669604015411720211645021870030880037340967565815300153154371004621521406455228546952158742440544715082056504407128756540129',
    'Qcccccc0': '1.663856002435359268629550387026039463006408480526722863114899059725450155011113257085906869715865854551129155410898272067743521808',
    'Pccccccc0': '-0.06090568666959832829592209338859205031460785048261484937704688501299825953827865552018726440005137612152597090644176371847554684914',
    'E14': '937.2950458409538196438349580760609509485987472590902300791060993905405840165706664866172608184828138355961299402672197545229985457',
}
k2774_lines = '\n'.join(
    f'K2774_{k} = D("{v[:55]}")' for k, v in K2774_FULL.items())
rep('''K2773_E13 = D("-467.89439837484309316866589666831911899995028125866624")
''',
'''K2773_E13 = D("-467.89439837484309316866589666831911899995028125866624")
# K2774 published 60-digit regression targets (prec130 e14fourteenth kit output)
''' + k2774_lines + '''
''')

# ---------- 5) GHKLM closed path: add X15/Y15/X ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W
''',
'''    p15v = TAU * (b ** 15 + 2 * b ** 14)
    q15v = TAU * (b ** 15 + b ** 14 * half)
    r15v = 2 * TAU * b ** 14
''' + gen_xy('X15', 'p', 'sinA', 'cosA', 15) + '''
''' + gen_xy('Y15', 'q', 'sinB', 'cosB', 15) + '''
    X = SQ2 * half * (
''' + gen_wN_val(15) + '''
        ) \\
        + 2 * (sinA * Y15 + X1 * Y14 + X2 * Y13 + X3 * Y12 + X4 * Y11
               + X5 * Y10 + X6 * Y9 + X7 * Y8 + X8 * Y7 + X9 * Y6
               + X10 * Y5 + X11 * Y4 + X12 * Y3 + X13 * Y2 + X14 * Y1
               + X15 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b))''')
rep('''        d13 = abs(Vf - Vp_)
        d14 = abs(Wf - Wp_)
        # relative two-path: 9th..14th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8) at b0-1, so absolute
        # prec-62 roundoff ~4e-58 there; compare relative.''',
'''        d13 = abs(Vf - Vp_)
        d14 = abs(Wf - Wp_)
        d15 = abs(Xf - Xp_)
        # relative two-path: 9th..15th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8) at b0-1, so
        # absolute prec-62 roundoff ~4e-58 there; compare relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf)) < D(10) ** -58''')
rep('''          f" |W reldiff|={rdiff(d14, Wf):.1E}")''',
'''          f" |W reldiff|={rdiff(d14, Wf):.1E}"
          f" |X reldiff|={rdiff(d15, Xf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..W at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..X at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("P6th(c0)", Pcccccc0, K2773_Pcccccc0), ("e13", E13, K2773_E13)]''',
'''           ("P6th(c0)", Pcccccc0, K2773_Pcccccc0), ("e13", E13, K2773_E13),
           ("W(c0)", W0, K2774_W0), ("V'(c0)", Vc0, K2774_Vc0),
           ("U''(c0)", Ucc0, K2774_Ucc0), ("T3rd(c0)", Tccc0, K2774_Tccc0),
           ("S4th(c0)", Scccc0, K2774_Scccc0), ("R5th(c0)", Rccccc0, K2774_Rccccc0),
           ("Q6th(c0)", Qcccccc0, K2774_Qcccccc0),
           ("P7th(c0)", Pccccccc0, K2774_Pccccccc0), ("e14", E14, K2774_E14)]''')
rep('P("(2) regression vs K2764..K2773 published 60-digit values:")',
    'P("(2) regression vs K2764..K2774 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (10x) + R16 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv = GHKLM(b)''', 10)
rep('''            P(f"    j={j} c=c0{dc:+d}: R15 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R15 = {float(R):+.6e}")
    P("")
    P("(3k) fifteenth-order residual R16 = (T_lo - ... - X/j^15)*j^16 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15)) * j ** 16
            P(f"    j={j} c=c0{dc:+d}: R16 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) (4k) e15 section after (4j) ----------
rep('''    P(f"    K2773 recorded: e14 ~= +937.295 (prec130 e14_j 2-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12:")''',
'''    P(f"    K2773 recorded: e14 ~= +937.295 (prec130 e14_j 2-point flat)")
    P("")
    P("(4k) closed-form e15:")
    P(f"    X(c0)    = {str(X0)[:55]}")
    P(f"    W'(c0)   = {str(Wc0)[:55]}   (= -W_b(b0)/alpha, first alive)")
    P(f"    V''(c0)  = {str(Vcc0)[:55]}   (= V_bb(b0)/alpha^2, first alive)")
    P(f"    U3rd(c0) = {str(Uccc0)[:55]}   (= -U_bbb(b0)/alpha^3, first alive)")
    P(f"    T4th(c0) = {str(Tcccc0)[:55]}   (= T_bbbb(b0)/alpha^4, first alive)")
    P(f"    S5th(c0) = {str(Sccccc0)[:55]}   (= -S_bbbbb(b0)/alpha^5, first alive)")
    P(f"    R6th(c0) = {str(Rcccccc0)[:55]}   (= R_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    Q7th(c0) = {str(Qccccccc0)[:55]}   (= -Q_bbbbbbb(b0)/alpha^7, first alive)")
    P("    P8th(c0) = 0 identically (P is degree 7 in b; r <= min(7, 15-7) = 7)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E15)[:55]}")
    P(f"       = {float(E15):.12f}")
    P("    K2774 recorded: e15 ~= -1892.667 (prec130 e15_j 2-point flat)")
    P("    K2774 preview X(c0) ~= +153.4 is CORRECTED by this closed form: that preview")
    P("    was prec62 correlated noise (R15@j=1e4 and R14 excess share the same tLoX")
    P("    noise field; excess14*j = excess15 = +72.15); true X(c0) = +81.2261")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13:")''')

# ---------- 10) Newton loop: add e16_j ----------
rep('''        e15j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)) * j ** 13
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e13_j = {float(e13j):+.4f}  e14_j = {float(e14j):+.4f}"
          f"  e15_j = {float(e15j):+.2f}")''',
'''        e15j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)) * j ** 13
        e16j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13)) * j ** 14
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e14_j = {float(e14j):+.4f}  e15_j = {float(e15j):+.4f}"
          f"  e16_j = {float(e16j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e14 = {str(E14)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + O(j^-14),")
    P(f"  d13 = -e14 = {float(D13):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + O(j^-13)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e15 = {str(E15)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + O(j^-15),")
    P(f"  d14 = -e15 = {float(D14):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + O(j^-14)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e15fifteenth.py', 'w').write(src)
print('e15fifteenth.py written,', len(src), 'bytes')
print('E15 D-form groups:', len(E15_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E15_DISPLAY[:120])
