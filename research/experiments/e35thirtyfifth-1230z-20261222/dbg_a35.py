# Independent check of a35/b35/w35/EP_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[35] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a35 = sA*[cos p]_35 + cA*[sin p]_35, b35 same with q/B
#   w35 = [cos R + sin R]_35 (R = 2u series), cos35 = w35
#   EP  = SQ2/2 * w35 + 2 * sum_{i+j=35} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 34 (a34/b34/w34/EO_poly
# class, published in the e34 kit (e34thirtyfourth-1130z-20261222)) must
# also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e35thirtyfifth.py'),
    '/home/user/work/e35kit/e35thirtyfifth.py',
    'e35thirtyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e35thirtyfifth.py not found'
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
N = 39  # series order (>= 35)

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
    cp, sp = cos_sin_parts(P, 35)
    cq, sq = cos_sin_parts(Q, 35)
    cr, sr = cos_sin_parts(Rr, 35)
    a35s = sA * cp + cA * sp
    b35s = sB * cq + cB * sq
    w35s = cr + sr
    SA, SB = SA_SB(b)
    conv35 = sum(SA[i] * SB[35 - i] for i in range(0, 36))
    EPs = SQ2 / 2 * w35s + 2 * conv35
    worst = max(worst, check('a35', b, ns['Acoef'][35], a35s))
    worst = max(worst, check('b35', b, ns['Bcoef'][35], b35s))
    worst = max(worst, check('w35', b, ns['Wcoef'][35], w35s))
    worst = max(worst, check('EP ', b, ns['LET'][35], EPs))
    print()

# regression of the checker itself at order 34 (published in the e34 kit
# (e34thirtyfourth-1130z-20261222); must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 34)
    cq, sq = cos_sin_parts(Q, 34)
    cr, sr = cos_sin_parts(Rr, 34)
    SA, SB = SA_SB(b)
    conv34 = sum(SA[i] * SB[34 - i] for i in range(0, 35))
    worst = max(worst, check('a34', b, ns['Acoef'][34], sA * cp + cA * sp))
    worst = max(worst, check('b34', b, ns['Bcoef'][34], sB * cq + cB * sq))
    worst = max(worst, check('w34', b, ns['Wcoef'][34], cr + sr))
    worst = max(worst, check('EO ', b, ns['LET'][34],
                             SQ2 / 2 * (cr + sr) + 2 * conv34))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A35:', 'PASS' if worst < 1e-9 else 'FAIL')
