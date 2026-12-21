#!/usr/bin/env python3
"""guard_merge.py — merge guard_split.js prefix files into a guard.js-schema JSON.
Usage: guard_merge.py progdir box_a box_b box_c outfile [runtime_s]"""
import json, os, sys
progdir, a, b, c, outf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
runtime = float(sys.argv[6]) if len(sys.argv) > 6 else None
files = sorted(os.listdir(progdir))
prefixes = [f for f in files if f.startswith('p_') and f.endswith('.json')]
assert prefixes, 'no prefix files'
def add_hist(dst, src):
    for k, v in src.items():
        dst[k] = dst.get(k, 0) + v
merged = {
  'box': [a, b, c], 'n': a*b*c, 'maximal_total': 0, 'block_points': 0,
  'tau_hist': {}, 'G_hist': {}, 'b_hist': {}, 'b_max': 0, 'tau_max': 0,
  'size_x_rho': {}, 'dichotomy_pass': True, 'tau_witnesses': {},
}
n_quads = None
for f in prefixes:
    d = json.load(open(os.path.join(progdir, f)))
    merged['maximal_total'] += d['maximal_total']
    merged['block_points'] += d['block_points']
    add_hist(merged['tau_hist'], d['tau_hist'])
    add_hist(merged['G_hist'], d['G_hist'])
    add_hist(merged['b_hist'], d['b_hist'])
    add_hist(merged['size_x_rho'], d['size_x_rho'])
    merged['b_max'] = max(merged['b_max'], d['b_max'])
    merged['tau_max'] = max(merged['tau_max'], d['tau_max'])
    merged['dichotomy_pass'] = merged['dichotomy_pass'] and d['dichotomy_pass']
    for tau, w in d.get('tau_witnesses', {}).items():
        merged['tau_witnesses'].setdefault(tau, w)
if runtime is not None:
    merged['runtime_s'] = runtime
merged['quads'] = None  # filled by caller if known
json.dump(merged, open(outf, 'w'))
print(f"merged {len(prefixes)} prefixes -> {outf}: maximal={merged['maximal_total']} block_points={merged['block_points']} tau_max={merged['tau_max']} b_max={merged['b_max']} dichotomy={merged['dichotomy_pass']}")
