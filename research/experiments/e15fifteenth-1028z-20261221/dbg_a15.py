#!/usr/bin/env python3
# Independent check of a15/b15/cos15/X_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[15] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a15 = sA*[cos p]_15 + cA*[sin p]_15, b15 same with q/B
#   w15 = [cos R + sin R]_15 (R = 2u series), cos15 = w15
#   X   = SQ2/2 * w15 + 2 * sum_{i+j=15} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 14 (a14/b14/cos14/W_poly,
# published in K2774) must also pass.
import math

src = open('/home/user/work/e10kit/e15fifteenth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 22  # series order (>= 15)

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
    cp, sp = cos_sin_parts(P, 15)
    cq, sq = cos_sin_parts(Q, 15)
    cr, sr = cos_sin_parts(Rr, 15)
    a15s = sA * cp + cA * sp
    b15s = sB * cq + cB * sq
    w15s = cr + sr
    SA, SB = SA_SB(b)
    conv15 = sum(SA[i] * SB[15 - i] for i in range(0, 16))
    Xs = SQ2 / 2 * w15s + 2 * conv15
    worst = max(worst, check('a15', b, ns['a15'], a15s))
    worst = max(worst, check('b15', b, ns['b15'], b15s))
    worst = max(worst, check('w15', b, ns['cos15'], w15s))
    worst = max(worst, check('X  ', b, ns['X_poly'], Xs))
    print()

# regression of the checker itself at order 14 (published in K2774; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 14)
    cq, sq = cos_sin_parts(Q, 14)
    cr, sr = cos_sin_parts(Rr, 14)
    SA, SB = SA_SB(b)
    conv14 = sum(SA[i] * SB[14 - i] for i in range(0, 15))
    worst = max(worst, check('a14', b, ns['a14'], sA * cp + cA * sp))
    worst = max(worst, check('b14', b, ns['b14'], sB * cq + cB * sq))
    worst = max(worst, check('w14', b, ns['cos14'], cr + sr))
    worst = max(worst, check('W  ', b, ns['W_poly'], SQ2 / 2 * (cr + sr) + 2 * conv14))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A15:', 'PASS' if worst < 1e-9 else 'FAIL')
