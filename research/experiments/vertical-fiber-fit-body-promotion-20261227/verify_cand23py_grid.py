#!/usr/bin/env python3
"""Cross-language check for the fit-body promotion (K3508 candidate).

The Node verifier verify_fit_body_promotion.js dumps bodyFor(y) values on
fixed grids to output/pygrid-body-y<y>.json for y in {20, 22, 23}. This
checker evaluates the PUBLISHED PYTHON fit正本 cand20.py / cand22.py /
cand23.py (loaded verbatim from their published experiment directories) on
the identical grids and requires exact agreement with the dumped bodyFor
values, point by point.

Why this matters:
  - y=23: cand23.py is the published K1258 fit正本 (status observed).
    Agreement with bodyFor(23) on these grids is the Python-side leg of
    cand23 == bodyFor(23), which together with K3502 (H = bodyFor(y),
    proved universal) promotes K1258 to proved.
  - y=20, y=22: cand20.py / cand22.py belong to the already-proved lineage
    (K1242/K1246/K1256/K1257); agreement here cross-checks the dump
    pipeline itself against an independent implementation, so a silent
    dump bug cannot fake the y=23 result.

Grids (identical to the Node P5 spec):
  dense: z = 0..36, x = y..y+36, R = 0..x+z+50
  merge: z = 50..90, x = y..y+12, R = 0..x+z+40

Run from the repo root:
  python3 research/experiments/vertical-fiber-fit-body-promotion-20261227/verify_cand23py_grid.py
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find_root():
    d = HERE
    while True:
        if os.path.exists(os.path.join(d, 'AGENTS.md')):
            return d
        p = os.path.dirname(d)
        if p == d:
            raise RuntimeError('repo root (AGENTS.md) not found')
        d = p


ROOT = find_root()

PY_FITS = {
    20: ('research/experiments/vertical-fiber-two-token-y20-parametric-allz-fit-20261123/cand20.py', 'cand20'),
    22: ('research/experiments/vertical-fiber-two-token-y22-parametric-fit-20261123/cand22.py', 'cand22'),
    23: ('research/experiments/vertical-fiber-two-token-y23-parametric-fit-20261123/cand23.py', 'cand23'),
}


def load_fit(y):
    rel, fname = PY_FITS[y]
    path = os.path.join(ROOT, rel)
    spec = importlib.util.spec_from_file_location('candfit%d' % y, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, fname)


def run_grid(fn, y, zmin, zmax, xspan, Rcap):
    """Evaluate fn on the grid; return list of digit-rows parallel to the dump."""
    rows = []
    n = 0
    for z in range(zmin, zmax + 1):
        for x in range(y, y + xspan + 1):
            Rmax = x + z + Rcap
            row = []
            for R in range(Rmax + 1):
                v = fn(z, x, R)
                assert v in (0, 1, 2), 'value out of {0,1,2}: %r at (z=%d,x=%d,R=%d)' % (v, z, x, R)
                row.append(chr(ord('0') + v))
                n += 1
            rows.append(''.join(row))
    return rows, n


def main():
    results = {}
    for y in (20, 22, 23):
        dump_path = os.path.join(HERE, 'output', 'pygrid-body-y%d.json' % y)
        with open(dump_path) as f:
            dump = json.load(f)
        spec = dump['spec']
        assert spec['y'] == y
        fn = load_fit(y)

        dense, dn = run_grid(fn, y, 0, spec['zmax'], spec['xmax'] - spec['xmin'], spec['Rcap'])
        merge, mn = run_grid(fn, y, spec['merge_zmin'], spec['merge_zmax'],
                             spec['merge_xmax'] - spec['xmin'], spec['merge_Rcap'])

        dense_bad = sum(1 for a, b in zip(dense, dump['dense']) if a != b)
        dense_bad_pts = sum(sum(1 for ca, cb in zip(a, b) if ca != cb)
                            for a, b in zip(dense, dump['dense']) if a != b)
        merge_bad = sum(1 for a, b in zip(merge, dump['merge']) if a != b)
        merge_bad_pts = sum(sum(1 for ca, cb in zip(a, b) if ca != cb)
                            for a, b in zip(merge, dump['merge']) if a != b)
        assert dn == spec['dense_points'], 'dense point count mismatch y=%d: %d != %d' % (y, dn, spec['dense_points'])
        assert mn == spec['merge_points'], 'merge point count mismatch y=%d: %d != %d' % (y, mn, spec['merge_points'])

        results['y%d' % y] = {
            'dense_points': dn, 'dense_bad_rows': dense_bad, 'dense_bad_points': dense_bad_pts,
            'merge_points': mn, 'merge_bad_rows': merge_bad, 'merge_bad_points': merge_bad_pts,
        }
        print('PY y=%d %s' % (y, json.dumps(results['y%d' % y])))

    expected = {
        'y20': {'dense_points': 146483, 'dense_bad_rows': 0, 'dense_bad_points': 0, 'merge_points': 73021, 'merge_bad_rows': 0, 'merge_bad_points': 0},
        'y22': {'dense_points': 149221, 'dense_bad_rows': 0, 'dense_bad_points': 0, 'merge_points': 74087, 'merge_bad_rows': 0, 'merge_bad_points': 0},
        'y23': {'dense_points': 150590, 'dense_bad_rows': 0, 'dense_bad_points': 0, 'merge_points': 74620, 'merge_bad_rows': 0, 'merge_bad_points': 0},
    }
    ok = results == expected
    if not ok:
        print('MISMATCH', json.dumps({'got': results, 'want': expected}))
    print('verify_cand23py_grid: %s' % ('PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
