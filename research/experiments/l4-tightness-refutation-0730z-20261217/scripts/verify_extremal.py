#!/usr/bin/env python3
"""verify_extremal.py — 2026-12-17 0730z session (high-speed lane s11).

Independent Python verification (different implementation from the Node
verify_doubling.js: class construction by direct residue filter over reps,
ncut5/ndiagMin by brute-force itertools.combinations) of the extremal
classes behind the K2567 refutation package:

  - M=883745, q0=3 (4 classes, 16 pts): slack 0  -> L4 tight (equality)
  - M=576665, q0=3 (4 classes, 16 pts): slack 2  -> refutes class-level -8
  - M=42025,  q0=3 (4 classes,  9 pts): dgap -1  -> refutes class-level diag-gap
  - M=84050,  q0=3 (4 classes,  9 pts): slack -2 -> refutes L4 extension to even M
  - M=336200, q0=3 (4 classes, 9 pts): slack -2  (same orbit as 84050, scaled 2x)
  - M=638450, q0=3 (4 classes, 9 pts): slack -2  (same structure)
  - M=40885,  q0=9, w0=(5,6): slack 6 -> min slack among asymmetric classes
  - M=325,    q0=3, w0=(2,0): slack 4  -> small-scan minimum (K2563 example)

Also verifies per class:
  - the doubling identity slack = 2*(ncut5(C) - ncut5(S(C)) - 1)
  - the reflection-symmetry types (a: q0|w0x+w0y, b: q0|w0x-w0y,
    c: q0|w0x, d: q0|w0y) against the actual point-set geometry.
"""
import json
from itertools import combinations
from math import isqrt


def reps(M):
    out = []
    r = isqrt(M)
    for x in range(0, r + 1):
        y2 = M - x * x
        y = isqrt(y2)
        if y * y != y2:
            continue
        if x == 0:
            out += [(0, y), (0, -y)]
        elif y == 0:
            out += [(x, 0), (-x, 0)]
        else:
            out += [(x, y), (x, -y), (-x, y), (-x, -y)]
    return out


def class_of(M, q0, w0):
    pts = []
    for (x, y) in reps(M):
        if (x + w0[0]) % q0 == 0 and (y + w0[1]) % q0 == 0:
            pts.append(((x + w0[0]) // q0, (y + w0[1]) // q0))
    pts.sort()
    return pts


def spans(S):
    xs = [p[0] for p in S]
    ys = [p[1] for p in S]
    us = [p[0] - p[1] for p in S]
    vs = [p[0] + p[1] for p in S]
    return (max(max(xs) - min(xs), max(ys) - min(ys)) + 1,
            max(max(us) - min(us), max(vs) - min(vs)))


def ncut5(pts):
    return min(spans(S)[0] for S in combinations(pts, 5))


def ndiag_min(pts):
    return min(spans(S)[1] for S in combinations(pts, 5))


def doubled_pts(M, q0, w0):
    """Image class D of 2M mod 2q0 (direct circle enumeration)."""
    in_e = ((w0[0] + w0[1]) % 2 == 1) if M % 2 == 1 else (w0[0] % 2 == w0[1] % 2)
    dl = 0 if in_e else 1
    wpp = (w0[0] - w0[1] - dl * q0, w0[0] + w0[1] - dl * q0)
    cx, cy = wpp[0] / (2 * q0), wpp[1] / (2 * q0)
    R = (2 * M) ** 0.5 / (2 * q0)
    D = []
    for x in range(int(cx - R) - 2, int(cx + R) + 3):
        for y in range(int(cy - R) - 2, int(cy + R) + 3):
            zx, zy = 2 * q0 * x - wpp[0], 2 * q0 * y - wpp[1]
            if zx * zx + zy * zy == 2 * M:
                D.append((x, y))
    D.sort()
    return D, wpp


def sym_types(w0, q0):
    t = []
    if (w0[0] + w0[1]) % q0 == 0:
        t.append('a')
    if (w0[0] - w0[1]) % q0 == 0:
        t.append('b')
    if w0[0] % q0 == 0:
        t.append('c')
    if w0[1] % q0 == 0:
        t.append('d')
    return t


def check_symmetry(pts, w0, q0):
    """Verify each claimed reflection maps the point set to itself."""
    res = {}
    cx, cy = w0[0] / q0, w0[1] / q0
    S = set(pts)
    refl = {
        'a': lambda p: (int(round(2 * (cx + cy))) - p[1] - p[0] + p[1] - (int(round(2 * (cx + cy))) - p[0] - p[1]) + 0, 0),  # placeholder
    }
    # build reflections explicitly: axis through center, lattice-preserving
    # a: x+y = c, c=(w0x+w0y)/q0 in Z: rho(x,y) = (c-y, c-x)
    # b: x-y = c: rho(x,y) = (y+c, x-c)
    # c: x = cx in Z: rho(x,y) = (2cx-x, y)
    # d: y = cy in Z: rho(x,y) = (x, 2cy-y)
    maps = {}
    if (w0[0] + w0[1]) % q0 == 0:
        c = (w0[0] + w0[1]) // q0
        maps['a'] = lambda p: (c - p[1], c - p[0])
    if (w0[0] - w0[1]) % q0 == 0:
        c = (w0[0] - w0[1]) // q0
        maps['b'] = lambda p: (p[1] + c, p[0] - c)
    if w0[0] % q0 == 0:
        maps['c'] = lambda p: (2 * cx - p[0], p[1])
    if w0[1] % q0 == 0:
        maps['d'] = lambda p: (p[0], 2 * cy - p[1])
    for k, f in maps.items():
        ok = all(f(p) in S for p in pts)
        res[k] = ok
    return res


def main():
    cases = [
        (883745, 3), (576665, 3), (42025, 3), (84050, 3),
        (336200, 3), (638450, 3), (325, 3), (40885, 9),
    ]
    out = []
    for M, q0 in cases:
        for w in range(q0):
            for w2 in range(q0):
                w0 = (w, w2)
                import math
                if math.gcd(math.gcd(w0[0], w0[1]), q0) != 1:
                    continue
                pts = class_of(M, q0, w0)
                if len(pts) < 5:
                    continue
                n = ncut5(pts)
                d = ndiag_min(pts)
                s = 2 * n - 4 - d
                D, wpp = doubled_pts(M, q0, w0)
                nD = ncut5(D) if len(D) >= 5 else None
                ident = (s == 2 * (n - nD - 1)) if nD is not None else None
                st = sym_types(w0, q0)
                symok = check_symmetry(pts, w0, q0)
                out.append({
                    'M': M, 'q0': q0, 'w0': list(w0), 'size': len(pts),
                    'ncut5': n, 'ndiagMin': d, 'slack': s, 'dgap': d - n,
                    'doubledSize': len(D), 'nD': nD, 'identityOk': ident,
                    'symTypes': st, 'symVerified': symok,
                })
    with open(__file__.replace('scripts/verify_extremal.py', 'outputs/extremal-python.json'), 'w') as f:
        json.dump(out, f, indent=1)
    # summary
    for r in out:
        print(f"M={r['M']:7d} q0={r['q0']} w0={r['w0']} size={r['size']:2d} "
              f"n={r['ncut5']:3d} d={r['ndiagMin']:3d} slack={r['slack']:3d} "
              f"dgap={r['dgap']:4d} sym={r['symTypes']} ident={r['identityOk']}")


if __name__ == '__main__':
    main()
