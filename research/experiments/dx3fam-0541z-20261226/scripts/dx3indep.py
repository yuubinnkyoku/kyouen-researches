#!/usr/bin/env python3
# dx3indep.py - independent verification of Dx=3 classes by DIRECT integer search.
# No Gaussian tuple machinery: for each M, enumerate ALL integer pairs (A,S) with
# A^2+S^2 = M by looping A over [-isqrt(M), isqrt(M)] and S = isqrt(M-A^2).
# Class points at q0=6, w0x: S>0, S%6==0, A%6==(6-w0x)%6. k = count. For k=3,
# compute the shape (Dx, Dy, z) with the same analyze() convention as the JS side.
# Usage: dx3indep.py M1 M2 ...        verify specific M (prints k, shape both w0x)
#        dx3indep.py --hits FILE      verify every hit M of a family-scan JSON
import json, sys, math

def points(M, w0x):
    pts = set()
    r = math.isqrt(M)
    for A in range(-r, r+1):
        s2 = M - A*A
        if s2 < 0: continue
        S = math.isqrt(s2)
        if S*S != s2: continue
        # both (A,S) and (A,-S) are representations; we consider all four
        # rotations directly: (A,S),(A,-S),(-A,S),(-A,-S) and swaps (S,A)...
        # rotation by i maps (A,S)->(-S,A); enumerate all 4 rotations of each rep
        for (a, s) in ((A, S), (A, -S), (-A, S), (-A, -S)):
            if A == 0 and S == 0: continue
            for _ in range(4):
                if s > 0 and s % 6 == 0 and a % 6 == (6 - w0x) % 6:
                    pts.add((a, s))
                a, s = -s, a
    return sorted(pts)

def analyze(pts):
    # pts: list of (A,S) raw; convert to grid coords like JS: x=(A+w0x)/6? No -
    # the JS analyze works on grid coords (x,y) = ((A+w0x)/6, S/6); Dx is
    # invariant under this affine map, so compute directly on raw A.
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    X = max(xs) - min(xs)
    ysort = sorted(ys, reverse=True)
    T = ysort[0] + ysort[1]  # note: T on raw S
    bb = [x + y for x, y in zip(xs, ys)]
    aa = [x - y for x, y in zip(xs, ys)]
    pi = max(range(3), key=lambda i: bb[i])
    qi = min(range(3), key=lambda i: aa[i])
    Dx = X - (xs[pi] - xs[qi])
    Dy = T - (ys[pi] + ys[qi])
    z = aa[pi] - bb[qi]
    return Dx, Dy, z

def verify(M, expect_dx3=True):
    out = {}
    ok = True
    for w0x in (1, 5):
        pts = points(M, w0x)
        k = len(pts)
        if k != 3:
            out[f'k{w0x}'] = k
            ok = False
            continue
        Dx, Dy, z = analyze(pts)
        # raw -> grid units (divide by 6) for comparison with the JS census
        out[f'sh{w0x}'] = {'Dx': Dx // 6, 'Dy': Dy // 6, 'z': z // 6}
        if expect_dx3 and Dx != 18:
            ok = False
    return ok, out

if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--hits':
        d = json.load(open(args[1]))
        Ms = [h['M'] for h in d['hits']] if isinstance(d.get('hits'), list) else d
        Ms = sorted(set(Ms))
    else:
        Ms = [int(a) for a in args]
    npass = 0; fails = []
    for M in Ms:
        ok, out = verify(M)
        if ok: npass += 1
        else: fails.append({'M': M, **out})
    print(json.dumps({'checked': len(Ms), 'pass': npass, 'fail': len(fails), 'failures': fails[:20]}, indent=1))
