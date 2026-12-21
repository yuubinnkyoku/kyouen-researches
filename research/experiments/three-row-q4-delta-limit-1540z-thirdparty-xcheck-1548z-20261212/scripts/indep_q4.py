#!/usr/bin/env python3
# indep_q4.py — independent third-party verification of the q4_delta_limit kit
# (three-row q=4 delta limit theorem, lim delta(m)*m = 18, K2203).
# Zero code shared with the published scripts/q4_delta_limit.js:
#  - concyclicity: circumcenter via Cramer (exact integer), not the 4x4 det
#  - N220 closed form: explicit f(sigma) range formula, not pair loop
#  - N211: independent reimplementation of the template method
#  - delta1: Fraction arithmetic end-to-end
#  - template equation 2g1^2 = g0^2+g2^2+8 re-derived from random circles
import json, math, random, time
from fractions import Fraction
from itertools import combinations
from math import comb

KIT = '/home/user/kit1540z'
pub = json.load(open(f'{KIT}/output/q4_delta_limit.json'))
FAILS = []
def check(name, cond, detail=''):
    print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + detail) if detail else ''))
    if not cond: FAILS.append(name)

# ---------- X3-geo: independent concyclicity (circumcenter, exact integers) ----------
def concyclic4(a, b, c, d):
    # 4 grid points on a common circle or line, via circumcenter of (a,b,c).
    ux, uy = b[0]-a[0], b[1]-a[1]
    vx, vy = c[0]-a[0], c[1]-a[1]
    det = ux*vy - uy*vx
    if det == 0:  # a,b,c collinear -> all four concyclic-or-collinear iff all collinear
        return (b[0]-a[0])*(d[1]-a[1]) == (b[1]-a[1])*(d[0]-a[0])
    r1 = (b[0]**2+b[1]**2) - (a[0]**2+a[1]**2)
    r2 = (c[0]**2+c[1]**2) - (a[0]**2+a[1]**2)
    # center = (P/Q, R/Q): [ux uy; vx vy] x = (r1/2, r2/2)
    P = r1*vy - uy*r2
    R = ux*r2 - r1*vx
    Q = 2*det
    # |X-a|^2 == |X-d|^2  (common denominator Q^2 cancels)
    return (P-d[0]*Q)**2 + (R-d[1]*Q)**2 == (P-a[0]*Q)**2 + (R-a[1]*Q)**2

def brute(m):
    cells = [(x, y) for y in range(3) for x in range(m)]
    n220 = n211 = nOther = nCol4 = 0
    for quad in combinations(cells, 4):
        rc = [0, 0, 0]
        for _, y in quad: rc[y] += 1
        mx = max(rc)
        if mx == 4: nCol4 += 1; continue      # 4 in one row: line, not circle-atom
        if mx == 3: continue                  # 3 in a row: line meets circle <= 2
        if not concyclic4(*quad): continue
        s = sorted(rc)
        if s == [0, 2, 2]: n220 += 1
        elif s == [1, 1, 2]: n211 += 1
        else: nOther += 1
    return n220, n211, nOther, nCol4

# ---------- N220 closed form: explicit f(sigma) range formula ----------
def n220_formula(m):
    tot = 0
    for s in range(1, 2*m-2+1):
        lo = max(0, s-(m-1)); hi = (s-1)//2
        n = hi-lo+1
        if n > 0: tot += n*n
    return 3*tot

def n220_quasi(m):  # README quasipolynomial m^3/2 - 3m^2/4 + m - (3/4)[m odd]
    v = 2*m**3 - 3*m**2 + 4*m
    if m % 2: v -= 3
    assert v % 4 == 0, (m, v)
    return v//4

# ---------- N211 template method (independent reimplementation) ----------
def n211_template(m):
    G = 2*m-2
    tmpls = []
    for g1 in range(1, G+1):
        t = 2*g1*g1 - 8
        for g0 in range(0, G+1):
            v = t - g0*g0
            if v < 0: break
            g2 = math.isqrt(v)
            if g2*g2 != v or g2 > G: continue
            tmpls.append((g0, g1, g2))
    tot = 0
    for g in tmpls:
        for r in range(3):
            U = g[r]
            if U < 1: continue
            o1, o2 = [i for i in range(3) if i != r]
            gs, gt = g[o1], g[o2]
            for u in range(U, 2*m-1-U, 2):
                ns = nt = 0
                for gy, cnt in ((gs, 's'), (gt, 't')):
                    c = 0
                    if gy == 0:
                        x = u/2
                        if x == int(x) and 0 <= x <= m-1: c = 1
                    else:
                        for x in ((u-gy)/2, (u+gy)/2):
                            if x == int(x) and 0 <= x <= m-1: c += 1
                    if cnt == 's': ns = c
                    else: nt = c
                tot += ns*nt
    return tot, len(tmpls)

# ---------- exact delta1 ----------
def delta1_exact(m, n220, n211):
    return Fraction(36*n220, m*m*(m-1)*(m-1)) + Fraction(54*n211, m*m*m*(m-1))

# ---------- published tables (transcribed from kit JSON for internal checks) ----------
F_PUB = {row['m']: row['F'] for row in pub['partC']}
K1671_DELTA1 = {row['m']: row['k1671Delta1'] for row in pub['partB'] if row['k1671Delta1'] is not None}
K1671_DELTA2 = {row['m']: row['d2'] for row in pub['partC'] if 'd2' in row}

random.seed(20261212)
print('== X3-geo2: template equation from first principles (random circles) ==')
ok_real = ok_par = ntrial = 0
for _ in range(200000):
    u = random.randint(-40, 40); E = random.randint(-40, 40); F = random.randint(-40, 40)
    gs = []
    for c in range(3):
        disc = u*u - 4*(c*c + E*c + F)
        if disc < 0: gs = None; break
        gs.append(math.sqrt(disc))
    if gs is None: continue
    g0, g1, g2 = gs
    ntrial += 1
    if abs(2*g1*g1 - (g0*g0 + g2*g2 + 8)) > 1e-7: break
    ok_real += 1
    # integer case: parity claim u = g_c (mod 2)
    if all(abs(g - round(g)) < 1e-9 for g in gs):
        gi = [round(g) for g in gs]
        if not all((u - x) % 2 == 0 for x in gi): ok_par = -10**9
        else: ok_par += 1
check('X3-geo2 template equation 2g1^2=g0^2+g2^2+8 (random circles)', ok_real == ntrial and ntrial > 1000, f'{ok_real}/{ntrial} circles')
check('X3-geo2 parity u=g_c mod 2 (integer cases)', ok_par >= 0, f'{ok_par} integer cases')

print('== X3-par: template parity uniformity (enumerated templates) ==')
allunif = True
for m in list(range(4, 60)) + [100, 200, 500, 1000, 2000]:
    G = 2*m-2
    for g1 in range(1, G+1):
        t = 2*g1*g1-8
        for g0 in range(0, G+1):
            v = t-g0*g0
            if v < 0: break
            g2 = math.isqrt(v)
            if g2*g2 != v or g2 > G: continue
            if len({g0 % 2, g1 % 2, g2 % 2}) != 1: allunif = False
check('X3-par uniform parity of all enumerated templates (m<=2000)', allunif)

print('== X3-prob: atom probability constants from combinatorics ==')
okp = True
for m in range(4, 60):
    p2 = Fraction(comb(m-2, 1), comb(m, 3))   # 2 specific cells in a row's 3-subset
    p1 = Fraction(comb(m-1, 2), comb(m, 3))   # 1 specific cell
    if p2 != Fraction(6, m*(m-1)): okp = False
    if p1 != Fraction(3, m): okp = False
    if p2*p2 != Fraction(36, m*m*(m-1)*(m-1)): okp = False
    if p2*p1*p1 != Fraction(54, m*m*m*(m-1)): okp = False
check('X3-prob p220=36/(m^2(m-1)^2), p211=54/(m^3(m-1)) via C(n,k)', okp)

print('== X3-lim: elementary limit, exact rational identities ==')
okl = True
for m in range(4, 400):
    N = n220_quasi(m)
    lhs = Fraction(36*N, m*(m-1)*(m-1))
    if m % 2 == 0:
        rhs = Fraction(18) + Fraction(9, m) + Fraction(9*(4*m-1), m*(m-1)*(m-1))
    else:
        rhs = Fraction(18) + Fraction(9, m) + Fraction(36, m*(m-1))
    if lhs != rhs: okl = False; break
check('X3-lim 36N220/(m(m-1)^2) = 18 + 9/m + O(1/m^2) exact (m=4..399)', okl)

print('== X3-qp: quasipolynomial == closed form (m=4..2000) ==')
okq = True
for m in range(4, 2001):
    if n220_quasi(m) != n220_formula(m): okq = False; break
check('X3-qp N220 quasipolynomial == 3*sum f(sigma)^2 (m=4..2000)', okq)

BRUTE_MAX = 14
print(f'== X3-A: brute force (independent predicate) m=4..{BRUTE_MAX} vs published partA ==')
for row in pub['partA']:
    m = row['m']
    t0 = time.time()
    if m <= BRUTE_MAX:
        b220, b211, bOther, bCol4 = brute(m)
        check(f'A m={m} bruteN220', b220 == row['bruteN220'], f'{b220} vs {row["bruteN220"]}')
        check(f'A m={m} bruteN211', b211 == row['bruteN211'], f'{b211} vs {row["bruteN211"]}')
        check(f'A m={m} bruteOther==0 both', bOther == 0 and row['bruteOther'] == 0)
    tp, ntp = n211_template(m)
    cf = n220_formula(m)
    check(f'A m={m} templateN211', tp == row['templateN211'], f'{tp} vs {row["templateN211"]}')
    check(f'A m={m} closedN220', cf == row['closedN220'], f'{cf} vs {row["closedN220"]}')
    check(f'A m={m} quasi==closed', n220_quasi(m) == cf)
    check(f'A m={m} n220Match/n211Match flags', row['n220Match'] is True and row['n211Match'] is True)
    if row['k1671Atoms'] is not None:
        check(f'A m={m} atomsMatchK1671 flag', row['atomsMatchK1671'] is True)

print('== X3-B: exact delta1 m=7..23 vs published partB ==')
for row in pub['partB']:
    m = row['m']
    n220 = n220_formula(m); n211, _ = n211_template(m)
    d1 = delta1_exact(m, n220, n211)
    check(f'B m={m} n220/n211', n220 == row['n220'] and n211 == row['n211'])
    check(f'B m={m} delta1Num string', f'{d1.numerator}/{d1.denominator}' == row['delta1Num'],
          f'{d1.numerator}/{d1.denominator} vs {row["delta1Num"]}')
    check(f'B m={m} delta1 float', abs(float(d1) - row['delta1']) < 1e-12)
    check(f'B m={m} delta1m', abs(float(d1)*m - row['delta1m']) < 1e-10)
    check(f'B m={m} d220/d211', abs(36*n220/(m*m*(m-1)*(m-1)) - row['d220']) < 1e-12
          and abs(54*n211/(m*m*m*(m-1)) - row['d211']) < 1e-12)
    if row['k1671Delta1'] is not None:
        check(f'B m={m} delta1MatchK1671 flag', row['delta1MatchK1671'] is True
              and abs(float(d1) - row['k1671Delta1']) < 5e-5)

print('== X3-C: Bonferroni sandwich from published F ==')
prev_dm = None; prev_inc = None; mono = True; incdec = True
for row in pub['partC']:
    m = row['m']; F = F_PUB[m]
    D = comb(m, 3)**3
    delta = 1.0 - F/D
    check(f'C m={m} delta recompute', abs(delta - row['delta']) < 1e-12)
    check(f'C m={m} deltam recompute', abs(delta*m - row['deltam']) < 1e-10)
    if 'd1' in row:
        check(f'C m={m} sandwich', row['sandwichOK'] is True and
              row['d1'] - row['d2'] <= row['delta'] + 1e-9 and row['delta'] <= row['d1'] + 1e-9)
    if prev_dm is not None:
        if not row['deltam'] > prev_dm: mono = False
        if prev_inc is not None and not (row['deltam'] - prev_dm) <= prev_inc + 1e-12: incdec = False
        prev_inc = row['deltam'] - prev_dm
    prev_dm = row['deltam']
check('C delta*m monotone increasing m=5..23', mono)
check('C increments non-increasing (README claim)', incdec)
c7 = next(r for r in pub['partC'] if r['m'] == 7)
c23 = next(r for r in pub['partC'] if r['m'] == 23)
check('C README endpoints 6.99/15.80', abs(c7['deltam']-6.99) < 0.005 and abs(c23['deltam']-15.80) < 0.005,
      f"{c7['deltam']:.4f}/{c23['deltam']:.4f}")

print('== X3-D: extended series m=24..2000 ==')
for row in pub['partD']:
    m = row['m']
    n220 = n220_formula(m); n211, ntp = n211_template(m)
    d1m = float(Fraction(36*n220, m*(m-1)*(m-1)) + Fraction(54*n211, m*m*(m-1)))
    check(f'D m={m} n220/n211/nTemplates', n220 == row['n220'] and n211 == row['n211'] and ntp == row['nTemplates'])
    check(f'D m={m} delta1m', abs(d1m - row['delta1m']) < 1e-9, f'{d1m} vs {row["delta1m"]}')
    check(f'D m={m} minus18', abs(d1m-18 - row['minus18']) < 1e-9)
    check(f'D m={m} n211_over_m2', abs(n211/(m*m) - row['n211_over_m2']) < 1e-9)
d24 = pub['partD'][0]; d2000 = pub['partD'][-1]
check('D README endpoints 25.35/18.0946', abs(d24['delta1m']-25.35) < 0.005 and abs(d2000['delta1m']-18.0946) < 5e-5,
      f"{d24['delta1m']:.4f}/{d2000['delta1m']:.4f}")
prop = (9 + 54*d2000['n211_over_m2'])/2000
check('D README prophecy (9+54*N211/m^2)/m vs minus18 at m=2000 (4 digits)',
      abs(prop - d2000['minus18']) < 5e-5 and round(prop, 4) == round(d2000['minus18'], 4),
      f'{prop:.4f} vs {d2000["minus18"]:.4f}')
check('D README N211/m^2 endpoints 2.94/3.3353', abs(d24['n211_over_m2']-2.94) < 0.005 and abs(d2000['n211_over_m2']-3.3353) < 5e-5)

# monotone convergence of delta1m to 18 in partD
vals = [r['delta1m'] for r in pub['partD']]
check('D delta1m strictly decreasing toward 18', all(vals[i] > vals[i+1] > 18 for i in range(len(vals)-1)))

print()
print('TOTAL FAILURES:', len(FAILS))
for f in FAILS: print('  FAILED:', f)
