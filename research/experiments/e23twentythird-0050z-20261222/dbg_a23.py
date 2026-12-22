#!/usr/bin/env python3
# Independent check of a23/b23/w23/ED_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[22] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a23 = sA*[cos p]_23 + cA*[sin p]_23, b23 same with q/B
#   w23 = [cos R + sin R]_23 (R = 2u series), cos23 = w23
#   ED  = SQ2/2 * w23 + 2 * sum_{i+j=23} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 22 (a22/b22/w22/EC_poly,
# published in K2802) must also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e23twentythird.py'),
    '/home/user/work/e23kit/e23twentythird.py',
    'e23twentythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e23twentythird.py not found'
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
N = 29  # series order (>= 23)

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
    cp, sp = cos_sin_parts(P, 23)
    cq, sq = cos_sin_parts(Q, 23)
    cr, sr = cos_sin_parts(Rr, 23)
    a23s = sA * cp + cA * sp
    b23s = sB * cq + cB * sq
    w23s = cr + sr
    SA, SB = SA_SB(b)
    conv23 = sum(SA[i] * SB[23 - i] for i in range(0, 24))
    EDs = SQ2 / 2 * w23s + 2 * conv23
    worst = max(worst, check('a23', b, ns['Acoef'][23], a23s))
    worst = max(worst, check('b23', b, ns['Bcoef'][23], b23s))
    worst = max(worst, check('w23', b, ns['Wcoef'][23], w23s))
    worst = max(worst, check('ED ', b, ns['LET'][23], EDs))
    print()

# regression of the checker itself at order 21 (published in K2800; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 22)
    cq, sq = cos_sin_parts(Q, 22)
    cr, sr = cos_sin_parts(Rr, 22)
    SA, SB = SA_SB(b)
    conv22 = sum(SA[i] * SB[22 - i] for i in range(0, 23))
    worst = max(worst, check('a22', b, ns['Acoef'][22], sA * cp + cA * sp))
    worst = max(worst, check('b22', b, ns['Bcoef'][22], sB * cq + cB * sq))
    worst = max(worst, check('w22', b, ns['Wcoef'][22], cr + sr))
    worst = max(worst, check('EC ', b, ns['LET'][22],
                             SQ2 / 2 * (cr + sr) + 2 * conv22))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A23:', 'PASS' if worst < 1e-9 else 'FAIL')
