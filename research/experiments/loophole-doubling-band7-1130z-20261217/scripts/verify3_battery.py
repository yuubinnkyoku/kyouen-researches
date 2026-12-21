#!/usr/bin/env python3
"""1130z fast-lane verification battery for the band-7 scan (scan3).

V0: walkedM cross-check: xcheck3 walkedM == independent sieve total
    (out-sieve.json; also records the pre-reset bookkeeping discrepancy).
V1: brute-force ncut5 (C(m,5) over all 5-subsets) vs the windowed span routine
    (_min_span5_exact) on EVERY admissible class of every target's minM
    (88 classes across 14 targets).
V2: doubling-image constructions with ncut5 achievement:
    - minM image: for each (k, 2k) pair, the (a,b)->(a-b, a+b) images of ALL
      admissible classes of minM(k), each gathered as the FULL image class
      mod 2k (image reps + extra reps of 2M in that class); the MINIMUM over
      classes must equal the recorded value: 71->142: 85, 83->166: 106
      (via THIRD classes, source ncut5 173 > argmin 167: same winner type as
      53->106 and 63->126), 69->138: 113, 73->146: 88, 77->154: 130,
      79->158: 91 (winners), 65->130: 131 (LOSES to first 124).
    - witness achievement: the published witness M of a loophole source
      itself achieves first(q0): ncut5min(28404025, 71) = 143,
      ncut5min(62538325, 83) = 166.
    - 130 winner source: at (43995701, 65) ncut5min over admissible classes
      = 196 (non-optimal at source), and its image class at (87991402, 130)
      achieves 124 = first(130); also ncut5min(87991402, 130) = 124.
    NOTE (own-record disclosure): the pre-reset session log line
    "witness71->143 / witness83->166" is reproduced under this witness-
    achievement semantics; a doubling-IMAGE semantics for those two lines
    (image class ncut5 = 143/166) is FALSE in the rebuild: the image classes
    achieve 94 (at 56808050 mod 142) and 134 (at 125076650 mod 166), and the
    (a-b, a+b) map is a 45-degree rotation, which does NOT preserve the
    axis-aligned span metric (only concyclicity).
V3: mutations on q0=71 (KILL expected, i.e. minM must change):
    MUT-PRIM-71: primitivity removed  -> 25205
    MUT-SIZE4-71: class size >=4       -> 1456985
V4: first-table consistency: for non-loophole targets ncut5min == published
    first; for loopholes ncut5min > first and firstAdmissible < witness.
V5: published-minM anchors re-derived with wv2core.min_m_fast (13 anchors,
    all <= 2.2e6, from the 1030z kit outA-minM.json published values).
Output: out-verify3.json (deterministic).
"""
import json, sys, time
from math import isqrt, gcd
from itertools import combinations
sys.path.insert(0, '/home/user/work/minm-pending4')
from wv2core import (classes_of, class_points, _min_span5_exact, primitive,
                     reps_of, ncut5_of_class, min_m_fast)

SCAN = json.load(open('out-scan3.json'))
XC = json.load(open('out-xcheck3-node.json'))
SIEVE = json.load(open('out-sieve.json'))

# published anchors (research/experiments/witness-v2-doubling-census-1030z-20261217/outputs/outA-minM.json)
ANCHORS = {1: 5, 2: 10, 3: 325, 5: 2873, 9: 27625, 11: 27625, 13: 61625,
           15: 571909, 19: 160225, 21: 929305, 25: 1623449, 46: 772850, 62: 2101250}


def brute_min_span5(pts):
    best = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]
        ys = [pts[i][1] for i in sub]
        c = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or c < best:
            best = c
    return best


def v0_walkedm():
    return {'xcheckWalkedM': XC['walkedM'], 'sieveTotal': SIEVE['total'],
            'match': XC['walkedM'] == SIEVE['total'],
            'preResetRecorded': 19444516,
            'preResetRecordedIsBookkeepingError': SIEVE['total'] == 19226085}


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


def admissible_classes_full(M, q0):
    reps = reps_of(M)
    return [(rho, rl) for rho, rl in classes_of(M, q0, reps).items()
            if len(rl) >= 5 and primitive(rho, q0)]


def argmin_class(M, q0):
    best = None
    for rho, rl in admissible_classes_full(M, q0):
        n = ncut5_of_class(M, q0, rl)
        if n is not None and (best is None or n < best[0]):
            best = (n, rho, rl)
    return best


def image_ncut5(srcM, k, src_rl):
    """Image of source class reps under (a,b)->(a-b, a+b) at (2*srcM, 2k).
    Image reps split into classes mod 2k (K2557); return min ncut5 over the
    primitive image classes, each gathered as the FULL class (extras incl.),
    plus per-split detail."""
    Q = 2 * k
    M2 = 2 * srcM
    img = [(a - b, a + b) for (a, b) in src_rl]
    assert all(x * x + y * y == M2 for (x, y) in img), 'image reps not reps of 2M'
    reps2 = reps_of(M2)
    # group image reps by class mod 2k
    img_classes = {}
    for w in img:
        img_classes.setdefault((w[0] % Q, w[1] % Q), []).append(w)
    detail = []
    best = None
    for rho_img, ireps in sorted(img_classes.items()):
        if not primitive(rho_img, Q):
            detail.append({'rho': list(rho_img), 'primitive': False, 'imageSize': len(ireps)})
            continue
        full = [w for w in reps2 if (w[0] % Q, w[1] % Q) == rho_img]
        # all image reps must be inside the gathered class
        assert set(ireps) <= set(full), 'image rep missing from full class'
        n = ncut5_of_class(M2, Q, full)
        detail.append({'rho': list(rho_img), 'primitive': True,
                       'imageSize': len(ireps), 'fullClassSize': len(full), 'ncut5': n})
        if n is not None and (best is None or n < best):
            best = n
    return best, detail


def v2_doubling_images():
    out = {}
    # (k, expected min over ALL admissible source classes of full image ncut5)
    minm_img_expect = {71: 85, 83: 106, 69: 113, 73: 88, 77: 130, 79: 91, 65: 131}
    for k, exp in minm_img_expect.items():
        Mk = SCAN['targets'][str(k)]['firstAdmissible']
        Q = 2 * k
        n_arg, rho_arg, rl_arg = argmin_class(Mk, k)
        best = None
        best_src = None
        arg_img = None
        per_class = []
        for rho, rl in sorted(admissible_classes_full(Mk, k)):
            n_src = ncut5_of_class(Mk, k, rl)
            img_best, detail = image_ncut5(Mk, k, rl)
            per_class.append({'rho': list(rho), 'sourceNcut5': n_src,
                              'imageNcut5': img_best})
            if img_best is not None and (best is None or img_best < best):
                best = img_best
                best_src = n_src
            if rho == rho_arg:
                arg_img = img_best
        winner_type = 'argmin' if best_src == n_arg else 'third'
        out[f'minM_image_{k}_to_{Q}'] = {
            'sourceM': Mk, 'sourceNcut5min': n_arg,
            'imageM': 2 * Mk,
            'minImageNcut5OverAllClasses': best, 'expected': exp,
            'match': best == exp,
            'argminClassImageNcut5': arg_img,
            'winnerSourceClassNcut5': best_src, 'winnerType': winner_type,
            'perClass': per_class}
    # witness achievement: the published witness M itself achieves first(q0)
    # (loophole targets 71, 83; 130's winM is covered by the winner-source check)
    for k, witM, first in [(71, 28404025, 143), (83, 62538325, 166)]:
        n, rho, rl = argmin_class(witM, k)
        out[f'witness_achieves_first_{k}'] = {
            'witnessM': witM, 'ncut5min': n, 'first': first,
            'match': n == first}
    # 130 winner source: non-optimal class at 43995701 (q0=65)
    Ms, k = 43995701, 65
    n, rho, rl = argmin_class(Ms, k)
    img_best, detail = image_ncut5(Ms, k, rl)
    # full ncut5min at the winner M for q0=130
    reps2 = reps_of(87991402)
    win_ncut5min = None
    for rho2, rl2 in classes_of(87991402, 130, reps2).items():
        if len(rl2) >= 5 and primitive(rho2, 130):
            n2 = ncut5_of_class(87991402, 130, rl2)
            if n2 is not None and (win_ncut5min is None or n2 < win_ncut5min):
                win_ncut5min = n2
    out['winner_source_65_to_130'] = {
        'sourceM': Ms, 'sourceNcut5min': n, 'expectedSourceNcut5min': 196,
        'sourceNonOptimal': n == 196,
        'imageM': 2 * Ms, 'imageNcut5': img_best, 'expectedImage': 124,
        'imageMatch': img_best == 124,
        'winnerM_full_ncut5min': win_ncut5min, 'winnerFullMatch': win_ncut5min == 124,
        'match': (n == 196 and img_best == 124 and win_ncut5min == 124)}
    return out


def walk_minM(q0, cap, drop_prim=False, min_size=5):
    """Windowed walk (same as scan) with mutation knobs."""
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
            if tot < min_size:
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
    base = SCAN['targets']['71']['firstAdmissible']  # 26884225
    muts = {
        'MUT-PRIM-71': walk_minM(71, 30000, drop_prim=True),
        'MUT-SIZE4-71': walk_minM(71, 1500000, min_size=4),
    }
    expected = {'MUT-PRIM-71': 25205, 'MUT-SIZE4-71': 1456985}
    return {'base': base, 'mutated': muts, 'expected': expected,
            'kills': {k: (v != base) for k, v in muts.items()},
            'expectedMatch': {k: (v == expected[k]) for k, v in muts.items()}}


def v4_first_table():
    out = {}
    for q0s, rec in SCAN['targets'].items():
        first = rec['publishedFirst']
        ncut5min = rec['ncut5min']
        if rec['loophole']:
            ok = ncut5min > first and rec['firstAdmissible'] < rec['publishedWitness']
        else:
            ok = ncut5min == first and rec['firstAdmissible'] == rec['publishedWitness']
        out[q0s] = {'first': first, 'ncut5min': ncut5min, 'loophole': rec['loophole'],
                    'consistent': ok}
    return out


def v5_anchors():
    out = {}
    for q0, pub in sorted(ANCHORS.items()):
        t = time.time()
        got = min_m_fast(q0, mcap=4 * pub)
        out[str(q0)] = {'published': pub, 'derived': got,
                        'match': got == pub, 'secs': round(time.time() - t, 1)}
    return out


t0 = time.time()
v0 = v0_walkedm()
v1 = v1_brute()
v2 = v2_doubling_images()
v3 = v3_mutations()
v4 = v4_first_table()
v5 = v5_anchors()
allpass = (v0['match']
           and all(not r['spanMismatches'] for r in v1.values())
           and all(r.get('match') for r in v2.values())
           and all(v2['winner_source_65_to_130'][k] for k in
                   ['sourceNonOptimal', 'imageMatch', 'winnerFullMatch'])
           and all(v3['kills'].values()) and all(v3['expectedMatch'].values())
           and all(r['consistent'] for r in v4.values())
           and all(r['match'] for r in v5.values()))
out = {'allPass': allpass, 'v0_walkedM': v0, 'v1_brute_span': v1,
       'v2_doubling_images': v2, 'v3_mutations': v3, 'v4_first_table': v4,
       'v5_anchors': v5, 'secs': round(time.time() - t0, 1)}
json.dump(out, open('out-verify3.json', 'w'), indent=1, sort_keys=True)
print('allPass:', allpass, f"({out['secs']}s)")
for name, r in v2.items():
    if 'perClass' in r:
        print('V2', name, 'match' if r['match'] else 'FAIL',
              'winnerType=' + r['winnerType'],
              f"argminImg={r['argminClassImageNcut5']} minImg={r['minImageNcut5OverAllClasses']}")
    elif 'winnerM_full_ncut5min' in r:
        print('V2', name, 'OK' if all(r[k] for k in ['sourceNonOptimal', 'imageMatch', 'winnerFullMatch']) else 'FAIL',
              json.dumps({k: v for k, v in r.items() if k not in ('splits',)}))
    else:
        print('V2', name, 'match' if r['match'] else 'FAIL', json.dumps(r))
print('V3', json.dumps(v3))
print('V5 anchors:', all(r['match'] for r in v5.values()), {k: r['derived'] for k, r in v5.items()})
