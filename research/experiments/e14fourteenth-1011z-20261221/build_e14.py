#!/usr/bin/env python3
# build_e14.py - generate e14fourteenth.py from e13thirteenth.py (K2774 kit).
#
# Same machine-generated-equation policy as build_e13.py (K2773): the
# 134-term e14 equation is generated from the d-multiset table (letter
# positions, degree rule r <= min(pos, 14-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=13 must reproduce the
#       published (K2773, byte-published) E13 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq14.py.
# Composition table (a14/b14/cos14) machinery is shared with build_e13.py.
# n=14 needs the new named power polys p7^2, p2^7, p1^14 (14 = 7+7 =
# 2*7 = 1*14 uniform partitions; 14 is not prime, unlike 13).

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e13thirteenth.py').read()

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
assert sum(len(multisets(13, m)) for m in range(1, 14)) == 101  # p(13)
assert sum(len(multisets(14, m)) for m in range(1, 15)) == 135  # p(14)
assert coef((1,) * 14) == Fraction(1, 87178291200)               # 1/14!
assert coef((1,) * 12 + (2,)) == Fraction(13, factorial(13))     # 13/13!
assert coef((7, 7)) == Fraction(1, 2)
assert coef((2,) * 7) == Fraction(1, factorial(7))              # 1/5040
assert coef((1, 1, 1, 2, 2, 2)) == Fraction(1, 36)      # K2768 lesson
assert sign_cos(14) == -1 and sign_sin(13) == 1 and sign_cos(12) == 1
print('composition selftest OK (n=14, p(14)=135)')

# ---------- e14 equation generator (degree rule r <= min(pos, n-pos)) ----------
N_E = 14
LSEQ = '?GHKLMNPQRSTUVW'         # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. V0 / W0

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
    """display string 'e<n> = (...)/G'\\''(c0)' in the e13 print style."""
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

# ---------- build-time wall (a): n=13 generator must reproduce published E13 ----------
m = re.search(r'\n(E13 = \(.*?)\nD12 = -E13', src, re.S)
assert m, 'E13 expression not found in e13thirteenth.py'
pub_e13 = m.group(1)
gen_e13_expr = 'E13 = (' + gen_dform(13) + ') / Gp'

names = set()
for nm in ['Hc0', 'Hcc0', 'Kc0', 'Kcc0', 'Kccc0', 'Lc0', 'Lcc0', 'Lccc0',
           'Lcccc0', 'Mc0', 'Mcc0', 'Mccc0', 'Mcccc0', 'Mccccc0', 'Nc0',
           'Ncc0', 'Nccc0', 'Ncccc0', 'Nccccc0', 'Ncccccc0', 'Pc0', 'Pcc0',
           'Pccc0', 'Pcccc0', 'Pccccc0', 'Pcccccc0', 'Qc0', 'Qcc0', 'Qccc0',
           'Qcccc0', 'Qccccc0', 'Rc0', 'Rcc0', 'Rccc0', 'Rcccc0', 'Sc0',
           'Scc0', 'Sccc0', 'Tc0', 'Tcc0', 'Uc0', 'V0', 'Gp',
           'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10',
           'D11', 'D12']:
    names.add(nm)
rng = 12345
def rv():
    global rng
    rng = (rng * 1103515245 + 12345) % (2 ** 31)
    v = Fraction(rng % 97 - 48, rng % 13 + 1)
    return v if v != 0 else Fraction(1, 3)   # never 0 (Gp is a divisor)
ns = {nm: rv() for nm in names}
v1 = eval(pub_e13.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e13_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=13 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e13.split('=', 1)[1], {}, dict(ns2)) == \
       eval(gen_e13_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=13 generator reproduces published E13 exactly (2 Fraction rounds)')

# n=14 structural selftest
g14 = eq_groups(14)
cnts = {p: sum(len(mss) for _, r, mss in
               [(pp, rr, mm) for pp, rr, mm in g14 if pp == p]) for p, _, _ in g14}
expect = {2: 7, 3: 16, 4: 23, 5: 23, 6: 20, 7: 15, 8: 11, 9: 7, 10: 5,
          11: 3, 12: 2, 13: 1, 14: 1}
assert cnts == expect, cnts
assert sum(expect.values()) == 134
assert dterm((1, 1, 7)) == 'D1 ** 2 * D7 / 2'
assert dterm((1,) * 6 + (2,)) == 'D1 ** 6 * D2 / 720'
assert dterm((1,) * 7) == 'D1 ** 7 / 5040'
assert eterm((1, 1, 7)) == 'gamma^2*e8/2'
assert eterm((1,) * 6 + (2,)) == 'gamma^6*delta/720'
print('n=14 equation selftest OK (134 terms, survival table', expect, ')')

E14_DFORM = gen_dform(14)
E14_DISPLAY = gen_display(14)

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

DISPLAY_P = wrap_display(E14_DISPLAY)

# ---------- 1) header ----------
rep('''# e13thirteenth.py - closed form of the thirteenth-order crossing constant e13
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d12/j^12 + O(j^-13),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e12/j^10 + e13/j^11 + O(j^-12)
# (K2772 next-task 1: e13 ~= -467.894 (prec130 e13_j 3-point flat);
#  closed form derived and 60-digit verified here.)
# Extends e12twelfth.py (K2772 kit: e12 closed form) to thirteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY (N is degree 6 in b): the degree rule
#  r <= min(pos, 13-pos) kills r=7 at pos=6 -- the first vanishing
#  higher derivative of the letter sequence (K2772 next-task 1 conjecture
#  confirmed structurally).
# NOTE 2: P^(6)(c0), Q^(5)(c0), R^(4)(c0), S3rd(c0), T''(c0), U'(c0) are
#  all ALIVE for the first time (P degree 7, Q degree 8, R degree 9,
#  S degree 10, T degree 11, U degree 12 in b); V(c0) is the new constant.
# NOTE 3: the 13th-order Taylor-composition coefficients (a13/b13/cos13,
#  X13/Y13/V) AND the full 100-term e13 equation are machine-generated
#  from composition/multiset tables by build_e13.py (K2768 1/36-vs-1/12
#  and K2772 (2,2,5)-partition lessons); the generator reproduces the
#  published E12 equation exactly under random Fraction evaluation
#  (wall (a)), dbg_a13.py re-derives the composition coefficients
#  independently by float64 truncated-series multiplication, and
#  dbg_eq13.py re-derives the e13 equation by per-letter Decimal
#  convolution of the d-array (route (b)).''',
'''# e14fourteenth.py - closed form of the fourteenth-order crossing constant e14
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
#  convolution of the d-array (route (b)).''')

# ---------- 2) fourteenth-order block before B0 ----------
fourteenth = '''
# ---------- fourteenth order (for e14) ----------
p14 = padd(pmul(pscale(VAR, TAU), ''' + chain(13) + '''),   # tau(b^14+2b^13)
          pscale(''' + chain(13) + ''', 2 * TAU))
q14 = padd(pmul(pscale(VAR, TAU), ''' + chain(13) + '''),   # tau(b^14+b^13/2)
          pscale(''' + chain(13) + ''', TAU * half))
r14 = pscale(''' + chain(13) + ''', 2 * TAU)        # 2 tau b^13
# additional named power polys (14th order needs p7^2, p2^7, p1^14;
# 14 = 7+7 = 2*7 = 1*14 uniform partitions, unlike prime 13)
p7_2 = pmul(p7, p7); p2_7 = pmul(p2_6, p2); p1_14 = pmul(p1_13, p1)
q7_2 = pmul(q7, q7); q2_7 = pmul(q2_6, q2); q1_14 = pmul(q1_13, q1)
r7_2 = pmul(r7, r7); r2_7 = pmul(r2_6, r2); r1_14 = pmul(r1_13, r1)
# a14/b14/cos14 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_14 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_14/m!, [cos X]_14 likewise m even):
''' + gen_ab('a14', 'p', 'sinA', 'cosA', 14) + '''
''' + gen_ab('b14', 'q', 'sinB', 'cosB', 14) + '''
''' + gen_cosN(14) + '''
W_poly = padd(pscale(cos14, SQ2 * half),
              pscale(padd(pmul(const(sinA), b14), pmul(a1, b13),
                          pmul(a2, b12), pmul(a3, b11), pmul(a4, b10),
                          pmul(a5, b9), pmul(a6, b8), pmul(a7, b7),
                          pmul(a8, b6), pmul(a9, b5), pmul(a10, b4),
                          pmul(a11, b3), pmul(a12, b2), pmul(a13, b1),
                          pscale(a14, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', fourteenth)

# ---------- 3) e14 computation after D12 = -E13 ----------
e14block = '''D12 = -E13
# ---------- fourteenth order: e14 = -d13 (j^-14 coefficient comparison) ----------
# Degree rule r <= min(pos, 14-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 14-pos):
#   H(pos2): H'd12 + H''(pairs12)                                  [7 terms]
#   K(pos3): K'd11 + K''(pairs11) + K3rd(triples11)                [16]
#   L(pos4): L'd10 + L''..L4th(quads10)                            [23]
#   M(pos5): M'd9 + M''..M5th(quints9)                             [23]
#   N(pos6): N'd8 + N''..N6th(sixts8) -- N7th = 0 IDENTICALLY      [20]
#   P(pos7): P'd7 + .. + P7th d1^7/5040 FIRST ALIVE (top deriv.)   [15]
#   Q(pos8): Q'd6 + .. + Q6th d1^6/720 FIRST ALIVE                 [11]
#   R(pos9): R'd5 + .. + R5th d1^5/120 FIRST ALIVE                 [7]
#   S(pos10): S'd4 + S''(1,3)+(2,2) + S3rd + S4th d1^4/24 ALIVE     [5]
#   T(pos11): T'd3 + T''(1,2) + T3rd d1^3/6 FIRST ALIVE             [3]
#   U(pos12): U'd2 + U'' d1^2/2 FIRST ALIVE                         [2]
#   V(pos13): V'd1 FIRST ALIVE                                      [1]
#   W(pos14): W(c0)                                                 [1]
#   (134 terms; G'd13 on the unknown side, d13 = -e14)
Vb0 = peval(pderiv(V_poly), B0)                                      # dV/db
Ubb0 = peval(pderiv(pderiv(U_poly)), B0)                             # d2U/db2
Tbbb0 = peval(pderiv(pderiv(pderiv(T_poly))), B0)                    # d3T/db3
Sbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(S_poly)))), B0)          # d4S/db4
Rbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly))))), B0)  # d5R/db5
Qbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly)))))), B0)  # d6Q/db6
Pbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(P_poly))))))), B0)  # d7P/db7
W0 = peval(W_poly, B0)
Vc0 = Vb0 * (D(-1) / ALPHA)                # V'(c0)   = -V_b/alpha
Ucc0 = Ubb0 / (ALPHA * ALPHA)              # U''(c0)  = U_bb/alpha^2
Tccc0 = -Tbbb0 / (ALPHA ** 3)              # T3rd(c0) = -T_bbb/alpha^3
Scccc0 = Sbbbb0 / (ALPHA ** 4)             # S4th(c0) = S_bbbb/alpha^4
Rccccc0 = -Rbbbbb0 / (ALPHA ** 5)          # R5th(c0) = -R_bbbbb/alpha^5
Qcccccc0 = Qbbbbbb0 / (ALPHA ** 6)         # Q6th(c0) = Q_bbbbbb/alpha^6
Pccccccc0 = -Pbbbbbbb0 / (ALPHA ** 7)      # P7th(c0) = -P_bbbbbbb/alpha^7
E14 = (''' + E14_DFORM + ''') / Gp
D13 = -E14

# K2764 published'''
rep('''D12 = -E13

# K2764 published''', e14block)

# ---------- 4) K2773 regression constants ----------
K2773_FULL = {
    'V0': '36.23654525202024650557838386232893829048079067264901965130023611339088893864578706831306021225257315178587265117895998854425484691',
    'Uc0': '-33.99729186047257135146036481639942894284266174265004131076680809923174869671659107616129823461948832478010208195127965269802952724',
    'Tcc0': '18.54957628364430530081454887494421166715531192392855535487731252952706207851262751450806745314883892150822345576545860708429950507',
    'Sccc0': '-1.105778814725116197175033220318531932527777895914627901381528491668827304712194509952408694471485784081237587086301069291008667925',
    'Rcccc0': '-5.380423737145242762860583639707259494882415954877960945042131249092364381965051236461043252882660760086608531661777460640423024835',
    'Qccccc0': '2.753975264807006171999178027102467552968699703343859262356697407851721300194666541142575389821823679078078739589101898109705096452',
    'Pcccccc0': '-0.3396365618284616221967012461919271105322624024582316815669316553089574958894954258445015219179403066445236709930840339007316771652',
    'E13': '-467.8943983748430931686658966683191189999502812586662412700296955353354594634699134550234069824536859916780692658786438476257645695',
}
k2773_lines = '\n'.join(
    f'K2773_{k} = D("{v[:55]}")' for k, v in K2773_FULL.items())
rep('''K2772_E12 = D("235.739993472600993427393588806846992957136590880136802")
''',
'''K2772_E12 = D("235.739993472600993427393588806846992957136590880136802")
# K2773 published 60-digit regression targets (prec130 e13thirteenth kit output)
''' + k2773_lines + '''
''')

# ---------- 5) GHKLM closed path: add X14/Y14/W ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V
''',
'''    p14v = TAU * (b ** 14 + 2 * b ** 13)
    q14v = TAU * (b ** 14 + b ** 13 * half)
    r14v = 2 * TAU * b ** 13
''' + gen_xy('X14', 'p', 'sinA', 'cosA', 14) + '''
''' + gen_xy('Y14', 'q', 'sinB', 'cosB', 14) + '''
    W = SQ2 * half * (
''' + gen_wN_val(14) + '''
        ) \\
        + 2 * (sinA * Y14 + X1 * Y13 + X2 * Y12 + X3 * Y11 + X4 * Y10
               + X5 * Y9 + X6 * Y8 + X7 * Y7 + X8 * Y6 + X9 * Y5
               + X10 * Y4 + X11 * Y3 + X12 * Y2 + X13 * Y1 + X14 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b))''')
rep('''        d13 = abs(Vf - Vp_)
        # relative two-path: 9th..13th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6) at b0-1, so absolute prec-62
        # roundoff ~4e-58 there; compare relative.''',
'''        d13 = abs(Vf - Vp_)
        d14 = abs(Wf - Wp_)
        # relative two-path: 9th..14th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8) at b0-1, so absolute
        # prec-62 roundoff ~4e-58 there; compare relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf)) < D(10) ** -58''')
rep('''          f" |V reldiff|={rdiff(d13, Vf):.1E}")''',
'''          f" |V reldiff|={rdiff(d13, Vf):.1E}"
          f" |W reldiff|={rdiff(d14, Wf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..V at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..W at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("T'(c0)", Tc0, K2772_Tc0), ("e12", E12, K2772_E12)]''',
'''           ("T'(c0)", Tc0, K2772_Tc0), ("e12", E12, K2772_E12),
           ("V(c0)", V0, K2773_V0), ("U'(c0)", Uc0, K2773_Uc0),
           ("T''(c0)", Tcc0, K2773_Tcc0), ("S3rd(c0)", Sccc0, K2773_Sccc0),
           ("R4th(c0)", Rcccc0, K2773_Rcccc0), ("Q5th(c0)", Qccccc0, K2773_Qccccc0),
           ("P6th(c0)", Pcccccc0, K2773_Pcccccc0), ("e13", E13, K2773_E13)]''')
rep('P("(2) regression vs K2764..K2772 published 60-digit values:")',
    'P("(2) regression vs K2764..K2773 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (9x) + R15 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv = GHKLM(b)''', 9)
rep('''            P(f"    j={j} c=c0{dc:+d}: R14 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R14 = {float(R):+.6e}")
    P("")
    P("(3j) fourteenth-order residual R15 = (T_lo - ... - W/j^14)*j^15 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14)) * j ** 15
            P(f"    j={j} c=c0{dc:+d}: R15 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) (4j) e14 section after (4i) ----------
rep('''    P(f"    K2772 recorded: e13 ~= -467.894 (prec130 e13_j 3-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11:")''',
'''    P(f"    K2772 recorded: e13 ~= -467.894 (prec130 e13_j 3-point flat)")
    P("")
    P("(4j) closed-form e14:")
    P(f"    W(c0)    = {str(W0)[:55]}")
    P(f"    V'(c0)   = {str(Vc0)[:55]}   (= -V_b(b0)/alpha, first alive)")
    P(f"    U''(c0)  = {str(Ucc0)[:55]}   (= U_bb(b0)/alpha^2, first alive)")
    P(f"    T3rd(c0) = {str(Tccc0)[:55]}   (= -T_bbb(b0)/alpha^3, first alive)")
    P(f"    S4th(c0) = {str(Scccc0)[:55]}   (= S_bbbb(b0)/alpha^4, first alive)")
    P(f"    R5th(c0) = {str(Rccccc0)[:55]}   (= -R_bbbbb(b0)/alpha^5, first alive)")
    P(f"    Q6th(c0) = {str(Qcccccc0)[:55]}   (= Q_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    P7th(c0) = {str(Pccccccc0)[:55]}   (= -P_bbbbbbb(b0)/alpha^7, first alive; TOP derivative)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E14)[:55]}")
    P(f"       = {float(E14):.12f}")
    P(f"    K2773 recorded: e14 ~= +937.295 (prec130 e14_j 2-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12:")''')

# ---------- 10) Newton loop: add e15_j ----------
rep('''        e14j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11)) * j ** 12
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e12_j = {float(e12j):+.4f}  e13_j = {float(e13j):+.4f}"
          f"  e14_j = {float(e14j):+.2f}")''',
'''        e14j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11)) * j ** 12
        e15j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)) * j ** 13
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e13_j = {float(e13j):+.4f}  e14_j = {float(e14j):+.4f}"
          f"  e15_j = {float(e15j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e13 = {str(E13)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + O(j^-13),")
    P(f"  d12 = -e13 = {float(D12):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + O(j^-12)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e14 = {str(E14)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + O(j^-14),")
    P(f"  d13 = -e14 = {float(D13):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + O(j^-13)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e14fourteenth.py', 'w').write(src)
print('e14fourteenth.py written,', len(src), 'bytes')
print('E14 D-form groups:', len(E14_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E14_DISPLAY[:120])
