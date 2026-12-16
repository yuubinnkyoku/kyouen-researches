#!/usr/bin/env python3
"""X2 layer: independent coverage audit of the (4,23,5) sweep, written from scratch.

Re-derives the expected instance set from the decomposition first principles,
then checks the records against it. Deliberately does NOT reuse coverage_check.py logic.
"""
import json, sys
from collections import defaultdict

M, Q = 23, 5
PMAX = (M - 1) // 2  # 11: sound H-split bound min(x1, 22-x_k) <= 11

# --- derive the 9 V-canonical classes (row mirror y -> 3-y) from scratch ---
def vmirror(D): return tuple(sorted(3 - d for d in D))
all_classes = []
for mask in range(1, 16):
    D = tuple(i for i in range(4) if mask >> i & 1)
    all_classes.append(D)
canon = []
for D in all_classes:
    V = vmirror(D)
    if D in canon or V in canon:
        continue
    canon.append(D)
canon_sorted = sorted(canon)
assert len(canon_sorted) == 9, canon_sorted

# --- expected instance keys ---
expected = {}   # key -> description
# control
expected['ctrl_4x20_c0k3p1'] = 'positive control (4,20,5) c0k3p1'
# singletons {0},{1}: exact k in 0..3; k>=1 minpos 0..11; class {0} k=3 p0/p1/p2 by x2 split
for y in (0, 1):
    expected[f'c{y}k0'] = f'class {{{y}}} k=0'
    for k in (1, 2, 3):
        for p in range(PMAX + 1):
            key = f'c{y}k{k}p{p}'
            if y == 0 and k == 3 and p <= 2:
                bmax = M - 2  # k=3: third stone c > b needs c <= 22 -> b <= 21
                for B in range(p + 1, bmax + 1):
                    expected[f'{key}b{B}'] = 'x2 sub-bucket'
            else:
                expected[key] = 'direct'
# multi classes direct
multi = ['0,1', '0,2', '0,3', '1,2', '0,1,2', '0,1,3', '0,1,2,3']
for D in multi:
    expected['c' + D.replace(',', '')] = f'multi class {D}'

# --- load records ---
recs = defaultdict(list)
for fn in ['records.jsonl', 'records23.jsonl']:
    for line in open(fn):
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r['key']].append((fn, r))

problems = []
# 1. every record key must be expected (or a duplicate of one)
for key in recs:
    if key not in expected:
        problems.append(f'unexpected key {key}')
# 2. every expected key must have records
for key in expected:
    if key not in recs:
        problems.append(f'missing key {key}')
# 3. per-key decision: SAT anywhere -> witness; else UNSAT anywhere -> decided; else INDET
decided = {}
for key, entries in recs.items():
    results = [(f, e['kissat']['result']) for f, e in entries]
    if any(r == 'SAT' for _, r in results):
        problems.append(f'SAT at {key}: witness!')
        decided[key] = 'SAT'
    elif any(r == 'UNSAT' for _, r in results):
        decided[key] = 'UNSAT'
    else:
        decided[key] = 'INDET'
        problems.append(f'undecided {key}: {results}')
# 4. x2 completeness: for each of c0k3p0/p1/p2, the sub-buckets present must be exactly B in p+1..21
for p in (0, 1, 2):
    want = {f'c0k3p{p}b{B}' for B in range(p + 1, M - 1)}
    got = {k for k in recs if k.startswith(f'c0k3p{p}b')}
    if want != got:
        problems.append(f'x2 bucket set mismatch p={p}: missing={want-got} extra={got-want}')
    if any(decided.get(k) != 'UNSAT' for k in want):
        problems.append(f'x2 bucket not UNSAT in p={p}')
# 5. duplicate-key cross-file consistency (same cnf_md5)
for key, entries in recs.items():
    if len(entries) > 1:
        md5s = {e['cnf_md5'] for _, e in entries}
        if len(md5s) != 1:
            problems.append(f'{key}: duplicate records disagree on cnf_md5: {md5s}')
# 6. field sanity: UNSAT records have integer conflicts>0, sec <= cap (+small slack), m in {20,23}
for key, entries in recs.items():
    for fn, e in entries:
        if e['m'] not in (20, 23) or e['w'] != 4 or e['q'] != 5:
            problems.append(f'{key}: bad w/m/q {e["w"]},{e["m"]},{e["q"]}')
        k = e['kissat']
        if k['result'] == 'UNSAT':
            if not (isinstance(k['conflicts'], int) and k['conflicts'] > 0):
                problems.append(f'{key}: UNSAT with conflicts={k["conflicts"]}')
            if k['rc'] != 20:
                problems.append(f'{key}: UNSAT with rc={k["rc"]}')
            if k['sec'] > e['cap'] + 5:
                problems.append(f'{key}: sec {k["sec"]} > cap {e["cap"]}')
        if k['result'] == 'INDET' and k['rc'] != 124:
            problems.append(f'{key}: INDET with rc={k["rc"]}')

# 7. tally
n_unsat = sum(1 for k, s in decided.items() if s == 'UNSAT')
n_sat = sum(1 for k, s in decided.items() if s == 'SAT')
n_indet = sum(1 for k, s in decided.items() if s == 'INDET')
total_conflicts = sum(e['kissat']['conflicts'] for entries in recs.values() for _, e in entries if e['kissat']['result'] == 'UNSAT')
ctrl = [e for _, e in recs['ctrl_4x20_c0k3p1']][0]
out = {
  'expected_instances': len(expected),
  'keys_in_records': len(recs),
  'decided_unsat': n_unsat, 'sat': n_sat, 'indet': n_indet,
  'm23_deciding_unsat': n_unsat - 1,  # minus control
  'total_unsat_conflicts_both_files': total_conflicts,
  'control': ctrl['kissat'],
  'control_cnf_md5': ctrl['cnf_md5'],
  'problems': problems,
  'canonical_classes': [list(D) for D in canon_sorted],
}
print(json.dumps(out, indent=1))
sys.exit(1 if problems else 0)
