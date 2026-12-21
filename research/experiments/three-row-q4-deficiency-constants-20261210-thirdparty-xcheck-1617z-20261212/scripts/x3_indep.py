#!/usr/bin/env python3
# x3_indep.py — independent third-party verification of the K2057 kit
# (three-row q=4 deficiency constants: lim d1*m=18, c2[220x220]=702/5,
#  220x220 pair classification, d3 exact values m=4..18).
# Zero code shared with the published scripts/*.js:
#  - concyclicity via circumcenter Cramer (exact integers), not chord-alignment/det4
#  - atoms as per-row column bitmasks; d1/d2/d3 by direct Fraction sums
#  - N220 via chord-sum alignment (a+b=c+d) re-derived from circle root sums
#  - N211 via (S, g0,g1,g2, doubled-row) template enumeration, re-derived from
#    the row-gap identity g0^2 - 2*g1^2 + g2^2 = -8 (circle meets all 3 rows)
#  - Laurent expansions via formal power series in x=1/m (Fraction)
import json, math, time, hashlib, os
from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

KIT = '/home/user/kit2057'
pubB = json.load(open(f'{KIT}/published_output/q4_deficiency_brute.json'))
pubC = json.load(open(f'{KIT}/published_output/q4_deficiency_constants.json'))
pubD = json.load(open(f'{KIT}/published_output/q4_delta3_exact.json'))
pubF = json.load(open(f'{KIT}/published_output/delta3_family.json'))
FAILS = []
NCHECK = [0]
def check(name, cond, detail=''):
    NCHECK[0] += 1
    if not cond: FAILS.append(name)
    print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + detail) if detail else ''), flush=True)
def F(s): return Fraction(s)

t0 = time.time()

# ================= X1b: MANIFEST sha256 =================
man_ok, man_n = True, 0
for line in open(f'{KIT}/MANIFEST-sha256.txt'):
    line = line.strip()
    if not line or line.startswith('#'): continue
    h, p = line.split(None, 1)
    p = p.strip()
    fp = f'{KIT}/{p}'
    if not os.path.exists(fp): man_ok = False; print('  manifest missing:', p); continue
    man_n += 1
    if hashlib.sha256(open(fp,'rb').read()).hexdigest() != h: man_ok = False; print('  manifest hash mismatch:', p)
check('X1b-manifest-sha256', man_ok, f'{man_n} files')

# ================= geometry (independent: circumcenter Cramer) =================
def concyclic4(a, b, c, d):
    ux, uy = b[0]-a[0], b[1]-a[1]
    vx, vy = c[0]-a[0], c[1]-a[1]
    det = ux*vy - uy*vx
    if det == 0:
        return (b[0]-a[0])*(d[1]-a[1]) == (b[1]-a[1])*(d[0]-a[0])
    r1 = (b[0]**2+b[1]**2) - (a[0]**2+a[1]**2)
    r2 = (c[0]**2+c[1]**2) - (a[0]**2+a[1]**2)
    P = r1*vy - uy*r2
    R = ux*r2 - r1*vx
    Q = 2*det
    return (P-d[0]*Q)**2 + (R-d[1]*Q)**2 == (P-a[0]*Q)**2 + (R-a[1]*Q)**2

def popcount(x): return bin(x).count('1')

def enum_atoms(m):
    # atom = concyclic 4-subset with max per-row count <= 2.
    # (non-horizontal lines hit <=1 point per row => <=3 points on 3 rows,
    #  so collinear quads are exactly horizontal, excluded by max<=2)
    atoms = []
    cells = [(x, y) for y in range(3) for x in range(m)]
    for quad in combinations(cells, 4):
        rc = [0, 0, 0]
        for _, y in quad: rc[y] += 1
        if max(rc) >= 3: continue
        if not concyclic4(*quad): continue
        m0 = m1 = m2 = 0
        for x, y in quad:
            if y == 0: m0 |= 1 << x
            elif y == 1: m1 |= 1 << x
            else: m2 |= 1 << x
        t = 220 if sorted(rc) == [0, 2, 2] else 211
        atoms.append((m0, m1, m2, t))
    return atoms

# ================= my closed forms (independent re-derivations) =================
def n220_formula(m):
    # circle root sums: row-r roots a,b and row-s roots c,d of the SAME circle
    # satisfy a+b = c+d = -u. So 220 atoms (empty row fixed) = pairs of
    # same-sum chords: Sum_S n(S)^2, n(S) = #pairs a<b, a+b=S. x3 for empty row.
    tot = 0
    for s in range(1, 2*m-1):
        lo = max(0, s-(m-1)); hi = (s-1)//2
        n = hi-lo+1
        if n > 0: tot += n*n
    return 3*tot

def n220_quasi(m):
    v = 2*m**3 - 3*m**2 + 4*m
    if m % 2: v -= 3
    return v//4

def n211_template(m):
    # circle x^2+y^2+u x+v y+w=0 meets row y in roots with sum S=-u and gap
    # g_y (g_y^2 = u^2-4P_y, P_y quadratic in y) => g0^2-2 g1^2+g2^2 = -8.
    # A 211 atom: doubled row d (both roots used, g_d>=1, both in [0,m)),
    # single rows s: one root in [0,m). All 6 roots are integers because
    # S is an integer and gaps share parity (forced by the identity mod 4).
    # Atom <-> (template, d, S, choice of in-range root per single row).
    G = 2*m - 2
    tmpls = set()
    for g1 in range(0, G+1):
        for g0 in range(0, G+1):
            v = 2*g1*g1 - g0*g0 - 8
            if v < 0: break
            g2 = isqrt(v)
            if g2*g2 != v or g2 > G: continue
            tmpls.add((g0, g1, g2))
    cnt = 0
    for (g0, g1, g2) in tmpls:
        gs = (g0, g1, g2)
        for d in range(3):
            gd = gs[d]
            if gd < 1: continue
            if gd > m-1: continue
            for S in range(gd, 2*m-1-gd+1):
                if (S - gd) % 2: continue
                prod = 1
                for s in range(3):
                    if s == d: continue
                    g = gs[s]
                    r1 = (S-g)//2; r2 = (S+g)//2
                    ns = (1 if 0 <= r1 < m else 0) + (1 if 0 <= r2 < m and r2 != r1 else 0)
                    if ns == 0: prod = 0; break
                    prod *= ns
                cnt += prod
    return cnt

# ================= Laurent (formal series, Fraction) =================
def laurent(poly, terms=15):
    cs = [Fraction(0)]*(terms+1)
    for j, p in enumerate(poly):
        if p == 0: continue
        for t in range(j, terms+1):
            cs[t] += p*(t-j+1)
    return cs

even_poly = [Fraction(0), Fraction(18), Fraction(-27), Fraction(36)]
odd_poly  = [Fraction(0), Fraction(18), Fraction(-27), Fraction(36), Fraction(-27)]
Le = laurent(even_poly); Lo = laurent(odd_poly)
ok = (Le[1] == 18 and Le[2] == 9 and all(Le[t] == 27*t-45 for t in range(3, 16)))
check('X3a-Laurent-even c_t=27t-45 (t=3..15), c1=18 c2=9', ok, f'c3..c6={[Le[3],Le[4],Le[5],Le[6]]}')
ok = (Lo[1] == 18 and Lo[2] == 9 and all(Lo[t] == 36 for t in range(3, 16)))
check('X3a-Laurent-odd c_t=36 (t=3..15), c1=18 c2=9', ok)
pubL = {int(k): F(v) for k, v in pubC['laurent_delta1_220'].items()}
ok = all(pubL[t] == Le[t] for t in range(1, 11))
check('X3a-Laurent-vs-published (even branch t=1..10)', ok, str(pubL))

# ================= c2 arithmetic =================
aI, aII, aIIb = F(pubC['constants']['a_I']), F(pubC['constants']['a_II']), F(pubC['constants']['a_IIb'])
c2 = 18*aI + 108*aII + 108*aIIb
check('X3d-a_I=3/2 a_II=27/40 a_IIb=3/8', aI == Fraction(3,2) and aII == Fraction(27,40) and aIIb == Fraction(3,8))
check('X3d-c2=18aI+108aII+108aIIb=702/5', c2 == Fraction(702,5), str(c2))
check('X3d-c2-vs-published', F(pubC['constants']['c2_220x220']) == c2 and pubC['constants']['c2_decimal'] == 140.4)

# ================= fits (published quasipolys, Fraction eval) =================
def eval_fit(fit, m):
    cls = fit['classes'][m % fit['period']]
    cs = [F(c) for c in cls['coeffs']]
    v = Fraction(0)
    for i, c in enumerate(cs): v += c * m**i
    return v

# ================= helpers =================
def Nprof(m, u0, u1, u2):
    n = 1
    for ur in (u0, u1, u2):
        k = 3 - ur
        if k < 0: return 0
        n *= comb(m-ur, k)
    return n

brute_tab = {r['m']: r for r in pubB['brute']}
d3_tab = {r['m']: r for r in pubD['rows']}
fam_tab = {r['m']: r for r in pubF['rows']}

# ---- closed-form counts vs published, m=4..32; formula==quasi m=4..300 ----
okF = True
for m in range(4, 33):
    r = brute_tab[m]
    if n220_formula(m) != r['n220'] or n220_quasi(m) != r['n220']:
        okF = False; print('  n220 mismatch m=', m, n220_formula(m), r['n220'])
    if n211_template(m) != r['n211']:
        okF = False; print('  n211 mismatch m=', m, n211_template(m), r['n211'])
check('X3b-atoms-closedform-vs-published m=4..32 (58 points)', okF)
okQ = all(n220_formula(m) == n220_quasi(m) for m in range(4, 301))
check('X3b-n220-formula==quasipoly m=4..300', okQ)

# ---- brute atoms + d1, m=4..14 ----
for m in range(4, 15):
    atoms = enum_atoms(m)
    n220 = sum(1 for a in atoms if a[3] == 220)
    n211 = len(atoms) - n220
    D = comb(m,3)**3
    d1 = d1_220 = d1_211 = Fraction(0)
    for (m0, m1, m2, t) in atoms:
        u = (popcount(m0), popcount(m1), popcount(m2))
        p = Fraction(Nprof(m, *u), D)
        d1 += p
        if t == 220: d1_220 += p
        else: d1_211 += p
    r = brute_tab[m]
    ok = (len(atoms) == r['atoms'] and n220 == r['n220'] and n211 == r['n211']
          and d1 == F(r['d1']) and d1_220 == F(r['d1_220']) and d1_211 == F(r['d1_211']))
    check(f'X3b-brute-atoms+d1 m={m}', ok, f'atoms={len(atoms)} d1={d1} ({time.time()-t0:.0f}s)')

# ---- d2 brute + classification + assembly, m=4..12 ----
for m in range(4, 13):
    atoms = enum_atoms(m)
    n = len(atoms)
    D = comb(m,3)**3
    d2 = d2_220 = c22 = d22 = Fraction(0)
    tnum = [Fraction(0)]*4
    numI = numII = numIIb = 0
    otherP = 0
    tge3_220 = 0
    t0_220_P = 0
    for i in range(n):
        m0, m1, m2, ti = atoms[i]
        for j in range(i+1, n):
            M0, M1, M2, tj = atoms[j]
            u0 = popcount(m0|M0); u1 = popcount(m1|M1); u2 = popcount(m2|M2)
            if u0 > 3 or u1 > 3 or u2 > 3: continue
            N = Nprof(m, u0, u1, u2)
            p = Fraction(N, D)
            t = popcount(m0&M0) + popcount(m1&M1) + popcount(m2&M2)
            if t >= 4:
                tnum[3] += p; continue
            tnum[t] += p
            d2 += p
            if ti == 220 and tj == 220:
                d2_220 += p
                ai = (m0, m1, m2); aj = (M0, M1, M2)
                rows_i = {r for r in range(3) if ai[r]}
                rows_j = {r for r in range(3) if aj[r]}
                if t >= 3: tge3_220 += 1
                if t == 0 and N > 0: t0_220_P += 1
                shared = rows_i & rows_j
                if len(shared) == 2:
                    sh = sorted(popcount(ai[r] & aj[r]) for r in shared)
                    if sh == [1, 1]:
                        numI += 1
                        if N != comb(m,3): otherP += 1
                    elif N > 0: otherP += 1
                elif len(shared) == 1:
                    r = next(iter(shared))
                    sh = popcount(ai[r] & aj[r])
                    if sh == 1:
                        numII += 1
                        if N != (m-2)**2: otherP += 1
                    elif sh == 2:
                        numIIb += 1
                        if N != (m-2)**3: otherP += 1
                    elif N > 0: otherP += 1
                elif N > 0: otherP += 1
            elif ti != tj:
                c22 += p
            else:
                d22 += p
    r = brute_tab[m]
    ok = (d2 == F(r['d2']) and d2_220 == F(r['d2_220'])
          and c22 == F(r['cross_220x211']) and d22 == F(r['cross_211x211'])
          and [F(x) for x in r['tNum'][:4]] == tnum and F(r['tNum'][4]) == 0
          and r['typeCnt'][0] == numI and r['typeCnt'][1] == numII and r['typeCnt'][2] == numIIb
          and [F(x) for x in r['caseNum']] ==
              [Fraction(numI*comb(m,3), D), Fraction(numII*(m-2)**2, D), Fraction(numIIb*(m-2)**3, D)])
    check(f'X3c-d2+split m={m}', ok, f'd2={d2} I/II/IIb={numI}/{numII}/{numIIb} ({time.time()-t0:.0f}s)')
    check(f'X3c-classification m={m}', otherP == 0 and tge3_220 == 0 and t0_220_P == 0,
          f'otherP={otherP} t>=3(220x220)={tge3_220} t0P={t0_220_P}')
    C = comb(m,3)
    asm = (eval_fit(pubC['fits']['OrdI'], m)*C + eval_fit(pubC['fits']['OrdII'], m)*(m-2)**2
           + eval_fit(pubC['fits']['OrdIIb'], m)*(m-2)**3) / (2*C**3)
    ok = (asm == d2_220 and eval_fit(pubC['fits']['OrdI'], m) == 2*numI
          and eval_fit(pubC['fits']['OrdII'], m) == 2*numII
          and eval_fit(pubC['fits']['OrdIIb'], m) == 2*numIIb)
    check(f'X3c-assembly+fits m={m}', ok)
    if m == 10:
        check('X3c-spot-m10 d2_220=29089/18000', d2_220 == Fraction(29089, 18000), str(d2_220))

print(f'--- elapsed {time.time()-t0:.0f}s, entering d3 ---', flush=True)

# ---- d3: naive m=4..6, smart m=4..8 ----
def d3_naive(m, atoms):
    n = len(atoms); D = comb(m,3)**3
    s = Fraction(0)
    for i in range(n):
        m0, m1, m2, ti = atoms[i]
        for j in range(i+1, n):
            M0, M1, M2, _ = atoms[j]
            u0 = popcount(m0|M0); u1 = popcount(m1|M1); u2 = popcount(m2|M2)
            if u0 > 3 or u1 > 3 or u2 > 3: continue
            U0, U1, U2 = m0|M0, m1|M1, m2|M2
            for k in range(j+1, n):
                K0, K1, K2, _ = atoms[k]
                v0 = popcount(U0|K0); v1 = popcount(U1|K1); v2 = popcount(U2|K2)
                if v0 > 3 or v1 > 3 or v2 > 3: continue
                s += Fraction(Nprof(m, v0, v1, v2), D)
    return s

def d3_smart(m, atoms, comp=None, prof=None):
    n = len(atoms); D = comb(m,3)**3
    s = Fraction(0)
    if comp is not None: comp[:] = [Fraction(0)]*4
    if prof is not None: prof.clear()
    for i in range(n):
        m0, m1, m2, ti = atoms[i]
        for j in range(i+1, n):
            M0, M1, M2, tj = atoms[j]
            u0 = popcount(m0|M0); u1 = popcount(m1|M1); u2 = popcount(m2|M2)
            if u0 > 3 or u1 > 3 or u2 > 3: continue
            U0, U1, U2 = m0|M0, m1|M1, m2|M2
            for k in range(j+1, n):
                K0, K1, K2, tk = atoms[k]
                v0 = popcount(U0|K0); v1 = popcount(U1|K1); v2 = popcount(U2|K2)
                if v0 > 3 or v1 > 3 or v2 > 3: continue
                N = Nprof(m, v0, v1, v2)
                p = Fraction(N, D)
                s += p
                if comp is not None:
                    n220s = (ti == 220) + (tj == 220) + (tk == 220)
                    comp[3-n220s] += p
                if prof is not None:
                    e = prof.setdefault((v0, v1, v2), [0, 0])
                    e[0] += 1; e[1] += N
    return s

for m in range(4, 9):
    atoms = enum_atoms(m)
    sn = d3_naive(m, atoms) if m <= 6 else None
    comp = [Fraction(0)]*4
    prof = {}
    ss = d3_smart(m, atoms, comp, prof)
    r = d3_tab[m]
    ok = (ss == F(r['d3']) and len(atoms) == r['atoms'])
    if sn is not None: ok = ok and (sn == ss)
    check(f'X3e-d3 m={m}', ok, f'd3={ss} naive-match={(sn==ss) if sn is not None else "n/a"} ({time.time()-t0:.0f}s)')
    ok = sorted(comp) == sorted(F(x) for x in r['d3_comp']) and sum(comp) == ss
    check(f'X3e-d3-comp m={m}', ok, f'{[str(c) for c in comp]}')
    d2v = F(brute_tab[m]['d2'])
    check(f'X3f-bound m={m}', ss <= Fraction(124,3)*d2v)
    if m >= 7:
        S3 = F(r['d1']) - F(r['d2']) + ss
        dpub = r['bonf']['delta_pub']
        check(f'X3f-bonf3 m={m}', float(S3) >= dpub - 1e-9, f'S3={float(S3):.6f} delta_pub={dpub}')

# perProfile m=8
atoms8 = enum_atoms(8)
comp8 = [Fraction(0)]*4
prof8 = {}
d3_8 = d3_smart(8, atoms8, comp8, prof8)
pub_pp = {(e['u'][0], e['u'][1], e['u'][2]): (int(e['triples']), int(e['d3_num'])) for e in pubD['perProfile_m8']}
mine_pp = {k: (v[0], v[1]) for k, v in prof8.items()}
# hypothesis A: triples=true count, d3_num = 3*sum(N)  (per-pair counting /3 later)
okA = all(pub_pp[k][0] == mine_pp[k][0] and pub_pp[k][1] == 3*mine_pp[k][1] for k in mine_pp) and set(pub_pp) == set(mine_pp)
# hypothesis B: both 3x
okB = all(pub_pp[k][0] == 3*mine_pp[k][0] and pub_pp[k][1] == 3*mine_pp[k][1] for k in mine_pp) and set(pub_pp) == set(mine_pp)
check('X3e-perProfile_m8', okA or okB, f'hypA={okA} hypB={okB} nprof={len(pub_pp)}')

# ---- T4 arithmetic ----
ok = all(comb(nn,3) == (nn-2)*comb(nn,2)//3 for nn in range(4, 127))
check('X3f-C(n,3)=(n-2)/3*C(n,2) n=4..126', ok)
check('X3f-n<=C(9,4)=126', comb(9,4) == 126)

# ---- T6 family m=4..10 ----
for m in range(4, 11):
    atoms = enum_atoms(m)
    by_rp = {}
    for (m0, m1, m2, t) in atoms:
        if t != 220: continue
        rows = frozenset(r for r in range(3) if (m0, m1, m2)[r])
        by_rp.setdefault(rows, []).append((m0, m1, m2))
    A_l = by_rp.get(frozenset({0,1}), [])
    B_l = by_rp.get(frozenset({0,2}), [])
    C_l = by_rp.get(frozenset({1,2}), [])
    cnt = 0
    for A in A_l:
        for B in B_l:
            if popcount(A[0] & B[0]) != 1: continue
            for C in C_l:
                if popcount(C[1] & A[1]) != 1: continue
                if popcount(C[2] & B[2]) != 1: continue
                cnt += 1
    r = fam_tab[m]
    D = comb(m,3)**3
    contrib = Fraction(cnt, D)
    ok = cnt == r['family'] and abs(float(contrib) - r['delta3_family_contrib']) < 1e-9
    check(f'X3g-family m={m}', ok, f'family={cnt} contrib={float(contrib):.9f} ({time.time()-t0:.0f}s)')

# ---- trend consistency ----
tr = pubC['trend']
vals = [tr[k]['d1_220_x_m'] for k in sorted(tr, key=int)]
check('X3h-trend-d1_220xm decreasing to >18', all(vals[i] > vals[i+1] for i in range(len(vals)-1)) and vals[-1] > 18,
      '->'.join(f'{v:.3f}' for v in vals))
spot = pubC['spot']
sv = [spot[k]['d2_220_x_m2'] for k in sorted(spot, key=int)]
check('X3h-spot-d2_220xm2 decreasing to >140.4', all(sv[i] > sv[i+1] for i in range(len(sv)-1)) and sv[-1] > 140.4,
      '->'.join(f'{v:.2f}' for v in sv))

print()
print(f'==== X3 SUMMARY: {NCHECK[0]} checks, {len(FAILS)} fails ====')
if FAILS: print('FAILED:', FAILS)
print(f'elapsed {time.time()-t0:.0f}s')
