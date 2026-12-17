#!/usr/bin/env python3
"""1130z verification battery part 2 (loophole doubling inheritance).

V1: brute-force ncut5 (C(m,5)) vs windowed span on EVERY admissible class of
    every scan2 target's minM.
V2: doubling-image explicit constructions and outcome checks:
    - 53 -> 106: image of minM(53) class is admissible mod 106 (primitive >=5),
      ncut5min == 84 > first(106)=83 (minM image FAILS)  [=> 106 loophole]
    - 63 -> 126: image of minM(63) class admissible mod 126,
      ncut5min == 150 > first(126)=124 (FAILS)          [=> 126 loophole]
    - 46 -> 92 NEGATIVE: 2*minM(46)=1545700 and 2*M*(46)=1582564 have NO
      primitive >=5 class mod 92 (doubling-image admissibility BREAKS for
      even source denominators; explains minM(92)=odd witness).
    - winner images: ncut5min(22952210, 106)==83, ncut5min(114203450, 126)==124,
      ncut5min(25456925, 92)==110 (all == published first).
    - M* images fail: ncut5min(22307090, 106) > 83; ncut5min(103285130, 126) > 124.
    - winner source classes admissible at source: (11476105, 53), (57101725, 63),
      with recorded ncut5min (non-optimal check vs source first).
V3: mutations on the scan2 walk (target 53, cap 10414625):
    MUT-PRIM (primitivity removed) and MUT-SIZE4 (>=4) must CHANGE minM.
V4: anchors: 7 published minM re-derived == published (both walks agree).
Output: out-verify2.json (deterministic).
"""
import json, sys, time
from math import isqrt, gcd
from itertools import combinations
sys.path.insert(0, '/home/user/work/minm-pending4')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, reps_of

SCAN2 = json.load(open('out-scan2.json'))
PUBLISHED_FIRST = {21: 82, 25: 89, 41: 86, 46: 36, 47: 95, 53: 107, 63: 190,
                   78: 94, 82: 66, 92: 110, 106: 83, 126: 124}


def brute_min_span5(pts):
    best = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        c = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or c < best:
            best = c
    return best


def ncut5min_and_classes(M, q0):
    reps = reps_of(M)
    adm = []
    best = None
    for rho, rl in classes_of(M, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            pts = class_points(rl, q0)
            s = _min_span5_exact(pts)
            n = None if s is None else s + 1
            adm.append((rho, len(rl), n))
            if n is not None and (best is None or n < best):
                best = n
    return best, adm


def v1_brute():
    out = {}
    for q0s, rec in sorted(SCAN2['targets'].items(), key=lambda kv: int(kv[0])):
        M = rec['firstAdmissible']
        if M is None:
            continue
        q0 = int(q0s)
        reps = reps_of(M)
        n_cls = 0
        mism = 0
        for rho, rl in classes_of(M, q0, reps).items():
            if len(rl) >= 5 and primitive(rho, q0):
                n_cls += 1
                pts = class_points(rl, q0)
                if _min_span5_exact(pts) != brute_min_span5(pts):
                    mism += 1
        out[q0s] = {'M': M, 'admissibleClasses': n_cls, 'spanMismatches': mism}
    return out


def v2_doubling():
    out = {}
    # 53 -> 106 (minM image)
    M53 = SCAN2['targets']['53']['firstAdmissible']
    img = [(a - b, a + b) for (a, b) in reps_of(M53)]
    ok_reps = all(x * x + y * y == 2 * M53 for (x, y) in img)
    n106, adm106 = ncut5min_and_classes(2 * M53, 106)
    out['53to106'] = {'sourceM': M53, 'imageM': 2 * M53,
                      'imageRepsOK': ok_reps,
                      'imageAdmissibleMod106': len(adm106) > 0,
                      'imageNcut5min': n106, 'first106': 83,
                      'imageFailsFirst': n106 > 83}
    # 63 -> 126 (minM image)
    M63 = SCAN2['targets']['63']['firstAdmissible']
    img = [(a - b, a + b) for (a, b) in reps_of(M63)]
    ok_reps = all(x * x + y * y == 2 * M63 for (x, y) in img)
    n126, adm126 = ncut5min_and_classes(2 * M63, 126)
    out['63to126'] = {'sourceM': M63, 'imageM': 2 * M63,
                      'imageRepsOK': ok_reps,
                      'imageAdmissibleMod126': len(adm126) > 0,
                      'imageNcut5min': n126, 'first126': 124,
                      'imageFailsFirst': n126 > 124}
    # 46 -> 92 NEGATIVE (both 2*minM(46) and 2*M*(46))
    for name, M46 in [('2xMinM46', 2 * 772850), ('2xMstar46', 2 * 791282)]:
        n92, adm92 = ncut5min_and_classes(M46, 92)
        out[name] = {'M': M46, 'admissibleClassesMod92': len(adm92),
                     'noAdmissibleClass': len(adm92) == 0}
    # winner images achieve first
    for name, (M, q0, first) in {
        'winner106': (22952210, 106, 83),
        'winner126': (114203450, 126, 124),
        'winner92': (25456925, 92, 110),
        'MstarImage106': (2 * 11153545, 106, 83),
        'MstarImage126': (2 * 51642565, 126, 124),
    }.items():
        n, adm = ncut5min_and_classes(M, q0)
        out[name] = {'M': M, 'q0': q0, 'ncut5min': n, 'first': first,
                     'admissibleClasses': len(adm),
                     'achievesFirst': n == first}
    # winner source classes admissible at source + their ncut5
    for name, (M, q0, first) in {
        'winnerSource53': (11476105, 53, 107),
        'winnerSource63': (57101725, 63, 190),
    }.items():
        n, adm = ncut5min_and_classes(M, q0)
        out[name] = {'M': M, 'q0': q0, 'ncut5min': n, 'sourceFirst': first,
                     'admissibleClasses': len(adm),
                     'nonOptimalAtSource': n is None or n > first}
    return out


def walk_minM(q0, cap, drop_prim=False, min_size=5):
    W = 1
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
                rho = (w[0] % q0, w[1] % q0)
                d.setdefault(rho, []).append(w)
            for rho, rl in d.items():
                if len(rl) >= min_size and (drop_prim or gcd(gcd(rho[0], rho[1]), q0) == 1):
                    return M
        W += 400000
    return None


def v3_mutations():
    base53 = SCAN2['targets']['53']['firstAdmissible']
    mut = {
        'MUT-PRIM-53': walk_minM(53, base53, drop_prim=True),
        'MUT-SIZE4-53': walk_minM(53, base53, min_size=4),
    }
    return {'base53': base53, 'mutated': mut,
            'kills': {k: (v != base53) for k, v in mut.items()}}


def v4_anchors():
    out = {}
    published = {21: 929305, 25: 1623449, 41: 3788705, 46: 772850,
                 47: 5784025, 78: 16492010, 82: 7577410}
    for q, pm in published.items():
        got = SCAN2['targets'][str(q)]['firstAdmissible']
        out[str(q)] = {'published': pm, 'walked': got, 'match': got == pm}
    return out


t0 = time.time()
v1 = v1_brute()
v2 = v2_doubling()
v3 = v3_mutations()
v4 = v4_anchors()
allpass = (all(r['spanMismatches'] == 0 for r in v1.values())
           and v2['53to106']['imageAdmissibleMod106'] and v2['53to106']['imageFailsFirst']
           and v2['63to126']['imageAdmissibleMod126'] and v2['63to126']['imageFailsFirst']
           and v2['2xMinM46']['noAdmissibleClass'] and v2['2xMstar46']['noAdmissibleClass']
           and v2['winner106']['achievesFirst'] and v2['winner126']['achievesFirst']
           and v2['winner92']['achievesFirst']
           and not v2['MstarImage106']['achievesFirst']
           and not v2['MstarImage126']['achievesFirst']
           and all(v3['kills'].values())
           and all(r['match'] for r in v4.values()))
out = {'v1_brute_span': v1, 'v2_doubling': v2, 'v3_mutations': v3,
       'v4_anchors': v4, 'allPass': allpass}
json.dump(out, open('out-verify2.json', 'w'), indent=1, sort_keys=True)
print('allPass:', allpass, f'({time.time()-t0:.1f}s)')
print('v1 classes:', sum(r['admissibleClasses'] for r in v1.values()),
      'mismatches:', sum(r['spanMismatches'] for r in v1.values()))
for k in ['53to106', '63to126', '2xMinM46', '2xMstar46', 'winner106',
          'winner126', 'winner92', 'MstarImage106', 'MstarImage126',
          'winnerSource53', 'winnerSource63']:
    print(k, json.dumps(v2[k]))
print('v3 kills:', json.dumps(v3['kills']))
print('v4 anchors:', all(r['match'] for r in v4.values()))
