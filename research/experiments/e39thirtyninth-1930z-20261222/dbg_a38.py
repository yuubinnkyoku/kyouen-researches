# Independent check of a38/b38/w38/ES_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[38] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a38 = sA*[cos p]_38 + cA*[sin p]_38, b38 same with q/B
#   w38 = [cos R + sin R]_38 (R = 2u series), cos38 = w38
#   ES  = SQ2/2 * w38 + 2 * sum_{i+j=38} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 37 (a37/b37/w37/ER_poly
# class, published in the e37 kit (e37thirtyseventh-1610z-20261222)) must
# also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e38thirtyeighth.py'),
    '/home/user/work/e38kit/e38thirtyeighth.py',
    'e38thirtyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e38thirtyeighth.py not found'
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
N = 41  # series order (>= 38)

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
    cp, sp = cos_sin_parts(P, 38)
    cq, sq = cos_sin_parts(Q, 38)
    cr, sr = cos_sin_parts(Rr, 38)
    a38s = sA * cp + cA * sp
    b38s = sB * cq + cB * sq
    w38s = cr + sr
    SA, SB = SA_SB(b)
    conv38 = sum(SA[i] * SB[38 - i] for i in range(0, 39))
    ESs = SQ2 / 2 * w38s + 2 * conv38
    worst = max(worst, check('a38', b, ns['Acoef'][38], a38s))
    worst = max(worst, check('b38', b, ns['Bcoef'][38], b38s))
    worst = max(worst, check('w38', b, ns['Wcoef'][38], w38s))
    worst = max(worst, check('ES ', b, ns['LET'][38], ESs))
    print()

# regression of the checker itself at order 37 (published in the e37 kit
# (e37thirtyseventh-1610z-20261222); must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 37)
    cq, sq = cos_sin_parts(Q, 37)
    cr, sr = cos_sin_parts(Rr, 37)
    SA, SB = SA_SB(b)
    conv37 = sum(SA[i] * SB[37 - i] for i in range(0, 38))
    worst = max(worst, check('a37', b, ns['Acoef'][37], sA * cp + cA * sp))
    worst = max(worst, check('b37', b, ns['Bcoef'][37], sB * cq + cB * sq))
    worst = max(worst, check('w37', b, ns['Wcoef'][37], cr + sr))
    worst = max(worst, check('ER ', b, ns['LET'][37],
                             SQ2 / 2 * (cr + sr) + 2 * conv37))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A38:', 'PASS' if worst < 1e-9 else 'FAIL')
