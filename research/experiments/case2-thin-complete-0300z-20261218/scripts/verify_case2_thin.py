#!/usr/bin/env python3
"""verify_case2_thin.py — independent verification of ALL case-2 saturation
hits from scan_case2_thin.js (M <= 9e8, even q0, all t).

For every hit record (q0, m, t):
  - reconstruct a = Q*m + t*(m-1), b = Q*(m-1) - t*m  (Q = q0/2)
  - M = a^2 + b^2 must equal the recorded M and be <= BOUND
  - primitivity: gcd(a, b, q0) == 1
  - band: |t| <= Q is 'fat', else 'THIN'
  - enumerate the class points INDEPENDENTLY by scanning zx in [-isqrt(M),
    isqrt(M)] (no reuse of the Node column scan), P = ((zx+a)/q0, (zy+b)/q0)
  - ncut5 and ndiagMin by EXHAUSTIVE combinations(C(pts,5)) (independent of
    the Node windowed/branch-and-bound algorithm)
  - hit condition: len(pts) >= 5 and ncut5 == m+1 and ndiagMin == 2m-1
  - case-2 signature on the ncut5-argmin subset: bbox exactly m x (m-1)
    with SW=(0,0) and NE=(m,m-1) both in the subset

Also re-checks the completeness bookkeeping: every hit has M <= BOUND and
mirror pairs (t <-> -t, same M) are both present.
"""
import json, math, os, sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

def isqrt(n):
    return math.isqrt(n)

def main():
    stats = json.load(open(os.path.join(KIT, 'outputs', 'scan-case2-thin.json')))
    BOUND = stats['bound']
    hits = stats['hits']
    n_ok = 0
    fails = []
    sig_ok = 0
    for h in hits:
        q0, m, t, Mrec = h['q0'], h['m'], h['t'], h['M']
        Q = q0 // 2
        a = Q * m + t * (m - 1)
        b = Q * (m - 1) - t * m
        M = a * a + b * b
        ok = (M == Mrec and M <= BOUND and gcd(gcd(a, b), q0) == 1
              and (h['band'] == ('fat' if abs(t) <= Q else 'THIN'))
              and (M % 2 == 0) == (h['v2'] == 1))
        pts = []
        r = isqrt(M)
        for zx in range(-r, r + 1):
            rem = M - zx * zx
            if rem < 0:
                continue
            s = isqrt(rem)
            if s * s != rem:
                continue
            for zy in ((0,) if s == 0 else (s, -s)):
                if (zx + a) % q0 == 0 and (zy + b) % q0 == 0:
                    pts.append(((zx + a) // q0, (zy + b) // q0))
        ok = ok and len(pts) == h['size'] and len(pts) >= 5
        if not ok or len(pts) < 5:
            fails.append({'q0': q0, 'm': m, 't': t, 'reason': 'setup/size', 'len': len(pts)})
            continue
        bestN = None; bestNd = None; sig = False
        for sub in combinations(pts, 5):
            xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
            span = max(max(xs) - min(xs), max(ys) - min(ys)) + 1
            us = [p[0] - p[1] for p in sub]; vs = [p[0] + p[1] for p in sub]
            nd = max(max(us) - min(us), max(vs) - min(vs))
            if bestN is None or span < bestN:
                bestN = span
                sig = (max(xs) - min(xs) == m and max(ys) - min(ys) == m - 1
                       and (0, 0) in sub and (m, m - 1) in sub)
            elif span == bestN and not sig:
                if (max(xs) - min(xs) == m and max(ys) - min(ys) == m - 1
                        and (0, 0) in sub and (m, m - 1) in sub):
                    sig = True
            if bestNd is None or nd < bestNd:
                bestNd = nd
        ok = ok and bestN == h['n'] and bestNd == h['nd']
        ok = ok and bestN == m + 1 and bestNd == 2 * m - 1
        # case-2 signature: SOME ncut5-argmin 5-subset has the m x (m-1) bbox
        # with SW=(0,0) and NE=(m,m-1) both in it (argmin need not be unique)
        if ok:
            n_ok += 1
            if sig:
                sig_ok += 1
        else:
            fails.append({'q0': q0, 'm': m, 't': t, 'reason': 'metrics',
                          'n': bestN, 'nd': bestNd, 'expect': (m + 1, 2 * m - 1)})
    # mirror completeness
    from collections import defaultdict
    bym = defaultdict(set)
    for h in hits:
        bym[(h['q0'], h['m'], h['M'])].add(h['t'])
    unpaired = [k for k, v in bym.items() if v != {-min(v) - 0 if False else (-min(v))} and not (len(v) == 2 and sum(v) == 0)]
    out = {
        'hitsTotal': len(hits),
        'verified': n_ok,
        'fails': fails,
        'signatureOK': sig_ok,
        'mirrorPairsComplete': len(unpaired) == 0,
        'unpaired': unpaired[:5],
        'bound': BOUND,
    }
    print(json.dumps({k: (v if not isinstance(v, list) or len(v) < 6 else v[:6]) for k, v in out.items()}, ensure_ascii=False, indent=1))
    with open(os.path.join(KIT, 'outputs', 'verify-case2-thin.json'), 'w') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sys.exit(0 if (n_ok == len(hits) and not fails and sig_ok == len(hits) and not unpaired) else 1)

main()
