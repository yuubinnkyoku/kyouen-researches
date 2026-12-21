#!/usr/bin/env python3
# End-to-end verification with TRUE constants (exact Vandermonde derivatives):
# (1) the prec130 e9_j anomalies at j=5e8/1e9 (+3.3e-5 / +1.07e-3, caused by
#     the FD E4 defect via delta_e4 * j^5) must VANISH;
# (2) e9_j must equal E9_pub + e10/j + e11/j^2 to ~1e-9 at j=1e8..1e9.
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
ns = C['ns']; D = ns['D']
B0 = ns['B0']; ALPHA = ns['ALPHA']; C0 = ns['C0']
coeffs = C['coeffs']

NPTS = 9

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
    resid = abs(pred - f(b0 + 9))
    assert resid < D(10) ** -95
    out = []; fact = D(1)
    for m in range(NPTS):
        if m: fact *= m
        out.append(fact * a[m])
    return out

idx = {'H': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'P': 6}
dd = {nm: polyfit_derivs(lambda b, i=i: coeffs(b)[i], B0) for nm, i in idx.items()}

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
D1 = -GAMMA; D2 = -DELTA; half = D('0.5')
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

E9 = D('-32.450494479133386159755167651777564972782722396265358')
E10 = D('61.939298222635154290973087416954147572695046350567356558137')
E11 = D('-120.064734')

def gj_at(j):
    x, res = ns['newton_crossing'](j)
    return -j * (x - ALPHA * j - C0)

print('=== e9_j with TRUE constants (prec130): old FD anomaly must vanish ===')
print('batch-4 (FD constants): e9_j(5e8) = -32.4504607 [dev +3.3e-5],'
      ' e9_j(1e9) = -32.449421 [dev +1.07e-3]')
for j in (100000000, 500000000, 1000000000):
    gj = gj_at(j)
    e9j = (gj - GAMMA - DELTA / j - E4x / (j * j) - E5x / (j ** 3)
           - E6x / (j ** 4) - E7x / (j ** 5) - E8x / (j ** 6)) * j ** 7
    model = E9 + E10 / j + E11 / (j * j)
    print(f'j={j:>11}: e9_j = {float(e9j):.9f}   '
          f'model E9+e10/j+e11/j^2 = {float(model):.9f}   '
          f'diff = {float(e9j - model):+.2e}')

print()
print('=== e10_j spot check at j=2e8 (reproducibility of dbg_fix) ===')
gj = gj_at(200000000)
v = (gj - GAMMA - DELTA / 200000000 - E4x / (200000000 ** 2)
     - E5x / (200000000 ** 3) - E6x / (200000000 ** 4)
     - E7x / (200000000 ** 5) - E8x / (200000000 ** 6)
     - E9 / (200000000 ** 7)) * 200000000 ** 8
print(f'e10_j(2e8) = {float(v):.9f}  (dbg_fix: 61.939297622)')
