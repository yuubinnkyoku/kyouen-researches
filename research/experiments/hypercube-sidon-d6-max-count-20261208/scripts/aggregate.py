#!/usr/bin/env python3
"""Aggregate d=6 counting sub-job outputs into per-(w,p) counts and the
0-containing total N0; derive the total count of maximum Sidon sets via the
xor-orbit identity total = 2^d * N0 / target (per orbit: 2^d/|stab| sets vs
target/|stab| 0-containing sets; linear in 1/|stab|, so the ratio is exact).

Usage: aggregate.py <dir> [d] [target]
"""
import json
import os
import sys

d = int(sys.argv[2]) if len(sys.argv) > 2 else 6
target = int(sys.argv[3]) if len(sys.argv) > 3 else 15
d6dir = sys.argv[1]

queue = []
with open(os.path.join(d6dir, 'queue.txt')) as f:
    for line in f:
        w, p, r = map(int, line.split())
        queue.append((w, p, r))
expected = {(w, p, r) for (w, p, r) in queue}

byp = {}
missing = []
badjson = []
verify_fail_total = 0
nodes_total = 0
for (w, p, r) in queue:
    fn = os.path.join(d6dir, 'j_w%d_p%d_r%d.json' % (w, p, r))
    if not os.path.exists(fn) or os.path.getsize(fn) == 0:
        missing.append((w, p, r))
        continue
    try:
        with open(fn) as f:
            j = json.load(f)
    except Exception:
        badjson.append((w, p, r))
        continue
    assert j['w'] == w and j['p'] == p and j['r'] == r, fn
    verify_fail_total += j.get('verifyFail', 0)
    nodes_total += j['nodes']
    byp[(w, p)] = byp.get((w, p), 0) + j['count']

N0 = sum(byp.values())
out = {
    'd': d, 'target': target,
    'subjobs_expected': len(queue),
    'subjobs_missing': len(missing),
    'subjobs_badjson': len(badjson),
    'verifyFail_total': verify_fail_total,
    'nodes_total': nodes_total,
    'per_wp': sorted([{'w': k[0], 'p': k[1], 'count': v} for k, v in byp.items()], key=lambda x: (x['w'], x['p'])),
    'N0_0containing': N0,
    'divisible_by_target': N0 % target == 0,
    'total_via_orbit_identity': (2 ** d) * N0 // target if N0 % target == 0 else None,
}
print(json.dumps(out, indent=1))
if missing[:10]:
    print('first missing:', missing[:10], file=sys.stderr)
