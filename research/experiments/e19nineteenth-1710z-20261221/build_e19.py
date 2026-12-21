#!/usr/bin/env python3
# build_e19.py - generate e19nineteenth.py from e18eighteenth.py (K2788 kit).
#
# Same machine-generated-equation policy as build_e13..e18 (K2773..8):
# the 489-term e19 equation is generated from the d-multiset table
# (letter positions, degree rule r <= min(pos, 19-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=18 must reproduce the
#       published (K2788, byte-published) E18 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq19.py.
# 19 is PRIME (like 17): the only new named power poly is p1_19
# (+ the monomial p19/q19/r19); every other (v,c) with v*c <= 18
# already exists from orders 2..18.
# New letter at position 19 is E (degree-19 poly in b); identifier E0
# does not collide with any name in e18eighteenth.py (verified by grep:
# \bE0\b has 0 occurrences and standalone E is unused -- only E4..E18
# prefixed crossing-constant identifiers exist, and published displays
# write those lowercase (e4..e18), so E(c0) is unambiguous.  Of the
# other single letters A..F: A (angle pi/4+tau), B (tau alias), C0
# (the c0 constant), D (the Decimal constructor) and F (the residual
# constant) are taken; I, O were excluded from the letter sequence from
# the start (1/0-confusable)).
# Q^(8)(c0) appears a FOURTH time at n=19 (r=8 d-multisets of 11 into 8
# parts: (1^7,4), (1^6,2,3), (1^5,2^3): the constant from n=16 is
# REUSED).  R^(9)(c0) appears a SECOND time (d-multiset (1^8,2) ->
# d1^8*d2/40320; no new R-derivative -- R's TOP entered at n=18).
# S^(9)(c0) is ALIVE for the first time (S deg 10: r <= min(10, 9) = 9).

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e19kit/e18eighteenth.py').read()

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
assert sum(len(multisets(18, m)) for m in range(1, 19)) == 385  # p(18)
assert sum(len(multisets(19, m)) for m in range(1, 20)) == 490  # p(19)
assert coef((1,) * 19) == Fraction(1, 121645100408832000)       # 1/19!
assert coef((1,) * 18) == Fraction(1, 6402373705728000)         # 1/18!
assert coef((2,) * 9 + (1,)) == Fraction(1, factorial(9))      # perms(2^9,1)/10!
assert sign_cos(18) == -1 and sign_sin(19) == -1 and sign_cos(16) == 1
print('composition selftest OK (n=19, p(19)=490)')

# ---------- e19 equation generator (degree rule r <= min(pos, n-pos)) ----------
LSEQ = '?GHKLMNPQRSTUVWXYZJE'       # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th', 9: '9th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. Y0 / E0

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

# ---------- build-time wall (a): n=18 generator must reproduce published E18 ----------
m = re.search(r'\n(E18 = \(Hc0 \* D16.*?)\nD17 = -E18', src, re.S)
assert m, 'E18 expression not found in e18eighteenth.py'
pub_e18 = m.group(1)
gen_e18_expr = 'E18 = (' + gen_dform(18) + ') / Gp'

# derive the constant-name set from the PUBLISHED expression itself (tokens)
body18 = pub_e18.split('=', 1)[1]
toks = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', body18))
expect_names = set()
for p, r, mss in eq_groups(18):
    expect_names.add(const_name(LSEQ[:19][p], r))
expect_names |= {f'D{k}' for k in range(1, 17)} | {'Gp'}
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
v1 = eval(pub_e18.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e18_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=18 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e18.split('=', 1)[1], {}, dict(ns2)) == \
       eval(gen_e18_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=18 generator reproduces published E18 exactly (2 Fraction rounds)')

# n=19 structural selftest (expect table computed independently via the
# partition recurrence P(n,k) = P(n-1,k-1) + P(n-k,k), not via multisets())
from functools import lru_cache
@lru_cache(None)
def part(n, k):
    if k == 0:
        return 1 if n == 0 else 0
    if k < 0 or n < k:
        return 0
    return part(n - 1, k - 1) + part(n - k, k)

g19 = eq_groups(19)
cnts = {}
for p, r, mss in g19:
    cnts[p] = cnts.get(p, 0) + len(mss)
expect = {p: (1 if p == 19 else sum(part(19 - p, r)
                                    for r in range(1, min(p, 19 - p) + 1)))
          for p in range(2, 20)}
assert cnts == expect, cnts
assert sum(expect.values()) == 489
assert part(19, 1) + sum(part(19, k) for k in range(2, 20)) == 490
assert dterm((1,) * 9) == 'D1 ** 9 / 362880'            # S9th (first alive)
assert dterm((1,) * 8 + (2,)) == 'D1 ** 8 * D2 / 40320'  # R9th 2nd appearance
assert dterm((1,) * 7 + (4,)) == 'D1 ** 7 * D4 / 5040'   # Q8th 4th appearance
assert dterm((1,) * 6 + (2, 3)) == 'D1 ** 6 * D2 * D3 / 720'  # Q8th 4th
assert dterm((1,) * 5 + (2, 2, 2)) == 'D1 ** 5 * D2 ** 3 / 720'  # Q8th 4th
assert eterm((1,) * 9) == 'gamma^9/362880'
assert eterm((1,) * 7 + (4,)) == 'gamma^7*e5/5040'
assert eterm((1,) * 6 + (2, 3)) == 'gamma^6*delta*e4/720'
assert eterm((1,) * 5 + (2, 2, 2)) == 'gamma^5*delta^3/720'
assert eterm((1,) * 8 + (2,)) == 'gamma^8*delta/40320'
print('n=19 equation selftest OK (489 terms, survival table', expect, ')')

E19_DFORM = gen_dform(19)
E19_DISPLAY = gen_display(19)
assert E19_DFORM.splitlines()[0] == 'Hc0 * D17'
assert E19_DFORM.splitlines()[-1] == '       + E0'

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

DISPLAY_P = wrap_display(E19_DISPLAY)

# ---------- 1) header ----------
_i = src.index('# e18eighteenth.py - closed form')
_j = src.index('\n#\n# Derivation.')
assert src[_i:_j].startswith('# e18eighteenth.py - closed form'), 'header block not found'
NEW_HEADER = '''# e19nineteenth.py - closed form of the nineteenth-order crossing constant e19
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d18/j^18 + O(j^-19),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e18/j^16 + e19/j^17 + O(j^-18)
# (K2788 next-task 1: e19 ~= -33483 (prec130 e19_j 3-point trend; K2789
#  3rd independent estimate -33482.85); closed form derived and 60-digit
#  verified here.)
# Extends e18eighteenth.py (K2788 kit: e18 closed form) to nineteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY continues (P is degree 7 in b; from n=15).
# NOTE 2: Q^(8)(c0) enters a FOURTH time (r=8 at pos=8: d-multisets
#  (1^7,4) -> d1^7*d4/5040, (1^6,2,3) -> d1^6*d2*d3/720 and
#  (1^5,2^3) -> d1^5*d2^3/720; the constant Q8th(c0) is REUSED from
#  n=16 -- no new Q-derivative ever appears).
#  R^(9)(c0) enters a SECOND time (r=9 at pos=9: d-multiset (1^8,2) ->
#  d1^8*d2/40320; the constant from n=18 is REUSED; no new R-derivative
#  ever appears -- the R TOP derivative entered at n=18).
#  First alive: S9th (S deg 10: r <= min(10, 9) = 9), T8th, U7th,
#  V6th, W5th, X4th, Y3rd, Z'', J'; E(c0) is the new constant
#  (position 19, degree-19 poly in b; identifier E0 does not collide
#  with any name in e18eighteenth.py (verified by grep: E0 unused;
#  standalone E is unused -- only E4..E18 crossing-constant
#  identifiers exist, and published displays write those lowercase
#  e4..e18, so E(c0) is unambiguous; of the other single letters
#  A..F: A (angle pi/4+tau), B (tau alias), C0 (the c0 constant),
#  D (the Decimal constructor) and F (the residual constant) are
#  taken; I, O were excluded from the letter sequence from the start
#  (1/0-confusable))).
# NOTE 3: the 19th-order Taylor-composition coefficients (a19/b19/cos19,
#  X19/Y19/E) AND the full 489-term e19 equation are machine-generated
#  from composition/multiset tables by build_e19.py; the generator
#  reproduces the published E18 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a19.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq19.py re-derives the e19 equation by per-letter Decimal
#  convolution of the d-array (route (b)).'''
src = src[:_i] + NEW_HEADER + src[_j:]
print('header swapped')

# ---------- 2) nineteenth-order block before B0 ----------
nineteenth = '''
# ---------- nineteenth order (for e19) ----------
p19 = padd(pmul(pscale(VAR, TAU), ''' + chain(18) + '''),   # tau(b^19+2b^18)
          pscale(''' + chain(18) + ''', 2 * TAU))
q19 = padd(pmul(pscale(VAR, TAU), ''' + chain(18) + '''),   # tau(b^19+b^18/2)
          pscale(''' + chain(18) + ''', TAU * half))
r19 = pscale(''' + chain(18) + ''', 2 * TAU)        # 2 tau b^18
# additional named power poly (19 is PRIME, like 17: only p1^19 is new;
# all other (v,c) with v*c <= 18 already exist from orders 2..18)
p1_19 = pmul(p1_18, p1)
q1_19 = pmul(q1_18, q1)
r1_19 = pmul(r1_18, r1)
# a19/b19/cos19 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_19 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_19/m!, [cos X]_19 likewise m even):
''' + gen_ab('a19', 'p', 'sinA', 'cosA', 19) + '''
''' + gen_ab('b19', 'q', 'sinB', 'cosB', 19) + '''
''' + gen_cosN(19) + '''
E_poly = padd(pscale(cos19, SQ2 * half),
              pscale(padd(pmul(const(sinA), b19), pmul(a1, b18),
                          pmul(a2, b17), pmul(a3, b16), pmul(a4, b15),
                          pmul(a5, b14), pmul(a6, b13), pmul(a7, b12),
                          pmul(a8, b11), pmul(a9, b10), pmul(a10, b9),
                          pmul(a11, b8), pmul(a12, b7), pmul(a13, b6),
                          pmul(a14, b5), pmul(a15, b4),
                          pmul(a16, b3), pmul(a17, b2),
                          pmul(a18, b1),
                          pscale(a19, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', nineteenth)

# ---------- 3) e19 computation after D17 = -E18 ----------
e19block = '''D17 = -E18
# ---------- nineteenth order: e19 = -d18 (j^-19 coefficient comparison) ----------
# Degree rule r <= min(pos, 19-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 19-pos):
#   H(pos2): H'd17 + H''(pairs17)                                  [9 terms]
#   K(pos3): K'd16 + K''(pairs16) + K3rd(triples16)                [30]
#   L(pos4): L'd15 + L''..L4th(quads15)                            [54]
#   M(pos5): M'd14 + M''..M5th(quints14)                            [70]
#   N(pos6): N'd13 + N''..N6th(sixts13) -- N7th = 0 IDENTICALLY     [71]
#   P(pos7): P'd12 + .. + P7th(septs12) -- P8th = 0 IDENTICALLY     [65]
#   Q(pos8): Q'd11 + .. + Q8th d1^7*d4/5040 + d1^6*d2*d3/720
#     + d1^5*d2^3/720 FOURTH APPEARANCE (3 d-multisets; Q8th(c0)
#     REUSED from n=16)                                            [52]
#   R(pos9): R'd10 + .. + R9th d1^8*d2/40320 SECOND APPEARANCE
#     (constant REUSED from n=18; no new R-derivative)             [41]
#   S(pos10): S'd9 + .. + S9th d1^9/362880 FIRST ALIVE             [30]
#     (S deg 10: r <= min(10, 9) = 9)
#   T(pos11): T'd8 + .. + T8th d1^8/40320 FIRST ALIVE              [22]
#   U(pos12): U'd7 + .. + U7th d1^7/5040 FIRST ALIVE               [15]
#   V(pos13): V'd6 + .. + V6th d1^6/720 FIRST ALIVE                [11]
#   W(pos14): W'd5 + .. + W5th d1^5/120 FIRST ALIVE                 [7]
#   X(pos15): X'd4 + X4th d1^4/24 FIRST ALIVE                       [5]
#   Y(pos16): Y'd3 + Y3rd d1^3/6 FIRST ALIVE                        [3]
#   Z(pos17): Z'd2 + Z'' d1^2/2 FIRST ALIVE                          [2]
#   J(pos18): J'd1 FIRST ALIVE                                      [1]
#   E(pos19): E(c0)                                                 [1]
#   (489 terms; G'd18 on the unknown side, d18 = -e19)
Jb0 = peval(pderiv(J_poly), B0)                                      # dJ/db
Zbb0 = peval(pderiv(pderiv(Z_poly)), B0)                             # d2Z/db2
Ybbb0 = peval(pderiv(pderiv(pderiv(Y_poly))), B0)                   # d3Y/db3
Xbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(X_poly)))), B0)          # d4X/db4
Wbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(W_poly))))), B0)  # d5W/db5
Vbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(V_poly)))))), B0)  # d6V/db6
Ubbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly))))))), B0)  # d7U/db7
Tbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly)))))))), B0)  # d8T/db8
Sbbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly))))))))), B0)  # d9S/db9
E0 = peval(E_poly, B0)
Jc0 = Jb0 * (D(-1) / ALPHA)               # J'(c0)  = -J_b/alpha
Zcc0 = Zbb0 / (ALPHA * ALPHA)             # Z''(c0) = Z_bb/alpha^2
Yccc0 = -Ybbb0 / (ALPHA ** 3)             # Y3rd(c0) = -Y_bbb/alpha^3
Xcccc0 = Xbbbb0 / (ALPHA ** 4)            # X4th(c0) = X_bbbb/alpha^4
Wccccc0 = -Wbbbbb0 / (ALPHA ** 5)         # W5th(c0) = -W_bbbbb/alpha^5
Vcccccc0 = Vbbbbbb0 / (ALPHA ** 6)        # V6th(c0) = V_bbbbbb/alpha^6
Uccccccc0 = -Ubbbbbbb0 / (ALPHA ** 7)     # U7th(c0) = -U_bbbbbbb/alpha^7
Tcccccccc0 = Tbbbbbbbb0 / (ALPHA ** 8)    # T8th(c0) = T_bbbbbbbb/alpha^8
Sccccccccc0 = -Sbbbbbbbbb0 / (ALPHA ** 9)  # S9th(c0) = -S_bbbbbbbbb/alpha^9
# (R9th(c0) = Rccccccccc0 is REUSED from the eighteenth-order block;
#  Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E19 = (''' + E19_DFORM + ''') / Gp
D18 = -E19

# K2764 published'''
rep('''D17 = -E18

# K2764 published''', e19block)

# ---------- 4) K2788 regression constants ----------
K2788_FULL = {
    'J0': '-255.8748177869991340055494655450819636396872816125739979150992516511628106708018130070854185492630216373608723362314418986765236509',
    'Zc0': '405.9469265501579506653658448617678556224903232822312309432976779306931532510972784253742193986429860437078620009601007794449311764',
    'Ycc0': '-489.1169465807411387739434757819288475681606206311401687100563172523437135553344129612300484737103728675401449163760547659370946702',
    'Xccc0': '406.6166937906051662751032112413680062767032714122552209510508627967619858443290930873814912271938625190422213923339182111334647460',
    'Wcccc0': '-175.1290040109095923800285838051969034315190025288262052510968172187978242574505183079814359873054194119943697891095101049107181768',
    'Vccccc0': '-38.03863272444731425926822973655567114694672809167508168740829248761900538401600547629439801603341877352022076039692780732171500333',
    'Ucccccc0': '94.64608631109448538632877885752550799150364273776725392822544878102860095779615734925026221626754727020654476500344785844486498078',
    'Tccccccc0': '-45.90837289587515564939048688030474320731815514426689859800652255059701791643696299977696663191819601156837362104300526723361983678',
    'Scccccccc0': '7.581196515565077313725246847943988593218871763550704945564708339136657727764731669469604510584320142208895844172815765533254232515',
    'Rccccccccc0': '-0.2007161063432430791833693358562139280701531410736950564621642744011778831160831591965680097556633492695016708973565007566577571501',
    'E18': '16197.62778024995172370143781152412021351247210749575380205986872254192126934638065516996833025232693824666614114776228591666433256',
}
k2788_lines = '\n'.join(
    f'K2788_{k} = D("{v[:55]}")' for k, v in K2788_FULL.items())
rep('''K2777_E17 = D("-7873.9603652101009731537661135035012597510139512746425")
''',
'''K2777_E17 = D("-7873.9603652101009731537661135035012597510139512746425")
# K2788 published 60-digit regression targets (prec130 e18eighteenth kit output)
''' + k2788_lines + '''
''')

# ---------- 5) GHKLM closed path: add X19/Y19/E ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, J
''',
'''    p19v = TAU * (b ** 19 + 2 * b ** 18)
    q19v = TAU * (b ** 19 + b ** 18 * half)
    r19v = 2 * TAU * b ** 18
''' + gen_xy('X19', 'p', 'sinA', 'cosA', 19) + '''
''' + gen_xy('Y19', 'q', 'sinB', 'cosB', 19) + '''
    E = SQ2 * half * (
''' + gen_wN_val(19) + '''
        ) \\
        + 2 * (sinA * Y19 + X1 * Y18 + X2 * Y17 + X3 * Y16 + X4 * Y15
               + X5 * Y14 + X6 * Y13 + X7 * Y12 + X8 * Y11 + X9 * Y10
               + X10 * Y9 + X11 * Y8 + X12 * Y7 + X13 * Y6 + X14 * Y5
               + X15 * Y4 + X16 * Y3 + X17 * Y2 + X18 * Y1 + X19 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, J, E
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf, Jf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_, Jp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b), peval(J_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf, Jf, Ef = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_, Jp_, Ep_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b), peval(J_poly, b),
                                       peval(E_poly, b))''')
rep('''        d18 = abs(Jf - Jp_)
        # relative two-path: 9th..18th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)/O(2.6e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''',
'''        d18 = abs(Jf - Jp_)
        d19 = abs(Ef - Ep_)
        # relative two-path: 9th..19th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)/O(2.6e9)/O(5.2e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf), rdiff(d18, Jf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf), rdiff(d18, Jf),
                        rdiff(d19, Ef)) < D(10) ** -58''')
rep('''          f" |J reldiff|={rdiff(d18, Jf):.1E}")''',
'''          f" |J reldiff|={rdiff(d18, Jf):.1E}"
          f" |E reldiff|={rdiff(d19, Ef):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..Z,J at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..Z,J,E at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("R8th(c0)", Rcccccccc0, K2777_Rcccccccc0), ("e17", E17, K2777_E17)]''',
'''           ("R8th(c0)", Rcccccccc0, K2777_Rcccccccc0), ("e17", E17, K2777_E17),
           ("J(c0)", J0, K2788_J0), ("Z'(c0)", Zc0, K2788_Zc0),
           ("Y''(c0)", Ycc0, K2788_Ycc0), ("X3rd(c0)", Xccc0, K2788_Xccc0),
           ("W4th(c0)", Wcccc0, K2788_Wcccc0), ("V5th(c0)", Vccccc0, K2788_Vccccc0),
           ("U6th(c0)", Ucccccc0, K2788_Ucccccc0),
           ("T7th(c0)", Tccccccc0, K2788_Tccccccc0),
           ("S8th(c0)", Scccccccc0, K2788_Scccccccc0),
           ("R9th(c0)", Rccccccccc0, K2788_Rccccccccc0), ("e18", E18, K2788_E18)]''')
rep('P("(2) regression vs K2764..K2777 published 60-digit values:")',
    'P("(2) regression vs K2764..K2788 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776+K2777 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776+K2777+K2788 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) R19 block -> add R20 (BEFORE the residual call-site rep) ----------
rep('''            P(f"    j={j} c=c0{dc:+d}: R19 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R19 = {float(R):+.6e}")
    P("")
    P("(3o) nineteenth-order residual R20 = (T_lo - ... - E/j^19)*j^20 (noise-only expected at prec62: 7.2e-59 * j^20):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17) - Jv / (j ** 18) - Ev / (j ** 19)) * j ** 20
            P(f"    j={j} c=c0{dc:+d}: R20 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) residual call sites (14x) ----------
rep('''Zv, Jv = GHKLM(b)''',
    '''Zv, Jv, Ev = GHKLM(b)''', 14)

# ---------- 10) (4o) e19 section after (4n) ----------
rep('''    P("    K2777 recorded: e18 ~= +16197.6 (prec130 e18_j 3-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15"
      " + e18/j^16:")''',
'''    P("    K2777 recorded: e18 ~= +16197.6 (prec130 e18_j 3-point flat)")
    P("")
    P("(4o) closed-form e19:")
    P(f"    E(c0)    = {str(E0)[:55]}")
    P(f"    J'(c0)   = {str(Jc0)[:55]}   (= -J_b(b0)/alpha, first alive)")
    P(f"    Z''(c0)  = {str(Zcc0)[:55]}   (= Z_bb(b0)/alpha^2, first alive)")
    P(f"    Y3rd(c0) = {str(Yccc0)[:55]}   (= -Y_bbb(b0)/alpha^3, first alive)")
    P(f"    X4th(c0) = {str(Xcccc0)[:55]}   (= X_bbbb(b0)/alpha^4, first alive)")
    P(f"    W5th(c0) = {str(Wccccc0)[:55]}   (= -W_bbbbb(b0)/alpha^5, first alive)")
    P(f"    V6th(c0) = {str(Vcccccc0)[:55]}   (= V_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    U7th(c0) = {str(Uccccccc0)[:55]}   (= -U_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    T8th(c0) = {str(Tcccccccc0)[:55]}   (= T_bbbbbbbb(b0)/alpha^8, first alive)")
    P(f"    S9th(c0) = {str(Sccccccccc0)[:55]}   (= -S_bbbbbbbbb(b0)/alpha^9, first alive)")
    P("    -- S 9th derivative FIRST ALIVE (S is degree 10 in b; r <= min(10,9) = 9)")
    P("    R9th(c0) enters a SECOND time with d-multiset (1^8,2) (constant")
    P("    reused from n=18; no new R-derivative ever appears -- the R TOP")
    P("    derivative entered at n=18)")
    P("    Q8th(c0) enters a FOURTH time with d-multisets (1^7,4),(1^6,2,3),(1^5,2^3)")
    P("    (constant reused); P8th(c0) = 0 identically (P deg 7; from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E19)[:55]}")
    P(f"       = {float(E19):.12f}")
    P("    K2788 recorded: e19 ~= -33483 (prec130 e19_j 3-point trend)")
    P("    K2789 3rd independent estimate: -33482.85 (D-corrected C18 inversion)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15"
      " + e18/j^16 + e19/j^17:")''')

# ---------- 11) Newton loop: add e20_j ----------
rep('''        e19j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16)) * j ** 17
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e17_j = {float(e17j):+.4f}  e18_j = {float(e18j):+.4f}"
          f"  e19_j = {float(e19j):+.2f}")''',
'''        e19j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16)) * j ** 17
        e20j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16) - E19 / (j ** 17)) * j ** 18
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e18_j = {float(e18j):+.4f}  e19_j = {float(e19j):+.4f}"
          f"  e20_j = {float(e20j):+.2f}")''')

# ---------- 12) SUMMARY ----------
rep('''    P(f"SUMMARY: e18 = {str(E18)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16"
      f" + d17/j^17 + O(j^-18),")
    P(f"  d17 = -e18 = {float(D17):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + e18/j^16 + O(j^-17)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e19 = {str(E19)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16"
      f" + d17/j^17 + d18/j^18 + O(j^-19),")
    P(f"  d18 = -e19 = {float(D18):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + e18/j^16"
      f" + e19/j^17 + O(j^-18)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e19kit/e19nineteenth.py', 'w').write(src)
print('e19nineteenth.py written,', len(src), 'bytes')
print('E19 D-form groups:', len(E19_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E19_DISPLAY[:120])
print('display last 80 chars:', E19_DISPLAY[-80:])
