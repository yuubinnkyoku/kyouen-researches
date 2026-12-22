#!/usr/bin/env python3
# Independent check of a31/b31/w31/EM_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[31] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a31 = sA*[cos p]_31 + cA*[sin p]_31, b31 same with q/B
#   w31 = [cos R + sin R]_31 (R = 2u series), cos31 = w31
#   EM  = SQ2/2 * w31 + 2 * sum_{i+j=32} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 31 (a31/b31/w31/EL_poly,
# published in the e31 kit (e31thirtyfirst-0850z-20261222)) must also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e32thirtysecond.py'),
    '/home/user/work/e32regen/e32thirtysecond.py',
    'e32thirtysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e32thirtysecond.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}

exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 36  # series order (>= 32)

def series_p(b):
    return [0.0] + [TAU * (b + 2.0) * b ** (k - 1) for k in range(1, N + 1)]
def series_q(b):
    return [0.0] + [TAU * (b + 0.5) * b ** (k - 1) for k in range(1, N + 1)]
def series_r(b):
    return [0.0] + [2.0 * TAU * b ** (k - 1) for k in range(1, N + 1)]

def mul(u, v):
    out = [0.0] * (N + 1)
    for i in range(0, N + 1):
        if u[i] == 0.0:
            continue
        for j in range(1, N + 1 - i):
            out[i + j] += u[i] * v[j]
    return out

def pw(u, m):
    out = [0.0] * (N + 1)
    out[0] = 1.0
    for _ in range(m):
        out = mul(out, u)
    return out

def cos_sin_parts(S, k):
    """([cos S]_k, [sin S]_k) by convolution; no partition table."""
    even = [(-1) ** (m // 2) * pw(S, m)[k] / math.factorial(m)
            for m in range(2, k + 1, 2)]
    odd = [(-1) ** ((m - 1) // 2) * pw(S, m)[k] / math.factorial(m)
           for m in range(3, k + 1, 2)]
    return sum(even), S[k] + sum(odd)

def check(name, b, spoly, series):
    exact = float(ns['peval'](spoly, D(str(b))))
    print(f'{name} @ b={b:+.4f}: series={series:+.12f} poly={exact:+.12f} '
          f'reldiff={abs(series-exact)/max(1e-300,abs(exact)):.3e}')
    return abs(series - exact) / max(1e-300, abs(exact))

def SA_SB(b):
    P, Q = series_p(b), series_q(b)
    SA = [0.0] * (N + 1)
    SB = [0.0] * (N + 1)
    for k in range(1, N + 1):
        cpk, spk = cos_sin_parts(P, k)
        cqk, sqk = cos_sin_parts(Q, k)
        SA[k] = sA * cpk + cA * spk
        SB[k] = sB * cqk + cB * sqk
    SA[0], SB[0] = sA, sB
    return SA, SB

worst = 0.0
for b in (B0, B0 - 1.0, B0 + 1.0):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 32)
    cq, sq = cos_sin_parts(Q, 32)
    cr, sr = cos_sin_parts(Rr, 32)
    a32s = sA * cp + cA * sp
    b32s = sB * cq + cB * sq
    w32s = cr + sr
    SA, SB = SA_SB(b)
    conv32 = sum(SA[i] * SB[32 - i] for i in range(0, 33))
    EMs = SQ2 / 2 * w32s + 2 * conv32
    worst = max(worst, check('a32', b, ns['Acoef'][32], a32s))
    worst = max(worst, check('b32', b, ns['Bcoef'][32], b32s))
    worst = max(worst, check('w32', b, ns['Wcoef'][32], w32s))
    worst = max(worst, check('EM ', b, ns['LET'][32], EMs))
    print()

# regression of the checker itself at order 31 (published in the e31 kit (e31thirtyfirst-0850z-20261222); must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 31)
    cq, sq = cos_sin_parts(Q, 31)
    cr, sr = cos_sin_parts(Rr, 31)
    SA, SB = SA_SB(b)
    conv31 = sum(SA[i] * SB[31 - i] for i in range(0, 32))
    worst = max(worst, check('a31', b, ns['Acoef'][31], sA * cp + cA * sp))
    worst = max(worst, check('b31', b, ns['Bcoef'][31], sB * cq + cB * sq))
    worst = max(worst, check('w31', b, ns['Wcoef'][31], cr + sr))
    worst = max(worst, check('EL ', b, ns['LET'][31],
                             SQ2 / 2 * (cr + sr) + 2 * conv31))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A32:', 'PASS' if worst < 1e-9 else 'FAIL')
