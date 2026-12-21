#!/usr/bin/env python3
# Independent check of a20/b20/cos20/EA_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[20] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a20 = sA*[cos p]_20 + cA*[sin p]_20, b20 same with q/B
#   w20 = [cos R + sin R]_20 (R = 2u series), cos20 = w20
#   EA  = SQ2/2 * w20 + 2 * sum_{i+j=20} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 19 (a19/b19/cos19/E_poly,
# published in K2790) must also pass.
import math

src = open('/home/user/work/e20kit/e20twentieth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 26  # series order (>= 20)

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
    cp, sp = cos_sin_parts(P, 20)
    cq, sq = cos_sin_parts(Q, 20)
    cr, sr = cos_sin_parts(Rr, 20)
    a20s = sA * cp + cA * sp
    b20s = sB * cq + cB * sq
    w20s = cr + sr
    SA, SB = SA_SB(b)
    conv20 = sum(SA[i] * SB[20 - i] for i in range(0, 21))
    EAs = SQ2 / 2 * w20s + 2 * conv20
    worst = max(worst, check('a20', b, ns['a20'], a20s))
    worst = max(worst, check('b20', b, ns['b20'], b20s))
    worst = max(worst, check('w20', b, ns['cos20'], w20s))
    worst = max(worst, check('EA ', b, ns['EA_poly'], EAs))
    print()

# regression of the checker itself at order 19 (published in K2790; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 19)
    cq, sq = cos_sin_parts(Q, 19)
    cr, sr = cos_sin_parts(Rr, 19)
    SA, SB = SA_SB(b)
    conv19 = sum(SA[i] * SB[19 - i] for i in range(0, 20))
    worst = max(worst, check('a19', b, ns['a19'], sA * cp + cA * sp))
    worst = max(worst, check('b19', b, ns['b19'], sB * cq + cB * sq))
    worst = max(worst, check('w19', b, ns['cos19'], cr + sr))
    worst = max(worst, check('E  ', b, ns['E_poly'], SQ2 / 2 * (cr + sr) + 2 * conv19))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A20:', 'PASS' if worst < 1e-9 else 'FAIL')
