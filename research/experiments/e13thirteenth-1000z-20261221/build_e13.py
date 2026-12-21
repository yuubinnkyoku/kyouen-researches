#!/usr/bin/env python3
# build_e13.py - generate e13thirteenth.py from e12twelfth.py (K2773 kit).
#
# Differences from build_e12.py (K2772 lesson): the 100-term e13 equation
# itself is MACHINE-GENERATED from the d-multiset table (letter positions,
# degree rule r <= min(pos, 13-pos), coefficient = perms/r! = 1/prod(cnt!)),
# not hand-written.  Two independent walls against transcription bugs:
#   (a) build-time selftest: the same generator at n=12 must reproduce the
#       published (K2772, byte-published) E12 D-form EXACTLY under random
#       Fraction evaluation;
#   (b) route (b) per-letter Decimal convolution in dbg_eq13.py.
# Composition table (a13/b13/cos13) machinery is shared with build_e12.py.

import re
from fractions import Fraction
from math import factorial

src = open('/home/user/work/e10kit/e12twelfth.py').read()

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
assert sum(len(multisets(12, m)) for m in range(1, 13)) == 77  # p(12)
assert coef((1,) * 12) == Fraction(1, 479001600)
assert sum(len(multisets(13, m)) for m in range(1, 14)) == 101  # p(13)
assert coef((1,) * 13) == Fraction(1, 6227020800)                # 1/13!
assert coef((1,) * 11 + (2,)) == Fraction(12, factorial(12))    # 12/12!
assert coef((1,) * 6 + (2,) * 3 + (3,)) == Fraction(1, 4320)   # 1/(6!3!)
assert coef((1, 1, 1, 2, 2, 2)) == Fraction(1, 36)      # K2768 lesson
assert sign_cos(12) == 1 and sign_sin(13) == 1 and sign_cos(10) == -1
print('composition selftest OK (n=13, p(13)=101)')

# ---------- e13 equation generator (degree rule r <= min(pos, n-pos)) ----------
N_E = 13
LSEQ = '?GHKLMNPQRSTUV'          # position -> letter (1-indexed)
SUF = {3: '3rd', 4: '4th', 5: '5th', 6: '6th'}

def const_name(letter, r):
    return letter + 'c' * r + '0'      # r=0 -> e.g. U0 / V0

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
    """display string 'e<n> = (...)/G'\\''(c0)' in the e12 print style."""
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
            items.append(f'+ {cd}*(-{("-".join(eterm(ms) for ms in mss))})')
    s = ' '.join(items)
    s = f'e{n} = ({s})/G\'(c0)'
    return s.replace(f'e{n} = (- ', f'e{n} = (-', 1)

# ---------- build-time wall (a): n=12 generator must reproduce published E12 ----------
m = re.search(r'\n(E12 = \(.*?)\nD11 = -E12', src, re.S)
assert m, 'E12 expression not found in e12twelfth.py'
pub_e12 = m.group(1)
gen_e12_expr = 'E12 = (' + gen_dform(12) + ') / Gp'

names = set()
for nm in ['Hc0', 'Hcc0', 'Kc0', 'Kcc0', 'Kccc0', 'Lc0', 'Lcc0', 'Lccc0',
           'Lcccc0', 'Mc0', 'Mcc0', 'Mccc0', 'Mcccc0', 'Mccccc0', 'Nc0',
           'Ncc0', 'Nccc0', 'Ncccc0', 'Nccccc0', 'Ncccccc0', 'Pc0', 'Pcc0',
           'Pccc0', 'Pcccc0', 'Pccccc0', 'Qc0', 'Qcc0', 'Qccc0', 'Qcccc0',
           'Rc0', 'Rcc0', 'Rccc0', 'Sc0', 'Scc0', 'Tc0', 'U0', 'Gp',
           'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10',
           'D11', 'half']:
    names.add(nm)
rng = 12345
def rv():
    global rng
    rng = (rng * 1103515245 + 12345) % (2 ** 31)
    v = Fraction(rng % 97 - 48, rng % 13 + 1)
    return v if v != 0 else Fraction(1, 3)   # never 0 (Gp is a divisor)
ns = {nm: rv() for nm in names}
ns['half'] = Fraction(1, 2)   # published E12 uses the literal `half` = 1/2
v1 = eval(pub_e12.split('=', 1)[1], {}, dict(ns))
v2 = eval(gen_e12_expr.split('=', 1)[1], {}, dict(ns))
assert v1 == v2, f'n=12 generator mismatch: {v1} vs {v2}'
# second round with different values
ns2 = {nm: rv() for nm in names}
ns2['half'] = Fraction(1, 2)
assert eval(pub_e12.split('=', 1)[1], {}, dict(ns2)) == \
       eval(gen_e12_expr.split('=', 1)[1], {}, dict(ns2))
print('wall (a) OK: n=12 generator reproduces published E12 exactly (2 Fraction rounds)')

# n=13 structural selftest
g13 = eq_groups(13)
cnts = {p: sum(len(mss) for _, r, mss in
               [(pp, rr, mm) for pp, rr, mm in g13 if pp == p]) for p, _, _ in g13}
expect = {2: 6, 3: 14, 4: 18, 5: 18, 6: 14, 7: 11, 8: 7, 9: 5, 10: 3, 11: 2, 12: 1, 13: 1}
assert cnts == expect, cnts
assert sum(expect.values()) == 100
assert dterm((1, 1, 7)) == 'D1 ** 2 * D7 / 2'
assert dterm((1, 1, 1, 1, 1, 2)) == 'D1 ** 5 * D2 / 120'
assert dterm((1,) * 6) == 'D1 ** 6 / 720'
assert eterm((1, 1, 7)) == 'gamma^2*e8/2'
assert eterm((1, 1, 1, 1, 1, 2)) == 'gamma^5*delta/120'
print('n=13 equation selftest OK (100 terms, survival table', expect, ')')

E13_DFORM = gen_dform(13)
E13_DISPLAY = gen_display(13)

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
                and disp[i - 2] != "'"):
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

DISPLAY_P = wrap_display(E13_DISPLAY)

# ---------- 1) header ----------
rep('''# e12twelfth.py - closed form of the twelfth-order crossing constant e12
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
#  independently by float64 truncated-series multiplication.''',
'''# e13thirteenth.py - closed form of the thirteenth-order crossing constant e13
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
#  convolution of the d-array (route (b)).''')

# ---------- 2) thirteenth-order block before B0 ----------
thirteenth = '''
# ---------- thirteenth order (for e13) ----------
p13 = padd(pmul(pscale(VAR, TAU), ''' + chain(12) + '''),   # tau(b^13+2b^12)
          pscale(''' + chain(12) + ''', 2 * TAU))
q13 = padd(pmul(pscale(VAR, TAU), ''' + chain(12) + '''),   # tau(b^13+b^12/2)
          pscale(''' + chain(12) + ''', TAU * half))
r13 = pscale(''' + chain(12) + ''', 2 * TAU)        # 2 tau b^12
# additional named power polys (13th order needs only p1^13; all other
# repeated-power names already exist from the 10th..12th-order blocks)
p1_13 = pmul(p1_12, p1)
q1_13 = pmul(q1_12, q1)
r1_13 = pmul(r1_12, r1)
# a13/b13/cos13 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_13 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_13/m!, [cos X]_13 likewise m even):
''' + gen_ab('a13', 'p', 'sinA', 'cosA', 13) + '''
''' + gen_ab('b13', 'q', 'sinB', 'cosB', 13) + '''
''' + gen_cosN(13) + '''
V_poly = padd(pscale(cos13, SQ2 * half),
              pscale(padd(pmul(const(sinA), b13), pmul(a1, b12),
                          pmul(a2, b11), pmul(a3, b10), pmul(a4, b9),
                          pmul(a5, b8), pmul(a6, b7), pmul(a7, b6),
                          pmul(a8, b5), pmul(a9, b4), pmul(a10, b3),
                          pmul(a11, b2), pmul(a12, b1),
                          pscale(a13, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)'''
rep('''
B0 = -(10 * S + SQ2) / (8 * S)''', thirteenth)

# ---------- 3) e13 computation after D11 = -E12 ----------
e13block = '''D11 = -E12
# ---------- thirteenth order: e13 = -d12 (j^-13 coefficient comparison) ----------
# Degree rule r <= min(pos, 13-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 13-pos):
#   H(pos2): H'd11 + H''(pairs11)                                  [6 terms]
#   K(pos3): K'd10 + K''(pairs10) + K3rd(triples10)                [14]
#   L(pos4): L'd9 + L''(pairs9) + L3rd(triples9) + L4th(quads9)    [18]
#   M(pos5): M'd8 + M''..M5th(quints8)                             [18]
#   N(pos6): N'd7 + N''..N6th(sixts7=(1^5,2)) -- N7th = 0 IDENTICALLY [14]
#   P(pos7): P'd6 + .. + P6th d1^6/720 FIRST ALIVE                 [11]
#   Q(pos8): Q'd5 + .. + Q5th d1^5/120 FIRST ALIVE                 [7]
#   R(pos9): R'd4 + .. + R4th d1^4/24 FIRST ALIVE                  [5]
#   S(pos10): S'd3 + S''(1,2) + S3rd d1^3/6 FIRST ALIVE            [3]
#   T(pos11): T'd2 + T'' d1^2/2 FIRST ALIVE                        [2]
#   U(pos12): U'd1 FIRST ALIVE                                     [1]
#   V(pos13): V(c0)                                                [1]
#   (100 terms; G'd12 on the unknown side, d12 = -e13)
Ub0 = peval(pderiv(U_poly), B0)                                      # dU/db
Tbb0 = peval(pderiv(pderiv(T_poly)), B0)                             # d2T/db2
Sbbb0 = peval(pderiv(pderiv(pderiv(S_poly))), B0)                    # d3S/db3
Rbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(R_poly)))), B0)          # d4R/db4
Qbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly))))), B0)  # d5Q/db5
Pbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(P_poly)))))), B0)  # d6P/db6
V0 = peval(V_poly, B0)
Uc0 = Ub0 * (D(-1) / ALPHA)                # U'(c0)   = -U_b/alpha
Tcc0 = Tbb0 / (ALPHA * ALPHA)              # T''(c0)  = T_bb/alpha^2
Sccc0 = -Sbbb0 / (ALPHA ** 3)              # S3rd(c0) = -S_bbb/alpha^3
Rcccc0 = Rbbbb0 / (ALPHA ** 4)             # R4th(c0) = R_bbbb/alpha^4
Qccccc0 = -Qbbbbb0 / (ALPHA ** 5)          # Q5th(c0) = -Q_bbbbb/alpha^5
Pcccccc0 = Pbbbbbb0 / (ALPHA ** 6)         # P6th(c0) = P_bbbbbb/alpha^6
E13 = (''' + E13_DFORM + ''') / Gp
D12 = -E13

# K2764 published'''
rep('''D11 = -E12

# K2764 published''', e13block)

# ---------- 4) K2772 regression constants ----------
K2772_FULL = {
    'U0': '-23.85811288011748277126201003491259600507653673144202677207976038938445313610067778599740529458767808954846326455576748662058628542',
    'Ncccccc0': '0.03922742843630979906956297895221462313075497811945460225911393749801320615255855906730841684780218261346285131481143237417818956128',
    'Pccccc0': '-0.8770345204878979593604057075878813904193635479359190155190283674840496880740129241830724647186604093652917530444591060789017603799',
    'Qcccc0': '2.929161332430864893463403019325640354100509858532901924862133079852097425740450436252792902983524886807851602591257427716992943038',
    'Rccc0': '-1.450522851367448171594054955344282984353613824443887960755494773947467540752237464231816464298503691176230149722665648015991044568',
    'Scc0': '-7.890505306061566069374904852871956979228744274387317324424496910254251768508734718489656316586878838791708709939458272393248261036',
    'Tc0': '19.36732649013633714752824246186290810715442199731260680393103113188370908600632797473431341288349300867840512666411725308395665005',
    'E12': '235.7399934726009934273935888068469929571365908801368026070345418355797229915865293102354073857226262017863630587947646333902894786',
}
k2772_lines = '\n'.join(
    f'K2772_{k} = D("{v[:55]}")' for k, v in K2772_FULL.items())
rep('''K2771_E11 = D("-120.06473735121168551858538816266609730416048102406263")
''',
'''K2771_E11 = D("-120.06473735121168551858538816266609730416048102406263")
# K2772 published 60-digit regression targets (prec130 e12twelfth kit output)
''' + k2772_lines + '''
''')

# ---------- 5) GHKLM closed path: add X13/Y13/V ----------
rep('''    return G, H, K, L, M, N, P, Q, R, S, T, U
''',
'''    p13v = TAU * (b ** 13 + 2 * b ** 12)
    q13v = TAU * (b ** 13 + b ** 12 * half)
    r13v = 2 * TAU * b ** 12
''' + gen_xy('X13', 'p', 'sinA', 'cosA', 13) + '''
''' + gen_xy('Y13', 'q', 'sinB', 'cosB', 13) + '''
    V = SQ2 * half * (
''' + gen_wN_val(13) + '''
        ) \\
        + 2 * (sinA * Y13 + X1 * Y12 + X2 * Y11 + X3 * Y10 + X4 * Y9
               + X5 * Y8 + X6 * Y7 + X7 * Y6 + X8 * Y5 + X9 * Y4
               + X10 * Y3 + X11 * Y2 + X12 * Y1 + X13 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V
''')

# ---------- 6) two-path call site ----------
rep('''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b))''',
'''        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b))''')
rep('''        d12 = abs(Uf - Up_)
        # relative two-path: 9th..12th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5) at b0-1, so absolute prec-62
        # roundoff ~4e-58 there; compare relative.''',
'''        d12 = abs(Uf - Up_)
        d13 = abs(Vf - Vp_)
        # relative two-path: 9th..13th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6) at b0-1, so absolute prec-62
        # roundoff ~4e-58 there; compare relative.''')
rep('''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf)) < D(10) ** -58''',
'''        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf)) < D(10) ** -58''')
rep('''          f" |U reldiff|={rdiff(d12, Uf):.1E}")''',
'''          f" |U reldiff|={rdiff(d12, Uf):.1E}"
          f" |V reldiff|={rdiff(d13, Vf):.1E}")''')
rep('P("(1) polynomial path vs closed-form path (G..U at b0, b0+-1):")',
    'P("(1) polynomial path vs closed-form path (G..V at b0, b0+-1):")')

# ---------- 7) regression list ----------
rep('''           ("R''(c0)", Rcc0, K2771_Rcc0), ("S'(c0)", Sc0, K2771_Sc0),
           ("e11", E11, K2771_E11)]''',
'''           ("R''(c0)", Rcc0, K2771_Rcc0), ("S'(c0)", Sc0, K2771_Sc0),
           ("e11", E11, K2771_E11),
           ("U(c0)", U0, K2772_U0), ("N6th(c0)", Ncccccc0, K2772_Ncccccc0),
           ("P5th(c0)", Pccccc0, K2772_Pccccc0), ("Q4th(c0)", Qcccc0, K2772_Qcccc0),
           ("R3rd(c0)", Rccc0, K2772_Rccc0), ("S''(c0)", Scc0, K2772_Scc0),
           ("T'(c0)", Tc0, K2772_Tc0), ("e12", E12, K2772_E12)]''')
rep('P("(2) regression vs K2764..K2771 published 60-digit values:")',
    'P("(2) regression vs K2764..K2772 published 60-digit values:")')
rep('''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771 regression: {'PASS' if allok else 'FAIL'}")''',
    '''P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772 regression: {'PASS' if allok else 'FAIL'}")''')

# ---------- 8) residual call sites (8x) + R14 ----------
rep('''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv = GHKLM(b)''',
    '''            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv = GHKLM(b)''', 8)
rep('''            P(f"    j={j} c=c0{dc:+d}: R13 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''',
'''            P(f"    j={j} c=c0{dc:+d}: R13 = {float(R):+.6e}")
    P("")
    P("(3i) thirteenth-order residual R14 = (T_lo - ... - V/j^13)*j^14 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)) * j ** 14
            P(f"    j={j} c=c0{dc:+d}: R14 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")''')

# ---------- 9) (4i) e13 section after (4h) ----------
rep('''    P(f"    K2771 recorded: e12 ~= +235.7400 (prec130 4-point flat e12_j)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10:")''',
'''    P(f"    K2771 recorded: e12 ~= +235.7400 (prec130 4-point flat e12_j)")
    P("")
    P("(4i) closed-form e13:")
    P(f"    V(c0)    = {str(V0)[:55]}")
    P(f"    U'(c0)   = {str(Uc0)[:55]}   (= -U_b(b0)/alpha, first alive)")
    P(f"    T''(c0)  = {str(Tcc0)[:55]}   (= T_bb(b0)/alpha^2, first alive)")
    P(f"    S3rd(c0) = {str(Sccc0)[:55]}   (= -S_bbb(b0)/alpha^3, first alive)")
    P(f"    R4th(c0) = {str(Rcccc0)[:55]}   (= R_bbbb(b0)/alpha^4, first alive)")
    P(f"    Q5th(c0) = {str(Qccccc0)[:55]}   (= -Q_bbbbb(b0)/alpha^5, first alive)")
    P(f"    P6th(c0) = {str(Pcccccc0)[:55]}   (= P_bbbbbb(b0)/alpha^6, first alive)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; degree rule")
    P("    r <= min(pos, 13-pos) kills r=7 at pos=6: first vanishing)")
''' + DISPLAY_P + '''
    P(f"       = {str(E13)[:55]}")
    P(f"       = {float(E13):.12f}")
    P(f"    K2772 recorded: e13 ~= -467.894 (prec130 e13_j 3-point flat)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11:")''')

# ---------- 10) Newton loop: add e14_j ----------
rep('''        e13j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10)) * j ** 11
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e11_j = {float(e11j):+.4f}  e12_j = {float(e12j):+.4f}"
          f"  e13_j = {float(e13j):+.2f}")''',
'''        e13j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10)) * j ** 11
        e14j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11)) * j ** 12
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e12_j = {float(e12j):+.4f}  e13_j = {float(e13j):+.4f}"
          f"  e14_j = {float(e14j):+.2f}")''')

# ---------- 11) SUMMARY ----------
rep('''    P(f"SUMMARY: e12 = {str(E12)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11 + O(j^-12),")
    P(f"  d11 = -e12 = {float(D11):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + O(j^-11)"
      "  [PROVED-level derivation, 60-digit]")''',
'''    P(f"SUMMARY: e13 = {str(E13)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + O(j^-13),")
    P(f"  d12 = -e13 = {float(D12):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + O(j^-12)"
      "  [PROVED-level derivation, 60-digit]")''')

open('/home/user/work/e10kit/e13thirteenth.py', 'w').write(src)
print('e13thirteenth.py written,', len(src), 'bytes')
print('E13 D-form groups:', len(E13_DFORM.split(chr(10))), 'lines')
print('display first 120 chars:', E13_DISPLAY[:120])
