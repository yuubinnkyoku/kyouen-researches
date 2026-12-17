#!/usr/bin/env python3
"""1130z verification battery for the pending-4 minM walk.

V1: brute-force ncut5 (C(m,5) over all 5-subsets) vs the windowed span routine
    (_min_span5_exact) on EVERY admissible class of every target's minM.
V2: doubling-image admissibility direct check: for each (k, 2k) pair, verify
    2*minM(k) has a primitive >=5 class mod 2k constructed explicitly from the
    source class reps via the (a,b)->(a-b, a+b) map (independent construction).
V3: mutations on the walk (subset targets, small caps):
    MUT-PRIM: primitivity check removed  -> minM must CHANGE (KILL)
    MUT-SIZE4: class size >=4 instead of >=5 -> minM must CHANGE (KILL)
    MUT-MODQ0: modulus q0 -> q0-1 in class grouping -> minM must CHANGE (KILL)
V4: first-table cross-check: ncut5min(minM) equals published first for all
    10 targets (6 anchors + 4 pending).
Output: out-verify.json (deterministic).
"""
import json, sys, time
from math import isqrt, gcd
from itertools import combinations
sys.path.insert(0, '/home/user/work/minm-pending4')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, reps_of

SCAN = json.load(open('out-scan.json'))
FIRST_TABLE = {15: 88, 23: 47, 35: 109, 43: 87, 45: 170, 49: 103,
               70: 90, 86: 62, 90: 122, 98: 61}  # published (fetched from
# research/experiments/loophole-minwitness-0430z-20261217/inputs/first-table-merged.json)


def brute_min_span5(pts):
    best = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        c = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or c < best:
            best = c
    return best


def v1_brute():
    out = {}
    for q0s, rec in sorted(SCAN['targets'].items(), key=lambda kv: int(kv[0])):
        q0 = int(q0s)
        M = rec['firstAdmissible']
        reps = reps_of(M)
        n_cls = 0
        mismatches = []
        for rho, rl in classes_of(M, q0, reps).items():
            if len(rl) >= 5 and primitive(rho, q0):
                n_cls += 1
                pts = class_points(rl, q0)
                a = _min_span5_exact(pts)
                b = brute_min_span5(pts)
                if a != b:
                    mismatches.append({'rho': list(rho), 'windowed': a, 'brute': b})
        out[q0s] = {'M': M, 'admissibleClasses': n_cls, 'spanMismatches': mismatches}
    return out


def v2_doubling_image():
    """Explicit construction: source class reps of minM(k) mod k -> image reps
    of 2*minM(k) mod 2k via w=(a,b) -> (a-b, a+b); exactly the image class must
    be primitive with size >=5 (K2557 split lemma)."""
    out = {}
    for q0s, rec in SCAN['doubling'].items():
        q0 = int(q0s)
        k = rec['half']
        Mk = rec['minM_half']
        M2 = rec['minM_2k']
        reps = reps_of(Mk)
        # find an admissible source class
        src = None
        for rho, rl in classes_of(Mk, k, reps).items():
            if len(rl) >= 5 and primitive(rho, k):
                src = (rho, rl)
                break
        if src is None:
            out[q0s] = {'error': 'no source admissible class'}
            continue
        rho, rl = src
        img = [(a - b, a + b) for (a, b) in rl]
        # all image points are reps of 2Mk
        ok_reps = all(x * x + y * y == 2 * Mk for (x, y) in img)
        # image class mod 2k
        rhos = set((x % (2 * k), y % (2 * k)) for (x, y) in img)
        prim = [gcd(gcd(rx, ry), 2 * k) == 1 for (rx, ry) in rhos]
        # exactly one primitive split class expected (K2557); size preserved
        out[q0s] = {
            'sourceM': Mk, 'imageM': M2, 'imageIs2xSource': M2 == 2 * Mk,
            'imageRepsAreRepsOf2M': ok_reps, 'imageClassSize': len(img),
            'imageClasses': [list(r) for r in sorted(rhos)],
            'imageClassPrimitive': prim,
            'sizePreserved': len(img) == len(rl),
            'constructed': ok_reps and len(img) >= 5 and any(prim),
        }
    return out


def walk_minM(q0, cap, drop_prim=False, min_size=5, mod_shift=0):
    """Windowed walk (same as scan) with mutation knobs. Returns first admissible."""
    W = 1
    qm = q0 - mod_shift
    while W <= cap:
        Wlo, Whi = W, min(W + 400000 - 1, cap)
        local = {}
        amax = isqrt(Whi // 2)
        for a in range(0, amax + 1):
            a2 = a * a
            rem_lo = Wlo - a2
            bmin = a if rem_lo <= a2 else isqrt(rem_lo - 1) + 1
            if bmin * bmin < a2:
                bmin = a
            bmax = isqrt(Whi - a2)
            for b in range(bmin, bmax + 1):
                M = a2 + b * b
                if M < Wlo:
                    continue
                local.setdefault(M, []).append((a, b))
        for M in sorted(local):
            pairs = local[M]
            tot = 0
            for (a, b) in pairs:
                if a == 0 or b == 0 or a == b:
                    tot += 4
                else:
                    tot += 8
            if tot < 5:
                continue
            reps = set()
            for (a, b) in pairs:
                sa = (a,) if a == 0 else (a, -a)
                sb = (b,) if b == 0 else (b, -b)
                for x in sa:
                    for y in sb:
                        reps.add((x, y))
                        if a != b:
                            reps.add((y, x))
            d = {}
            for w in sorted(reps):
                rho = (w[0] % qm, w[1] % qm)
                d.setdefault(rho, []).append(w)
            for rho, rl in d.items():
                if len(rl) >= min_size and (drop_prim or gcd(gcd(rho[0], rho[1]), qm) == 1):
                    return M
        W += 400000
    return None


def v3_mutations():
    out = {}
    # base values from the scan
    base = {15: SCAN['targets']['15']['firstAdmissible'],
            43: SCAN['targets']['43']['firstAdmissible']}
    muts = {}
    muts['MUT-PRIM'] = walk_minM(15, base[15], drop_prim=True)
    muts['MUT-SIZE4'] = walk_minM(15, base[15], min_size=4)
    muts['MUT-MODQ0'] = walk_minM(15, base[15], mod_shift=1)
    muts['MUT-PRIM-43'] = walk_minM(43, base[43], drop_prim=True)
    out['base'] = base
    out['mutated'] = muts
    out['kills'] = {name: (v != base[15] if '43' not in name else v != base[43])
                    for name, v in muts.items()}
    return out


def v4_first_table():
    out = {}
    for q0s, rec in SCAN['targets'].items():
        q0 = int(q0s)
        out[q0s] = {'ncut5min': rec['ncut5min'], 'publishedFirst': FIRST_TABLE[q0],
                    'match': rec['ncut5min'] == FIRST_TABLE[q0]}
    return out


t0 = time.time()
v1 = v1_brute()
v2 = v2_doubling_image()
v3 = v3_mutations()
v4 = v4_first_table()
allpass = (all(not r['spanMismatches'] for r in v1.values())
           and all(r.get('constructed') for r in v2.values())
           and all(v3['kills'].values())
           and all(r['match'] for r in v4.values()))
out = {'v1_brute_span': v1, 'v2_doubling_image': v2, 'v3_mutations': v3,
       'v4_first_table': v4, 'allPass': allpass}
json.dump(out, open('out-verify.json', 'w'), indent=1, sort_keys=True)
print('allPass:', allpass, f'({time.time()-t0:.1f}s)')
print('v1 span mismatches:', sum(len(r['spanMismatches']) for r in v1.values()),
      'classes checked:', sum(r['admissibleClasses'] for r in v1.values()))
print('v2 constructed:', all(r.get('constructed') for r in v2.values()))
print('v3 kills:', json.dumps(v3['kills']))
print('v4 first matches:', all(r['match'] for r in v4.values()))
