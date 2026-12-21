#!/usr/bin/env python3
# Independent check of a21/b21/w21/EB_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[21] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a21 = sA*[cos p]_21 + cA*[sin p]_21, b21 same with q/B
#   w21 = [cos R + sin R]_21 (R = 2u series), cos21 = w21
#   EB  = SQ2/2 * w21 + 2 * sum_{i+j=21} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
# Regression of the checker itself at order 20 (a20/b20/w20/EA_poly,
# published in K2798) must also pass.
import math

src = open('/home/user/work/e21kit/e21twentyfirst.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 27  # series order (>= 21)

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
    cp, sp = cos_sin_parts(P, 21)
    cq, sq = cos_sin_parts(Q, 21)
    cr, sr = cos_sin_parts(Rr, 21)
    a21s = sA * cp + cA * sp
    b21s = sB * cq + cB * sq
    w21s = cr + sr
    SA, SB = SA_SB(b)
    conv21 = sum(SA[i] * SB[21 - i] for i in range(0, 22))
    EBs = SQ2 / 2 * w21s + 2 * conv21
    worst = max(worst, check('a21', b, ns['Acoef'][21], a21s))
    worst = max(worst, check('b21', b, ns['Bcoef'][21], b21s))
    worst = max(worst, check('w21', b, ns['Wcoef'][21], w21s))
    worst = max(worst, check('EB ', b, ns['LET'][21], EBs))
    print()

# regression of the checker itself at order 20 (published in K2798; must pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 20)
    cq, sq = cos_sin_parts(Q, 20)
    cr, sr = cos_sin_parts(Rr, 20)
    SA, SB = SA_SB(b)
    conv20 = sum(SA[i] * SB[20 - i] for i in range(0, 21))
    worst = max(worst, check('a20', b, ns['Acoef'][20], sA * cp + cA * sp))
    worst = max(worst, check('b20', b, ns['Bcoef'][20], sB * cq + cB * sq))
    worst = max(worst, check('w20', b, ns['Wcoef'][20], cr + sr))
    worst = max(worst, check('EA ', b, ns['LET'][20],
                             SQ2 / 2 * (cr + sr) + 2 * conv20))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A21:', 'PASS' if worst < 1e-9 else 'FAIL')
