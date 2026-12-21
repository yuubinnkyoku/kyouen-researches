#!/usr/bin/env python3
# Independent check of a10/b10/cos10/S_poly via mechanical truncated-series
# multiplication (float64).  This route does NOT use the partition/
# composition table: pw(u,m)[10] is computed by repeated convolution, so a
# wrong multinomial coefficient (the K2768 1/36-vs-1/12 class of bug)
# shows up as a mismatch.
#   p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1)
#   a10 = sA*[cos p]_10 + cA*[sin p]_10, b10 same with q/B
#   w10 = [cos R + sin R]_10 (R = 2u series), cos10 = w10
#   S   = SQ2/2 * w10 + 2 * sum_{i+j=10} SA[i]*SB[j]
#         where SA = [sin(A+p)] series, SB = [sin(B+q)] series.
import math

src = open('/home/user/work/e10kit/e10tenth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 14  # series order (>= 10)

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
    cp, sp = cos_sin_parts(P, 10)
    cq, sq = cos_sin_parts(Q, 10)
    cr, sr = cos_sin_parts(Rr, 10)
    a10s = sA * cp + cA * sp
    b10s = sB * cq + cB * sq
    w10s = cr + sr
    # S: full sin(A+p), sin(B+q) series, then order-10 convolution
    SA = [0.0] * (N + 1)
    SB = [0.0] * (N + 1)
    for k in range(1, N + 1):
        cpk, spk = cos_sin_parts(P, k)
        cqk, sqk = cos_sin_parts(Q, k)
        SA[k] = sA * cpk + cA * spk
        SB[k] = sB * cqk + cB * sqk
    SA[0], SB[0] = sA, sB
    conv10 = sum(SA[i] * SB[10 - i] for i in range(0, 11))
    Ss = SQ2 / 2 * w10s + 2 * conv10
    worst = max(worst, check('a10', b, ns['a10'], a10s))
    worst = max(worst, check('b10', b, ns['b10'], b10s))
    worst = max(worst, check('w10', b, ns['cos10'], w10s))
    worst = max(worst, check('S  ', b, ns['S_poly'], Ss))
    print()

# regression of the checker itself at order 9 (must also pass)
for b in (B0,):
    P, Q, Rr = series_p(b), series_q(b), series_r(b)
    cp, sp = cos_sin_parts(P, 9)
    cq, sq = cos_sin_parts(Q, 9)
    cr, sr = cos_sin_parts(Rr, 9)
    worst = max(worst, check('a9 ', b, ns['a9'], sA * cp + cA * sp))
    worst = max(worst, check('b9 ', b, ns['b9'], sB * cq + cB * sq))
    worst = max(worst, check('w9 ', b, ns['cos9'], cr + sr))

print(f'\nworst relative diff: {worst:.3e}')
print('DBG-A10:', 'PASS' if worst < 1e-9 else 'FAIL')
