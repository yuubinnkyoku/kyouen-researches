#!/usr/bin/env python3
"""k5mod8.py — mod 8 / mod 16 structure of k=5 failures (K2623 support).

Structural fact (conditional on conjecture C5's failure structure):
  W = 2*max(x3, x5) (interval 1) or 2*max(x5, -x4) (interval 2), with
  x3 = 2AB|3A^4-10A^2B^2+3B^4|*p^2*u, x5 = 2AB|5A^8-60A^6B^2+126A^4B^4
  -60A^2B^6+5B^8|*u both == 0 mod 4 (2AB factor, remaining factors odd
  for opposite-parity A,B), and -x4 = -8AB|c||A^4-6A^2B^2+B^4|*p*u == 0
  mod 8. Hence W == 0 mod 8 on every failure (K2623 necessary condition,
  structural for the m = p^5 u family given C5). mod 16 depends on the
  2-adic valuation of 2AB and the switch sigma_2 (max = x5 vs -x4), so
  the mod-16 strengthening fails in general.

Empirical check here: all Farey-grid failures (both sweeps of k5farey),
split by parity of (A,B):
  - opposite parity: closed-form integer points (x == 0 mod 4 family),
    exact brute W, tally W mod 8 / mod 16 (also split by p = A^2+B^2
    prime, i.e. actual game units with u = 1).
  - both odd: x-coords are 2 mod 4 (outside B(m)); counted only to
    reconcile with the 27 Farey failures of k5farey.py.

All arithmetic exact. Deterministic.
"""
import sys, json
from fractions import Fraction as Fr
from collections import Counter
from math import gcd, isqrt
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from k5core import brute_int

with open(__file__.rsplit('/', 1)[0] + '/k5bounds-zones.json') as f:
    _z = json.load(f)
Z = {k: (Fr(v[0]), Fr(v[1])) for k, v in _z.items()}

def in_failure(t):
    return (Z['a1'][1] < t < Z['b1'][0]) or (Z['a2'][1] < t < Z['b2'][0])

def is_prime(n):
    for q in range(2, isqrt(n) + 1):
        if n % q == 0:
            return False
    return n >= 2

def closed_form_pts(A, B, u):
    p = A*A + B*B; c = A*A - B*B
    A2, B2, A4, B4 = A*A, B*B, A**4, B**4
    s46  = A4 - 6*A2*B2 + B4
    s414 = A4 - 14*A2*B2 + B4
    o28  = A**8 - 28*A**6*B2 + 70*A4*B4 - 28*A2*B**6 + B**8
    o44  = A**8 - 44*A**6*B2 + 166*A4*B4 - 44*A2*B**6 + B**8
    x5q  = 5*A**8 - 60*A**6*B2 + 126*A4*B4 - 60*A2*B**6 + 5*B**8
    vals = [(0, p**5),
            (2*A*B*p**4, c*p**4),
            (4*A*B*c*p**3, abs(s46)*p**3),
            (2*A*B*abs(3*A4-10*A2*B2+3*B4)*p**2, abs(c*s414)*p**2),
            (8*A*B*abs(c)*abs(s46)*p, abs(o28)*p),
            (2*A*B*abs(x5q), abs(c*o44))]
    pts = set()
    for (x, H) in vals:
        if x == 0:
            pts.add((0, u*H)); pts.add((0, -u*H))
        else:
            for sx in (1, -1):
                for sy in (1, -1):
                    pts.add((sx*u*x, sy*u*H))
    return sorted(pts)

def main():
    fails = []
    for (bmax, tlo, thi) in ((24, 1, 8), (12, 8, 30)):
        for B in range(1, bmax + 1):
            for A in range(B + 1, thi*B + 1):
                if gcd(A, B) != 1:
                    continue
                t = Fr(A, B)
                if tlo < t <= thi and in_failure(t):
                    fails.append((A, B))
    opp = [(A, B) for (A, B) in fails if (A - B) % 2 == 1]
    odd = [(A, B) for (A, B) in fails if (A - B) % 2 == 0]
    print(f"Farey failures total {len(fails)}: opposite-parity {len(opp)}, "
          f"both-odd {len(odd)} (both-odd pairs give x = 2 mod 4, outside B(m))")
    m8 = Counter(); m16 = Counter(); m8p = Counter(); m16p = Counter()
    for (A, B) in opp:
        pr = is_prime(A*A + B*B)
        pts = closed_form_pts(A, B, 1)
        assert len(pts) == 22
        assert all(x % 4 == 0 for (x, y) in pts), (A, B)
        W, D = brute_int(pts)
        assert W == D, (A, B)
        m8[W % 8] += 1; m16[W % 16] += 1
        if pr:
            m8p[W % 8] += 1; m16p[W % 16] += 1
    print(f"opposite-parity failures: W mod 8 {dict(m8)} (all zero: {set(m8)=={0}}), "
          f"W mod 16 {dict(m16)}")
    print(f"  with p = A^2+B^2 prime ({sum(m8p.values())} units): "
          f"W mod 8 {dict(m8p)}, W mod 16 {dict(m16p)}")
    ok = (set(m8) == {0})
    print("K5MOD8", "OK" if ok else "FAIL")

if __name__ == "__main__":
    main()
