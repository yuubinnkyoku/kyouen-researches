#!/usr/bin/env python3
# build_e18.py - generate e18eighteenth.py from e17seventeenth.py (K2787 kit).
#
# Same machine-generated-equation policy as build_e13..e17 (K2773..7):
# the 384-term e18 equation is generated from the d-multiset table
# (letter positions, degree rule r <= min(pos, 18-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=17 must reproduce the
#       published (K2777, byte-published) E17 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq18.py.
# Composition table (a18/b18/cos18) machinery is shared with build_e16.py
# (18 = 2*3^2 is composite, like 16 = 2^4: named power polys p1_18,
# p2_9, p3_6, p6_3, p9_2 + the monomial p18).
# New letter at position 18 is J (degree-18 poly in b); identifier J does
# not collide with any name in e17seventeenth.py (verified by grep; of the
# unused single letters A..F, J: B0, C0, D (Decimal ctor), F (residual
# constant) and standalone A are taken in e17seventeenth.py).
# Q^(8)(c0) appears a THIRD time at n=18 (r=8 d-multisets (1^7,3) and
# (1^6,2^2): the constant from n=16 is REUSED).  R^(9)(c0) is ALIVE for
# the first time (R is degree 9 in b: r <= min(9, 18-9) = 9 admits the R
# TOP derivative; n=18 is the LAST order at which any new R-derivative
# can appear).

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e18kit/e17seventeenth.py').read()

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
assert sum(len(multisets(17, m)) for m in range(1, 18)) == 297  # p(17)
assert sum(len(multisets(18, m)) for m in range(1, 19)) == 385  # p(18)
assert coef((1,) * 18) == Fraction(1, 6402373705728000)         # 1/18!
assert coef((1,) * 17) == Fraction(1, 355687428096000)          # 1/17!
assert coef((2,) * 9) == Fraction(1, factorial(9))              # 1/9!
assert sign_cos(18) == -1 and sign_sin(17) == 1 and sign_cos(16) == 1
print('composition selftest OK (n=18, p(18)=385)')

# ---------- e18 equation generator (degree rule r <= min(pos, n-pos)) ----------
LSEQ = '?GHKLMNPQRSTUVWXYZJ'       # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th', 9: '9th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. Y0 / J0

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

# ---------- build-time wall (a): n=17 generator must reproduce published E17 ----------
m = re.search(r'\n(E17 = \(Hc0 \* D15.*?)\nD16 = -E17', src, re.S)
assert m, 'E17 expression not found in e17seventeenth.py'
pub_e17 = m.group(1)
gen_e17_expr = 'E17 = (' + gen_dform(17) + ') / Gp'

# derive the constant-name set from the PUBLISHED expression itself (tokens)
body17 = pub_e17.split('=', 1)[1]
toks = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', body17))
expect_names = set()
for p, r, mss in eq_groups(17):
    expect_names.add(const_name(LSEQ[p], r))
expect_names |= {f'D{k}' for k in range(1, 16)} | {'Gp'}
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
v1 = eval(pub_e17.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e17_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=17 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e17.split('=', 1)[1], {}, dict(ns2)) == \
       eval(gen_e17_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=17 generator reproduces published E17 exactly (2 Fraction rounds)')

# n=18 structural selftest (expect table computed independently via the
# partition recurrence P(n,k) = P(n-1,k-1) + P(n-k,k), not via multisets())
from functools import lru_cache
@lru_cache(None)
def part(n, k):
    if k == 0:
        return 1 if n == 0 else 0
    if k < 0 or n < k:
        return 0
    return part(n - 1, k - 1) + part(n - k, k)

g18 = eq_groups(18)
cnts = {}
for p, r, mss in g18:
    cnts[p] = cnts.get(p, 0) + len(mss)
expect = {p: (1 if p == 18 else sum(part(18 - p, r)
                                    for r in range(1, min(p, 18 - p) + 1)))
          for p in range(2, 19)}
assert cnts == expect, cnts
assert sum(expect.values()) == 384
assert part(18, 1) + sum(part(18, k) for k in range(2, 19)) == 385
assert dterm((1,) * 9) == 'D1 ** 9 / 362880'            # R9th (first alive, TOP)
assert dterm((1,) * 7 + (3,)) == 'D1 ** 7 * D3 / 5040'     # Q8th 3rd appearance
assert dterm((1,) * 6 + (2, 2)) == 'D1 ** 6 * D2 ** 2 / 1440'  # Q8th 3rd appearance
assert dterm((1, 1, 7)) == 'D1 ** 2 * D7 / 2'
assert eterm((1,) * 9) == 'gamma^9/362880'
assert eterm((1,) * 7 + (3,)) == 'gamma^7*e4/5040'
assert eterm((1,) * 6 + (2, 2)) == 'gamma^6*delta^2/1440'
print('n=18 equation selftest OK (384 terms, survival table', expect, ')')

E18_DFORM = gen_dform(18)
E18_DISPLAY = gen_display(18)
assert E18_DFORM.splitlines()[0] == 'Hc0 * D16'
assert E18_DFORM.splitlines()[-1] == '       + J0'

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

DISPLAY_P = wrap_display(E18_DISPLAY)

# ---------- 1) header ----------
OLD_HEADER = '''# e17seventeenth.py - closed form of the seventeenth-order crossing constant e17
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
#  new constant (position 17, degree-17 poly in b; identifier Z does
#  not collide with any name in e16sixteenth.py (verified by grep)).
# NOTE 3: the 17th-order Taylor-composition coefficients (a17/b17/cos17,
#  X17/Y17/Z) AND the full 296-term e17 equation are machine-generated
#  from composition/multiset tables by build_e17.py; the generator
#  reproduces the published E16 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a17.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq17.py re-derives the e17 equation by per-letter Decimal
#  convolution of the d-array (route (b)).'''
NEW_HEADER = '''# e18eighteenth.py - closed form of the eighteenth-order crossing constant e18
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d17/j^17 + O(j^-18),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e17/j^15 + e18/j^16 + O(j^-17)
# (K2777 next-task 1: e18 ~= +16197.6 (prec130 e18_j 3-point flat);
#  closed form derived and 60-digit verified here.)
# Extends e17seventeenth.py (K2777 kit: e17 closed form) to eighteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY continues (P is degree 7 in b; from n=15).
# NOTE 2: Q^(8)(c0) enters a THIRD time (r=8 at pos=8: d-multisets
#  (1^7,3) -> d1^7*d3/5040 and (1^6,2^2) -> d1^6*d2^2/1440; the constant
#  Q8th(c0) is REUSED from n=16 -- no new Q-derivative ever appears).
#  First alive: R9th (R deg 9: r <= min(9, 18-9) = 9 -- the TOP derivative
#  of R; n=18 is the LAST order at which any new R-derivative can appear),
#  S8th (S deg 10: r <= min(10, 8) = 8), T7th, U6th, V5th, W4th, X3rd,
#  Y'', Z'; J(c0) is the new constant (position 18, degree-18 poly in b;
#  identifier J does not collide with any name in e17seventeenth.py
#  (verified by grep; of the unused single letters A..F, J: B0, C0,
#  D (the Decimal constructor), F (the residual constant) and standalone
#  A are taken in e17seventeenth.py)).
# NOTE 3: the 18th-order Taylor-composition coefficients (a18/b18/cos18,
#  X18/Y18/J) AND the full 384-term e18 equation are machine-generated
#  from composition/multiset tables by build_e18.py; the generator
#  reproduces the published E17 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a18.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq18.py re-derives the e18 equation by per-letter Decimal
#  convolution of the d-array (route (b)).'''
# robust header swap: the header is the comment block from the first line
# up to the '#\n# Derivation.' marker (line-wrap-exact anchor is brittle)
_i = src.index(OLD_HEADER[:60])
_j = src.index('\n#\n# Derivation.')
assert src[_i:_j] == OLD_HEADER or src[_i:_j].startswith(
    '# e17seventeenth.py - closed form'), 'header block not found'
src = src[:_i] + NEW_HEADER + src[_j:]
print('header swapped')

# ---------- 2) eighteenth-order block before B0 ----------
eighteenth = '''
# ---------- eighteenth order (for e18) ----------
p18 = padd(pmul(pscale(VAR, TAU), ''' + chain(17) + '''),   # tau(b^18+2b^17)
          pscale(''' + chain(17) + ''', 2 * TAU))
q18 = padd(pmul(pscale(VAR, TAU), ''' + chain(17) + '''),   # tau(b^18+b^17/2)
          pscale(''' + chain(17) + ''', TAU * half))
r18 = pscale(''' + chain(17) + ''', 2 * TAU)        # 2 tau b^17
# additional named power polys (18th order needs p1^18, p2^9, p3^6, p6^3,
# p9^2; 18 = 1*18 = 2*9 = 3*6 = 6*3 = 9*2 uniform partitions, 18 = 2*3^2;
# all other (v,c) with v*c <= 17 already exist from orders 2..17)
p1_18 = pmul(p1_17, p1); p2_9 = pmul(p2_8, p2); p3_6 = pmul(p3_5, p3)
p6_3 = pmul(p6_2, p6); p9_2 = pmul(p9, p9)
q1_18 = pmul(q1_17, q1); q2_9 = pmul(q2_8, q2); q3_6 = pmul(q3_5, q3)
q6_3 = pmul(q6_2, q6); q9_2 = pmul(q9, q9)
r1_18 = pmul(r1_17, r1); r2_9 = pmul(r2_8, r2); r3_6 = pmul(r3_5, r3)
r6_3 = pmul(r6_2, r6); r9_2 = pmul(r9, r9)
# a18/b18/cos18 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_18 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_18/m!, [cos X]_18 likewise m even):
''' + gen_ab('a18', 'p', 'sinA', 'cosA', 18) + '''
''' + gen_ab('b18', 'q', 'sinB', 'cosB', 18) + '''
''' + gen_cosN(18) + '''
J_poly = padd(pscale(cos18, SQ2 * half),
              pscale(padd(pmul(const(sinA), b18), pmul(a1, b17),
                          pmul(a2, b16), pmul(a3, b15), pmul(a4, b14),
                          pmul(a5, b13), pmul(a6, b12), pmul(a7, b11),
                          pmul(a8, b10), pmul(a9, b9), pmul(a10, b8),
                          pmul(a11, b7), pmul(a12, b6), pmul(a13, b5),
                          pmul(a14, b4), pmul(a15, b3),
                          pmul(a16, b2), pmul(a17, b1),
                          pscale(a18, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', eighteenth)

# ---------- 3) e18 computation after D16 = -E17 ----------
e18block = '''D16 = -E17
# ---------- eighteenth order: e18 = -d17 (j^-18 coefficient comparison) ----------
# Degree rule r <= min(pos, 18-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 18-pos):
#   H(pos2): H'd16 + H''(pairs16)                                  [9 terms]
#   K(pos3): K'd15 + K''(pairs15) + K3rd(triples15)                [27]
#   L(pos4): L'd14 + L''..L4th(quads14)                            [47]
#   M(pos5): M'd13 + M''..M5th(quints13)                            [57]
#   N(pos6): N'd12 + N''..N6th(sixts12) -- N7th = 0 IDENTICALLY     [58]
#   P(pos7): P'd11 + .. + P7th(septs11) -- P8th = 0 IDENTICALLY     [49]
#   Q(pos8): Q'd10 + .. + Q8th d1^7*d3/5040 + d1^6*d2^2/1440
#     THIRD APPEARANCE (2 d-multisets; Q8th(c0) REUSED from n=16)  [40]
#   R(pos9): R'd9 + .. + R9th d1^9/362880 FIRST ALIVE              [30]
#     (R deg 9: r <= min(9, 9) = 9 admits the R TOP derivative --
#     n=18 is the LAST order at which any new R-derivative can appear)
#   S(pos10): S'd8 + .. + S8th d1^8/40320 FIRST ALIVE              [22]
#   T(pos11): T'd7 + .. + T7th d1^7/5040 FIRST ALIVE               [15]
#   U(pos12): U'd6 + .. + U6th d1^6/720 FIRST ALIVE                [11]
#   V(pos13): V'd5 + .. + V5th d1^5/120 FIRST ALIVE                 [7]
#   W(pos14): W'd4 + .. + W4th d1^4/24 FIRST ALIVE                  [5]
#   X(pos15): X'd3 + X3rd d1^3/6 FIRST ALIVE                        [3]
#   Y(pos16): Y'd2 + Y'' d1^2/2 FIRST ALIVE                          [2]
#   Z(pos17): Z'd1 FIRST ALIVE                                      [1]
#   J(pos18): J(c0)                                                 [1]
#   (384 terms; G'd17 on the unknown side, d17 = -e18)
Zb0 = peval(pderiv(Z_poly), B0)                                      # dZ/db
Ybb0 = peval(pderiv(pderiv(Y_poly)), B0)                             # d2Y/db2
Xbbb0 = peval(pderiv(pderiv(pderiv(X_poly))), B0)                    # d3X/db3
Wbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(W_poly)))), B0)           # d4W/db4
Vbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(V_poly))))), B0)  # d5V/db5
Ubbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly)))))), B0)  # d6U/db6
Tbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly))))))), B0)  # d7T/db7
Sbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly)))))))), B0)  # d8S/db8
Rbbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly))))))))), B0)  # d9R/db9
J0 = peval(J_poly, B0)
Zc0 = Zb0 * (D(-1) / ALPHA)               # Z'(c0)  = -Z_b/alpha
Ycc0 = Ybb0 / (ALPHA * ALPHA)             # Y''(c0) = Y_bb/alpha^2
Xccc0 = -Xbbb0 / (ALPHA ** 3)             # X3rd(c0) = -X_bbb/alpha^3
Wcccc0 = Wbbbb0 / (ALPHA ** 4)            # W4th(c0) = W_bbbb/alpha^4
Vccccc0 = -Vbbbbb0 / (ALPHA ** 5)         # V5th(c0) = -V_bbbbb/alpha^5
Ucccccc0 = Ubbbbbb0 / (ALPHA ** 6)        # U6th(c0) = U_bbbbbb/alpha^6
Tccccccc0 = -Tbbbbbbb0 / (ALPHA ** 7)     # T7th(c0) = -T_bbbbbbb/alpha^7
Scccccccc0 = Sbbbbbbbb0 / (ALPHA ** 8)    # S8th(c0) = S_bbbbbbbb/alpha^8
Rccccccccc0 = -Rbbbbbbbbb0 / (ALPHA ** 9)  # R9th(c0) = -R_bbbbbbbbb/alpha^9
# (Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E18 = (''' + E18_DFORM + ''') / Gp
D17 = -E18

# K2764 published'''
rep('''D16 = -E17

# K2764 published''', e18block)

# ---------- 4) K2777 regression constants ----------
K2777_FULL = {
    'Z0': '175.9577875977673897837286373633324394611701941525188022168769489719819137858449960791429622447452909583803260626781241062202436729',
    'Yc0': '-255.7239362670877303624251527093576117089375733590123309992445631109954355286308295033929846125605810994511566990360958438079053544',
    'Xcc0': '274.4968878001683449890186339827523294356441801508620343343637755738297545051673292450085724001008373190658156095156231987743726856',
    'Wccc0': '-190.6507145031927569840885559753200132831359112389402680900901636581950644392522706359324416383096125191051550200284658492502031640',
    'Vcccc0': '49.30272230144266861889844652661690706451533251007688558263329857745153558974481924189079822062906886928813103152420807976459001446',
    'Uccccc0': '42.77978305189746734858014151214627064506899136253155156930323554774988207683391721539737506268061238060284584273010714345234182024',
    'Tcccccc0': '-44.13210415850168460086947758283139462245489141541978039583125954325378551467327772007979618451996379042897305244011866300594568918',
    'Sccccccc0': '13.96535715270811582550187913899528850876236226987918381093553030503598833512746679977898417616798629054489300789027895157611716225',
    'Rcccccccc0': '-1.208549592883022268874301327277253284336303903258600040857458273755150289451914701436248865739975691980676747113280870008868840417',
    'E17': '-7873.960365210100973153766113503501259751013951274642517369471704569687309044693578325954143410962985817090411297046207391372899399',
}
k2777_lines = '\n'.join(
    f'K2777_{k} = D("{v[:55]}")' for k, v in K2777_FULL.items())
rep('''K2776_E16 = D("3848.58003624785041843764318671641037384077628594471739")
''',
'''K2776_E16 = D("3848.58003624785041843764318671641037384077628594471739")
# K2777 published 60-digit regression targets (prec130 e17seventeenth kit output)
''' + k2777_lines + '''
''')

# ---------- 5) GHKLM closed path: add X18/Y18/J ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z
''',
'''    p18v = TAU * (b ** 18 + 2 * b ** 17)
    q18v = TAU * (b ** 18 + b ** 17 * half)
    r18v = 2 * TAU * b ** 17
''' + gen_xy('X18', 'p', 'sinA', 'cosA', 18) + '''
''' + gen_xy('Y18', 'q', 'sinB', 'cosB', 18) + '''
    J = SQ2 * half * (
''' + gen_wN_val(18) + '''
        ) \\
        + 2 * (sinA * Y18 + X1 * Y17 + X2 * Y16 + X3 * Y15 + X4 * Y14
               + X5 * Y13 + X6 * Y12 + X7 * Y11 + X8 * Y10 + X9 * Y9
               + X10 * Y8 + X11 * Y7 + X12 * Y6 + X13 * Y5 + X14 * Y4
               + X15 * Y3 + X16 * Y2 + X17 * Y1 + X18 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, J
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf, Jf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_, Jp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b), peval(J_poly, b))''')
rep('''        d16 = abs(Yf - Yp_)
        d17 = abs(Zf - Zp_)
        # relative two-path: 9th..17th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''',
'''        d16 = abs(Yf - Yp_)
        d17 = abs(Zf - Zp_)
        d18 = abs(Jf - Jp_)
        # relative two-path: 9th..18th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)/O(2.6e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf), rdiff(d18, Jf)) < D(10) ** -58''')
rep('''          f" |X reldiff|={rdiff(d15, Xf):.1E}"
          f" |Y reldiff|={rdiff(d16, Yf):.1E}"
          f" |Z reldiff|={rdiff(d17, Zf):.1E}")''',
'''          f" |X reldiff|={rdiff(d15, Xf):.1E}"
          f" |Y reldiff|={rdiff(d16, Yf):.1E}"
          f" |Z reldiff|={rdiff(d17, Zf):.1E}"
          f" |J reldiff|={rdiff(d18, Jf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..Z at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..Z,J at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("Q8th(c0)", Qcccccccc0, K2776_Qcccccccc0), ("e16", E16, K2776_E16)]''',
'''           ("Q8th(c0)", Qcccccccc0, K2776_Qcccccccc0), ("e16", E16, K2776_E16),
           ("Z(c0)", Z0, K2777_Z0), ("Y'(c0)", Yc0, K2777_Yc0),
           ("X''(c0)", Xcc0, K2777_Xcc0), ("W3rd(c0)", Wccc0, K2777_Wccc0),
           ("V4th(c0)", Vcccc0, K2777_Vcccc0), ("U5th(c0)", Uccccc0, K2777_Uccccc0),
           ("T6th(c0)", Tcccccc0, K2777_Tcccccc0),
           ("S7th(c0)", Sccccccc0, K2777_Sccccccc0),
           ("R8th(c0)", Rcccccccc0, K2777_Rcccccccc0), ("e17", E17, K2777_E17)]''')
rep('P("(2) regression vs K2764..K2776 published 60-digit values:")',
    'P("(2) regression vs K2764..K2777 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776+K2777 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) R18 block -> add R19 (BEFORE the residual call-site rep) ----------
rep('''    P("(3m) seventeenth-order residual R18 = (T_lo - ... - Z/j^17)*j^18 (noise-only expected at prec62: 7.2e-59 * j^18):")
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
    P("(4) closed-form e5:")''',
'''    P("(3m) seventeenth-order residual R18 = (T_lo - ... - Z/j^17)*j^18 (noise-only expected at prec62: 7.2e-59 * j^18):")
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
    P("(3n) eighteenth-order residual R19 = (T_lo - ... - J/j^18)*j^19 (noise-only expected at prec62: 7.2e-59 * j^19):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17) - Jv / (j ** 18)) * j ** 19
            P(f"    j={j} c=c0{dc:+d}: R19 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) residual call sites (13x) ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv = GHKLM(b)''', 13)

# ---------- 10) (4n) e18 section after (4m) ----------
rep('''    P("    K2776 recorded: e17 ~= -7873.96 (prec130 e17_j 3-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15:")''',
'''    P("    K2776 recorded: e17 ~= -7873.96 (prec130 e17_j 3-point flat)")
    P("")
    P("(4n) closed-form e18:")
    P(f"    J(c0)    = {str(J0)[:55]}")
    P(f"    Z'(c0)   = {str(Zc0)[:55]}   (= -Z_b(b0)/alpha, first alive)")
    P(f"    Y''(c0)  = {str(Ycc0)[:55]}   (= Y_bb(b0)/alpha^2, first alive)")
    P(f"    X3rd(c0) = {str(Xccc0)[:55]}   (= -X_bbb(b0)/alpha^3, first alive)")
    P(f"    W4th(c0) = {str(Wcccc0)[:55]}   (= W_bbbb(b0)/alpha^4, first alive)")
    P(f"    V5th(c0) = {str(Vccccc0)[:55]}   (= -V_bbbbb(b0)/alpha^5, first alive)")
    P(f"    U6th(c0) = {str(Ucccccc0)[:55]}   (= U_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    T7th(c0) = {str(Tccccccc0)[:55]}   (= -T_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    S8th(c0) = {str(Scccccccc0)[:55]}   (= S_bbbbbbbb(b0)/alpha^8, first alive)")
    P(f"    R9th(c0) = {str(Rccccccccc0)[:55]}   (= -R_bbbbbbbbb(b0)/alpha^9, first alive)")
    P("    -- R 9th derivative FIRST ALIVE (R is degree 9 in b; r <= min(9,9) = 9:")
    P("    the R TOP derivative enters, and n=18 is the LAST order at which")
    P("    any new R-derivative can appear (r <= min(9, n-9) needs n >= 18)")
    P("    Q8th(c0) enters a THIRD time with d-multisets (1^7,3),(1^6,2^2)")
    P("    (constant reused); P8th(c0) = 0 identically (P deg 7; from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E18)[:55]}")
    P(f"       = {float(E18):.12f}")
    P("    K2777 recorded: e18 ~= +16197.6 (prec130 e18_j 3-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15"
      " + e18/j^16:")''')

# ---------- 11) Newton loop: add e19_j ----------
rep('''        e17j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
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
          f"  e18_j = {float(e18j):+.2f}")''',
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
        e19j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16)) * j ** 17
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e17_j = {float(e17j):+.4f}  e18_j = {float(e18j):+.4f}"
          f"  e19_j = {float(e19j):+.2f}")''')

# ---------- 12) SUMMARY ----------
rep('''    P(f"SUMMARY: e17 = {str(E17)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16 + O(j^-17),")
    P(f"  d16 = -e17 = {float(D16):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + O(j^-16)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e18 = {str(E18)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16"
      f" + d17/j^17 + O(j^-18),")
    P(f"  d17 = -e18 = {float(D17):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + e18/j^16 + O(j^-17)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e18kit/e18eighteenth.py', 'w').write(src)
print('e18eighteenth.py written,', len(src), 'bytes')
print('E18 D-form groups:', len(E18_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E18_DISPLAY[:120])
