#!/usr/bin/env python3
# Independent check of a30/b30/w30/EK_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[29] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a30 = sA*[cos p]_30 + cA*[sin p]_30, b30 same with q/B
#   w30 = [cos R + sin R]_30 (R = 2u series), cos30 = w30
#   EK  = SQ2/2 * w30 + 2 * sum_{i+j=30} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 29 (a29/b29/w29/EJ_poly,
# published in K2816) must also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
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
N = 35  # series order (>= 30)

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
    cp, sp = cos_sin_parts(P, 30)
    cq, sq = cos_sin_parts(Q, 30)
    cr, sr = cos_sin_parts(Rr, 30)
    a30s = sA * cp + cA * sp
    b30s = sB * cq + cB * sq
    w30s = cr + sr
    SA, SB = SA_SB(b)
    conv30 = sum(SA[i] * SB[30 - i] for i in range(0, 31))
    EKs = SQ2 / 2 * w30s + 2 * conv30
    worst = max(worst, check('a30', b, ns['Acoef'][30], a30s))
    worst = max(worst, check('b30', b, ns['Bcoef'][30], b30s))
    worst = max(worst, check('w30', b, ns['Wcoef'][30], w30s))
    worst = max(worst, check('EK ', b, ns['LET'][30], EKs))
    print()

# regression of the checker itself at order 29 (published in K2816; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 29)
    cq, sq = cos_sin_parts(Q, 29)
    cr, sr = cos_sin_parts(Rr, 29)
    SA, SB = SA_SB(b)
    conv29 = sum(SA[i] * SB[29 - i] for i in range(0, 30))
    worst = max(worst, check('a29', b, ns['Acoef'][29], sA * cp + cA * sp))
    worst = max(worst, check('b29', b, ns['Bcoef'][29], sB * cq + cB * sq))
    worst = max(worst, check('w29', b, ns['Wcoef'][29], cr + sr))
    worst = max(worst, check('EJ ', b, ns['LET'][29],
                             SQ2 / 2 * (cr + sr) + 2 * conv29))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A30:', 'PASS' if worst < 1e-9 else 'FAIL')
