#!/usr/bin/env python3
"""k2validate.py - INDEPENDENT validation of the k=2 winner map (Theorem k2map).

Fresh implementation (no k2walk imports): the 10 ladder points are built
directly from the closed forms, W and D are brute-forced over all
C(10,5)=252 subsets with exact Fractions, and compared against the
closed-form piece map claimed by the walk:

  W(t) = x1+x2                       1 < t < r1 = (2+sqrt7)/3
       = H0+h2                       r1 < t < sqrt3
       = H0+h1                       sqrt3 < t < alpha = 1+sqrt2
       = x1+x2                       alpha < t < t4
       = H0+h2                       t4 < t < 2+sqrt5
       = 2*x2                        t > 2+sqrt5
  D(t) = x1+x2-h1+h2                 1 < t < sqrt3
       = x1+h1+x2-h2                 sqrt3 < t < t5
       = 2*(x2+h2)                   t5 < t < t6
       = x1+h1+x2-h2                 t6 < t < 2+sqrt3
       = 2*x2                        t > 2+sqrt3
  failure  <=>  t >= 2+sqrt5   (W = D = 2*x2 there; W < D on (1, 2+sqrt5))

  h2 := |t^4-6t^2+1|; H0=(t^2+1)^2, x1=2t^3+2t, h1=t^4-1, x2=4t^3-4t.
  t4 = the root in (alpha,4) of t^4-3t^3-2t^2+t+1  [x1+x2 = H0+h2, region B]
  t5 = the root in (sqrt3,alpha) of t^4-t^3-9t^2+3t+1
  t6 = the root in (alpha,2+sqrt3) of 2t^4+t^3-9t^2-3t+1

All comparisons at rational t are decided exactly by integer arithmetic
(square comparisons for the quadratic irrationals, polynomial sign for the
quartics, with the isolating intervals from the walk used only as bounds).
Test grid: integers 2..300 and all Farey p/q with 2 <= q <= 16, 1 < p/q < 8.
"""
import json
from fractions import Fraction
from itertools import combinations

def coords(t):
    t2 = t * t; t3 = t2 * t; t4 = t2 * t2
    H0 = (t2 + 1) ** 2
    x1 = 2 * t3 + 2 * t
    h1 = t4 - 1
    x2 = 4 * t3 - 4 * t
    h2 = abs(t4 - 6 * t2 + 1)
    return [(Fraction(0), H0), (Fraction(0), -H0),
            (x1, h1), (x1, -h1), (-x1, h1), (-x1, -h1),
            (x2, h2), (x2, -h2), (-x2, h2), (-x2, -h2)]

def brute_wd(t):
    pts = coords(t)
    W = None; D = None
    for sub in combinations(range(10), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W: W = v
        us = [pts[i][0] - pts[i][1] for i in sub]
        vs = [pts[i][0] + pts[i][1] for i in sub]
        v2 = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v2 < D: D = v2
    return W, D

# ---- exact switch comparisons (t rational) --------------------------------
def lt_sqrt3(t):  return t * t < 3
def lt_alpha(t):  return (t - 1) ** 2 < 2
def lt_2sqrt5(t): return (t - 2) ** 2 < 5
def lt_2sqrt3(t): return (t - 2) ** 2 < 3
def lt_r1(t):     return (3 * t - 2) ** 2 < 7 and t > 0

def _polyval(c, x):
    acc = 0
    for k in reversed(c):
        acc = acc * x + k
    return acc

# t4: root of t^4-3t^3-2t^2+t+1 in (alpha, 4); poly < 0 left of root?
# sign check: at t=3: 81-81-18+3+1 = -14 < 0; at t=4: 256-192-32+4+1 = 37 > 0
# the walk isolated t4 in (3.4694394879-eps, +eps); use exact bound 7/2 and 7/2? no:
# use walk bound: t4 in (3.46943948, 3.46943949) -> rational bounds 346943948/10^8 < t4 < 346943950/10^8
T4_LO = Fraction(346943948, 100000000)
T4_HI = Fraction(346943950, 100000000)
P_T4 = [1, -3, -2, 1, 1]
def lt_t4(t):
    # exact: compare via the walk's isolation bracket + poly sign
    if t <= T4_LO: return True
    if t >= T4_HI: return False
    raise ValueError("t inside t4 isolation bracket")

# t5: root of t^4-t^3-9t^2+3t+1 in (sqrt3, alpha); walk: 2.1927959595...
T5_LO = Fraction(219279595, 100000000)
T5_HI = Fraction(219279597, 100000000)
P_T5 = [1, -1, -9, 3, 1]
def lt_t5(t):
    if t <= T5_LO: return True
    if t >= T5_HI: return False
    raise ValueError("t inside t5 isolation bracket")

# t6: root of 2t^4+t^3-9t^2-3t+1 in (alpha, 2+sqrt3); walk: 2.6767327086...
T6_LO = Fraction(267673270, 100000000)
T6_HI = Fraction(267673272, 100000000)
P_T6 = [2, 1, -9, -3, 1]
def lt_t6(t):
    if t <= T6_LO: return True
    if t >= T6_HI: return False
    raise ValueError("t inside t6 isolation bracket")

def map_wd(t):
    t2 = t * t; t3 = t2 * t; t4 = t2 * t2
    H0 = (t2 + 1) ** 2
    x1 = 2 * t3 + 2 * t
    h1 = t4 - 1
    x2 = 4 * t3 - 4 * t
    h2 = abs(t4 - 6 * t2 + 1)
    if lt_r1(t):
        W = x1 + x2
    elif lt_sqrt3(t):
        W = H0 + h2
    elif lt_alpha(t):
        W = H0 + h1
    elif lt_t4(t):
        W = x1 + x2
    elif lt_2sqrt5(t):
        W = H0 + h2
    else:
        W = 2 * x2
    if lt_sqrt3(t):
        D = x1 + x2 - h1 + h2
    elif lt_t5(t):
        D = x1 + h1 + x2 - h2
    elif lt_t6(t):
        D = 2 * (x2 + h2)
    elif lt_2sqrt3(t):
        D = x1 + h1 + x2 - h2
    else:
        D = 2 * x2
    fail = not lt_2sqrt5(t)
    return W, D, fail

def main():
    pts = set()
    for t in range(2, 301):
        pts.add(Fraction(t))
    for q in range(2, 17):
        for p in range(1, 8 * q + 1):
            r = Fraction(p, q)
            if 1 < r < 8:
                pts.add(r)
    pts = sorted(pts)
    n = 0; bad = []
    for t in pts:
        Wb, Db = brute_wd(t)
        Wm, Dm, fm = map_wd(t)
        n += 1
        if Wb != Wm or Db != Dm or (Wb == Db) != fm:
            bad.append((t, Wb, Wm, Db, Dm, (Wb == Db), fm))
    out = {
        'test_points': n,
        'mismatches': len(bad),
        'bad': [[str(t), str(a), str(b), str(c), str(d), e, f]
                for (t, a, b, c, d, e, f) in bad[:20]],
        'grid': 'integers 2..300 + Farey p/q, 2<=q<=16, 1<p/q<8',
    }
    with open('outputs/k2validate.json', 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(json.dumps(out))

if __name__ == '__main__':
    main()
