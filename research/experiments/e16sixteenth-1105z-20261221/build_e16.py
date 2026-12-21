#!/usr/bin/env python3
# build_e16.py - generate e16sixteenth.py from e15fifteenth.py (K2776 kit).
#
# Same machine-generated-equation policy as build_e13/e14/e15 (K2773/4/5):
# the 230-term e16 equation is generated from the d-multiset table
# (letter positions, degree rule r <= min(pos, 16-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=15 must reproduce the
#       published (K2775, byte-published) E15 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq16.py.
# Composition table (a16/b16/cos16) machinery is shared with build_e15.py.
# n=16 needs the new named power polys p1_16, p2_8, p4_4, p8_2, p16
# (16 = 1*16 = 2*8 = 4+4+4+4 = 8+8 uniform partitions; 16 = 2^4).
# New letter at position 16 is Y (degree-16 poly in b); identifier Y does
# not collide with the b_k value variables Y1..Y16 (verified by grep).
# Q^(8)(c0) is the TOP derivative of Q (degree 8): r <= min(8, 16-8) = 8
# admits it for the first (and last) time.

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e15fifteenth.py').read()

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
    lines.append('        ) \\')
    lines.append('        + (')
    lines.append(f'        r{n}v \\')
    st = sin_terms('r', 'val', n)
    for i, (c, t) in enumerate(st):
        lines.append(f'        + ({frac_str(c)}) * {t}' + (' \\' if i < len(st) - 1 else ''))
    lines.append('        )')
    return '\n'.join(lines)

# selftest: composition table fingerprints
assert sum(len(multisets(15, m)) for m in range(1, 16)) == 176  # p(15)
assert sum(len(multisets(16, m)) for m in range(1, 17)) == 231  # p(16)
assert coef((1,) * 16) == Fraction(1, 20922789888000)           # 1/16!
assert coef((2,) * 8) == Fraction(1, factorial(8))            # 1/8! = 1/40320
assert coef((8, 8)) == Fraction(1, 2)
assert coef((4, 4, 4, 4)) == Fraction(1, factorial(4))         # 1/24
assert sign_cos(16) == 1 and sign_sin(15) == -1 and sign_cos(14) == -1
print('composition selftest OK (n=16, p(16)=231)')

# ---------- e16 equation generator (degree rule r <= min(pos, n-pos)) ----------
N_E = 16
LSEQ = '?GHKLMNPQRSTUVWXY'        # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. X0 / Y0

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

# ---------- build-time wall (a): n=15 generator must reproduce published E15 ----------
m = re.search(r'\n(E15 = \(.*?)\nD14 = -E15', src, re.S)
assert m, 'E15 expression not found in e15fifteenth.py'
pub_e15 = m.group(1)
gen_e15_expr = 'E15 = (' + gen_dform(15) + ') / Gp'

names = set()
for nm in ['Hc0', 'Hcc0', 'Kc0', 'Kcc0', 'Kccc0', 'Lc0', 'Lcc0', 'Lccc0',
           'Lcccc0', 'Mc0', 'Mcc0', 'Mccc0', 'Mcccc0', 'Mccccc0', 'Nc0',
           'Ncc0', 'Nccc0', 'Ncccc0', 'Nccccc0', 'Ncccccc0', 'Pc0', 'Pcc0',
           'Pccc0', 'Pcccc0', 'Pccccc0', 'Pcccccc0', 'Pccccccc0', 'Qc0',
           'Qcc0', 'Qccc0', 'Qcccc0', 'Qccccc0', 'Qcccccc0', 'Qccccccc0',
           'Rc0', 'Rcc0', 'Rccc0', 'Rcccc0', 'Rccccc0', 'Rcccccc0', 'Sc0',
           'Scc0', 'Sccc0', 'Scccc0', 'Sccccc0', 'Tc0', 'Tcc0', 'Tccc0',
           'Tcccc0', 'Uc0', 'Ucc0', 'Uccc0', 'Vc0', 'Vcc0', 'Wc0', 'X0',
           'Gp', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9',
           'D10', 'D11', 'D12', 'D13', 'D14']:
    names.add(nm)
rng = 12345
def rv():
    global rng
    rng = (rng * 1103515245 + 12345) % (2 ** 31)
    v = Fraction(rng % 97 - 48, rng % 13 + 1)
    return v if v != 0 else Fraction(1, 3)   # never 0 (Gp is a divisor)
ns = {nm: rv() for nm in names}
v1 = eval(pub_e15.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e15_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=15 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e15.split('=', 1)[1], {}, dict(ns2)) == eval(gen_e15_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=15 generator reproduces published E15 exactly (2 Fraction rounds)')

# n=16 structural selftest
g16 = eq_groups(16)
cnts = {p: sum(len(mss) for _, r, mss in
               [(pp, rr, mm) for pp, rr, mm in g16 if pp == p]) for p, _, _ in g16}
expect = {2: 8, 3: 21, 4: 34, 5: 37, 6: 35, 7: 28, 8: 22, 9: 15, 10: 11,
          11: 7, 12: 5, 13: 3, 14: 2, 15: 1, 16: 1}
assert cnts == expect, cnts
assert sum(expect.values()) == 230
assert dterm((1,) * 8) == 'D1 ** 8 / 40320'
assert dterm((1,) * 7 + (2,)) == 'D1 ** 7 * D2 / 5040'
assert dterm((1, 1, 7)) == 'D1 ** 2 * D7 / 2'
assert eterm((1,) * 8) == 'gamma^8/40320'
assert eterm((1,) * 7 + (2,)) == 'gamma^7*delta/5040'
print('n=16 equation selftest OK (230 terms, survival table', expect, ')')

E16_DFORM = gen_dform(16)
E16_DISPLAY = gen_display(16)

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
    out = '    P("' + lines[0] + '"'
    for ln in lines[1:]:
        out += '\n      "' + ln + '"'
    out += ')'
    return out

DISPLAY_P = wrap_display(E16_DISPLAY)

# ---------- 1) header ----------
rep('''# e15fifteenth.py - closed form of the fifteenth-order crossing constant e15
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
#  convolution of the d-array (route (b)).''',
'''# e16sixteenth.py - closed form of the sixteenth-order crossing constant e16
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d15/j^15 + O(j^-16),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e15/j^13 + e16/j^14 + O(j^-15)
# (K2775 next-task 1: e16 ~= +3848.58 (prec130 e16_j 4-point flat);
#  closed form derived and 60-digit verified here.)
# Extends e15fifteenth.py (K2775 kit: e15 closed form) to sixteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY continues (P is degree 7 in b; from n=15).
# NOTE 2: Q^(8)(c0) is ALIVE for the first time (Q is degree 8 in b;
#  r <= min(8, 16-8) = 8 at pos=8 -- the TOP derivative of Q enters, and
#  this is the LAST order at which any new Q-derivative can appear).
#  Also first alive: R7th, S6th, T5th, U4th, V3rd, W'', X'; Y(c0) is the
#  new constant (position 16, degree-16 poly in b; identifier Y does not
#  collide with the b_k value variables Y1..Y16 (verified by grep)).
# NOTE 3: the 16th-order Taylor-composition coefficients (a16/b16/cos16,
#  X16/Y16/Y) AND the full 230-term e16 equation are machine-generated
#  from composition/multiset tables by build_e16.py; the generator
#  reproduces the published E15 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a16.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq16.py re-derives the e16 equation by per-letter Decimal
#  convolution of the d-array (route (b)).''')

# ---------- 2) sixteenth-order block before B0 ----------
sixteenth = '''
# ---------- sixteenth order (for e16) ----------
p16 = padd(pmul(pscale(VAR, TAU), ''' + chain(15) + '''),   # tau(b^16+2b^15)
          pscale(''' + chain(15) + ''', 2 * TAU))
q16 = padd(pmul(pscale(VAR, TAU), ''' + chain(15) + '''),   # tau(b^16+b^15/2)
          pscale(''' + chain(15) + ''', TAU * half))
r16 = pscale(''' + chain(15) + ''', 2 * TAU)        # 2 tau b^15
# additional named power polys (16th order needs p1^16, p2^8, p4^4, p8^2;
# 16 = 1*16 = 2*8 = 4+4+4+4 = 8+8 uniform partitions, 16 = 2^4)
p1_16 = pmul(p1_15, p1); p2_8 = pmul(p2_7, p2); p4_4 = pmul(p4_3, p4)
p8_2 = pmul(p8, p8)
q1_16 = pmul(q1_15, q1); q2_8 = pmul(q2_7, q2); q4_4 = pmul(q4_3, q4)
q8_2 = pmul(q8, q8)
r1_16 = pmul(r1_15, r1); r2_8 = pmul(r2_7, r2); r4_4 = pmul(r4_3, r4)
r8_2 = pmul(r8, r8)
# a16/b16/cos16 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_16 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_16/m!, [cos X]_16 likewise m even):
''' + gen_ab('a16', 'p', 'sinA', 'cosA', 16) + '''
''' + gen_ab('b16', 'q', 'sinB', 'cosB', 16) + '''
''' + gen_cosN(16) + '''
Y_poly = padd(pscale(cos16, SQ2 * half),
              pscale(padd(pmul(const(sinA), b16), pmul(a1, b15),
                          pmul(a2, b14), pmul(a3, b13), pmul(a4, b12),
                          pmul(a5, b11), pmul(a6, b10), pmul(a7, b9),
                          pmul(a8, b8), pmul(a9, b7), pmul(a10, b6),
                          pmul(a11, b5), pmul(a12, b4), pmul(a13, b3),
                          pmul(a14, b2), pmul(a15, b1), pscale(a16, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', sixteenth)

# ---------- 3) e16 computation after D14 = -E15 ----------
e16block = '''D14 = -E15
# ---------- sixteenth order: e16 = -d15 (j^-16 coefficient comparison) ----------
# Degree rule r <= min(pos, 16-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 16-pos):
#   H(pos2): H'd14 + H''(pairs14)                                  [8 terms]
#   K(pos3): K'd13 + K''(pairs13) + K3rd(triples13)                [21]
#   L(pos4): L'd12 + L''..L4th(quads12)                             [34]
#   M(pos5): M'd11 + M''..M5th(quints11)                            [37]
#   N(pos6): N'd10 + N''..N6th(sixts10) -- N7th = 0 IDENTICALLY     [35]
#   P(pos7): P'd9 + .. + P7th(septs9) -- P8th = 0 IDENTICALLY      [28]
#   Q(pos8): Q'd8 + .. + Q8th d1^8/40320 FIRST ALIVE (Q deg 8)    [22]
#   R(pos9): R'd7 + .. + R7th d1^7/5040 FIRST ALIVE               [15]
#   S(pos10): S'd6 + .. + S6th d1^6/720 FIRST ALIVE                [11]
#   T(pos11): T'd5 + .. + T5th d1^5/120 FIRST ALIVE                [7]
#   U(pos12): U'd4 + .. + U4th d1^4/24 FIRST ALIVE                 [5]
#   V(pos13): V'd3 + V''(1,2) + V3rd d1^3/6 FIRST ALIVE             [3]
#   W(pos14): W'd2 + W'' d1^2/2 FIRST ALIVE                          [2]
#   X(pos15): X'd1 FIRST ALIVE                                      [1]
#   Y(pos16): Y(c0)                                                 [1]
#   (230 terms; G'd15 on the unknown side, d15 = -e16)
Xb0 = peval(pderiv(X_poly), B0)                                      # dX/db
Wbb0 = peval(pderiv(pderiv(W_poly)), B0)                             # d2W/db2
Vbbb0 = peval(pderiv(pderiv(pderiv(V_poly))), B0)                   # d3V/db3
Ubbbb0 = peval(pderiv(pderiv(pderiv(pderiv(U_poly)))), B0)          # d4U/db4
Tbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly))))), B0)  # d5T/db5
Sbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly)))))), B0)  # d6S/db6
Rbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly))))))), B0)  # d7R/db7
Qbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly)))))))), B0)  # d8Q/db8
Y0 = peval(Y_poly, B0)
Xc0 = Xb0 * (D(-1) / ALPHA)                # X'(c0)   = -X_b/alpha
Wcc0 = Wbb0 / (ALPHA * ALPHA)              # W''(c0)  = W_bb/alpha^2
Vccc0 = -Vbbb0 / (ALPHA ** 3)              # V3rd(c0) = -V_bbb/alpha^3
Ucccc0 = Ubbbb0 / (ALPHA ** 4)             # U4th(c0) = U_bbbb/alpha^4
Tccccc0 = -Tbbbbb0 / (ALPHA ** 5)           # T5th(c0) = -T_bbbbb/alpha^5
Scccccc0 = Sbbbbbb0 / (ALPHA ** 6)         # S6th(c0) = S_bbbbbb/alpha^6
Rccccccc0 = -Rbbbbbbb0 / (ALPHA ** 7)      # R7th(c0) = -R_bbbbbbb/alpha^7
Qcccccccc0 = Qbbbbbbbb0 / (ALPHA ** 8)    # Q8th(c0) = Q_bbbbbbbb/alpha^8
E16 = (''' + E16_DFORM + ''') / Gp
D15 = -E16

# K2764 published'''
rep('''D14 = -E15

# K2764 published''', e16block)

# ---------- 4) K2775 regression constants ----------
K2775_FULL = {
    'X0': '81.22609630979419248542805815540445520569156515933987653561193726050809329443563910757567168106801810590233005632012776253047702521',
    'Wc0': '-96.91075181587322716872397396562955670594419063585058804252808669435823180870338432947773827956365076871407265750999937941020197927',
    'Vcc0': '78.65467129999295976928832350808499768632438449267019849964588457677857274206459274031419202726884887278160151610707765316838874953',
    'Uccc0': '-31.95616273947281908171894340228941654367790858582619614866768381111065816807176373727917554666363411692287026446653497612396864439',
    'Tcccc0': '-7.713515194800030960094942275787380385910713284838316443439931847954255959057184867752915744898034145632997055812781525095560096493',
    'Sccccc0': '15.50578945811358938568603480416379280454267491073808798038483419295260015689522943155430180949187352676511326418000938372376036863',
    'Rcccccc0': '-6.014464817418372952615236202644186424169534625659340604894650691597140322179123927719300084494614997071564910467509687859171504733',
    'Qccccccc0': '0.6126069315290148143375225883539570663803446364565424126950138908914400541169651644071179060075710205540897639018011143019383142524',
    'E15': '-1892.666967806056450244795589704896388337220061134146196988292563997086711090467011085504377190050596814028157914661582714287953180',
}
k2775_lines = '\n'.join(
    f'K2775_{k} = D("{v[:55]}")' for k, v in K2775_FULL.items())
rep('''K2774_E14 = D("937.295045840953819643834958076060950948598747259090230")
''',
'''K2774_E14 = D("937.295045840953819643834958076060950948598747259090230")
# K2775 published 60-digit regression targets (prec130 e15fifteenth kit output)
''' + k2775_lines + '''
''')

# ---------- 5) GHKLM closed path: add X16/Y16/Y ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X
''',
'''    p16v = TAU * (b ** 16 + 2 * b ** 15)
    q16v = TAU * (b ** 16 + b ** 15 * half)
    r16v = 2 * TAU * b ** 15
''' + gen_xy('X16', 'p', 'sinA', 'cosA', 16) + '''
''' + gen_xy('Y16', 'q', 'sinB', 'cosB', 16) + '''
    Y = SQ2 * half * (
''' + gen_wN_val(16) + '''
        ) \\
        + 2 * (sinA * Y16 + X1 * Y15 + X2 * Y14 + X3 * Y13 + X4 * Y12
               + X5 * Y11 + X6 * Y10 + X7 * Y9 + X8 * Y8 + X9 * Y7
               + X10 * Y6 + X11 * Y5 + X12 * Y4 + X13 * Y3 + X14 * Y2
               + X15 * Y1 + X16 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b))''')
rep('''        d13 = abs(Vf - Vp_)
        d14 = abs(Wf - Wp_)
        d15 = abs(Xf - Xp_)
        # relative two-path: 9th..15th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8) at b0-1, so
        # absolute prec-62 roundoff ~4e-58 there; compare relative.''',
'''        d13 = abs(Vf - Vp_)
        d14 = abs(Wf - Wp_)
        d15 = abs(Xf - Xp_)
        d16 = abs(Yf - Yp_)
        # relative two-path: 9th..16th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf)) < D(10) ** -58''')
rep('''          f" |W reldiff|={rdiff(d14, Wf):.1E}"
          f" |X reldiff|={rdiff(d15, Xf):.1E}")''',
'''          f" |W reldiff|={rdiff(d14, Wf):.1E}"
          f" |X reldiff|={rdiff(d15, Xf):.1E}"
          f" |Y reldiff|={rdiff(d16, Yf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..X at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..Y at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("P6th(c0)", Pcccccc0, K2773_Pcccccc0), ("e13", E13, K2773_E13),
           ("W(c0)", W0, K2774_W0), ("V'(c0)", Vc0, K2774_Vc0),
           ("U''(c0)", Ucc0, K2774_Ucc0), ("T3rd(c0)", Tccc0, K2774_Tccc0),
           ("S4th(c0)", Scccc0, K2774_Scccc0), ("R5th(c0)", Rccccc0, K2774_Rccccc0),
           ("Q6th(c0)", Qcccccc0, K2774_Qcccccc0),
           ("P7th(c0)", Pccccccc0, K2774_Pccccccc0), ("e14", E14, K2774_E14)]''',
'''           ("P6th(c0)", Pcccccc0, K2773_Pcccccc0), ("e13", E13, K2773_E13),
           ("W(c0)", W0, K2774_W0), ("V'(c0)", Vc0, K2774_Vc0),
           ("U''(c0)", Ucc0, K2774_Ucc0), ("T3rd(c0)", Tccc0, K2774_Tccc0),
           ("S4th(c0)", Scccc0, K2774_Scccc0), ("R5th(c0)", Rccccc0, K2774_Rccccc0),
           ("Q6th(c0)", Qcccccc0, K2774_Qcccccc0),
           ("P7th(c0)", Pccccccc0, K2774_Pccccccc0), ("e14", E14, K2774_E14),
           ("X(c0)", X0, K2775_X0), ("W'(c0)", Wc0, K2775_Wc0),
           ("V''(c0)", Vcc0, K2775_Vcc0), ("U3rd(c0)", Uccc0, K2775_Uccc0),
           ("T4th(c0)", Tcccc0, K2775_Tcccc0), ("S5th(c0)", Sccccc0, K2775_Sccccc0),
           ("R6th(c0)", Rcccccc0, K2775_Rcccccc0),
           ("Q7th(c0)", Qccccccc0, K2775_Qccccccc0), ("e15", E15, K2775_E15)]''')
rep('P("(2) regression vs K2764..K2774 published 60-digit values:")',
    'P("(2) regression vs K2764..K2775 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (11x) + R17 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv = GHKLM(b)''', 11)
rep('''            P(f"    j={j} c=c0{dc:+d}: R16 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R16 = {float(R):+.6e}")
    P("")
    P("(3l) sixteenth-order residual R17 = (T_lo - ... - Y/j^16)*j^17 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)) * j ** 17
            P(f"    j={j} c=c0{dc:+d}: R17 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) (4l) e16 section after (4k) ----------
rep('''    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13:")''',
'''    P("")
    P("(4l) closed-form e16:")
    P(f"    Y(c0)    = {str(Y0)[:55]}")
    P(f"    X'(c0)   = {str(Xc0)[:55]}   (= -X_b(b0)/alpha, first alive)")
    P(f"    W''(c0)  = {str(Wcc0)[:55]}   (= W_bb(b0)/alpha^2, first alive)")
    P(f"    V3rd(c0) = {str(Vccc0)[:55]}   (= -V_bbb(b0)/alpha^3, first alive)")
    P(f"    U4th(c0) = {str(Ucccc0)[:55]}   (= U_bbbb(b0)/alpha^4, first alive)")
    P(f"    T5th(c0) = {str(Tccccc0)[:55]}   (= -T_bbbbb(b0)/alpha^5, first alive)")
    P(f"    S6th(c0) = {str(Scccccc0)[:55]}   (= S_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    R7th(c0) = {str(Rccccccc0)[:55]}   (= R_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    Q8th(c0) = {str(Qcccccccc0)[:55]}   (= Q_bbbbbbbb(b0)/alpha^8, first alive)")
    P("    -- TOP derivative of Q (degree 8): r <= min(8, 16-8) = 8 admits it;")
    P("    this is the LAST order at which a new Q-derivative can appear)")
    P("    P8th(c0) = 0 identically (P is degree 7 in b; continues from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E16)[:55]}")
    P(f"       = {float(E16):.12f}")
    P("    K2775 recorded: e16 ~= +3848.58 (prec130 e16_j 4-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14:")''')

# ---------- 10) Newton loop: add e17_j ----------
rep('''        e16j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13)) * j ** 14
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e14_j = {float(e14j):+.4f}  e15_j = {float(e15j):+.4f}"
          f"  e16_j = {float(e16j):+.2f}")''',
'''        e16j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13)) * j ** 14
        e17j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14)) * j ** 15
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e15_j = {float(e15j):+.4f}  e16_j = {float(e16j):+.4f}"
          f"  e17_j = {float(e17j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e15 = {str(E15)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + O(j^-15),")
    P(f"  d14 = -e15 = {float(D14):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + O(j^-14)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e16 = {str(E16)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + O(j^-16),")
    P(f"  d15 = -e16 = {float(D15):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + O(j^-15)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e16sixteenth.py', 'w').write(src)
print('e16sixteenth.py written,', len(src), 'bytes')
print('E16 D-form groups:', len(E16_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E16_DISPLAY[:120])
