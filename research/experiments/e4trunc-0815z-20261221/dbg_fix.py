#!/usr/bin/env python3
# Fix the hA=1e-24 FD truncation (h^2 f'''/6 ~ 1e-48 on d1 of deg>=3 polys)
# in e9probe's E4..E8: rebuild constants with EXACT polynomial derivatives
# (integer-node Vandermonde fit at prec=130), verify the truncation model,
# compare vs published 60-digit constants, then re-extract e10/e11 with
# TRUE constants (e10_j must go flat at j=1e8..2e8).
import builtins

src = open('/home/user/work/e5kit/e9probe.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
cap = ("    import builtins\n"
       "    builtins._CAP = dict(gamma=GAMMA, delta=DELTA, E4=E4, E5=E5, E6=E6,"
       " E7=E7, E8=E8, Gp=Gp, H0=H0, K0=K0, L0=L0, M0=M0, N0=N0, P0=P0, Q0=Q0,"
       " Hb=Hb, Hbb=Hbb, Kb=Kb, Kbb=Kbb, Kbbb=Kbbb, Lb=Lb, Lbb=Lbb, Lbbb=Lbbb,"
       " Lbbbb=Lbbbb, Mb=Mb, Mbb=Mbb, Mbbb=Mbbb, Nb=Nb, Nbb=Nbb, Pb=Pb,"
       " coeffs=coeffs)\n"
       "    return\n"
       "    out = []")

def build(prec, tolexp, bigexp):
    s = src.replace('    out = []', cap, 1)
    s = s.replace('getcontext().prec = 90', f'getcontext().prec = {prec}')
    s = s.replace('TOL = D(10) ** -84', f'TOL = D(10) ** {tolexp}')
    s = s.replace('BIG = D(10) ** -78', f'BIG = D(10) ** {bigexp}')
    ns = {}
    exec(s, ns)
    ns['main']()
    C = dict(builtins._CAP)
    del builtins._CAP
    C['ns'] = ns
    return C

C = build(130, '-124', '-118')
ns = C['ns']
D = ns['D']
B0 = ns['B0']; ALPHA = ns['ALPHA']; TAU = ns['TAU']; C0 = ns['C0']
coeffs = C['coeffs']
getcontext = ns['getcontext']

pub = {
 'alpha': '4.38378594863405866402389253661821735213845186061412821',
 'tau':   '0.17915978850248609206750698125045943087297809948139201',
 'c0':    '7.08115900013084562103232329212931615586048931452241693',
 'gamma': '0.93990088737540188632766609997492143703057774806324933',
 'delta': '-1.2862120714677410069545066397167123518198587146139121',
 'E4': '1.93575851883326132875862449792428372748912616553936551',
 'E5': '-3.1300811251019384960442384532284390890981282987576949',
 'E6': '5.33786813822061014871079799263873245415174504251404361',
 'E7': '-9.4721275002799825549678590604182858140600946926051242',
 'E8': '17.3258085787445917024710473426541159195191519249943892',
}

print('=== base constants: prec130 exact vs published (prec62) ===')
for nm, v130, vpub in (('alpha', ALPHA, pub['alpha']), ('tau', TAU, pub['tau']),
                       ('c0', C0, pub['c0'])):
    d = v130 - D(vpub)
    print(f'{nm:>6}: prec130 - published = {float(d):+.3e}   (prec130: {str(v130)[:40]}...)')

# ---- exact polynomial derivatives via integer-node Vandermonde fit ----
NPTS = 9  # nodes t=0..8, exact for degree <= 8

def polyfit_derivs(f, b0):
    v = [f(b0 + k) for k in range(NPTS)]
    A = [[D(k ** n) for n in range(NPTS)] + [v[k]] for k in range(NPTS)]
    for col in range(NPTS):
        piv = max(range(col, NPTS), key=lambda r: abs(A[r][col]))
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(NPTS):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [x - fac * y for x, y in zip(A[r], A[col])]
    a = [A[r][NPTS] for r in range(NPTS)]
    pred = sum(a[n] * D(9 ** n) for n in range(NPTS))
    act = f(b0 + 9)
    resid = abs(pred - act)
    assert resid < D(10) ** -95, f'degree overflow: resid={float(resid):.2e}'
    out = []
    fact = D(1)
    for m in range(NPTS):
        if m:
            fact *= m
        out.append(fact * a[m])
    return out, resid

idx = {'H': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'P': 6}
dd = {}
for nm, i in idx.items():
    dd[nm], resid = polyfit_derivs(lambda b, i=i: coeffs(b)[i], B0)
    print(f'polyfit {nm}: t=9 check resid = {float(resid):.2e}')

print()
print('=== self-check: exact vs FD derivatives (H deg2 must agree to ~1e-100) ===')
for nm, fd1, fd2 in (('H', C['Hb'], C['Hbb']), ('K', C['Kb'], C['Kbb']),
                     ('L', C['Lb'], C['Lbb']), ('M', C['Mb'], C['Mbb']),
                     ('N', C['Nb'], C['Nbb']), ('P', C['Pb'], None)):
    e1 = dd[nm][1] - fd1
    s = f'{nm}: d1 exact-FD = {float(e1):+.3e}'
    if fd2 is not None:
        s += f'   d2 exact-FD = {float(dd[nm][2] - fd2):+.3e}'
    print(s)

# ---- rebuild E4..E8 with exact derivatives ----
ia = D(-1) / ALPHA
a2 = ALPHA * ALPHA
Hc0x = dd['H'][1] * ia;              Hcc0x = dd['H'][2] / a2
Kc0x = dd['K'][1] * ia;              Kcc0x = dd['K'][2] / a2
Kccc0x = -dd['K'][3] / (a2 * ALPHA)
Lc0x = dd['L'][1] * ia;              Lcc0x = dd['L'][2] / a2
Lccc0x = -dd['L'][3] / (a2 * ALPHA); Lcccc0x = dd['L'][4] / (a2 * a2)
Mc0x = dd['M'][1] * ia;              Mcc0x = dd['M'][2] / a2
Mccc0x = -dd['M'][3] / (a2 * ALPHA)
Nc0x = dd['N'][1] * ia;              Ncc0x = dd['N'][2] / a2
Pc0x = dd['P'][1] * ia

Gp = C['Gp']; GAMMA = C['gamma']; DELTA = C['delta']
D1 = -GAMMA; D2 = -DELTA
half = D('0.5')
E4x = (Hc0x * D2 + Hcc0x * D1 * D1 * half + Kc0x * D1 + C['L0']) / Gp
D3 = -E4x
E5x = (Hc0x * D3 + Hcc0x * D1 * D2 + Kc0x * D2
       + Kcc0x * D1 * D1 * half + Lc0x * D1 + C['M0']) / Gp
D4 = -E5x
E6x = (Hc0x * D4 + Hcc0x * (D1 * D3 + D2 * D2 * half)
       + Kc0x * D3 + Kcc0x * D1 * D2 + Kccc0x * D1 * D1 * D1 / 6
       + Lc0x * D2 + Lcc0x * D1 * D1 * half + Mc0x * D1 + C['N0']) / Gp
D5 = -E6x
E7x = (Hc0x * D5 + Hcc0x * (D1 * D4 + D2 * D3)
       + Kc0x * D4 + Kcc0x * (D1 * D3 + D2 * D2 * half)
       + Kccc0x * D1 * D1 * D2 * half
       + Lc0x * D3 + Lcc0x * D1 * D2 + Lccc0x * D1 * D1 * D1 / 6
       + Mc0x * D2 + Mcc0x * D1 * D1 * half
       + Nc0x * D1 + C['P0']) / Gp
D6 = -E7x
E8x = (Hc0x * D6 + Hcc0x * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Kc0x * D5 + Kcc0x * (D1 * D4 + D2 * D3)
       + Kccc0x * (D1 * D1 * D3 + D1 * D2 * D2) * half
       + Lc0x * D4 + Lcc0x * (D1 * D3 + D2 * D2 * half)
       + Lccc0x * D1 * D1 * D2 * half
       + Lcccc0x * D1 * D1 * D1 * D1 / 24
       + Mc0x * D3 + Mcc0x * D1 * D2 + Mccc0x * D1 * D1 * D1 / 6
       + Nc0x * D2 + Ncc0x * D1 * D1 * half
       + Pc0x * D1 + C['Q0']) / Gp

print()
print('=== truncation model check: (E_kx - E_kFD) vs hA^2 prediction ===')
hA2 = D(10) ** -48
dKb = hA2 * dd['K'][3] / 6          # d1 trunc = +h^2 f'''/6
dLb = hA2 * dd['L'][3] / 6
dLbb = hA2 * dd['L'][4] / 12        # d2 trunc = +h^2 f''''/12
dMb = hA2 * dd['M'][3] / 6
dMbb = hA2 * dd['M'][4] / 12
dNb = hA2 * dd['N'][3] / 6
dNbb = hA2 * dd['N'][4] / 12
dPb = hA2 * dd['P'][3] / 6
dKc0 = dKb * ia; dLc0 = dLb * ia; dMc0 = dMb * ia; dNc0 = dNb * ia; dPc0 = dPb * ia
dLcc0 = dLbb / a2; dMcc0 = dMbb / a2; dNcc0 = dNbb / a2
pE4 = (dKc0 * D1) / Gp
pE5 = (dKc0 * D2 + dLc0 * D1) / Gp
pE6 = (dKc0 * D3 + dLc0 * D2 + dLcc0 * D1 * D1 * half + dMc0 * D1) / Gp
pE7 = (dKc0 * D4 + dLc0 * D3 + dLcc0 * D1 * D2 + dMc0 * D2
       + dMcc0 * D1 * D1 * half + dNc0 * D1) / Gp
pE8 = (dKc0 * D5 + dLc0 * D4 + dLcc0 * (D1 * D3 + D2 * D2 * half)
       + dMc0 * D3 + dMcc0 * D1 * D2 + dNc0 * D2
       + dNcc0 * D1 * D1 * half + dPc0 * D1) / Gp
for k, ex, efd, pp in ((4, E4x, C['E4'], pE4), (5, E5x, C['E5'], pE5),
                      (6, E6x, C['E6'], pE6), (7, E7x, C['E7'], pE7),
                      (8, E8x, C['E8'], pE8)):
    act = ex - efd
    print(f'E{k}: exact-FD = {float(act):+.6e}   predicted = {float(pp):+.6e}'
          f'   match = {float(act - pp):+.2e}')

print()
print('=== TRUE constants (prec130) vs published 60-digit ===')
for nm, vx in (('gamma', GAMMA), ('delta', DELTA), ('E4', E4x), ('E5', E5x),
               ('E6', E6x), ('E7', E7x), ('E8', E8x)):
    d = vx - D(pub[nm])
    print(f'{nm:>6}: true - published = {float(d):+.4e}')
print()
for nm, vx in (('gamma', GAMMA), ('delta', DELTA), ('E4', E4x), ('E5', E5x),
               ('E6', E6x), ('E7', E7x), ('E8', E8x)):
    print(f'{nm:>6} = {str(vx)[:105]}')

# ---- e10_j with TRUE constants: must be flat through j=2e8 now ----
print()
E9 = D('-32.450494479133386159755167651777564972782722396265358')

def e10j_at(j):
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ALPHA * j - C0)
    return (gj - GAMMA - DELTA / j - E4x / (j * j) - E5x / (j ** 3)
            - E6x / (j ** 4) - E7x / (j ** 5) - E8x / (j ** 6)
            - E9 / (j ** 7)) * j ** 8

print('=== e10_j with TRUE constants (prec130) ===')
js = [1000000, 2000000, 5000000, 10000000, 20000000, 50000000,
      100000000, 200000000]
vals = {}
for j in js:
    v = e10j_at(j)
    vals[j] = v
    print(f'j={j:>11}: e10_j = {float(v):.9f}')

j1, j2 = 100000000, 200000000
e10_pair = (vals[j1] * j1 - vals[j2] * j2) / (j1 - j2)
j3, j4 = 50000000, 100000000
e10_pair2 = (vals[j3] * j3 - vals[j4] * j4) / (j3 - j4)
print()
print(f'e10 (pair 1e8,2e8)   = {float(e10_pair):.12f}')
print(f'e10 (pair 5e7,1e8)   = {float(e10_pair2):.12f}')
e11 = (vals[j2] - e10_pair) * j2
print(f'e11 (from j=2e8)     = {float(e11):.6f}')
print()
print('e10 full:', str(e10_pair)[:60])
