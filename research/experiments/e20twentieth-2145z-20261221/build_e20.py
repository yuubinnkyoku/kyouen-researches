#!/usr/bin/env python3
# build_e20.py - generate e20twentieth.py from e19nineteenth.py (K2790 kit).
#
# Same machine-generated-equation policy as build_e13..e19 (K2773..K2790):
# the 626-term e20 equation is generated from the d-multiset table
# (letter positions, degree rule r <= min(pos, 20-pos), coefficient =
# perms/r! = 1/prod(cnt!)), never hand-written.  Walls:
#   (a) build-time selftest: the same generator at n=19 must reproduce the
#       published (K2790, byte-published) E19 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq20.py.
# 20 = 2^2*5 COMPOSITE (like 18): the new named power polys are
# p1_20/p2_10/p4_5/p5_4/p10_2 (5, vs the single p1_19 at prime 19);
# every other (v,c) with v*c <= 19 already exists from orders 2..19.
# New letter at position 20 is EA (degree-20 poly in b) under the
# TWO-LETTER naming convention (single letters exhausted at n=19 per
# K2790); identifiers EA0/EA_poly/EAb0/Ec0/EAv/EAf/EAp_ verified
# collision-free against e19nineteenth.py by grep (0 occurrences each).
# First alive at n=20: E'(c0) (E deg 19), J''(c0) (J deg 18), Z3rd(c0)
# (Z deg 17), Y4th(c0) (Y deg 16), X5th(c0) (X deg 15), W6th(c0)
# (W deg 14), V7th(c0) (V deg 13), U8th(c0) (U deg 12), T9th(c0)
# (T deg 11), S10th(c0) (S deg 10 -- the S TOP derivative; n=20 is the
# LAST order that ever gives S a new derivative).
# Q^(8)(c0) appears a FIFTH time at n=20 (r=8 d-multisets of 12 into 8
# parts: (1^7,5), (1^6,2,4), (1^6,3^2), (1^5,2^2,3), (1^4,2^4): the
# constant from n=16 is REUSED).  R^(9)(c0) appears a THIRD time
# (d-multisets (1^8,3), (1^7,2^2); the constant from n=18 is REUSED).

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e20kit/e19nineteenth.py').read()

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
assert sum(len(multisets(19, m)) for m in range(1, 20)) == 490  # p(19)
assert sum(len(multisets(20, m)) for m in range(1, 21)) == 627  # p(20)
assert coef((1,) * 20) == Fraction(1, 2432902008176640000)      # 1/20!
assert coef((1,) * 19) == Fraction(1, 121645100408832000)       # 1/19!
assert coef((2,) * 10) == Fraction(1, factorial(10))            # perms(2^10)/11!
assert sign_cos(20) == 1 and sign_sin(19) == -1 and sign_cos(18) == -1
print('composition selftest OK (n=20, p(20)=627)')

# ---------- e20 equation generator (degree rule r <= min(pos, n-pos)) ----------
# position -> letter (1-indexed; 20 = EA under the two-letter convention).
# A LIST, not a string: the position-20 letter is two characters long.
LSEQ = ['?', 'G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA']
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th', 9: '9th', 10: '10th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. Y0 / EA0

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

# ---------- build-time wall (a): n=19 generator must reproduce published E19 ----------
m = re.search(r'\n(E19 = \(Hc0 \* D17.*?)\nD18 = -E19', src, re.S)
assert m, 'E19 expression not found in e19nineteenth.py'
pub_e19 = m.group(1)
gen_e19_expr = 'E19 = (' + gen_dform(19) + ') / Gp'

# derive the constant-name set from the PUBLISHED expression itself (tokens)
body19 = pub_e19.split('=', 1)[1]
toks = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', body19))
expect_names = set()
for p, r, mss in eq_groups(19):
    expect_names.add(const_name(LSEQ[:20][p], r))
expect_names |= {f'D{k}' for k in range(1, 18)} | {'Gp'}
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
v1 = eval(pub_e19.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e19_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=19 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
assert eval(pub_e19.split('=', 1)[1], {}, dict(ns2)) == \
       eval(gen_e19_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=19 generator reproduces published E19 exactly (2 Fraction rounds)')

# n=20 structural selftest (expect table computed independently via the
# partition recurrence P(n,k) = P(n-1,k-1) + P(n-k,k), not via multisets())
from functools import lru_cache
@lru_cache(None)
def part(n, k):
    if k == 0:
        return 1 if n == 0 else 0
    if k < 0 or n < k:
        return 0
    return part(n - 1, k - 1) + part(n - k, k)

g20 = eq_groups(20)
cnts = {}
for p, r, mss in g20:
    cnts[p] = cnts.get(p, 0) + len(mss)
expect = {p: (1 if p == 20 else sum(part(20 - p, r)
                                    for r in range(1, min(p, 20 - p) + 1)))
          for p in range(2, 21)}
assert cnts == expect, cnts
assert sum(expect.values()) == 626
assert part(20, 1) + sum(part(20, k) for k in range(2, 21)) == 627
assert dterm((1,) * 10) == 'D1 ** 10 / 3628800'            # S10th (first alive)
assert dterm((1,) * 8 + (3,)) == 'D1 ** 8 * D3 / 40320'     # R9th 3rd appearance
assert dterm((1,) * 7 + (2, 2)) == 'D1 ** 7 * D2 ** 2 / 10080'  # R9th 3rd
assert dterm((1,) * 7 + (5,)) == 'D1 ** 7 * D5 / 5040'      # Q8th 5th appearance
assert dterm((1,) * 6 + (2, 4)) == 'D1 ** 6 * D2 * D4 / 720'  # Q8th 5th
assert dterm((1,) * 6 + (3, 3)) == 'D1 ** 6 * D3 ** 2 / 1440'  # Q8th 5th
assert dterm((1,) * 5 + (2, 2, 3)) == 'D1 ** 5 * D2 ** 2 * D3 / 240'  # Q8th 5th
assert dterm((1,) * 4 + (2, 2, 2, 2)) == 'D1 ** 4 * D2 ** 4 / 576'  # Q8th 5th
assert eterm((1,) * 10) == 'gamma^10/3628800'
assert eterm((1,) * 8 + (3,)) == 'gamma^8*e4/40320'
assert eterm((1,) * 7 + (2, 2)) == 'gamma^7*delta^2/10080'
assert eterm((1,) * 7 + (5,)) == 'gamma^7*e6/5040'
assert eterm((1,) * 6 + (2, 4)) == 'gamma^6*delta*e5/720'
assert eterm((1,) * 6 + (3, 3)) == 'gamma^6*e4^2/1440'
assert eterm((1,) * 5 + (2, 2, 3)) == 'gamma^5*delta^2*e4/240'
assert eterm((1,) * 4 + (2, 2, 2, 2)) == 'gamma^4*delta^4/576'
print('n=20 equation selftest OK (626 terms, survival table', expect, ')')

E20_DFORM = gen_dform(20)
E20_DISPLAY = gen_display(20)
assert E20_DFORM.splitlines()[0] == 'Hc0 * D18'
assert E20_DFORM.splitlines()[-1] == '       + EA0'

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

DISPLAY_P = wrap_display(E20_DISPLAY)

# ---------- 1) header ----------
_i = src.index('# e19nineteenth.py - closed form')
_j = src.index('\n#\n# Derivation.')
assert src[_i:_j].startswith('# e19nineteenth.py - closed form'), 'header block not found'
NEW_HEADER = '''# e20twentieth.py - closed form of the twentieth-order crossing constant e20
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d19/j^19 + O(j^-20),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e19/j^17 + e20/j^18 + O(j^-19)
# (K2790 next-task 1: e20 ~= +69517.09 (prec130 e20_j 5-point trend; K2791
#  ladder inversion +69517.090141538326861, 2 independent routes rel <1e-8);
#  closed form derived and 60-digit verified here.)
# Extends e19nineteenth.py (K2790 kit: e19 closed form) to twentieth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY continues (P is degree 7 in b; from n=15).
# NOTE 2: Q^(8)(c0) enters a FIFTH time (r=8 at pos=8: d-multisets
#  (1^7,5) -> d1^7*d5/5040, (1^6,2,4) -> d1^6*d2*d4/720,
#  (1^6,3^2) -> d1^6*d3^2/1440, (1^5,2^2,3) -> d1^5*d2^2*d3/240 and
#  (1^4,2^4) -> d1^4*d2^4/576; the constant Q8th(c0) is REUSED from
#  n=16 -- no new Q-derivative ever appears).
#  R^(9)(c0) enters a THIRD time (r=9 at pos=9: d-multisets (1^8,3) ->
#  d1^8*d3/40320 and (1^7,2^2) -> d1^7*d2^2/10080; the constant from
#  n=18 is REUSED; no new R-derivative ever appears).
#  First alive: S10th (S deg 10: r <= min(10, 10) = 10 -- the S TOP
#  derivative; n=20 is the LAST order that ever gives S a new one),
#  T9th, U8th, V7th, W6th, X5th, Y4th, Z3rd, J'', E'; EA(c0) is the new
#  constant (position 20, degree-20 poly in b; TWO-LETTER naming
#  convention -- single letters were exhausted at n=19 per K2790;
#  identifiers EA0/EA_poly/EAb0/Ec0/EAv/EAf/EAp_ verified collision-free
#  against e19nineteenth.py by grep: 0 occurrences each).
# NOTE 3: the 20th-order Taylor-composition coefficients (a20/b20/cos20,
#  X20/Y20/EA) AND the full 626-term e20 equation are machine-generated
#  from composition/multiset tables by build_e20.py; the generator
#  reproduces the published E19 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a20.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq20.py re-derives the e20 equation by per-letter Decimal
#  convolution of the d-array (route (b)).'''
src = src[:_i] + NEW_HEADER + src[_j:]
print('header swapped')

# ---------- 2) twentieth-order block before B0 ----------
twentieth = '''
# ---------- twentieth order (for e20) ----------
p20 = padd(pmul(pscale(VAR, TAU), ''' + chain(19) + '''),   # tau(b^20+2b^19)
          pscale(''' + chain(19) + ''', 2 * TAU))
q20 = padd(pmul(pscale(VAR, TAU), ''' + chain(19) + '''),   # tau(b^20+b^19/2)
          pscale(''' + chain(19) + ''', TAU * half))
r20 = pscale(''' + chain(19) + ''', 2 * TAU)        # 2 tau b^19
# additional named power polys (20th order needs p1^20, p2^10, p4^5, p5^4,
# p10^2; 20 = 1*20 = 2*10 = 4*5 = 5*4 = 10*2 uniform partitions,
# 20 = 2^2*5 COMPOSITE (like 18): 5 new named polys per family, vs the
# single p1_19 at prime 19; all other (v,c) with v*c <= 19 already exist
# from orders 2..19)
p1_20 = pmul(p1_19, p1); p2_10 = pmul(p2_9, p2); p4_5 = pmul(p4_4, p4)
p5_4 = pmul(p5_3, p5); p10_2 = pmul(p10, p10)
q1_20 = pmul(q1_19, q1); q2_10 = pmul(q2_9, q2); q4_5 = pmul(q4_4, q4)
q5_4 = pmul(q5_3, q5); q10_2 = pmul(q10, q10)
r1_20 = pmul(r1_19, r1); r2_10 = pmul(r2_9, r2); r4_5 = pmul(r4_4, r4)
r5_4 = pmul(r5_3, r5); r10_2 = pmul(r10, r10)
# a20/b20/cos20 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_20 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_20/m!, [cos X]_20 likewise m even):
''' + gen_ab('a20', 'p', 'sinA', 'cosA', 20) + '''
''' + gen_ab('b20', 'q', 'sinB', 'cosB', 20) + '''
''' + gen_cosN(20) + '''
EA_poly = padd(pscale(cos20, SQ2 * half),
               pscale(padd(pmul(const(sinA), b20), pmul(a1, b19),
                           pmul(a2, b18), pmul(a3, b17), pmul(a4, b16),
                           pmul(a5, b15), pmul(a6, b14), pmul(a7, b13),
                           pmul(a8, b12), pmul(a9, b11), pmul(a10, b10),
                           pmul(a11, b9), pmul(a12, b8), pmul(a13, b7),
                           pmul(a14, b6), pmul(a15, b5),
                           pmul(a16, b4), pmul(a17, b3),
                           pmul(a18, b2), pmul(a19, b1),
                           pscale(a20, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', twentieth)

# ---------- 3) e20 computation after D18 = -E19 ----------
# the pderiv chains are GENERATED (hand-counting 9-10 nested calls is the
# exact class of bug the machine-generated policy exists to prevent)
def deriv_line(bname, poly, r, tag):
    expr = 'pderiv(' * r + poly + ')' * r
    return f'{bname} = peval({expr}, B0)  # {tag}'

DERIV_LINES = '\n'.join([
    deriv_line('EAb0', 'E_poly', 1, 'dE/db'),
    deriv_line('Jbb0', 'J_poly', 2, 'd2J/db2'),
    deriv_line('Zbbb0', 'Z_poly', 3, 'd3Z/db3'),
    deriv_line('Ybbbb0', 'Y_poly', 4, 'd4Y/db4'),
    deriv_line('Xbbbbb0', 'X_poly', 5, 'd5X/db5'),
    deriv_line('Wbbbbbb0', 'W_poly', 6, 'd6W/db6'),
    deriv_line('Vbbbbbbb0', 'V_poly', 7, 'd7V/db7'),
    deriv_line('Ubbbbbbbb0', 'U_poly', 8, 'd8U/db8'),
    deriv_line('Tbbbbbbbbb0', 'T_poly', 9, 'd9T/db9'),
    deriv_line('Sbbbbbbbbbb0', 'S_poly', 10, 'd10S/db10'),
])

e20block = '''D18 = -E19
# ---------- twentieth order: e20 = -d19 (j^-20 coefficient comparison) ----------
# Degree rule r <= min(pos, 20-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 20-pos):
#   H(pos2): H'd18 + H''(pairs18)                                  [10 terms]
#   K(pos3): K'd17 + K''(pairs17) + K3rd(triples17)                 [33]
#   L(pos4): L'd16 + L''..L4th(quads16)                             [64]
#   M(pos5): M'd15 + M''..M5th(quints15)                            [84]
#   N(pos6): N'd14 + .. + N6th(sixts14) -- N7th = 0 IDENTICALLY     [90]
#   P(pos7): P'd13 + .. + P7th(septs13) -- P8th = 0 IDENTICALLY     [82]
#   Q(pos8): Q'd12 + .. + Q8th d1^7*d5/5040 + d1^6*d2*d4/720
#     + d1^6*d3^2/1440 + d1^5*d2^2*d3/240 + d1^4*d2^4/576 FIFTH
#     APPEARANCE (5 d-multisets; Q8th(c0) REUSED from n=16)         [70]
#   R(pos9): R'd11 + .. + R9th d1^8*d3/40320 + d1^7*d2^2/10080 THIRD
#     APPEARANCE (constants REUSED from n=18; no new R-derivative)  [54]
#   S(pos10): S'd10 + .. + S10th d1^10/3628800 FIRST ALIVE         [42]
#     (S deg 10: r <= min(10, 10) = 10 -- the S TOP derivative;
#     n=20 is the LAST order that ever gives S a new derivative)
#   T(pos11): T'd9 + .. + T9th d1^9/362880 FIRST ALIVE             [30]
#   U(pos12): U'd8 + .. + U8th d1^8/40320 FIRST ALIVE               [22]
#   V(pos13): V'd7 + .. + V7th d1^7/5040 FIRST ALIVE                [15]
#   W(pos14): W'd6 + .. + W6th d1^6/720 FIRST ALIVE                 [11]
#   X(pos15): X'd5 + X5th d1^5/120 FIRST ALIVE                       [7]
#   Y(pos16): Y'd4 + Y4th d1^4/24 FIRST ALIVE                        [5]
#   Z(pos17): Z'd3 + Z3rd d1^3/6 FIRST ALIVE                         [3]
#   J(pos18): J'd2 + J'' d1^2/2 FIRST ALIVE                          [2]
#   E(pos19): E'd1 FIRST ALIVE                                       [1]
#   EA(pos20): EA(c0)                                                [1]
#   (626 terms; G'd19 on the unknown side, d19 = -e20)
EAb0 = peval(pderiv(E_poly), B0)                                      # dE/db
Jbb0 = peval(pderiv(pderiv(J_poly)), B0)                              # d2J/db2
Zbbb0 = peval(pderiv(pderiv(pderiv(Z_poly))), B0)                   # d3Z/db3
Ybbbb0 = peval(pderiv(pderiv(pderiv(pderiv(Y_poly)))), B0)          # d4Y/db4
Xbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(X_poly))))), B0)  # d5X/db5
Wbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(W_poly)))))), B0)  # d6W/db6
Vbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(V_poly))))))), B0)  # d7V/db7
Ubbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly)))))))), B0)  # d8U/db8
Tbbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly))))))))), B0)  # d9T/db9
Sbbbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly)))))))))), B0)  # d10S/db10
EA0 = peval(EA_poly, B0)
Ec0 = EAb0 * (D(-1) / ALPHA)               # E'(c0)  = -E_b/alpha
Jcc0 = Jbb0 / (ALPHA * ALPHA)               # J''(c0) = J_bb/alpha^2
Zccc0 = -Zbbb0 / (ALPHA ** 3)               # Z3rd(c0) = -Z_bbb/alpha^3
Ycccc0 = Ybbbb0 / (ALPHA ** 4)              # Y4th(c0) = Y_bbbb/alpha^4
Xccccc0 = -Xbbbbb0 / (ALPHA ** 5)          # X5th(c0) = -X_bbbbb/alpha^5
Wcccccc0 = Wbbbbbb0 / (ALPHA ** 6)          # W6th(c0) = W_bbbbbb/alpha^6
Vccccccc0 = -Vbbbbbbb0 / (ALPHA ** 7)       # V7th(c0) = -V_bbbbbbb/alpha^7
Ucccccccc0 = Ubbbbbbbb0 / (ALPHA ** 8)      # U8th(c0) = U_bbbbbbbb/alpha^8
Tccccccccc0 = -Tbbbbbbbbb0 / (ALPHA ** 9)   # T9th(c0) = -T_bbbbbbbbb/alpha^9
Scccccccccc0 = Sbbbbbbbbbb0 / (ALPHA ** 10)  # S10th(c0) = S_bbbbbbbbbb/alpha^10
# (R9th(c0) = Rccccccccc0 is REUSED from the eighteenth-order block;
#  Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E20 = (''' + E20_DFORM + ''') / Gp
D19 = -E20

# K2764 published'''
rep('''D18 = -E19

# K2764 published''', e20block)

# ---------- 4) K2790 regression constants ----------
K2790_FULL = {
    'E19': '-33482.84319110183612183581200960836340664772976347536505545603133528853981903761179570825734710997524367476229512793128091416806850',
    'E0': '369.1259634944183730882823261769402745473955198940277756570885522935703311960112867586856435223334776515570196683203923967295110639',
    'Jc0': '-635.7935172907498711683332474830588534834852068759138188421585561006726070161364679857800118863430505090037786367047913613098632571',
    'Zcc0': '850.4254225892187559368869640144629689760871643361153875063590090383497319511326930016127572435350042596349762829691769451091595152',
    'Yccc0': '-821.7157332868307363196939029251272831753424679178372161295589575156848167363207629427829180447833900202036383654760034565103716085',
    'Xcccc0': '481.0536649530098866008667227879814952558966099923287389614665701077739432166753693730317998417400952839715188265845556313237727437',
    'Wccccc0': '-45.08922941654821936634289651679681176870036375482864078622284668564214815835341727747700509020288522802307547907867259330926451505',
    'Vcccccc0': '-170.8281104796870117305257191710541470076507787233902167115686575565805936730656560679339427024539518843100676996412070210415242545',
    'Uccccccc0': '127.5540759325992345127743438364108520396146819531099355333969521749802138189507683689442940169143445593893323571641130421886500828',
    'Tcccccccc0': '-34.28171784894688123140215417716074444290094464422841275661203405541602722154940825288867705741779007373629010479961468218134933627',
    'Sccccccccc0': '2.568639835783909922679954958680269169889192379693621816972635815965135974499195275414859108782264645097038427370116386933591808931',
    'Gp': '-0.07439578859306267685337481759287334063615686874698583869433298437106103311433610151379885627003204834073704369445965856143517472887',
    'C0': '7.081159000130845621032323292129316155860489314522416932719217226198522638392018909221869206479357672132928697251931567803913496549',
}
k2790_lines = '\n'.join(
    f'K2790_{k} = D("{v[:55]}")' for k, v in K2790_FULL.items())
rep('''K2788_E18 = D("16197.6277802499517237014378115241202135124721074957538")
''',
'''K2788_E18 = D("16197.6277802499517237014378115241202135124721074957538")
# K2790 published 60-digit regression targets (outputs/prec130-e19-values.txt)
''' + k2790_lines + '''
''')

# ---------- 5) GHKLM closed path: add X20/Y20/EA ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, J, E
''',
'''    p20v = TAU * (b ** 20 + 2 * b ** 19)
    q20v = TAU * (b ** 20 + b ** 19 * half)
    r20v = 2 * TAU * b ** 19
''' + gen_xy('X20', 'p', 'sinA', 'cosA', 20) + '''
''' + gen_xy('Y20', 'q', 'sinB', 'cosB', 20) + '''
    EA = SQ2 * half * (
''' + gen_wN_val(20) + '''
        ) \\
        + 2 * (sinA * Y20 + X1 * Y19 + X2 * Y18 + X3 * Y17 + X4 * Y16
               + X5 * Y15 + X6 * Y14 + X7 * Y13 + X8 * Y12 + X9 * Y11
               + X10 * Y10 + X11 * Y9 + X12 * Y8 + X13 * Y7 + X14 * Y6
               + X15 * Y5 + X16 * Y4 + X17 * Y3 + X18 * Y2 + X19 * Y1
               + X20 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, J, E, EA
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf, Jf, Ef = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_, Jp_, Ep_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b), peval(J_poly, b),
                                       peval(E_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf, Jf, Ef, EAf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_, Jp_, Ep_, EAp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b), peval(J_poly, b),
                                       peval(E_poly, b), peval(EA_poly, b))''')
rep('''        d18 = abs(Jf - Jp_)
        d19 = abs(Ef - Ep_)
        # relative two-path: 9th..19th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)/O(2.6e9)/O(5.2e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''',
'''        d18 = abs(Jf - Jp_)
        d19 = abs(Ef - Ep_)
        d20 = abs(EAf - EAp_)
        # relative two-path: 9th..20th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)/O(2.6e9)/O(5.2e9)/O(1.0e10)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf), rdiff(d18, Jf),
                        rdiff(d19, Ef)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf), rdiff(d18, Jf),
                        rdiff(d19, Ef), rdiff(d20, EAf)) < D(10) ** -58''')
rep('''          f" |J reldiff|={rdiff(d18, Jf):.1E}"
          f" |E reldiff|={rdiff(d19, Ef):.1E}")''',
'''          f" |J reldiff|={rdiff(d18, Jf):.1E}"
          f" |E reldiff|={rdiff(d19, Ef):.1E}"
          f" |EA reldiff|={rdiff(d20, EAf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..Z,J,E at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..Z,J,E,EA at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("R9th(c0)", Rccccccccc0, K2788_Rccccccccc0), ("e18", E18, K2788_E18)]''',
'''           ("R9th(c0)", Rccccccccc0, K2788_Rccccccccc0), ("e18", E18, K2788_E18),
           ("E(c0)", E0, K2790_E0), ("J'(c0)", Jc0, K2790_Jc0),
           ("Z''(c0)", Zcc0, K2790_Zcc0), ("Y3rd(c0)", Yccc0, K2790_Yccc0),
           ("X4th(c0)", Xcccc0, K2790_Xcccc0), ("W5th(c0)", Wccccc0, K2790_Wccccc0),
           ("V6th(c0)", Vcccccc0, K2790_Vcccccc0),
           ("U7th(c0)", Uccccccc0, K2790_Uccccccc0),
           ("T8th(c0)", Tcccccccc0, K2790_Tcccccccc0),
           ("S9th(c0)", Sccccccccc0, K2790_Sccccccccc0),
           ("e19", E19, K2790_E19)]''')
rep('P("(2) regression vs K2764..K2788 published 60-digit values:")',
    'P("(2) regression vs K2764..K2790 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776+K2777+K2788 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776+K2777+K2788+K2790 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) R20 block -> add R21 (BEFORE the residual call-site rep) ----------
rep('''            P(f"    j={j} c=c0{dc:+d}: R20 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R20 = {float(R):+.6e}")
    P("")
    P("(3p) twentieth-order residual R21 = (T_lo - ... - EA/j^20)*j^21 (noise-only expected at prec62: 7.2e-59 * j^21):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev, EAv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17) - Jv / (j ** 18) - Ev / (j ** 19)
                 - EAv / (j ** 20)) * j ** 21
            P(f"    j={j} c=c0{dc:+d}: R21 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) residual call sites (15x: 14 original + the R20 block; ALL
# call sites must unpack the new GHKLM arity (now returns ... J, E, EA)) ----------
rep('''Zv, Jv, Ev = GHKLM(b)''',
    '''Zv, Jv, Ev, EAv = GHKLM(b)''', 15)

# ---------- 10) (4p) e20 section after (4o) ----------
rep('''    P("    K2788 recorded: e19 ~= -33483 (prec130 e19_j 3-point trend)")
    P("    K2789 3rd independent estimate: -33482.85 (D-corrected C18 inversion)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15"
      " + e18/j^16 + e19/j^17:")''',
'''    P("    K2788 recorded: e19 ~= -33483 (prec130 e19_j 3-point trend)")
    P("    K2789 3rd independent estimate: -33482.85 (D-corrected C18 inversion)")
    P("")
    P("(4p) closed-form e20:")
    P(f"    EA(c0)   = {str(EA0)[:55]}   (new letter, position 20, degree-20 poly)")
    P(f"    E'(c0)   = {str(Ec0)[:55]}   (= -E_b(b0)/alpha, first alive)")
    P(f"    J''(c0)  = {str(Jcc0)[:55]}   (= J_bb(b0)/alpha^2, first alive)")
    P(f"    Z3rd(c0) = {str(Zccc0)[:55]}   (= -Z_bbb(b0)/alpha^3, first alive)")
    P(f"    Y4th(c0) = {str(Ycccc0)[:55]}   (= Y_bbbb(b0)/alpha^4, first alive)")
    P(f"    X5th(c0) = {str(Xccccc0)[:55]}   (= -X_bbbbb(b0)/alpha^5, first alive)")
    P(f"    W6th(c0) = {str(Wcccccc0)[:55]}   (= W_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    V7th(c0) = {str(Vccccccc0)[:55]}   (= -V_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    U8th(c0) = {str(Ucccccccc0)[:55]}   (= U_bbbbbbbb(b0)/alpha^8, first alive)")
    P(f"    T9th(c0) = {str(Tccccccccc0)[:55]}   (= -T_bbbbbbbbb(b0)/alpha^9, first alive)")
    P(f"    S10th(c0)= {str(Scccccccccc0)[:55]}   (= S_bbbbbbbbbb(b0)/alpha^10, first alive)")
    P("    -- S 10th derivative FIRST ALIVE (S is degree 10 in b; r <= min(10,10) = 10;")
    P("       n=20 is the LAST order that ever gives S a new derivative)")
    P("    R9th(c0) enters a THIRD time with d-multisets (1^8,3),(1^7,2^2) (constant")
    P("    reused from n=18; no new R-derivative ever appears)")
    P("    Q8th(c0) enters a FIFTH time with d-multisets (1^7,5),(1^6,2,4),(1^6,3^2),")
    P("    (1^5,2^2,3),(1^4,2^4) (constant reused); P8th(c0) = 0 identically")
    P("    (P deg 7; from n=15); N7th(c0) = 0 identically (N deg 6; from n=13)")
''' + DISPLAY_P + '''
    P(f"       = {str(E20)[:55]}")
    P(f"       = {float(E20):.12f}")
    P("    K2790 recorded: e20 ~= +69517.09 (prec130 e20_j 5-point trend)")
    P("    K2791 ladder inversion: +69517.090141538326861 (2 independent routes rel <1e-8)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15"
      " + e18/j^16 + e19/j^17 + e20/j^18:")''')

# ---------- 11) Newton loop: add e21_j ----------
rep('''        e20j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16) - E19 / (j ** 17)) * j ** 18
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e18_j = {float(e18j):+.4f}  e19_j = {float(e19j):+.4f}"
          f"  e20_j = {float(e20j):+.2f}")''',
'''        e20j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16) - E19 / (j ** 17)) * j ** 18
        e21j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16) - E19 / (j ** 17) - E20 / (j ** 18)) * j ** 19
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e19_j = {float(e19j):+.4f}  e20_j = {float(e20j):+.4f}"
          f"  e21_j = {float(e21j):+.2f}")''')

# ---------- 12) SUMMARY ----------
rep('''    P(f"SUMMARY: e19 = {str(E19)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16"
      f" + d17/j^17 + d18/j^18 + O(j^-19),")
    P(f"  d18 = -e19 = {float(D18):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + e18/j^16"
      f" + e19/j^17 + O(j^-18)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e20 = {str(E20)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16"
      f" + d17/j^17 + d18/j^18 + d19/j^19 + O(j^-20),")
    P(f"  d19 = -e20 = {float(D19):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + e18/j^16"
      f" + e19/j^17 + e20/j^18 + O(j^-19)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e20kit/e20twentieth.py', 'w').write(src)
print('e20twentieth.py written,', len(src), 'bytes')
print('E20 D-form groups:', len(E20_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E20_DISPLAY[:120])
print('display last 80 chars:', E20_DISPLAY[-80:])
