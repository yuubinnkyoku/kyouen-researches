#!/usr/bin/env python3
# Independent check of a26/b26/w26/EG_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[26] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a26 = sA*[cos p]_26 + cA*[sin p]_26, b26 same with q/B
#   w26 = [cos R + sin R]_26 (R = 2u series), cos26 = w26
#   EG  = SQ2/2 * w26 + 2 * sum_{i+j=26} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 25 (a25/b25/w25/EF_poly,
# published in K2808) must also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e26twentysixth.py'),
    '/home/user/work/e26kit/e26twentysixth.py',
    'e26twentysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e26twentysixth.py not found'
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
N = 32  # series order (>= 26)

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
    cp, sp = cos_sin_parts(P, 26)
    cq, sq = cos_sin_parts(Q, 26)
    cr, sr = cos_sin_parts(Rr, 26)
    a26s = sA * cp + cA * sp
    b26s = sB * cq + cB * sq
    w26s = cr + sr
    SA, SB = SA_SB(b)
    conv26 = sum(SA[i] * SB[26 - i] for i in range(0, 27))
    EGs = SQ2 / 2 * w26s + 2 * conv26
    worst = max(worst, check('a26', b, ns['Acoef'][26], a26s))
    worst = max(worst, check('b26', b, ns['Bcoef'][26], b26s))
    worst = max(worst, check('w26', b, ns['Wcoef'][26], w26s))
    worst = max(worst, check('EG ', b, ns['LET'][26], EGs))
    print()

# regression of the checker itself at order 25 (published in K2808; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 25)
    cq, sq = cos_sin_parts(Q, 25)
    cr, sr = cos_sin_parts(Rr, 25)
    SA, SB = SA_SB(b)
    conv25 = sum(SA[i] * SB[25 - i] for i in range(0, 26))
    worst = max(worst, check('a25', b, ns['Acoef'][25], sA * cp + cA * sp))
    worst = max(worst, check('b25', b, ns['Bcoef'][25], sB * cq + cB * sq))
    worst = max(worst, check('w25', b, ns['Wcoef'][25], cr + sr))
    worst = max(worst, check('EF ', b, ns['LET'][25],
                             SQ2 / 2 * (cr + sr) + 2 * conv25))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A26:', 'PASS' if worst < 1e-9 else 'FAIL')
