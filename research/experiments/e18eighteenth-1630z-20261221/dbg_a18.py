#!/usr/bin/env python3
# Independent check of a18/b18/cos18/J_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[18] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a18 = sA*[cos p]_18 + cA*[sin p]_18, b18 same with q/B
#   w18 = [cos R + sin R]_18 (R = 2u series), cos18 = w18
#   J   = SQ2/2 * w18 + 2 * sum_{i+j=18} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 17 (a17/b17/cos17/Z_poly,
# published in K2777) must also pass.
import math

src = open('/home/user/work/e18kit/e18eighteenth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 24  # series order (>= 18)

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
    cp, sp = cos_sin_parts(P, 18)
    cq, sq = cos_sin_parts(Q, 18)
    cr, sr = cos_sin_parts(Rr, 18)
    a18s = sA * cp + cA * sp
    b18s = sB * cq + cB * sq
    w18s = cr + sr
    SA, SB = SA_SB(b)
    conv18 = sum(SA[i] * SB[18 - i] for i in range(0, 19))
    Js = SQ2 / 2 * w18s + 2 * conv18
    worst = max(worst, check('a18', b, ns['a18'], a18s))
    worst = max(worst, check('b18', b, ns['b18'], b18s))
    worst = max(worst, check('w18', b, ns['cos18'], w18s))
    worst = max(worst, check('J  ', b, ns['J_poly'], Js))
    print()

# regression of the checker itself at order 17 (published in K2777; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 17)
    cq, sq = cos_sin_parts(Q, 17)
    cr, sr = cos_sin_parts(Rr, 17)
    SA, SB = SA_SB(b)
    conv17 = sum(SA[i] * SB[17 - i] for i in range(0, 18))
    worst = max(worst, check('a17', b, ns['a17'], sA * cp + cA * sp))
    worst = max(worst, check('b17', b, ns['b17'], sB * cq + cB * sq))
    worst = max(worst, check('w17', b, ns['cos17'], cr + sr))
    worst = max(worst, check('Z  ', b, ns['Z_poly'], SQ2 / 2 * (cr + sr) + 2 * conv17))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A18:', 'PASS' if worst < 1e-9 else 'FAIL')
