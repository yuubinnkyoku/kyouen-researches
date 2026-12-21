#!/usr/bin/env python3
"""k6check.py — Corollary Tka structure check at k=6 (K2649's k-general rung
parameterization, here verified for the k=6 class family m = p^6 u).

For every prime p <= 1000 with p = 1 mod 4 (80 primes) and u in {1, 3}:
  1. |B(m)| = 26 exactly (integer_points, exact enumeration of the lattice);
  2. the actual point set EQUALS the u-scaled k=6 model point set
     (x_r^s, H_r^s polynomials of k6core evaluated at (A, B));
  3. rung structure: exactly 7 rungs; rung 0 has 2 points (0, +-H0),
     rungs 1..6 have 4 points (+-x_r, +-H_r) each;
  4. rung values match the class representatives
     z_j = p^j (c - d i)^(6-j),  j = 0..6,  c = A^2-B^2, d = 2AB
     (equivalently z_j = (A+iB)^j (A-iB)^(12-j); both forms checked):
     rung r = 6-j carries |x| = |Im z_j| * u, |y| = |Re z_j| * u.

Deterministic. Output: k6check-log.txt.
"""
import sys
from math import isqrt
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from k6core import integer_points, find_AB, PX, PY, NPTS, ev_scaled, cipow

def primes_1mod4(limit):
    ps = []
    sieve = [True] * (limit + 1)
    for n in range(2, limit + 1):
        if sieve[n]:
            if n % 4 == 1: ps.append(n)
            for m in range(n * n, limit + 1, n): sieve[m] = False
    return ps

ps = primes_1mod4(1000)
print(f"primes 1 mod 4 up to 1000: {len(ps)}")
assert len(ps) == 80

ok = 0; bad = 0
for p in ps:
    for u in (1, 3):
        AB = find_AB(p)
        assert AB is not None, p
        A, B = AB
        pts = integer_points(A, B, u)
        # 1. point count
        if len(pts) != NPTS:
            print(f"p={p} u={u}: BAD point count {len(pts)}"); bad += 1; continue
        # 2. full set equality with the model
        modpts = set((ev_scaled(PX[i], A, B) * u, ev_scaled(PY[i], A, B) * u) for i in range(NPTS))
        if modpts != set(pts):
            print(f"p={p} u={u}: BAD set equality"); bad += 1; continue
        # 3+4. rung structure and z_j values
        c, d = A * A - B * B, 2 * A * B
        good = True
        xs_zero = [q for q in pts if q[0] == 0]
        if len(xs_zero) != 2 or xs_zero[0][0] != 0 or xs_zero[1][0] != 0 \
           or xs_zero[0][1] != -xs_zero[1][1]:
            print(f"p={p} u={u}: BAD rung 0"); good = False
        rung_sizes = {}
        for j in range(7):
            r = 6 - j
            # form 1: (A+iB)^j (A-iB)^(12-j)
            w1 = cipow((A, B), j); w2 = cipow((A, -B), 12 - j)
            re1 = w1[0] * w2[0] - w1[1] * w2[1]
            im1 = w1[0] * w2[1] + w1[1] * w2[0]
            # form 2: p^j (c - d i)^(6-j)
            w3 = cipow((c, -d), 6 - j)
            re2 = (p ** j) * w3[0]; im2 = (p ** j) * w3[1]
            if (re1, im1) != (re2, im2):
                print(f"p={p} u={u}: BAD z_j form equivalence j={j}"); good = False; break
            re, im = re1 * u, im1 * u
            if r == 0:
                if im != 0 or (0, re) not in pts or (0, -re) not in pts:
                    print(f"p={p} u={u}: BAD rung 0 z_6"); good = False; break
            else:
                mem = [q for q in pts if abs(q[0]) == abs(im)]
                if len(mem) != 4 or any(abs(q[1]) != abs(re) for q in mem):
                    print(f"p={p} u={u}: BAD rung {r} (j={j}) members={len(mem)}"); good = False; break
                rung_sizes[r] = len(mem)
        if good and sorted(rung_sizes) == [1, 2, 3, 4, 5, 6] and all(v == 4 for v in rung_sizes.values()):
            ok += 1
        else:
            if good: print(f"p={p} u={u}: BAD rung census {rung_sizes}")
            bad += 1

print(f"cases: {ok} ok, {bad} bad (of {2 * len(ps)})")
assert bad == 0
print("K6CHECK OK")
