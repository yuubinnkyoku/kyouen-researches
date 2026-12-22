# Independent check of a39/b39/w39/ET_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[39] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a39 = sA*[cos p]_39 + cA*[sin p]_39, b39 same with q/B
#   w39 = [cos R + sin R]_39 (R = 2u series), cos39 = w39
#   ET  = SQ2/2 * w39 + 2 * sum_{i+j=39} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 38 (a38/b38/w38/ES_poly
# class, published in the e38 kit (e38thirtyeighth-1730z-20261222)) must
# also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e39thirtyninth.py'),
    '/home/user/work/e39kit/e39thirtyninth.py',
    'e39thirtyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e39thirtyninth.py not found'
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
N = 41  # series order (>= 39)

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
    cp, sp = cos_sin_parts(P, 39)
    cq, sq = cos_sin_parts(Q, 39)
    cr, sr = cos_sin_parts(Rr, 39)
    a39s = sA * cp + cA * sp
    b39s = sB * cq + cB * sq
    w39s = cr + sr
    SA, SB = SA_SB(b)
    conv39 = sum(SA[i] * SB[39 - i] for i in range(0, 40))
    ETs = SQ2 / 2 * w39s + 2 * conv39
    worst = max(worst, check('a39', b, ns['Acoef'][39], a39s))
    worst = max(worst, check('b39', b, ns['Bcoef'][39], b39s))
    worst = max(worst, check('w39', b, ns['Wcoef'][39], w39s))
    worst = max(worst, check('ET ', b, ns['LET'][39], ETs))
    print()

# regression of the checker itself at order 38 (published in the e38 kit
# (e38thirtyeighth-1730z-20261222); must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 38)
    cq, sq = cos_sin_parts(Q, 38)
    cr, sr = cos_sin_parts(Rr, 38)
    SA, SB = SA_SB(b)
    conv38 = sum(SA[i] * SB[38 - i] for i in range(0, 39))
    worst = max(worst, check('a38', b, ns['Acoef'][38], sA * cp + cA * sp))
    worst = max(worst, check('b38', b, ns['Bcoef'][38], sB * cq + cB * sq))
    worst = max(worst, check('w38', b, ns['Wcoef'][38], cr + sr))
    worst = max(worst, check('ES ', b, ns['LET'][38],
                             SQ2 / 2 * (cr + sr) + 2 * conv38))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A39:', 'PASS' if worst < 1e-9 else 'FAIL')
