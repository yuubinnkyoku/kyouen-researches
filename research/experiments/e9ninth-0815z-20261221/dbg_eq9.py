#!/usr/bin/env python3
# Independent semi-numeric check of the j^-9 equation via direct tLoX evaluation.
# With d truncated at k=7 (d8=0), [T_lo(x)-1]_9 = rest (all non-G' terms),
# and e9 = -d8 = rest/G'.  rest(j) = rest_inf + C10/j -> Richardson.
src = open('/home/user/work/e5kit/e9probe.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
# capture constants computed inside main() and bail before the slow j-loop
cap = ("    import builtins\n"
       "    builtins._CAP = dict(gamma=GAMMA, delta=DELTA, E4=E4, E5=E5, E6=E6,"
       " E7=E7, E8=E8, Gp=Gp)\n"
       "    return\n"
       "    out = []")
assert '    out = []' in src
src = src.replace('    out = []', cap, 1)
ns = {}
exec(src, ns)
ns['main']()
CAP = __import__('builtins')._CAP
D = ns['D']
tLoX = ns['tLoX']
ALPHA = ns['ALPHA']
C0 = ns['C0']
GAMMA = CAP['gamma']; DELTA = CAP['delta']
E4, E5, E6, E7, E8 = CAP['E4'], CAP['E5'], CAP['E6'], CAP['E7'], CAP['E8']
Gp = CAP['Gp']

def rest_at(j):
    j = D(j)
    d = (-GAMMA / j - DELTA / (j * j) - E4 / (j ** 3) - E5 / (j ** 4)
         - E6 / (j ** 5) - E7 / (j ** 6) - E8 / (j ** 7))
    x = ALPHA * j + C0 + d
    T, Te = tLoX(j, x)
    return (T - 1) * j ** 9

r7 = rest_at(10 ** 7)
r8 = rest_at(10 ** 8)
r9_ = rest_at(10 ** 9)
print('rest(1e7) =', float(r7))
print('rest(1e8) =', float(r8))
print('rest(1e9) =', float(r9_))
R_78 = (10 * r8 - r7) / 9
R_89 = (10 * r9_ - r8) / 9
print('rest_rich(1e7,1e8) =', float(R_78))
print('rest_rich(1e8,1e9) =', float(R_89))
print('e9 = rest/Gp:')
print('  from 1e7,1e8:', float(R_78 / Gp))
print('  from 1e8,1e9:', float(R_89 / Gp))
print('Gp =', float(Gp))
print('closed-form e9ninth gave: -32.453877142884')
print('probe e9_j gave:          -32.4505 (8 tight pts)')
