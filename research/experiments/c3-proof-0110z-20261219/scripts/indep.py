#!/usr/bin/env python3
"""indep.py — independent end-to-end check: random rational t, brute force vs piece-claim prediction."""
import json, random, time
from fractions import Fraction as Fr
from math import gcd
import c3core as C

BOUNDS = [1.342923050, 1.376381898, 1.467889807, 1.620965360, 1.732050808,
          1.851160755, 1.985011845, 2.414213562, 2.850106386,
          3.077683296, 3.275526241, 3.732050808, 4.827004502]
ALPHA, BETA = 1.342923050, 1.467889807
random.seed(20261219)
claims = json.load(open('c3run_report.json'))['claims']
claims = [([Fr(c) for c in w], [Fr(c) for c in d]) for (w, d) in claims]

def predict(m):
    fv = float(m)
    k = 0
    while k < len(BOUNDS) and fv > BOUNDS[k]: k += 1
    w, d = claims[k]
    return C.ev(w, m), C.ev(d, m), k

bad = 0; checked = 0
t0 = time.time()
results = []
for i in range(400):
    B = random.randint(2, 10**6)
    A = random.randint(B+1, min(10*B, 10**7))
    if gcd(A, B) != 1: continue
    m = Fr(A, B)
    W, D = C.brute_WD(m)
    pw, pd, k = predict(m)
    ok = (pw == W and pd == D)
    # gap behavior: failure iff t in (alpha, beta)
    in_ab = ALPHA < float(m) < BETA
    gap_ok = (D - W == 0) == in_ab
    checked += 1
    if not ok or not gap_ok:
        bad += 1
        results.append([str(m), k, W, D, pw, pd, in_ab])
print("checked=%d bad=%d  (%.1fs)" % (checked, bad, time.time()-t0))
json.dump({"checked": checked, "bad": bad, "examples": results[:10]},
          open('indep_check.json', 'w'), indent=1)
