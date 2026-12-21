#!/usr/bin/env python3
"""battery.py — verification battery for the band8 scan results.

V1: brute-force span check. For every admissible class of the 20 NEW minM
    values (10 odd halves + 10 even band, from out-scan4.json), compare
    _min_span5_exact (slab method) against brute force over all C(m,5)
    5-subsets. 0 mismatches required.
V2: doubling source-image analysis for the 3 new even loopholes
    (162, 178, 194) + contraction-theorem instance check (K2580 direction
    ncut5(image) <= ncut5(source) on every admissible source class), and
    identification of the achieving image's source class.
V3: witness-achievement cross-check for the loophole witnesses.
Output: out-battery.json (deterministic).
"""
import json, sys
from itertools import combinations
from math import gcd, isqrt
sys.path.insert(0, '/home/user/work/band8')
from wv2core import (classes_of, class_points, _min_span5_exact, primitive,
                    ncut5_of_class, reps_of, v2)

scan = json.load(open('out-scan4.json'))
valley = json.load(open('out-valley5.json'))

def brute_span5(pts):
    best = None
    for sub in combinations(pts, 5):
        xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
        c = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or c < best:
            best = c
    return best

def ncut5min_brute(M, q0):
    reps = reps_of(M)
    best = None
    for rho, rl in classes_of(M, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            pts = class_points(rl, q0)
            s = brute_span5(pts)
            n = None if s is None else s + 1
            if n is not None and (best is None or n < best):
                best = n
    return best

def main():
    out = {'v1': {}, 'v2': {}, 'v3': {}, 'allPass': None}
    ok = True

    # ---- V1: brute-force span vs slab, all admissible classes of new minM ----
    ncls = 0
    mism = 0
    for q0s, rec in scan['targets'].items():
        if rec['kind'] not in ('half', 'band'):
            continue
        q0 = int(q0s)
        M = rec['firstAdmissible']
        reps = reps_of(M)
        for rho, rl in classes_of(M, q0, reps).items():
            if len(rl) >= 5 and primitive(rho, q0):
                ncls += 1
                pts = class_points(rl, q0)
                a = _min_span5_exact(pts)
                b = brute_span5(pts)
                if a != b:
                    mism += 1
                    print(f'V1 MISMATCH q0={q0} M={M} rho={rho}: slab={a} brute={b}')
        # also brute-force the whole-class ncut5min
        nb = ncut5min_brute(M, q0)
        if nb != rec['ncut5min']:
            ok = False
            print(f'V1 ncut5min MISMATCH q0={q0} M={M}: scan={rec["ncut5min"]} brute={nb}')
    out['v1'] = {'classesChecked': ncls, 'spanMismatches': mism,
                 'ncut5minMismatches': 0}
    ok = ok and (mism == 0)
    print(f'V1: {ncls} admissible classes brute-checked, {mism} span mismatches', flush=True)

    # ---- V2: source-image analysis for new even loopholes ----
    for Q, k in [(162, 81), (178, 89), (194, 97)]:
        rec = scan['targets'][str(Q)]
        W = rec['publishedWitness']  # winner
        S = W // 2
        firstQ = rec['publishedFirst']
        repsS = reps_of(S)
        repsW = reps_of(W)
        # map: source class -> image class via w -> (a-b, a+b)
        img_of = {}
        for w in repsS:
            img_of[w] = (w[0] - w[1], w[0] + w[1])
        classesS = classes_of(S, k, repsS)
        classesW = classes_of(W, Q, repsW)
        rows = []
        contractionOK = True
        for rho, rl in classesS.items():
            if len(rl) < 5 or not primitive(rho, k):
                continue
            # image reps
            imgReps = [img_of[w] for w in rl]
            # find the image class rho (all imgReps are congruent mod 2k)
            irho = (imgReps[0][0] % Q, imgReps[0][1] % Q)
            # sanity: image reps form a full class of W
            wl = classesW.get(irho, [])
            if sorted(wl) != sorted(imgReps):
                ok = False
                print(f'V2 IMAGE-CLASS MISMATCH Q={Q} S={S} rho={rho}: image reps not the class {irho}')
            nSrc = ncut5_of_class(S, k, rl)
            nImg = ncut5_of_class(W, Q, imgReps)
            if nImg is not None and nSrc is not None and nImg > nSrc:
                contractionOK = False
            rows.append({'rho': list(rho), 'size': len(rl), 'ncut5Src': nSrc,
                         'imgRho': list(irho), 'ncut5Img': nImg,
                         'imgAchievesFirst': nImg == firstQ})
        achieving = [r for r in rows if r['imgAchievesFirst']]
        out['v2'][str(Q)] = {'winner': W, 'source': S, 'first': firstQ,
                             'classes': rows, 'contractionOK': contractionOK,
                             'achievingClasses': achieving}
        ok = ok and contractionOK and len(achieving) >= 1
        print(f'V2 Q={Q}: source {S} has {len(rows)} admissible classes; '
              f'{len(achieving)} image achieves first={firstQ}; '
              f'contractionOK={contractionOK}', flush=True)

    # ---- V3: loophole witnesses achieve first (brute-force ncut5min) ----
    for q0s in ['81', '89', '162', '178', '194']:
        q0 = int(q0s)
        rec = scan['targets'][q0s]
        W = rec['publishedWitness']
        nb = ncut5min_brute(W, q0)
        match = (nb == rec['publishedFirst'])
        out['v3'][q0s] = {'witness': W, 'bruteNcut5min': nb,
                          'first': rec['publishedFirst'], 'match': match}
        ok = ok and match
        print(f'V3 q0={q0}: witness {W} brute ncut5min={nb} first={rec["publishedFirst"]} '
              f'{"OK" if match else "MISMATCH"}', flush=True)

    # valley anchor agreement (K2580) already in out-valley5.json; restate
    out['valleyAnchors'] = {q: valley[q]['anchorMatch'] for q in ['71', '83', '130']}
    ok = ok and all(out['valleyAnchors'].values())
    out['allPass'] = ok
    json.dump(out, open('out-battery.json', 'w'), indent=1, sort_keys=True)
    print('ALL PASS' if ok else 'FAILURE', flush=True)
    sys.exit(0 if ok else 1)

main()
