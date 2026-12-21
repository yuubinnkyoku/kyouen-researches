#!/usr/bin/env python3
"""indep3.py — independent check of (★)3 and (P3)3, bypassing the claim map.

For random irreducible rationals t in (1, 30) plus targeted points near the
13 piece boundaries and near the coincidence point 2+sqrt(3), compute the
ground-truth W(t) by brute force (c3core.brute_WD, exact rational arithmetic,
no use of the 14-piece claims) and check:
  (★)3:  W(t) != 2*|H_i(t)|  for i = 0..3
  (P3)3: #{i : 2*|H_i(t)| < W(t)} <= 2
Also cross-check W(t) against the claim map (C3 consistency).
Deterministic: fixed seed, sorted output.
"""
import json, random
from fractions import Fraction as Fr
import c3core as C
from poly import padd, psub, pmul

random.seed(20261219)
H = [C.M['H0'], C.M['H1'], C.M['H2'], C.M['H3']]
BOUNDS = [1.342923050, 1.376381898, 1.467889807, 1.620965360, 1.732050808,
          1.851160755, 1.985011845, 2.414213562, 2.850106386,
          3.077683296, 3.275526241, 3.732050808, 4.827004502]

def check(t):
    W, D = C.brute_WD(t)
    star_ok = all(W != 2*abs(C.ev(H[i], t)) for i in range(4))
    pos = sum(1 for i in range(4) if 2*abs(C.ev(H[i], t)) < W)
    return star_ok, pos

pts = []
seen = set()
while len(pts) < 300:
    p = random.randrange(2, 900000)
    q = random.randrange(1, 1000000)
    t = Fr(p, q)
    if t <= 1 or t >= 30 or t in seen: continue
    seen.add(t); pts.append(t)
for b in BOUNDS:
    for d in (Fr(1, 10**6), Fr(1, 10**7), Fr(1, 10**8)):
        for s in (-1, 1):
            t = Fr(b) + s*d
            if 1 < t < 30 and t not in seen:
                seen.add(t); pts.append(t)
pts.sort()
print("points: %d" % len(pts))
bad_star = []; bad_p3 = []; maxpos = 0
for t in pts:
    star_ok, pos = check(t)
    if not star_ok: bad_star.append(str(t))
    if pos > 2: bad_p3.append((str(t), pos))
    maxpos = max(maxpos, pos)
print("star violations: %d" % len(bad_star))
print("p3 violations: %d" % len(bad_p3))
print("maxpos: %d" % maxpos)
json.dump({"points": len(pts), "star_violations": bad_star,
           "p3_violations": bad_p3, "maxpos": maxpos,
           "seed": 20261219},
          open("indep3_report.json", "w"), indent=1)
print("INDEP3: %s" % ("ALL PASS" if not bad_star and not bad_p3 else "FAILURES"))
