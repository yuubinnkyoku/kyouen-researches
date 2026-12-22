# Independent check of a37/b37/w37/ER_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[37] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a37 = sA*[cos p]_37 + cA*[sin p]_37, b37 same with q/B
#   w37 = [cos R + sin R]_37 (R = 2u series), cos37 = w37
#   ER  = SQ2/2 * w37 + 2 * sum_{i+j=37} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 36 (a36/b36/w36/EQ_poly
# class, published in the e36 kit (e36thirtysixth-1430z-20261222)) must
# also pass.
import math
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e37thirtyseventh.py'),
    '/home/user/work/e37kit/e37thirtyseventh.py',
    'e37thirtyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e37thirtyseventh.py not found'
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
N = 40  # series order (>= 37)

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
    cp, sp = cos_sin_parts(P, 37)
    cq, sq = cos_sin_parts(Q, 37)
    cr, sr = cos_sin_parts(Rr, 37)
    a37s = sA * cp + cA * sp
    b37s = sB * cq + cB * sq
    w37s = cr + sr
    SA, SB = SA_SB(b)
    conv37 = sum(SA[i] * SB[37 - i] for i in range(0, 38))
    ERs = SQ2 / 2 * w37s + 2 * conv37
    worst = max(worst, check('a37', b, ns['Acoef'][37], a37s))
    worst = max(worst, check('b37', b, ns['Bcoef'][37], b37s))
    worst = max(worst, check('w37', b, ns['Wcoef'][37], w37s))
    worst = max(worst, check('ER ', b, ns['LET'][37], ERs))
    print()

# regression of the checker itself at order 36 (published in the e36 kit
# (e36thirtysixth-1430z-20261222); must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 36)
    cq, sq = cos_sin_parts(Q, 36)
    cr, sr = cos_sin_parts(Rr, 36)
    SA, SB = SA_SB(b)
    conv36 = sum(SA[i] * SB[36 - i] for i in range(0, 37))
    worst = max(worst, check('a36', b, ns['Acoef'][36], sA * cp + cA * sp))
    worst = max(worst, check('b36', b, ns['Bcoef'][36], sB * cq + cB * sq))
    worst = max(worst, check('w36', b, ns['Wcoef'][36], cr + sr))
    worst = max(worst, check('EQ ', b, ns['LET'][36],
                             SQ2 / 2 * (cr + sr) + 2 * conv36))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A37:', 'PASS' if worst < 1e-9 else 'FAIL')
