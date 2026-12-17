#!/usr/bin/env python3
"""Metric duality verification for the doubling map C -> (1+i)C/2.

Lemma (hand-proved, verified here):
  For source class point set P (denominator k, odd M) and image class at Q=2k,
  image points are exactly T/2 where T = {(x-y, x+y) : (x,y) in P}.
  For any 5-subset S: span(S) <= rotspan(S) <= 2*span(S), where
  rotspan(S) = max(delta(x-y), delta(x+y)) over S.
  Hence with s* = min span, rho* = min rotspan:
      s* <= rho* <= 2 s*   ==>
      (ncut5Src+1)/2 <= ncut5Img <= ncut5Src      [sandwich]
  Equality ncut5Img = ncut5Src  <=> rho* = 2 s* (corner-type optimal subset);
  ncut5Img = (ncut5Src+1)/2     <=> rho* = s* (axis-aligned optimal subset).

Checks:
  A. per-class sandwich over ALL admissible classes of the 17 odd sources
     (at minM) and the 3 winner sources (162/178/194).
  B. exact identity ncut5Img - 1 == rho*/2 by independent brute force on P.
  C. band inequality (first(k)+1)/2 <= first(2k) <= first(k) for 17 targets.
  D. equality-condition classification: report rotspan/span ratio of the
     optimal subsets.
"""
import json
from itertools import combinations
from math import gcd
from wv2core import (reps_of, classes_of, class_points, ncut5_of_class,
                     primitive, _min_span5_exact)

def brute_rotspan(pts):
    """min over 5-subsets of max(delta(x-y), delta(x+y)) - brute force."""
    best = None
    for S in combinations(pts, 5):
        xs = [p[0] - p[1] for p in S]
        ys = [p[0] + p[1] for p in S]
        r = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or r < best:
            best = r
    return best

def brute_span(pts):
    best = None
    for S in combinations(pts, 5):
        r = max(max(p[0] for p in S) - min(p[0] for p in S),
                max(p[1] for p in S) - min(p[1] for p in S))
        if best is None or r < best:
            best = r
    return best

def img_reps_of(rl):
    return [(w[0] - w[1], w[0] + w[1]) for w in rl]

def main():
    scan = json.load(open('out-scan4.json'))
    t = scan['targets']
    odd_sources = [65, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99]
    extra_sources = [(81, 89311625), (89, 65605465), (97, 92256025),
                      (65, 43995701)]  # winner/carrier sources

    nA = nAok = 0
    nB = nBok = 0
    rows = []
    for k in odd_sources:
        M = t[str(k)]['firstAdmissible']
        for (kk, MM) in [(k, M)] + [(kk, MM) for (kk, MM) in extra_sources if kk == k]:
            reps = reps_of(MM)
            Q = 2 * kk
            repsW = reps_of(2 * MM) if MM % 2 == 1 else None
            classesW = classes_of(2 * MM, Q, repsW) if repsW else {}
            for rho, rl in classes_of(MM, kk, reps).items():
                if len(rl) < 5 or not primitive(rho, kk):
                    continue
                pts = class_points(rl, kk)
                nSrc = ncut5_of_class(MM, kk, rl)
                ireps = img_reps_of(rl)
                irho = (ireps[0][0] % Q, ireps[0][1] % Q)
                wl = classesW.get(irho, [])
                assert sorted(wl) == sorted(ireps), f'image class mismatch {kk} {MM} {rho}'
                nImg = ncut5_of_class(2 * MM, Q, ireps)
                # A. sandwich
                okA = ((nSrc + 1) / 2) <= nImg <= nSrc
                nA += 1; nAok += okA
                # B. exact identity by independent brute force on source points
                rho_star = brute_rotspan(pts)
                okB = (nImg - 1) == rho_star // 2 and rho_star % 2 == 0
                nB += 1; nBok += okB
                s_star = brute_span(pts)
                rows.append({'k': kk, 'M': MM, 'rho': list(rho), 'size': len(rl),
                             'ncut5Src': nSrc, 'ncut5Img': nImg,
                             'sStar': s_star, 'rhoStar': rho_star,
                             'ratio': round(rho_star / s_star, 3) if s_star else None,
                             'okA': okA, 'okB': okB})
    # C. band inequality
    bandOK = []
    for k in odd_sources:
        Q = 2 * k
        fk = t[str(k)]['publishedFirst']
        fQ = t[str(Q)]['publishedFirst']
        bandOK.append({'k': k, 'first_k': fk, 'first_2k': fQ,
                       'ok': ((fk + 1) / 2) <= fQ <= fk})
    out = {
        'A': {'classes': nA, 'sandwichOK': nAok},
        'B': {'classes': nB, 'identityOK': nBok},
        'C': {'bandInequality': bandOK,
              'allOK': all(b['ok'] for b in bandOK)},
        'rows': rows,
        'allPass': (nA == nAok and nB == nBok and all(b['ok'] for b in bandOK)),
    }
    json.dump(out, open('out-duality.json', 'w'), indent=1)
    print(f"A sandwich: {nAok}/{nA}")
    print(f"B identity:  {nBok}/{nB}")
    print(f"C band:     {sum(1 for b in bandOK if b['ok'])}/{len(bandOK)}")
    print("allPass:", out['allPass'])
    # D. ratio distribution
    from collections import Counter
    c = Counter(r['ratio'] for r in rows)
    print("rotspan/span ratio of optimal subsets:", dict(sorted(c.items())))

if __name__ == '__main__':
    main()
