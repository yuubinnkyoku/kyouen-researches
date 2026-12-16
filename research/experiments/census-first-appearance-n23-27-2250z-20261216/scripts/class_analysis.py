#!/usr/bin/env python3
"""class_analysis.py — full-class (residue-class) analysis of the new-denominator
m>=5 circles found by the n=23..27 non-half-integer census extension.

For every circle in ext2-n{25,26,27}.json whose center denominator cd is one of
the newly appearing denominators {18, 26, 34} (38 does not appear up to n=27),
this script recomputes the FULL residue class of the circle
(K2543 RC parametrisation):

    circle: cd*|p|^2 - 2*(cu*x + cv*y) = base,  M = cd*base + cu^2 + cv^2,
    center (cu/cd, cv/cd), radius^2 = M/cd^2.
    class points: P = (z + (cu,cv))/cd for all z with z ≡ -(cu,cv) (mod cd)
    and |z|^2 = M.

and records, per distinct class (cd, M, class u = z mod cd):
  - class_size (number of representations of M in the class),
  - on-board count for each census occurrence (must equal the census m),
  - full-class bbox (w x h) and nfull_cand = max(w, h).

Classes are enumerated exhaustively by brute force over the |z| <= sqrt(M)
lattice (M <= 211250 here, so sqrt(M) <= 460 — exhaustive and cheap).

The output is the evidence for:
  (a) nfull_star(26) = 26 (class (1,23)-orbit, 5 points, bbox 24x26 / 26x24,
      all points on the n=26 board) vs the published witness-class value 28;
  (b) nfull_star(18) = 25 and nfull_star(34) = 25 (already published values,
      re-derived here class-by-class);
  (c) the class-size dichotomy of M=123250 (size-5 classes with bbox 26 and
      size-6 classes with bbox 27x28/28x27 — the latter appear one board later,
      at n=27, with one point cut off).

Usage: class_analysis.py OUTDIR [OUTJSON]
  OUTDIR: directory containing ext2-n25.json, ext2-n26.json, ext2-n27.json
  OUTJSON: output path (default OUTDIR/class-analysis.json)
"""
import json
import os
import sys
from math import isqrt

NEW_DENOMS = (18, 26, 34, 38)


def class_zpoints(u1, u2, cd, M):
    """All z = (x,y) with x ≡ u1, y ≡ u2 (mod cd) and |z|^2 = M."""
    R = isqrt(M)
    out = []
    # z = (u1 + cd*t1, u2 + cd*t2); need |z|^2 = M, so |t| <= R/cd + 1
    T = R // cd + 2
    for t1 in range(-T, T + 1):
        x = u1 + cd * t1
        if abs(x) > R:
            continue
        r2 = M - x * x
        if r2 < 0:
            continue
        r = isqrt(r2)
        if r * r != r2:
            continue
        for y in (u2 + cd * k for k in range(-T, T + 1)):
            if y * y == r2:
                out.append((x, y))
    return out


def class_points(cu, cv, cd, M):
    """All P = (z + (cu,cv))/cd with z ≡ -(cu,cv) mod cd, |z|^2 = M."""
    return [((x + cu) // cd, (y + cv) // cd)
            for (x, y) in class_zpoints((-cu) % cd, (-cv) % cd, cd, M)]


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'output'
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(outdir, 'class-analysis.json')

    classes = {}   # (cd, M, u1, u2) -> record
    checks = []    # per-census-circle checks
    for n in (25, 26, 27):
        d = json.load(open(os.path.join(outdir, f'ext2-n{n}.json')))
        assert d['allPass'] and not d['violations']
        for c in d['circles']:
            cu, cv, cd, base, m, nc, M = c
            if cd not in NEW_DENOMS:
                continue
            u = ((-cu) % cd, (-cv) % cd)
            key = (cd, M, u[0], u[1])
            if key not in classes:
                zs = class_zpoints(u[0], u[1], cd, M)
                assert len(set(zs)) == len(zs)
                # class shape is translation-invariant: use the circle's own
                # (cu,cv) as representative for the bbox
                pts = [((z[0] + cu) // cd, (z[1] + cv) // cd) for z in zs]
                xs = [p[0] for p in pts]
                ys = [p[1] for p in pts]
                w = max(xs) - min(xs) + 1
                h = max(ys) - min(ys) + 1
                classes[key] = {
                    'cd': cd, 'M': M, 'class': list(u),
                    'class_size': len(zs), 'full_bbox': [w, h],
                    'nfull_cand': max(w, h),
                    'z_points': [list(z) for z in zs],
                }
            rec = classes[key]
            # per-circle placement: map the class z-points through THIS
            # circle's (cu,cv) — circles sharing a class are translates
            pts = [((z[0] + cu) // cd, (z[1] + cv) // cd)
                   for z in rec['z_points']]
            onboard = [p for p in pts
                       if 0 <= p[0] < n and 0 <= p[1] < n]
            assert len(onboard) == m, (n, c, len(onboard))
            checks.append({'n': n, 'circle': c, 'class_size': rec['class_size'],
                           'onboard': len(onboard), 'ok': True})

    # per (cd, M): min nfull over classes, class-size multiset
    per_M = {}
    for (cd, M, _, _), rec in classes.items():
        k = (cd, M)
        per_M.setdefault(k, []).append(rec)
    summary = {}
    for (cd, M), recs in sorted(per_M.items()):
        summary[f'{cd}/{M}'] = {
            'n_classes': len(recs),
            'class_sizes': sorted(r['class_size'] for r in recs),
            'nfull_min': min(r['nfull_cand'] for r in recs),
            'nfull_values': sorted(r['nfull_cand'] for r in recs),
        }

    doc = {
        'meta': {
            'script': 'class_analysis.py',
            'inputs': [f'ext2-n{n}.json' for n in (25, 26, 27)],
            'new_denoms': list(NEW_DENOMS),
            'note': 'exhaustive class enumeration by |z|^2=M brute force; '
                    'on-board count asserted equal to census m for every '
                    'census occurrence',
        },
        'per_M': summary,
        'classes': {f'{k[0]}/{k[1]}/{k[2]},{k[3]}': v
                    for k, v in sorted(classes.items())},
        'n_circle_checks': len(checks),
        'all_checks_ok': all(c['ok'] for c in checks),
    }
    with open(out, 'w') as f:
        json.dump(doc, f, indent=1, sort_keys=True)
    print(json.dumps({'per_M': summary, 'n_circle_checks': len(checks),
                      'all_checks_ok': doc['all_checks_ok']}, indent=1))


if __name__ == '__main__':
    main()
