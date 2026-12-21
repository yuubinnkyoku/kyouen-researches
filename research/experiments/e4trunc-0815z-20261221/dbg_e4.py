#!/usr/bin/env python3
# Pin down the +1.07e-48/j^2 anomaly in gamma_j:
# compare FD constants E4 (and gamma/delta/E5..E8) across precisions, and
# against the published 60-digit closed-form values.
import builtins

src = open('/home/user/work/e5kit/e9probe.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
cap = ("    import builtins\n"
       "    builtins._CAP = dict(gamma=GAMMA, delta=DELTA, E4=E4, E5=E5, E6=E6,"
       " E7=E7, E8=E8, Gp=Gp)\n"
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

C130 = build(130, '-124', '-118')
C170 = build(170, '-164', '-158')

pub = {
 'gamma': '0.93990088737540188632766609997492143703057774806324933',
 'delta': '-1.2862120714677410069545066397167123518198587146139121',
 'E4': '1.93575851883326132875862449792428372748912616553936551',
 'E5': '-3.1300811251019384960442384532284390890981282987576949',
 'E6': '5.33786813822061014871079799263873245415174504251404361',
 'E7': '-9.4721275002799825549678590604182858140600946926051242',
 'E8': '17.3258085787445917024710473426541159195191519249943892',
}
D = C130['ns']['D']
print('=== FD E4 across precision (diff should be ~1e-100 if FD is exact) ===')
for k in ('gamma', 'delta', 'E4', 'E5', 'E6', 'E7', 'E8'):
    d = C170[k] - C130[k]
    dp = C130[k] - D(pub[k])
    print(f'{k:>6}: FD170-FD130 = {float(d):+.3e}   FD130-published = {float(dp):+.3e}')
print()
print('FD170 E4 full:', str(C170['E4'])[:80])
print('published E4:', pub['E4'])
print()
# The anomaly implies true_e4 = FD_E4 + 1.07e-48.  Check FD170 vs FD130
# in the 45-55 digit window:
e4_130 = C130['E4']; e4_170 = C170['E4']
diff = e4_170 - e4_130
print('E4 FD170-FD130 (60 digits):', str(diff)[:60])
