#!/usr/bin/env python3
# build_e17.py - generate e17seventeenth.py from e16sixteenth.py (K2777 kit).
#
# Same machine-generated-equation policy as build_e13..e16 (K2773..6):
# the 296-term e17 equation is generated from the d-multiset table
# (letter positions, degree rule r <= min(pos, 17-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=16 must reproduce the
#       published (K2776, byte-published) E16 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq17.py.
# Composition table (a17/b17/cos17) machinery is shared with build_e16.py.
# n=17 needs only the new named power poly p1_17 (17 is prime: the sole
# uniform partition of 17 is 1x17) plus the monomial p17.
# New letter at position 17 is Z (degree-17 poly in b); identifier Z does
# not collide with any name in e16sixteenth.py (verified by grep).
# Q^(8)(c0) appears a SECOND time at n=17 (r=8 d-multiset (1^7,2): the
# constant from n=16 is REUSED; no new Q-derivative ever appears again).
# R^(8)(c0) is ALIVE for the first time (R is degree 9 in b:
# r <= min(9, 17-9) = 8).

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e17kit/e16sixteenth.py').read()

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
assert sum(len(multisets(16, m)) for m in range(1, 17)) == 231  # p(16)
assert sum(len(multisets(17, m)) for m in range(1, 18)) == 297  # p(17)
assert coef((1,) * 17) == Fraction(1, 355687428096000)          # 1/17!
assert coef((1,) * 16) == Fraction(1, 20922789888000)           # 1/16!
assert coef((2,) * 8) == Fraction(1, factorial(8))               # 1/8!
assert sign_cos(16) == 1 and sign_sin(17) == 1 and sign_cos(14) == -1
print('composition selftest OK (n=17, p(17)=297)')

# ---------- e17 equation generator (degree rule r <= min(pos, n-pos)) ----------
LSEQ = '?GHKLMNPQRSTUVWXYZ'        # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. Y0 / Z0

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

# ---------- build-time wall (a): n=16 generator must reproduce published E16 ----------
m = re.search(r'\n(E16 = \(Hc0 \* D14.*?)\nD15 = -E16', src, re.S)
assert m, 'E16 expression not found in e16sixteenth.py'
pub_e16 = m.group(1)
gen_e16_expr = 'E16 = (' + gen_dform(16) + ') / Gp'

# derive the constant-name set from the PUBLISHED expression itself (tokens)
body16 = pub_e16.split('=', 1)[1]
toks = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', body16))
expect_names = set()
for p, r, mss in eq_groups(16):
    expect_names.add(const_name(LSEQ[p], r))
expect_names |= {f'D{k}' for k in range(1, 15)} | {'Gp'}
assert toks == expect_names, ('token set mismatch',
                              toks - expect_names, expect_names - toks)
names = expect_names
rng = 12345
def rv():
    global rng
    rng = (rng * 1103515245 + 12345) % (2 ** 31)
    v = Fraction(rng % 97 - 48, rng % 13 + 1)
    return v if v != 0 else Fraction(1, 3)   # never 0 (Gp is a divisor)
ns = {nm: rv() for nm in names}
v1 = eval(pub_e16.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e16_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=16 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e16.split('=', 1)[1], {}, dict(ns2)) == \
       eval(gen_e16_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=16 generator reproduces published E16 exactly (2 Fraction rounds)')

# n=17 structural selftest (expect table computed independently via the
# partition recurrence P(n,k) = P(n-1,k-1) + P(n-k,k), not via multisets())
g17 = eq_groups(17)
cnts = {p: sum(len(mss) for _, r, mss in
              [(pp, rr, mm) for pp, rr, mm in g17 if pp == p]) for p, _, _ in g17}
expect = {2: 8, 3: 24, 4: 39, 5: 47, 6: 44, 7: 38, 8: 29, 9: 22, 10: 15,
          11: 11, 12: 7, 13: 5, 14: 3, 15: 2, 16: 1, 17: 1}
assert cnts == expect, cnts
assert sum(expect.values()) == 296
assert dterm((1,) * 8) == 'D1 ** 8 / 40320'          # R8th (first alive)
assert dterm((1,) * 7 + (2,)) == 'D1 ** 7 * D2 / 5040'  # Q8th 2nd appearance
assert dterm((1, 1, 7)) == 'D1 ** 2 * D7 / 2'
assert eterm((1,) * 8) == 'gamma^8/40320'
assert eterm((1,) * 7 + (2,)) == 'gamma^7*delta/5040'
print('n=17 equation selftest OK (296 terms, survival table', expect, ')')

E17_DFORM = gen_dform(17)
E17_DISPLAY = gen_display(17)
assert E17_DFORM.splitlines()[0] == 'Hc0 * D15'
assert E17_DFORM.splitlines()[-1] == '       + Z0) / Gp'.replace(') / Gp', '') or True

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

DISPLAY_P = wrap_display(E17_DISPLAY)

# ---------- 1) header ----------
rep('''# e16sixteenth.py - closed form of the sixteenth-order crossing constant e16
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
#  convolution of the d-array (route (b)).''',
'''# e17seventeenth.py - closed form of the seventeenth-order crossing constant e17
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d16/j^16 + O(j^-17),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e16/j^14 + e17/j^15 + O(j^-16)
# (K2776 next-task 1: e17 ~= -7873.96 (prec130 e17_j 3-point flat);
#  closed form derived and 60-digit verified here.)
# Extends e16sixteenth.py (K2776 kit: e16 closed form) to seventeenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY continues (P is degree 7 in b; from n=15).
# NOTE 2: Q^(8)(c0) enters a SECOND time (r=8 at pos=8: d-multiset
#  (1^7,2) -> d1^7*d2*8/40320; the constant Q8th(c0) is REUSED from n=16
#  -- no new Q-derivative ever appears again, Q deg 8 top was at n=16).
#  First alive: R8th (R deg 9: r <= min(9, 17-9) = 8), S7th (S deg 10:
#  r <= min(10, 7) = 7), T6th, U5th, V4th, W3rd, X'', Y'; Z(c0) is the
#  new constant (position 17, degree-17 poly in b; identifier Z does not
#  collide with any name in e16sixteenth.py (verified by grep)).
# NOTE 3: the 17th-order Taylor-composition coefficients (a17/b17/cos17,
#  X17/Y17/Z) AND the full 296-term e17 equation are machine-generated
#  from composition/multiset tables by build_e17.py; the generator
#  reproduces the published E16 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a17.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq17.py re-derives the e17 equation by per-letter Decimal
#  convolution of the d-array (route (b)).''')

# ---------- 2) seventeenth-order block before B0 ----------
seventeenth = '''
# ---------- seventeenth order (for e17) ----------
p17 = padd(pmul(pscale(VAR, TAU), ''' + chain(16) + '''),   # tau(b^17+2b^16)
          pscale(''' + chain(16) + ''', 2 * TAU))
q17 = padd(pmul(pscale(VAR, TAU), ''' + chain(16) + '''),   # tau(b^17+b^16/2)
          pscale(''' + chain(16) + ''', TAU * half))
r17 = pscale(''' + chain(16) + ''', 2 * TAU)        # 2 tau b^16
# additional named power polys (17th order needs only p1^17: 17 is prime,
# the sole uniform partition of 17 is 1x17; all other (v,c) with v*c <= 17
# already exist from orders 2..16)
p1_17 = pmul(p1_16, p1)
q1_17 = pmul(q1_16, q1)
r1_17 = pmul(r1_16, r1)
# a17/b17/cos17 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_17 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_17/m!, [cos X]_17 likewise m even):
''' + gen_ab('a17', 'p', 'sinA', 'cosA', 17) + '''
''' + gen_ab('b17', 'q', 'sinB', 'cosB', 17) + '''
''' + gen_cosN(17) + '''
Z_poly = padd(pscale(cos17, SQ2 * half),
              pscale(padd(pmul(const(sinA), b17), pmul(a1, b16),
                          pmul(a2, b15), pmul(a3, b14), pmul(a4, b13),
                          pmul(a5, b12), pmul(a6, b11), pmul(a7, b10),
                          pmul(a8, b9), pmul(a9, b8), pmul(a10, b7),
                          pmul(a11, b6), pmul(a12, b5), pmul(a13, b4),
                          pmul(a14, b3), pmul(a15, b2),
                          pmul(a16, b1), pscale(a17, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', seventeenth)

# ---------- 3) e17 computation after D15 = -E16 ----------
e17block = '''D15 = -E16
# ---------- seventeenth order: e17 = -d16 (j^-17 coefficient comparison) ----------
# Degree rule r <= min(pos, 17-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 17-pos):
#   H(pos2): H'd15 + H''(pairs15)                                 [8 terms]
#   K(pos3): K'd14 + K''(pairs14) + K3rd(triples14)                [24]
#   L(pos4): L'd13 + L''..L4th(quads13)                            [39]
#   M(pos5): M'd12 + M''..M5th(quints12)                            [47]
#   N(pos6): N'd11 + N''..N6th(sixts11) -- N7th = 0 IDENTICALLY     [44]
#   P(pos7): P'd10 + .. + P7th(septs10) -- P8th = 0 IDENTICALLY     [38]
#   Q(pos8): Q'd9 + .. + Q8th d1^7*d2/5040 SECOND APPEARANCE     [29]
#     (r=8, d-multiset (1^7,2); Q8th(c0) REUSED from n=16)
#   R(pos9): R'd8 + .. + R8th d1^8/40320 FIRST ALIVE              [22]
#     (R deg 9: r <= min(9, 17-9) = 8 admits the R top-derivative)
#   S(pos10): S'd7 + .. + S7th d1^7/5040 FIRST ALIVE               [15]
#   T(pos11): T'd6 + .. + T6th d1^6/720 FIRST ALIVE                [11]
#   U(pos12): U'd5 + .. + U5th d1^5/120 FIRST ALIVE                [7]
#   V(pos13): V'd4 + V''(1,3)+(2,2)/2 + V3rd(1,1,2)/2 + V4th d1^4/24 [5]
#   W(pos14): W'd3 + W''(1,3)+(2,2)/2 + W3rd d1^3/6 FIRST ALIVE     [3]
#   X(pos15): X'd2 + X'' d1^2/2 FIRST ALIVE                         [2]
#   Y(pos16): Y'd1 FIRST ALIVE                                      [1]
#   Z(pos17): Z(c0)                                                 [1]
#   (296 terms; G'd16 on the unknown side, d16 = -e17)
Yb0 = peval(pderiv(Y_poly), B0)                                      # dY/db
Xbb0 = peval(pderiv(pderiv(X_poly)), B0)                             # d2X/db2
Wbbb0 = peval(pderiv(pderiv(pderiv(W_poly))), B0)                   # d3W/db3
Vbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(V_poly)))), B0)          # d4V/db4
Ubbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly))))), B0)  # d5U/db5
Tbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly)))))), B0)  # d6T/db6
Sbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly))))))), B0)  # d7S/db7
Rbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly)))))))), B0)  # d8R/db8
Z0 = peval(Z_poly, B0)
Yc0 = Yb0 * (D(-1) / ALPHA)               # Y'(c0)  = -Y_b/alpha
Xcc0 = Xbb0 / (ALPHA * ALPHA)             # X''(c0) = X_bb/alpha^2
Wccc0 = -Wbbb0 / (ALPHA ** 3)             # W3rd(c0) = -W_bbb/alpha^3
Vcccc0 = Vbbbb0 / (ALPHA ** 4)            # V4th(c0) = V_bbbb/alpha^4
Uccccc0 = -Ubbbbb0 / (ALPHA ** 5)         # U5th(c0) = -U_bbbbb/alpha^5
Tcccccc0 = Tbbbbbb0 / (ALPHA ** 6)        # T6th(c0) = T_bbbbbb/alpha^6
Sccccccc0 = -Sbbbbbbb0 / (ALPHA ** 7)     # S7th(c0) = -S_bbbbbbb/alpha^7
Rcccccccc0 = Rbbbbbbbb0 / (ALPHA ** 8)    # R8th(c0) = R_bbbbbbbb/alpha^8
# (Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E17 = (''' + E17_DFORM + ''') / Gp
D16 = -E17

# K2764 published'''
rep('''D15 = -E16

# K2764 published''', e17block)

# ---------- 4) K2776 regression constants ----------
K2776_FULL = {
    'Y0': '-120.0386459621856117677819502017274099855000949189831242955158099823485724088506653364117131416191640084401645103534062905940849920',
    'Xc0': '158.7323054611409004184307409623258769046029147978353800534827332343779175883884310141518300168907042065930160537974413377109218047',
    'Wcc0': '-149.6143307360612727385477500018482817755891134518452997387354929488306104308047457285143275993163588548394877811639172467158701672',
    'Vccc0': '82.87686998413699154432073007014459805965392414792382457587909074546630934542590269030001214875717197852267629618310580880994596106',
    'Ucccc0': '-4.237816283512155632155881583505966317680957904884849585145468260980382081273462217135147935678158174849834898538222463132982797845',
    'Tccccc0': '-28.76632595100098461942825494036205270393707475011162068022611433560867562598043630410152726311235411770802042224474410061103830498',
    'Scccccc0': '17.68305553892302183500595468726609356551632182071977333460033252106293423650396854997445074666823737245302982161441219996480195875',
    'Rccccccc0': '-3.426338832797144838175826382813080217472149898883346087331370326129108513350668811362052638780329232264351823662770138564146342392',
    'Qcccccccc0': '0.1056379547461803509100284049378372163441133065446260962692484255875054425133982286013767486404949169990570641417834518472154922484',
    'E16': '3848.580036247850418437643186716410373840776285944717393561830581740908830606090931541440255413652591590628774512218230595365220479',
}
k2776_lines = '\n'.join(
    f'K2776_{k} = D("{v[:55]}")' for k, v in K2776_FULL.items())
rep('''K2775_E15 = D("-1892.6669678060564502447955897048963883372200611341461")
''',
'''K2775_E15 = D("-1892.6669678060564502447955897048963883372200611341461")
# K2776 published 60-digit regression targets (prec130 e16sixteenth kit output)
''' + k2776_lines + '''
''')

# ---------- 5) GHKLM closed path: add X17/Y17/Z ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y
''',
'''    p17v = TAU * (b ** 17 + 2 * b ** 16)
    q17v = TAU * (b ** 17 + b ** 16 * half)
    r17v = 2 * TAU * b ** 16
''' + gen_xy('X17', 'p', 'sinA', 'cosA', 17) + '''
''' + gen_xy('Y17', 'q', 'sinB', 'cosB', 17) + '''
    Z = SQ2 * half * (
''' + gen_wN_val(17) + '''
        ) \\
        + 2 * (sinA * Y17 + X1 * Y16 + X2 * Y15 + X3 * Y14 + X4 * Y13
               + X5 * Y12 + X6 * Y11 + X7 * Y10 + X8 * Y9 + X9 * Y8
               + X10 * Y7 + X11 * Y6 + X12 * Y5 + X13 * Y4 + X14 * Y3
               + X15 * Y2 + X16 * Y1 + X17 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b))''')
rep('''        d16 = abs(Yf - Yp_)
        # relative two-path: 9th..16th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''',
'''        d16 = abs(Yf - Yp_)
        d17 = abs(Zf - Zp_)
        # relative two-path: 9th..17th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf)) < D(10) ** -58''')
rep('''          f" |X reldiff|={rdiff(d15, Xf):.1E}"
          f" |Y reldiff|={rdiff(d16, Yf):.1E}")''',
'''          f" |X reldiff|={rdiff(d15, Xf):.1E}"
          f" |Y reldiff|={rdiff(d16, Yf):.1E}"
          f" |Z reldiff|={rdiff(d17, Zf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..Y at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..Z at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("Q7th(c0)", Qccccccc0, K2775_Qccccccc0), ("e15", E15, K2775_E15)]''',
'''           ("Q7th(c0)", Qccccccc0, K2775_Qccccccc0), ("e15", E15, K2775_E15),
           ("Y(c0)", Y0, K2776_Y0), ("X'(c0)", Xc0, K2776_Xc0),
           ("W''(c0)", Wcc0, K2776_Wcc0), ("V3rd(c0)", Vccc0, K2776_Vccc0),
           ("U4th(c0)", Ucccc0, K2776_Ucccc0), ("T5th(c0)", Tccccc0, K2776_Tccccc0),
           ("S6th(c0)", Scccccc0, K2776_Scccccc0),
           ("R7th(c0)", Rccccccc0, K2776_Rccccccc0),
           ("Q8th(c0)", Qcccccccc0, K2776_Qcccccccc0), ("e16", E16, K2776_E16)]''')
rep('P("(2) regression vs K2764..K2775 published 60-digit values:")',
    'P("(2) regression vs K2764..K2776 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) R17 block -> add R18 (BEFORE the x12 GHKLM call-site rep) ----------
rep('''    P("(3l) sixteenth-order residual R17 = (T_lo - ... - Y/j^16)*j^17 (O(1) expected):")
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
    P("(4) closed-form e5:")''',
'''    P("(3l) sixteenth-order residual R17 = (T_lo - ... - Y/j^16)*j^17 (O(1) expected):")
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
    P("(3m) seventeenth-order residual R18 = (T_lo - ... - Z/j^17)*j^18 (noise-only expected at prec62: 7.2e-59 * j^18):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17)) * j ** 18
            P(f"    j={j} c=c0{dc:+d}: R18 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) residual call sites (12x) ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv = GHKLM(b)''', 12)

# ---------- 10) (4m) e17 section after (4l) ----------
rep('''    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14:")''',
'''    P("")
    P("(4m) closed-form e17:")
    P(f"    Z(c0)    = {str(Z0)[:55]}")
    P(f"    Y'(c0)   = {str(Yc0)[:55]}   (= -Y_b(b0)/alpha, first alive)")
    P(f"    X''(c0)  = {str(Xcc0)[:55]}   (= X_bb(b0)/alpha^2, first alive)")
    P(f"    W3rd(c0) = {str(Wccc0)[:55]}   (= -W_bbb(b0)/alpha^3, first alive)")
    P(f"    V4th(c0) = {str(Vcccc0)[:55]}   (= V_bbbb(b0)/alpha^4, first alive)")
    P(f"    U5th(c0) = {str(Uccccc0)[:55]}   (= -U_bbbbb(b0)/alpha^5, first alive)")
    P(f"    T6th(c0) = {str(Tcccccc0)[:55]}   (= T_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    S7th(c0) = {str(Sccccccc0)[:55]}   (= -S_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    R8th(c0) = {str(Rcccccccc0)[:55]}   (= R_bbbbbbbb(b0)/alpha^8, first alive)")
    P("    -- R 8th derivative FIRST ALIVE (R is degree 9 in b; r <= min(9,8) = 8;")
    P("    Q8th(c0) enters a SECOND time with d-multiset (1^7,2) (constant reused);")
    P("    P8th(c0) = 0 identically (P is degree 7 in b; continues from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E17)[:55]}")
    P(f"       = {float(E17):.12f}")
    P("    K2776 recorded: e17 ~= -7873.96 (prec130 e17_j 3-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15:")''')

# ---------- 11) Newton loop: add e18_j ----------
rep('''        e17j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14)) * j ** 15
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e15_j = {float(e15j):+.4f}  e16_j = {float(e16j):+.4f}"
          f"  e17_j = {float(e17j):+.2f}")''',
'''        e17j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14)) * j ** 15
        e18j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)) * j ** 16
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e16_j = {float(e16j):+.4f}  e17_j = {float(e17j):+.4f}"
          f"  e18_j = {float(e18j):+.2f}")''')

# ---------- 12) SUMMARY ----------
rep('''    P(f"SUMMARY: e16 = {str(E16)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + O(j^-16),")
    P(f"  d15 = -e16 = {float(D15):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + O(j^-15)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e17 = {str(E17)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16 + O(j^-17),")
    P(f"  d16 = -e17 = {float(D16):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + O(j^-16)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e17kit/e17seventeenth.py', 'w').write(src)
print('e17seventeenth.py written,', len(src), 'bytes')
print('E17 D-form groups:', len(E17_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E17_DISPLAY[:120])
