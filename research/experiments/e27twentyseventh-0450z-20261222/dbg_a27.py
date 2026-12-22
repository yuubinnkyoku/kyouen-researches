#!/usr/bin/env python3
# Independent check of a27/b27/w27/EH_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[26] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a27 = sA*[cos p]_27 + cA*[sin p]_27, b27 same with q/B
#   w27 = [cos R + sin R]_27 (R = 2u series), cos27 = w27
#   EH  = SQ2/2 * w27 + 2 * sum_{i+j=27} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 26 (a26/b26/w26/EG_poly,
# published in K2810) must also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e27twentyseventh.py'),
    '/home/user/work/e27kit/e27twentyseventh.py',
    'e27twentyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e27twentyseventh.py not found'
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
N = 32  # series order (>= 27)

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
    cp, sp = cos_sin_parts(P, 27)
    cq, sq = cos_sin_parts(Q, 27)
    cr, sr = cos_sin_parts(Rr, 27)
    a27s = sA * cp + cA * sp
    b27s = sB * cq + cB * sq
    w27s = cr + sr
    SA, SB = SA_SB(b)
    conv27 = sum(SA[i] * SB[27 - i] for i in range(0, 28))
    EHs = SQ2 / 2 * w27s + 2 * conv27
    worst = max(worst, check('a27', b, ns['Acoef'][27], a27s))
    worst = max(worst, check('b27', b, ns['Bcoef'][27], b27s))
    worst = max(worst, check('w27', b, ns['Wcoef'][27], w27s))
    worst = max(worst, check('EH ', b, ns['LET'][27], EHs))
    print()

# regression of the checker itself at order 26 (published in K2810; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 26)
    cq, sq = cos_sin_parts(Q, 26)
    cr, sr = cos_sin_parts(Rr, 26)
    SA, SB = SA_SB(b)
    conv26 = sum(SA[i] * SB[26 - i] for i in range(0, 27))
    worst = max(worst, check('a26', b, ns['Acoef'][26], sA * cp + cA * sp))
    worst = max(worst, check('b26', b, ns['Bcoef'][26], sB * cq + cB * sq))
    worst = max(worst, check('w26', b, ns['Wcoef'][26], cr + sr))
    worst = max(worst, check('EG ', b, ns['LET'][26],
                             SQ2 / 2 * (cr + sr) + 2 * conv26))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A27:', 'PASS' if worst < 1e-9 else 'FAIL')
