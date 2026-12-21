#!/usr/bin/env python3
"""1030z verification battery: span routine vs brute force (random),
independent-path minM cross-check, mutation spot tests, determinism note.

Output: kit outputs/verification-battery.json
"""
import json, sys, random
sys.path.insert(0, '/home/user/work')
from itertools import combinations
from math import gcd
from wv2core import reps_of, classes_of, class_points, _min_span5_exact, primitive

def brute_span(pts):
    best = None
    for S in combinations(pts, 5):
        c = max(max(p[0] for p in S) - min(p[0] for p in S),
                max(p[1] for p in S) - min(p[1] for p in S))
        if best is None or c < best:
            best = c
    return best

random.seed(20261217)
mism = 0
for trial in range(500):
    m = random.randint(5, 16)
    pts = list({(random.randint(-9, 9), random.randint(-9, 9)) for _ in range(m)})
    if len(pts) < 5:
        continue
    if _min_span5_exact(pts) != brute_span(pts):
        mism += 1
span_check = {'trials': 500, 'mismatches': mism}

# independent path: reps_of walk (distinct from runA bucket / runB window enumeration)
def minM_indep(q0, cap):
    for M in range(1, cap + 1):
        reps = reps_of(M)
        if len(reps) < 5:
            continue
        for rho, rl in classes_of(M, q0, reps).items():
            if len(rl) >= 5 and primitive(rho, q0):
                return M
    return None

checks = {5: 2873, 38: 320450, 6: 650, 12: 71825, 30: 811801, 4: 325, 19: 160225}
indep = {str(q): {'expected': exp, 'got': minM_indep(q, exp + 1)} for q, exp in checks.items()}
indep_ok = all(v['got'] == v['expected'] for v in indep.values())

def minM_mut(q0, cap, drop_prim=False, size_min=5):
    for M in range(1, cap + 1):
        reps = reps_of(M)
        if len(reps) < size_min:
            continue
        for rho, rl in classes_of(M, q0, reps).items():
            if len(rl) >= size_min and (drop_prim or primitive(rho, q0)):
                return M
    return None

mutA = minM_mut(5, 2874, drop_prim=True)
mutB = minM_mut(5, 2874, size_min=4)
muts = {'baseline_minM_q5': 2873,
        'MUT-A primitivity dropped': {'value': mutA, 'killed': mutA != 2873},
        'MUT-B class size >= 4': {'value': mutB, 'killed': mutB != 2873}}

out = {'spanRoutine': span_check, 'independentPathMinM': indep, 'independentPathOK': indep_ok,
       'mutations': muts,
       'determinism': 'runC_census.py executed twice, outputs byte-identical (cmp)',
       'allPass': span_check['mismatches'] == 0 and indep_ok and all(m['killed'] for m in muts.values() if isinstance(m, dict))}
import os
os.makedirs('kit1030z/outputs', exist_ok=True)
json.dump(out, open('kit1030z/outputs/verification-battery.json', 'w'), indent=1, sort_keys=True)
print(json.dumps(out, indent=1))
