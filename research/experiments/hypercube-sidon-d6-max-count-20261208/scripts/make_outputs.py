#!/usr/bin/env python3
"""Produce publication outputs: calibration files (d=4/d=5, JS+Python per-p
counts), the d=5 p=1 split check, and the compact d=6 sub-job summary JSONL."""
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'output')


def wt(x):
    return bin(x).count('1')


def run_js(d, t, w, p, r='-'):
    out = subprocess.run(['node', 'count0.js', str(d), str(t), str(w), str(p), str(r)],
                         capture_output=True, text=True, cwd=os.path.join(BASE, 'scripts'))
    return json.loads(out.stdout)


def run_py(d, t, w, p, r='-'):
    out = subprocess.run(['python3', 'count0_py.py', str(d), str(t), str(w), str(p), str(r)],
                         capture_output=True, text=True, cwd=os.path.join(BASE, 'scripts'))
    return json.loads(out.stdout)


def calibration(d, target, npoints):
    js, py = [], []
    for p in range(1, npoints + 1):
        w = wt(p)
        j = run_js(d, target, w, p)
        q = run_py(d, target, w, p)
        assert j['count'] == q['count'], (d, p, j['count'], q['count'])
        js.append({'p': p, 'w': w, 'count': j['count'], 'js_nodes': j['nodes'], 'py_nodes': q['nodes']})
    N0 = sum(e['count'] for e in js)
    total = (2 ** d) * N0 // target
    return {'d': d, 'target': target, 'per_p': js, 'N0': N0, 'total': total,
            'identity_check': total * target == (2 ** d) * N0}


def main():
    res = {}
    res['calib_d4'] = calibration(4, 7, 15)
    res['calib_d5'] = calibration(5, 12, 31)
    # d=5 p=1 split check: JS vs Python per r, and vs unsplit
    split = []
    for r in range(2, 32):
        j = run_js(5, 12, 1, 1, r)
        q = run_py(5, 12, 1, 1, r)
        assert j['count'] == q['count'], (r, j['count'], q['count'])
        split.append({'r': r, 'count': j['count']})
    unsplit = run_js(5, 12, 1, 1, '-')
    res['split_check_d5_p1'] = {
        'subjobs': split, 'sum': sum(e['count'] for e in split),
        'unsplit_js': unsplit['count'], 'match': sum(e['count'] for e in split) == unsplit['count']}
    with open(os.path.join(OUT, 'calibration.json'), 'w') as f:
        json.dump(res, f, indent=1)
    print(json.dumps({'calib_d4_N0': res['calib_d4']['N0'], 'calib_d4_total': res['calib_d4']['total'],
                      'calib_d5_N0': res['calib_d5']['N0'], 'calib_d5_total': res['calib_d5']['total'],
                      'split_match': res['split_check_d5_p1']['match']}))


if __name__ == '__main__':
    main()
