#!/usr/bin/env python3
# Precision escalation test: is the j-dependence of e9_j / rest(j) a
# tLoX/Newton precision artifact?  Rebuild the whole probe machinery at
# prec=130 (TOL=1e-124) and compare rest(j) and e9_j against prec=90.
import builtins
from decimal import Decimal as D

src = open('/home/user/work/e5kit/e9probe.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
cap = ("    import builtins\n"
       "    builtins._CAP = dict(gamma=GAMMA, delta=DELTA, E4=E4, E5=E5, E6=E6,"
       " E7=E7, E8=E8, Gp=Gp)\n"
       "    return\n"
       "    out = []")

def build(prec, tolexp, bigexp, tag):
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
    C['tag'] = tag
    return C

def rest_at(C, j):
    ns = C['ns']; D_ = ns['D']
    j = D_(j)
    d = (-C['gamma'] / j - C['delta'] / (j * j) - C['E4'] / (j ** 3)
         - C['E5'] / (j ** 4) - C['E6'] / (j ** 5) - C['E7'] / (j ** 6)
         - C['E8'] / (j ** 7))
    x = ns['ALPHA'] * j + ns['C0'] + d
    T, Te = ns['tLoX'](int(j), x)
    return (T - 1) * j ** 9

def e9j_at(C, j):
    ns = C['ns']; D_ = ns['D']
    x, res = ns['newton_crossing'](j)
    gj = -j * (x - ns['ALPHA'] * j - ns['C0'])
    e9j = (gj - C['gamma'] - C['delta'] / j - C['E4'] / (j * j)
           - C['E5'] / (j ** 3) - C['E6'] / (j ** 4) - C['E7'] / (j ** 5)
           - C['E8'] / (j ** 6)) * j ** 7
    return e9j

C90 = build(90, '-84', '-78', 'prec90')
C130 = build(130, '-124', '-118', 'prec130')

print('=== rest(j) = j^9*(T_lo(x_trunc7)-1), e9 = rest/Gp ===')
for j in (10 ** 7, 10 ** 8, 2 * 10 ** 8, 10 ** 9):
    r90 = rest_at(C90, j); r130 = rest_at(C130, j)
    print(f'j={j:>12}: rest90={float(r90):+.8f}  rest130={float(r130):+.8f}'
          f'  e9_130={float(r130 / C130["Gp"]):+.6f}')
print()
print('=== probe e9_j (Newton crossing) ===')
for j in (2781506, 12404542, 58764405, 10 ** 8, 5 * 10 ** 8, 10 ** 9):
    e90 = e9j_at(C90, j); e130 = e9j_at(C130, j)
    print(f'j={j:>12}: e9j90={float(e90):+.6f}  e9j130={float(e130):+.6f}')
print()
print('Gp90 =', float(C90['Gp']), ' Gp130 =', float(C130['Gp']))
print('e8_90 =', float(C90['E8']), ' e8_130 =', float(C130['E8']))
