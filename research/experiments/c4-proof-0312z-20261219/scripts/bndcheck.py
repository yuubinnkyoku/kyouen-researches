import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ws = json.load(open(os.path.join(HERE, '..', 'outputs', 'walk-state.json')))

def P(cs):
    return [Fraction(int(c)) for c in cs]

def mul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def divides(a, b):
    """exact polynomial division a/b (b low->high, nonzero lead)"""
    a = [Fraction(x) for x in a]
    b = [Fraction(x) for x in b]
    while b and b[-1] == 0:
        b.pop()
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    while len(a) >= len(b) and any(x != 0 for x in a):
        while a and a[-1] == 0:
            a.pop()
        if len(a) < len(b):
            break
        c = a[-1] / b[-1]
        q[len(a) - len(b)] = c
        for i, x in enumerate(b):
            a[len(a) - len(b) + i] -= c * x
        a.pop()
    return all(x == 0 for x in a)

def getbp(j):
    b = ws['boundaries'][j]
    e = b['bpoly'][0]
    return P(e[1] if isinstance(e, list) else e)

t = [0, 1]

# expected factors (low->high coefficient lists)
beta4 = mul(t, P([0, 7, 0, -53, 0, 59, 0, -9]))   # t*(9t6-53t4+59t2-7) reversed sign
# careful: 9t^6-53t^4+59t^2-7 low->high = [-7,0,59,0,-53,0,9]
f_beta = P([-7, 0, 59, 0, -53, 0, 9])
gamma4 = P([5, 0, -22, 0, 5])                      # 5t4-22t2+5
delta4 = P([2, 0, -5, 0, 1])                      # t4-5t2+2
switch = P([-1, 0, 21, 0, -35, 0, 7])             # 7t6-35t4+21t2-1
sqrt3 = P([-3, 0, 1])                             # t2-3
onepsqrt2 = P([-1, -2, 1])                         # t2-2t-1
twopsqrt3 = P([1, -4, 1])                          # t2-4t+1

checks = [
    (0,  'beta4 (x1+2x4^s=0)', f_beta),
    (11, 'gamma4', gamma4),
    (12, 'sigma4 (x3+x4=0)', switch),
    (13, 'delta4', delta4),
    (9,  'sqrt3', sqrt3),
    (16, '1+sqrt2', onepsqrt2),
    (22, '2+sqrt3', twopsqrt3),
]
for j, name, fac in checks:
    bp = getbp(j)
    print(j, name, 'bpoly divisible by factor:', divides(bp, fac), 'bp:', bp)

# also check the OTHER 26 boundaries are NOT roots of these polys:
# i.e. zpoly of boundary j has no root in zone unless j in {0,11,12,13} for
# beta/gamma/delta/switch. Quick check: evaluate each factor at zone midpoint.
from fractions import Fraction
def ev(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + c
    return r

key = {0: f_beta, 11: gamma4, 12: switch, 13: delta4}
for j, b in enumerate(ws['boundaries']):
    mid = (Fraction(b['l']) + Fraction(b['r'])) / 2
    for name, fac in [('f_beta', f_beta), ('gamma', gamma4), ('delta', delta4), ('switch', switch)]:
        v = ev(fac, mid)
        if v == 0:
            print('EXACT ZERO', j, name)
# sign-change check: factor changes sign across zone => root in zone
print('--- sign changes across zones ---')
for j, b in enumerate(ws['boundaries']):
    l, r = Fraction(b['l']), Fraction(b['r'])
    for name, fac in [('f_beta', f_beta), ('gamma', gamma4), ('delta', delta4), ('switch', switch)]:
        if ev(fac, l) * ev(fac, r) < 0:
            print('root-in-zone:', j, name)

# --- K2649 crossing-polynomial cross-check (C_beta/C_gamma/C_delta) ---
def polyeq(a, b):
    a = [Fraction(x) for x in a]; b = [Fraction(x) for x in b]
    while a and a[-1] == 0: a.pop()
    while b and b[-1] == 0: b.pop()
    return a == b

def scale(c, p):
    return [Fraction(c) * x for x in p]

# K2649: C_beta  = 2t(9t6-53t4+59t2-7)
#        C_gamma = 4t(t2-1)(5t4-22t2+5)
#        C_delta = -8t(t2+1)(t4-5t2+2)
C_beta  = scale(2, mul(t, f_beta))
C_gamma = scale(4, mul(mul(t, P([-1, 0, 1])), gamma4))
C_delta = scale(-8, mul(mul(t, P([1, 0, 1])), delta4))
ok = True
for j, C in [(0, C_beta), (11, C_gamma), (13, C_delta)]:
    bp = getbp(j)
    same = polyeq(bp, C) or polyeq(bp, scale(-1, C))
    print('boundary', j, 'matches K2649 crossing poly (up to sign):', same)
    ok = ok and same
# boundary 12: bpoly == -2*(x3+x4) == -4t*(7t6-35t4+21t2-1)
x3px4 = scale(2, mul(t, switch))          # x3+x4 = 2t*f_switch
bp12 = getbp(12)
same12 = polyeq(bp12, scale(-2, x3px4))
print('boundary 12 == -2*(x3+x4):', same12)
ok = ok and same12
print('BNDCHECK', 'OK' if ok else 'FAIL')
