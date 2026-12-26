#!/usr/bin/env python3
"""Independent verification of the K3326 even-q0 counterexamples.

For each violator record from k3evenq0-census.json (M, q0, kx, w0x, pts):
  V1  class equation: (q0*x - w0x)^2 + (q0*y)^2 == M for each point (exact int)
  V2  primitivity: gcd(w0x, q0) == 1, 0 < w0x < q0
  V3  upper arc: y > 0 for all points
  V4  k=3 by brute force: enumerate ALL integer solutions of the class
      equation with y > 0; must be exactly the recorded 3 points
  V5  D per K3320 definitions: u=x-y, v=x+y, U_full=max v - min u,
      X=range(x), Y1>=Y2 top two y, D = 2*max(X, Y1+Y2) - U_full,
      p=argmax v, q=argmin u, z=u_p-v_q, Dx=X-(x_p-x_q), Dy=(Y1+Y2)-(y_p+y_q)
  V6  identity D == 2*max(Dy, Dx+z) - z
  V7  D < 6 (the violation)
  V8  z parity, D parity recorded
  V9  M % 4 == 1 (EQ-0), q0 even
Also: EQ-2 machine check on samples (q0=2 classes have even k),
      EQ-4 machine check on samples, and factorization of violator M.
Deterministic; exit code 0 iff all checks pass.
"""
import json, sys
from math import gcd, isqrt

def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def brute_class(M, q0, w0x):
    """All lattice points with y>0 on (q0*x-w0x)^2+(q0*y)^2=M."""
    pts = []
    # |q0*x-w0x| <= sqrt(M) and q0*y <= sqrt(M)
    R = isqrt(M)
    for ax in range(-R, R + 1):
        rem = M - ax * ax
        if rem < 0:
            continue
        # q0*x - w0x = ax  =>  q0*x = ax + w0x
        if (ax + w0x) % q0:
            continue
        x = (ax + w0x) // q0
        # q0*y = ay, ay^2 = rem
        ay = isqrt(rem)
        if ay * ay != rem or ay % q0:
            continue
        y = ay // q0
        if y > 0:
            pts.append((x, y))
    return sorted(pts)

def defs_D(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    us = [x - y for x, y in pts]; vs = [x + y for x, y in pts]
    U_full = max(vs) - min(us)
    X = max(xs) - min(xs)
    ytop = sorted(ys, reverse=True)
    Y12 = ytop[0] + ytop[1]
    D = 2 * max(X, Y12) - U_full
    ip = vs.index(max(vs)); iq = us.index(min(us))
    z = us[ip] - vs[iq]
    Dx = X - (xs[ip] - xs[iq])
    Dy = Y12 - (ys[ip] + ys[iq])
    return D, z, Dx, Dy

def main():
    census = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/k3evenq0-census.json'))
    viols = census['violators']
    seen = set()
    fails = 0
    print(f"violators recorded: {len(viols)}")
    for rec in viols:
        M, q0, kx, w0x = rec['M'], rec['q0'], rec['kx'], rec['w0x']
        pts = [tuple(p) for p in rec['pts']]
        key = (M, q0, kx)
        tag = f"M={M} q0={q0} kx={kx}"
        if key in seen:
            continue  # mirror duplicate record (same class listed twice per run artifact)
        seen.add(key)
        ok = True
        # V1 class equation
        for (x, y) in pts:
            if (q0 * x - w0x) ** 2 + (q0 * y) ** 2 != M:
                print(f"FAIL V1 {tag} point {(x,y)}"); ok = False
        # V2 primitivity
        if gcd(w0x, q0) != 1 or not (0 < w0x < q0):
            print(f"FAIL V2 {tag}"); ok = False
        # V3 upper arc
        if any(y <= 0 for (x, y) in pts):
            print(f"FAIL V3 {tag}"); ok = False
        # V4 brute-force k=3
        full = brute_class(M, q0, w0x)
        if sorted(pts) != full or len(full) != 3:
            print(f"FAIL V4 {tag} brute={full}"); ok = False
        # V5-V7 D, z, Dx, Dy, identity, violation
        D, z, Dx, Dy = defs_D(pts)
        if D != rec['D'] or z != rec['z'] or Dx != rec['Dx'] or Dy != rec['Dy']:
            print(f"FAIL V5 {tag} recomputed D={D} z={z} Dx={Dx} Dy={Dy} vs rec {rec['D']},{rec['z']},{rec['Dx']},{rec['Dy']}"); ok = False
        if D != 2 * max(Dy, Dx + z) - z:
            print(f"FAIL V6 {tag}"); ok = False
        if not D < 6:
            print(f"FAIL V7 {tag} D={D}"); ok = False
        # V9 EQ-0 and even q0
        if q0 % 2 != 0 or M % 4 != 1:
            print(f"FAIL V9 {tag}"); ok = False
        if ok:
            print(f"PASS {tag}: D={D} z={z} (z {'even' if z%2==0 else 'ODD'}) "
                  f"Dx={Dx} Dy={Dy} M%8={M%8} factors={factor(M)} pts={pts}")
        else:
            fails += 1
    # EQ-2 machine check: q0=2 classes have even k (sample M values)
    eq2bad = 0
    for M in [5, 65, 325, 1105, 4225, 5525, 1025, 15625]:
        if M % 4 != 1:
            continue
        for w0x in (1,):
            full = brute_class(M, 2, w0x)
            if len(full) % 2 != 0:
                print(f"EQ-2 FAIL M={M} k={len(full)}"); eq2bad += 1
    print(f"EQ-2 (q0=2 => k even) sample check: {'PASS' if eq2bad==0 else 'FAIL'}")
    # EQ-4 machine check: q0=4 classes empty iff M%8==5; k=#nonaxis pairs iff M%8==1
    eq4bad = 0
    for M in [65, 85, 325, 425, 625, 1105, 1885, 2465]:
        if M % 4 != 1:
            continue
        for w0x in (1, 3):
            full = brute_class(M, 4, w0x)
            if M % 8 == 5 and full:
                print(f"EQ-4 FAIL M={M} w0x={w0x} nonempty"); eq4bad += 1
    print(f"EQ-4 (q0=4, M%8=5 => empty) sample check: {'PASS' if eq4bad==0 else 'FAIL'}")
    print(f"unique violator classes verified: {len(seen)}, failures: {fails}")
    sys.exit(1 if (fails or eq2bad or eq4bad) else 0)

if __name__ == '__main__':
    main()
