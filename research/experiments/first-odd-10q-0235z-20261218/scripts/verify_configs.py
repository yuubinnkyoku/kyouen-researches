#!/usr/bin/env python3
# verify_configs.py — independent re-verification of config_enum merge outputs.
# 高速レーン 1845z (4|Q band first(120..152)). Fresh code path: no shared code
# with config_enum_chunk.js / merge_chunks.js.
#
# For every config (g, q0, s) in the merge outputs:
#   1. denomExact: gcd(g mod q0 components, q0) == 1
#   2. direct box scan [-s,s]^2: point P is on the circle iff
#      (q0*Px - gx)^2 + (q0*Py - gy)^2 == M  (M = gx^2+gy^2), i.e. the full
#      integer quadratic — no square-root shortcut, no row-wise trick.
#   3. >= 5 points, all within the box
#   4. minSpan5 by full C(n,5) brute force
#   5. reported minSpan5 == recomputed, reported subset is a valid 5-subset
#      with the same span, span <= s
#   6. cross-check the JS-reported points list against the direct scan
# Also re-derives the global minSpan5 and verdict per target.
#
# Usage: python3 verify_configs.py merge-q<t>-s<s>.json [more.json ...] --json out.json
import json, sys, math
from itertools import combinations

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

def denom_exact(gx, gy, q0):
    return gcd(gcd(gx % q0, gy % q0), q0) == 1

def box_scan(gx, gy, q0, s):
    M = gx * gx + gy * gy
    pts = []
    for x in range(-s, s + 1):
        for y in range(-s, s + 1):
            dx = q0 * x - gx
            dy = q0 * y - gy
            if dx * dx + dy * dy == M:
                pts.append((x, y))
    return pts

def min_span5(pts):
    best = None
    for c in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in c]
        ys = [pts[i][1] for i in c]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
            bc = list(c)
    return best, bc

def main():
    args = sys.argv[1:]
    outpath = None
    files = []
    i = 0
    while i < len(args):
        if args[i] == '--json':
            outpath = args[i + 1]; i += 2
        else:
            files.append(args[i]); i += 1
    results = []
    all_ok = True
    for f in files:
        d = json.load(open(f))
        q0, s = d['q0'], d['s']
        rec = {'file': f, 'q0': q0, 's': s, 'configs': len(d['configs']),
               'checks': [], 'ok': True}
        gmin = None
        for cfg in d['configs']:
            gx, gy = cfg['g']
            M = gx * gx + gy * gy
            c = {'g': cfg['g'], 'M': M}
            ok = True
            if M != cfg['M']:
                c['M_mismatch'] = True; ok = False
            if not denom_exact(gx, gy, q0):
                c['denomExact_fail'] = True; ok = False
            pts = box_scan(gx, gy, q0, s)
            c['nPoints_scan'] = len(pts)
            if len(pts) < 5:
                c['lt5'] = True; ok = False
            if sorted(map(tuple, cfg['points'])) != sorted(pts):
                c['points_mismatch'] = True; ok = False
            sp, _ = min_span5(pts)
            c['minSpan5_scan'] = sp
            if sp != cfg['minSpan5']:
                c['minSpan5_mismatch'] = True; ok = False
            if sp > s:
                c['span_gt_s'] = True; ok = False
            # reported subset validity
            sub = [tuple(p) for p in cfg['subset']]
            if len(sub) != 5 or len(set(sub)) != 5 or not set(sub) <= set(pts):
                c['subset_invalid'] = True; ok = False
            else:
                xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
                ssp = max(max(xs) - min(xs), max(ys) - min(ys))
                if ssp != cfg['minSpan5']:
                    c['subset_span_mismatch'] = True; ok = False
            if gmin is None or sp < gmin:
                gmin = sp
            c['ok'] = ok
            if not ok:
                rec['ok'] = False
                all_ok = False
            rec['checks'].append(c)
        rec['minSpan5_global_scan'] = gmin
        rec['verdict_expected'] = 'CONFIG_FOUND' if (gmin is not None and gmin <= s) else 'NO_CONFIG'
        if d.get('verdict') is not None and d['verdict'] != rec['verdict_expected']:
            rec['verdict_mismatch'] = True; rec['ok'] = False; all_ok = False
        if d.get('minSpan5OverCircles') is not None and d['minSpan5OverCircles'] != gmin:
            # NO_CONFIG brackets report the min span over >=5-point circles
            # regardless of the window; that value must exceed s (else a config
            # would exist). CONFIG_FOUND mains must match the global rescan.
            if rec['verdict_expected'] == 'NO_CONFIG':
                if not (d['minSpan5OverCircles'] > s):
                    rec['bracket_minSpan_le_s'] = True; rec['ok'] = False; all_ok = False
                rec['bracket_minSpan5OverCircles'] = d['minSpan5OverCircles']
            else:
                rec['minSpan5_global_mismatch'] = True; rec['ok'] = False; all_ok = False
        if rec['verdict_expected'] == 'NO_CONFIG':
            rec['coverageOK'] = d.get('coverageOK')
            if d.get('coverageOK') is not True:
                rec['coverage_fail'] = True; rec['ok'] = False; all_ok = False
            msc = d.get('minSpan5Circle')
            if msc is not None:
                # the reported >=5-point circle must be genuine: M=|g|^2,
                # denomExact, and a box scan at s'=minSpan5 finds >=5 points
                # whose min 5-span equals the reported value (and s' > s).
                gx, gy = msc['g']
                bok = True
                if gx * gx + gy * gy != msc['M']:
                    rec['bracket_circle_M_mismatch'] = True; bok = False
                if not denom_exact(gx, gy, q0):
                    rec['bracket_circle_denomExact_fail'] = True; bok = False
                pts = box_scan(gx, gy, q0, msc['minSpan5'])
                if len(pts) < 5:
                    rec['bracket_circle_lt5'] = True; bok = False
                sp, _ = min_span5(pts)
                if sp != msc['minSpan5']:
                    rec['bracket_circle_span_mismatch'] = True; bok = False
                if not (msc['minSpan5'] > s):
                    rec['bracket_circle_span_le_s'] = True; bok = False
                rec['bracket_circle_check'] = {'g': msc['g'], 'nPoints_scan': len(pts), 'minSpan5_scan': sp, 'ok': bok}
                if not bok:
                    rec['ok'] = False; all_ok = False
        results.append(rec)
    out = {'all_ok': all_ok, 'results': results}
    if outpath:
        with open(outpath, 'w') as fh:
            json.dump(out, fh, indent=1)
            fh.write('\n')
    print(json.dumps({'all_ok': all_ok,
                      'per_file': [{k: r[k] for k in ('file', 'q0', 's', 'configs', 'ok', 'minSpan5_global_scan', 'verdict_expected')} for r in results]}))

if __name__ == '__main__':
    main()
