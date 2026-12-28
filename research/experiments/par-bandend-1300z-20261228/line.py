#!/usr/bin/env python3
r"""line.py - out-of-domain extension of the in-domain line laws (K3633 JD / E0 / E1).

Line decomposition: t = R - z.  f_t(X) = H(t, X, 0),  h_t(X) = H(t+1, X, 1).
In-domain (t+1 <= s): JD pairs (f_t,h_t) in {(0,0),(1,1),(2,0),(0,2)}, E0 (f=2 => t odd),
E1 (h=2 => t even) are proven (K3633).  Here we test the out-of-domain line o = t-s >= 0:

  JD-OD : pairs (f_t, h_t) stay inside the same 4-pair set for o >= 1
  PAR-OD: h_t ≡ f_t (mod 2) for o >= 1   (C-parity line form)
  E0-OD : f_t = 2  => t odd   for o >= 1   (this is exactly T2Z0: t = s+d)
  E1-OD : h_t = 2  => t even  for o >= 0
  TSI2-OD: value census of (H(t,B,2), f_{t-2}(B)) for o >= 1 - what replaces in-domain
           TSI at the h-row's B-option: equality / parity / other?
  CP-OD : C-parity H(R,X,z) ≡ H(R-1,X,z-1) (mod 2) for z=1..3, d=R-s >= 1 (out-of-domain)
Usage: python3 line.py [S_MAX] [O_MAX]
"""
import sys
from collections import Counter
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
O_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12

bad = Counter()
pairs_by_o = {}      # o -> Counter of (f,h)
tsi2 = Counter()     # (H(t,B,2) - relation) census for o >= 1
tsi2_eq = Counter()  # equality histogram
n_pairs = 0
n_z2 = 0

for s in range(1, S_MAX + 1):
    for X in partitions(s):
        for o in range(-1, O_MAX + 1):        # o = t - s ; -1 = in-domain control
            t = s + o
            if t < 0:
                continue
            f = H(t, X, 0)
            h = H(t + 1, X, 1)
            n_pairs += 1
            pairs_by_o.setdefault(o, Counter())[(f, h)] += 1
            if o >= 1:
                if (f, h) not in {(0, 0), (1, 1), (2, 0), (0, 2)}:
                    bad['JDOD'] += 1
                if (f + h) % 2 != 0:
                    bad['PAROD'] += 1
                if f == 2 and t % 2 != 1:
                    bad['E0OD'] += 1
                if h == 2 and t % 2 != 0:
                    bad['E1OD'] += 1
            elif o == 0:
                if h == 2 and t % 2 != 0:
                    bad['E1OD0'] += 1
                if (f, h) not in {(0, 0), (1, 1), (2, 0), (0, 2)}:
                    bad['JDOD0'] += 1
            # TSI2-OD: the h-row's B-option out-of-domain
            if o >= 1 and 1 in X:
                B = tuple(sorted([x for i, x in enumerate(X) if i != X.index(1)], reverse=True))
                v2 = H(t, B, 2) if B else 0
                # B empty: H(R,B=(),2): engine handles empty tuple? guard:
                if sum(B) == 0:
                    v2 = 0
                fb = H(t - 2, B, 0) if t - 2 >= 0 else 0
                n_z2 += 1
                tsi2_eq[(v2 == fb)] += 1
                tsi2[(v2, fb, (v2 + fb) % 2 == 0)] += 1
        # CP-OD: C-parity out-of-domain, z = 1..3
        for d in range(1, min(O_MAX, 10) + 1):
            R = s + d
            for z in range(1, 4):
                if R - 1 < 0:
                    continue
                if (H(R, X, z) + H(R - 1, X, z - 1)) % 2 != 0:
                    bad['CPOD'] += 1

print(f"line.py: S<={S_MAX} O<={O_MAX}, pairs checked: {n_pairs}, z2-options: {n_z2}")
print(f"  JD-OD  (o>=1 pairs in 4-set):   BAD={bad['JDOD']}")
print(f"  PAR-OD (h≡f mod 2, o>=1):      BAD={bad['PAROD']}")
print(f"  E0-OD  (f=2 => t odd, o>=1):   BAD={bad['E0OD']}   [= T2Z0]")
print(f"  E1-OD  (h=2 => t even, o>=0):  BAD={bad['E1OD'] + bad['E1OD0']}")
print(f"  JD-OD0 (o=0 pairs in 4-set):   BAD={bad['JDOD0']}")
print(f"  CP-OD  (C-parity o.o.d. z<=3): BAD={bad['CPOD']}")
print(f"  TSI2-OD equality census: {dict(tsi2_eq)}")
print(f"  TSI2-OD (v2, fb, same-parity) top: {tsi2.most_common(12)}")
for o in sorted(pairs_by_o):
    print(f"  o={o:3d}: {dict(pairs_by_o[o])}")
print("ALL BAD = 0" if sum(bad.values()) == 0 else f"FAILURES: {dict(bad)}")

# witnesses of the new out-of-domain pairs (2,1) and (1,2), and of CP/TSI2 failures
print("\nWitnesses (smallest) for new pairs and failures:")
seen = {}
for s in range(1, S_MAX + 1):
    for X in partitions(s):
        for o in range(0, O_MAX + 1):
            t = s + o
            f = H(t, X, 0); h = H(t + 1, X, 1)
            for key in [(f, h)]:
                if key in [(2, 1), (1, 2)] and ('pair', key) not in seen and len(seen) < 8:
                    seen[('pair', key)] = (s, X, t)
        for d in range(1, min(O_MAX, 10) + 1):
            R = s + d
            for z in range(1, 4):
                if (H(R, X, z) + H(R - 1, X, z - 1)) % 2 != 0 and ('cp', z) not in seen and len(seen) < 8:
                    seen[('cp', z)] = (s, X, R, z, H(R, X, z), H(R - 1, X, z - 1))
for k in sorted(seen, key=str):
    print(" ", k, "->", seen[k])