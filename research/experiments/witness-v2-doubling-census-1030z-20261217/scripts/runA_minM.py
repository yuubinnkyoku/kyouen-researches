#!/usr/bin/env python3
"""1030z driver part A: compute minM for the 24 census-missing denominators
(those without recorded witnessM in the published first tables), verify
minM machinery against published anchors, and check ncut5(minM)==first.

Output: work/outA-minM.json
"""
import json, sys, time
sys.path.insert(0, '/home/user/work')
from math import isqrt, gcd
from wv2core import reps_of, classes_of, class_points, _min_span5_exact, primitive, v2

MISSING = [3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 16, 17, 18, 19, 22, 26, 34, 62]
ANCHORS = {1: 5, 2: 10, 9: 27625, 11: 27625, 15: 571909, 21: 929305,
           25: 1623449, 46: 772850}  # published minM values (K2561 scans / small)

CAP = 2600000  # covers M*(62) <= 2101250 (0045z witness upper bound)

def full_reps(pairs):
    out = set()
    for (a, b) in pairs:
        for sa in ((a,) if a == 0 else (a, -a)):
            for sb in ((b,) if b == 0 else (b, -b)):
                out.add((sa, sb))
                if a != b:
                    out.add((sb, sa))
    return sorted(out)

def admissible_check(M, q0, reps):
    """return (ncut5min, n_classes_admissible) or (None, 0)."""
    best = None
    cnt = 0
    for rho, rl in classes_of(M, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            cnt += 1
            pts = class_points(rl, q0)
            s = _min_span5_exact(pts)
            if s is not None and (best is None or s + 1 < best):
                best = s + 1
    return best, cnt

def main():
    t0 = time.time()
    # shared pair enumeration
    buckets = {}
    R = isqrt(CAP)
    for a in range(0, R + 1):
        a2 = a * a
        if a2 > CAP:
            break
        bmax = isqrt(CAP - a2)
        for b in range(a, bmax + 1):
            M = a2 + b * b
            if M < 1:
                continue
            buckets.setdefault(M, []).append((a, b))
    Ms = sorted(buckets)
    print(f'enumerated {len(Ms)} sums-of-two-squares M <= {CAP} ({time.time()-t0:.1f}s)')

    targets = {}   # q0 -> minM (computed)
    unsolved = set(MISSING) | set(ANCHORS) - set(ANCHORS)  # only MISSING need solving
    anchor_check = {q: None for q in ANCHORS}  # first admissible M found (must equal published)
    anchor_qs = set(ANCHORS)
    nM = 0
    for M in Ms:
        nM += 1
        reps = full_reps(buckets[M]) if (unsolved or anchor_qs) else None
        if not reps:
            continue
        # anchors: record first admissible
        for q0 in sorted(anchor_qs):
            n, c = admissible_check(M, q0, reps)
            if c > 0:
                if anchor_check[q0] is None:
                    anchor_check[q0] = M
        anchor_qs = {q for q in anchor_qs if anchor_check[q] is None}
        # missing: solve
        still = set()
        for q0 in sorted(unsolved):
            n, c = admissible_check(M, q0, reps)
            if c > 0:
                targets[q0] = M
            else:
                still.add(q0)
        unsolved = still
        if not unsolved and not anchor_qs:
            break
    print(f'walked {nM} M values ({time.time()-t0:.1f}s)')

    # anchor verification
    anchor_res = {}
    for q, pub in sorted(ANCHORS.items()):
        got = anchor_check[q]
        anchor_res[q] = {'published': pub, 'computed': got, 'match': got == pub}
    print('anchors:', json.dumps(anchor_res))

    # ncut5(minM) == first check for the 19
    t80 = json.load(open('first-table-q0-1-80.json'))
    first = {r['q0']: r['first'] for r in t80['rows']}
    res = {}
    for q0 in MISSING:
        M = targets.get(q0)
        reps = full_reps(buckets[M])
        n, c = admissible_check(M, q0, reps)
        res[q0] = {'minM': M, 'ncut5min': n, 'first': first[q0],
                   'achievesFirst': n == first[q0],
                   'v2': v2(M), 'admissibleClasses': c}
        print(q0, res[q0])
    all_ok = all(r['achievesFirst'] for r in res.values()) and all(a['match'] for a in anchor_res.values())
    out = {'anchors': anchor_res, 'minM': {str(k): v for k, v in res.items()},
           'allChecksPass': all_ok, 'cap': CAP, 'walkedM': nM}
    json.dump(out, open('outA-minM.json', 'w'), indent=1, sort_keys=True)
    print('ALL CHECKS PASS' if all_ok else 'CHECK FAILURE')

main()
