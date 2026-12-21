#!/usr/bin/env python3
# Independent check of a12/b12/cos12/T_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[12] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a12 = sA*[cos p]_12 + cA*[sin p]_12, b12 same with q/B
#   w12 = [cos R + sin R]_12 (R = 2u series), cos12 = w12
#   U   = SQ2/2 * w12 + 2 * sum_{i+j=12} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
import math

src = open('/home/user/work/e10kit/e12twelfth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 18  # series order (>= 12)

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

worst = 0.0
for b in (B0, B0 - 1.0, B0 + 1.0):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 12)
    cq, sq = cos_sin_parts(Q, 12)
    cr, sr = cos_sin_parts(Rr, 12)
    a12s = sA * cp + cA * sp
    b12s = sB * cq + cB * sq
    w12s = cr + sr
    # T: full sin(A+p), sin(B+q) series, then order-12 convolution
    SA = [0.0] * (N + 1)
    SB = [0.0] * (N + 1)
    for k in range(1, N + 1):
        cpk, spk = cos_sin_parts(P, k)
        cqk, sqk = cos_sin_parts(Q, k)
        SA[k] = sA * cpk + cA * spk
        SB[k] = sB * cqk + cB * sqk
    SA[0], SB[0] = sA, sB
    conv12 = sum(SA[i] * SB[12 - i] for i in range(0, 13))
    Ts = SQ2 / 2 * w12s + 2 * conv12
    worst = max(worst, check('a12', b, ns['a12'], a12s))
    worst = max(worst, check('b12', b, ns['b12'], b12s))
    worst = max(worst, check('w12', b, ns['cos12'], w12s))
    worst = max(worst, check('U  ', b, ns['U_poly'], Ts))
    print()

# regression of the checker itself at order 11 (must also pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 11)
    cq, sq = cos_sin_parts(Q, 11)
    cr, sr = cos_sin_parts(Rr, 11)
    worst = max(worst, check('a11', b, ns['a11'], sA * cp + cA * sp))
    worst = max(worst, check('b11', b, ns['b11'], sB * cq + cB * sq))
    worst = max(worst, check('w11', b, ns['cos11'], cr + sr))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A12:', 'PASS' if worst < 1e-9 else 'FAIL')
