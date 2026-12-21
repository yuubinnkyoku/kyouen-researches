#!/usr/bin/env python3
# Independent check of a9/b9/cos9 via mechanical truncated-series multiplication.
# p_k = tau*(b+2)*b^(k-1), q_k = tau*(b+1/2)*b^(k-1), r_k = 2*tau*b^(k-1).
# a9 = sA*[cos p]_9 + cA*[sin p]_9, b9 same with q, w9 = [cos R + sin R]_9.
import math

src = open('/home/user/work/e5kit/e9ninth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {}
exec(src, ns)

D = ns['D']
B0 = float(ns['B0'])
TAU = float(ns['TAU'])
sA, cA = float(ns['sinA']), float(ns['cosA'])
sB, cB = float(ns['sinB']), float(ns['cosB'])
SQ2 = math.sqrt(2.0)
N = 12  # series order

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

def check(name, b, spoly, make):
    P = series_p(b) if name == 'a' else (series_q(b) if name == 'b' else series_r(b))
    coeff = make(P)
    exact = float(ns['peval'](spoly, D(str(b))))
    print(f'{name}9 @ b={b:+.4f}: series={coeff:+.12f} poly={exact:+.12f} diff={coeff-exact:+.3e}')
    return coeff - exact

def make_a9(P):
    p2, p3, p4 = pw(P,2), pw(P,3), pw(P,4)
    p5, p6, p7 = pw(P,5), pw(P,6), pw(P,7)
    p8, p9 = pw(P,8), pw(P,9)
    cosp = [-p2[9]/2 + p4[9]/24 - p6[9]/720 + p8[9]/40320]
    sinp = [P[9] - p3[9]/6 + p5[9]/120 - p7[9]/5040 + p9[9]/362880]
    return sA*cosp[0] + cA*sinp[0]

def make_b9(Q):
    q2, q3, q4 = pw(Q,2), pw(Q,3), pw(Q,4)
    q5, q6, q7 = pw(Q,5), pw(Q,6), pw(Q,7)
    q8, q9 = pw(Q,8), pw(Q,9)
    cosq = [-q2[9]/2 + q4[9]/24 - q6[9]/720 + q8[9]/40320]
    sinq = [Q[9] - q3[9]/6 + q5[9]/120 - q7[9]/5040 + q9[9]/362880]
    return sB*cosq[0] + cB*sinq[0]

def make_w9(Rr):
    r2, r3, r4 = pw(Rr,2), pw(Rr,3), pw(Rr,4)
    r5, r6, r7 = pw(Rr,5), pw(Rr,6), pw(Rr,7)
    r8, r9 = pw(Rr,8), pw(Rr,9)
    cosr = [-r2[9]/2 + r4[9]/24 - r6[9]/720 + r8[9]/40320]
    sinr = [Rr[9] - r3[9]/6 + r5[9]/120 - r7[9]/5040 + r9[9]/362880]
    return cosr[0] + sinr[0]

for b in (B0, B0 - 1.0, B0 + 1.0):
    check('a', b, ns['a9'], make_a9)
    check('b', b, ns['b9'], make_b9)
    check('w', b, ns['cos9'], make_w9)
    print()

# also re-verify a8/b9 predecessor at order 8 for sanity (should be ~0 diff)
def make_a8(P):
    p2, p3, p4 = pw(P,2), pw(P,3), pw(P,4)
    p5, p6, p7, p8 = pw(P,5), pw(P,6), pw(P,7), pw(P,8)
    cosp = -p2[8]/2 + p4[8]/24 - p6[8]/720 + p8[8]/40320
    sinp = P[8] - p3[8]/6 + p5[8]/120 - p7[8]/5040
    return sA*cosp + cA*sinp
P = series_p(B0)
print('a8 sanity:', make_a8(P), float(ns['peval'](ns['a8'], ns['B0'])))
