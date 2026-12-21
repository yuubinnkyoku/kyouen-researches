#!/usr/bin/env python3
# Independent Python verification of the six-row tangent 7-point classification.
# V1: modulus certificates (18 settings)  V2: {1,4,5} factorization check
# V3: {1,2,5} Pell search (u1 <= 10^40)   V4: negative controls
# V5: geometric positive control 6 x m (m=11..16)
import math, json, sys
sys.setrecursionlimit(10000)

def squares_mod(M):
    return {(x*x) % M for x in range(M)}

def has_survivor(j, M):
    sq = squares_mod(M)
    for h in range(M):
        if all(((jj % M) * ((h - jj) % M)) % M in sq for jj in j):
            return h
    return None

CERTS = [('-1,1,2',8),('-1,1,3',8),('-1,1,4',8),('-1,2,3',9),('-1,2,4',16),
         ('-1,3,4',9),('-2,-1,2',16),('-2,-1,3',7),('-2,1,3',8),('-2,2,3',9),
         ('-3,-2,-1',8),('-4,-2,-1',7),('-4,-3,-1',8),('-4,-3,-2',9),('-5,-3,-1',8),
         ('-5,-3,-2',8),('-5,-4,-2',16),('-5,-4,-3',8)]

def v1():
    out = []
    for s, M in CERTS:
        j = [int(x) for x in s.split(',')]
        out.append((s, M, has_survivor(j, M) is None))
    return out

def v2(limit=2_000_000):
    # {1,4,5}: H=u1^2+1, u4^2=4(u1^2-3) (=> v^2=u1^2-3), u5^2=5(u1^2-4)>0
    sols = []
    for u1 in range(2, limit):
        t = u1*u1 - 3
        r = math.isqrt(t)
        if r*r == t:
            t5 = 5*(u1*u1 - 4)
            r5 = math.isqrt(t5)
            sols.append({'u1': u1, 'v': r, 'H': u1*u1+1,
                         'u5sq': t5, 'u5': r5 if r5*r5 == t5 else None})
    return sols

def v3(limit=10**40):
    # {1,2,5}: u1^2-2v^2=1 (all solutions (3+2sqrt2)^n), test 5(u1^2-4) square
    u1, v, n = 3, 2, 1
    sols, tested = [], 0
    while u1 <= limit:
        tested += 1
        t = 5*(u1*u1 - 4)
        r = math.isqrt(t)
        if r*r == t:
            sols.append({'n': n, 'u1': str(u1), 'H': str(u1*u1+1), 'u5': str(r)})
        u1, v, n = 3*u1 + 4*v, 2*u1 + 3*v, n+1
    return tested, sols

def v4():
    # negative controls: {1,2,5} must survive every single modulus (H=10 exists);
    # a deliberately wrong cert claim must be rejected.
    j125 = [-5,-2,-1]
    wrong_detected = has_survivor(j125, 8) is not None  # claim "M=8 kills {1,2,5}" must be False
    surv = [M for M in [7,8,9,11,13,16,19,23,25,27,29,31,32,37,41,43,47,49,64,81,121]
            if has_survivor(j125, M) is None]
    return {'wrong_cert_rejected': wrong_detected, 'surviving_mods_for_125': surv}

def v5(w=6, ms=range(11,17)):
    # geometric: all 7-point circles on 6 x m via exact rational arithmetic (Fraction)
    from fractions import Fraction
    import itertools
    out = {}
    for m in ms:
        P = [(x,y) for y in range(w) for x in range(m)]
        circles = {}
        for p1,p2,p3 in itertools.combinations(P,3):
            (x1,y1),(x2,y2),(x3,y3) = p1,p2,p3
            det = x1*(y2-y3)-y1*(x2-x3)+(x2*y3-x3*y2)
            if det == 0: continue
            s1,s2,s3 = x1*x1+y1*y1, x2*x2+y2*y2, x3*x3+y3*y3
            # center (cx,cy) rational, r^2 rational; use exact Fraction
            cx = Fraction(x1*(s2-s3) - s1*(x2-x3) + (x2*s3-x3*s2), -2*det) if False else None
            # standard: 2*det*cx = -(x1*(s2-s3)-s1*(x2-x3)+(x2*s3-x3*s2))
            num_x = s1*(y2-y3) - y1*(s2-s3) + (s2*y3-s3*y2)   # coefficient B of x
            num_y = x1*(s2-s3) - s1*(x2-x3) + (x2*s3-x3*s2)   # coefficient C of y
            cx = Fraction(num_x, 2*det); cy = Fraction(num_y, 2*det)
            key = (cx, cy)
            if key not in circles:
                # collect points lazily later
                circles[key] = (cx, cy)
        # count 7-point circles and tangent ones
        n7, ntan = 0, 0
        tans = []
        for (cx, cy) in circles.values():
            pts = [(x,y) for (x,y) in P
                   if (x-cx)**2 + (y-cy)**2 == (0-cx)**2 + (0-cy)**2 - ((0)**2) - 0 or False]
            # careful: need r^2; recompute per circle: use any point? Instead compute r^2 from first point on it.
            pass
        # simpler: recompute point sets directly
        circles2 = {}
        for p1,p2,p3 in itertools.combinations(P,3):
            (x1,y1),(x2,y2),(x3,y3) = p1,p2,p3
            det = x1*(y2-y3)-y1*(x2-x3)+(x2*y3-x3*y2)
            if det == 0: continue
            s1,s2,s3 = x1*x1+y1*y1, x2*x2+y2*y2, x3*x3+y3*y3
            num_x = s1*(y2-y3) - y1*(s2-s3) + (s2*y3-s3*y2)   # coefficient B of x
            num_y = x1*(s2-s3) - s1*(x2-x3) + (x2*s3-x3*s2)   # coefficient C of y
            cx = Fraction(num_x, 2*det); cy = Fraction(num_y, 2*det)
            r2 = (x1-cx)**2 + (y1-cy)**2
            circles2[(cx,cy,r2)] = True
        for (cx,cy,r2) in circles2:
            pts = [(x,y) for (x,y) in P if (x-cx)**2+(y-cy)**2 == r2]
            if len(pts) != 7: continue
            n7 += 1
            # tangent: a row y where the vertical line x=... disc zero AND sole point at double root
            for y in range(w):
                # (x-cx)^2 = r2-(y-cy)^2 ; tangent iff r2 == (y-cy)^2
                if r2 == (y-cy)**2:
                    rowpts = [x for (x,yy) in pts if yy == y]
                    if len(rowpts) == 1 and cx.denominator == 1 and rowpts[0] == cx.numerator:
                        ntan += 1; tans.append((str(cx), str(cy))); break
        out[m] = {'n7': n7, 'tangent': ntan, 'expect_tangent': 2*(m-10), 'ok': ntan == 2*(m-10)}
    return out

res = {
 'v1_certs_all_obstructed': all(ok for _,_,ok in v1()),
 'v1_detail': v1(),
 'v2_145_solutions': v2(200000),
 'v3_125': {'tested': v3()[0], 'sols': v3()[1]},
 'v4': v4(),
 'v5': v5(),
}
print(json.dumps(res, indent=1))