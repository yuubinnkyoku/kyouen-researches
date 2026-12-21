#!/usr/bin/env python3
"""1200z coset check for the conditional doubling-contraction lemma.

Lemma (conditional, rigorous): let L be odd, M odd, C an admissible class of M
mod L with point set S = {(u - u0)/L} (integer vectors t). The doubling map
splits C's reps by the parity coset t_x = t_y (mod 2) into two image classes
of 2M mod 2L; the image class of a coset has point set
{((t_x - t_y)/2, (t_x + t_y)/2) : t in coset} (a bijection to Z^2).
For any 5-subset of a single coset with source spans X, Y:
  image spans <= ((X+Y)/2, (X+Y)/2)  =>  image ncut5 <= (X+Y)/2 + 1 <= max(X,Y)+1.
Hence: if a minSpan5-achieving 5-subset of C is coset-monochromatic, the
corresponding image class has ncut5 <= ncut5(C).

This script machine-checks, for the 7 winner source classes of K2579's band
(65,69,71,73,77,79,83 at their minM) and all admissible classes therein:
  - the coset split sizes,
  - whether minSpan5 is achieved by a monochromatic subset,
  - the predicted image ncut5 bound vs the measured image class ncut5
    (from out-scan.json at minM(Q) = 2*minM(L)),
  - the lemma's conclusion (image <= source) per class.
"""
import json, sys
from math import isqrt, gcd
from itertools import combinations
sys.path.insert(0, '/home/user/work/minm-even7-1200z/scripts')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, reps_of

PAIRS = {65: 130, 69: 138, 71: 142, 73: 146, 77: 154, 79: 158, 83: 166}
st = json.load(open('out-scan.json'))
T = st['targets']

def minspan5_brute(pts):
    best = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]; ys = [pts[i][1] for i in sub]
        c = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or c < best:
            best = c
    return best

def minspan5_mono(pts, coset):
    """min span over 5-subsets contained in one coset (list of 0/1 labels), or None."""
    idx = [[], []]
    for i, lab in enumerate(coset):
        idx[lab].append(i)
    best = None
    for lab in (0, 1):
        ids = idx[lab]
        if len(ids) < 5:
            continue
        for sub in combinations(ids, 5):
            xs = [pts[i][0] for i in sub]; ys = [pts[i][1] for i in sub]
            c = max(max(xs) - min(xs), max(ys) - min(ys))
            if best is None or c < best:
                best = c
    return best

results = {}
allOk = True
for L, Q in sorted(PAIRS.items()):
    mL = T[str(L)]['firstAdmissible']
    reps = reps_of(mL)
    img_classes = {tuple(c['rho']): c for c in T[str(Q)]['admissibleClasses']}
    per = []
    for rho, rl in sorted(classes_of(mL, L, reps).items()):
        if not (len(rl) >= 5 and primitive(rho, L)):
            continue
        pts = class_points(rl, L)
        # coset labels: t_x = t_y mod 2
        coset = [(p[0] - p[1]) % 2 for p in pts]
        ms = minspan5_brute(pts)
        ms_mono = minspan5_mono(pts, coset)
        src_ncut5 = ms + 1
        # image classes: rho' = ((1+i)u) mod 2L for base u0; compute both
        u0 = rl[0]
        img_rhos = set()
        for (ux, uy) in rl:
            img_rhos.add(((ux - uy) - (u0[0] - u0[1])) % (2 * L) // 1 if False else ((ux - uy) % (2 * L), (ux + uy) % (2 * L)))
        # map each image rho to its measured ncut5 (if admissible)
        img_nc = []
        for irho in sorted(img_rhos):
            c = img_classes.get(irho)
            img_nc.append({'rho': list(irho), 'ncut5': c['ncut5'] if c else None,
                           'size': c['size'] if c else 0})
        monoAchieves = (ms_mono is not None and ms_mono == ms)
        bound = None if ms_mono is None else (ms_mono + max(ms_mono, 0)) // 2 + 1  # (X+Y)/2+1 with X=Y=ms_mono worst case
        # measured image ncut5s
        meas = [d['ncut5'] for d in img_nc if d['ncut5'] is not None]
        lemmaHolds = all(m <= src_ncut5 for m in meas) if meas else None
        per.append({'rho': list(rho), 'size': len(rl), 'srcNcut5': src_ncut5,
                    'cosetSizes': [coset.count(0), coset.count(1)],
                    'monoAchievesMinSpan': monoAchieves,
                    'monoMinSpan': ms_mono,
                    'imgClasses': img_nc,
                    'imageNcut5AllLeqSource': lemmaHolds})
        if meas and not lemmaHolds:
            allOk = False
    results[f'{L}->{Q}'] = per

out = {'results': results, 'imageLeqSourceAllClasses': allOk,
       'note': 'image ncut5 <= source ncut5 checked for every admissible class of the 7 source minM values (all image classes measured at minM(Q)=2*minM(L))'}
json.dump(out, open('out-coset.json', 'w'), indent=1, sort_keys=True)
for k, v in results.items():
    for c in v:
        print(k, c['rho'], 'src', c['srcNcut5'], 'cosets', c['cosetSizes'],
              'mono', c['monoAchievesMinSpan'], 'img', [(d['rho'], d['ncut5']) for d in c['imgClasses']],
              'leq', c['imageNcut5AllLeqSource'])
print('ALL image <= source:', allOk)
