#!/usr/bin/env python3
# Independent check of a24/b24/w24/EE_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[24] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a24 = sA*[cos p]_24 + cA*[sin p]_24, b24 same with q/B
#   w24 = [cos R + sin R]_24 (R = 2u series), cos24 = w24
#   EE  = SQ2/2 * w24 + 2 * sum_{i+j=24} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 23 (a23/b23/w23/ED_poly,
# published in K2804) must also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e24twentyfourth.py'),
    '/home/user/work/e24kit/e24twentyfourth.py',
    'e24twentyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e24twentyfourth.py not found'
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
N = 30  # series order (>= 24)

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
    cp, sp = cos_sin_parts(P, 24)
    cq, sq = cos_sin_parts(Q, 24)
    cr, sr = cos_sin_parts(Rr, 24)
    a24s = sA * cp + cA * sp
    b24s = sB * cq + cB * sq
    w24s = cr + sr
    SA, SB = SA_SB(b)
    conv24 = sum(SA[i] * SB[24 - i] for i in range(0, 25))
    EEs = SQ2 / 2 * w24s + 2 * conv24
    worst = max(worst, check('a24', b, ns['Acoef'][24], a24s))
    worst = max(worst, check('b24', b, ns['Bcoef'][24], b24s))
    worst = max(worst, check('w24', b, ns['Wcoef'][24], w24s))
    worst = max(worst, check('EE ', b, ns['LET'][24], EEs))
    print()

# regression of the checker itself at order 23 (published in K2804; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 23)
    cq, sq = cos_sin_parts(Q, 23)
    cr, sr = cos_sin_parts(Rr, 23)
    SA, SB = SA_SB(b)
    conv23 = sum(SA[i] * SB[23 - i] for i in range(0, 24))
    worst = max(worst, check('a23', b, ns['Acoef'][23], sA * cp + cA * sp))
    worst = max(worst, check('b23', b, ns['Bcoef'][23], sB * cq + cB * sq))
    worst = max(worst, check('w23', b, ns['Wcoef'][23], cr + sr))
    worst = max(worst, check('ED ', b, ns['LET'][23],
                             SQ2 / 2 * (cr + sr) + 2 * conv23))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A24:', 'PASS' if worst < 1e-9 else 'FAIL')
