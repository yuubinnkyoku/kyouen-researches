#!/usr/bin/env python3
# compare_outputs.py — assert Node (residue-partition + windowed DFS) and
# Python (circle-scan + pruned DFS/combinations) implementations agree.
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'outputs')

py = json.load(open(os.path.join(OUT, 'outputs-identities.json')))
nd = json.load(open(os.path.join(OUT, 'outputs-identities-node.json')))

checks = []

# 1. witness battery
assert len(py['witnesses']) == len(nd['witnesses']) == 49
for a, b in zip(py['witnesses'], nd['witnesses']):
    assert a['q0'] == b['q0']
    for k in ('first', 'witnessM', 'classesGE5', 'optClasses'):
        assert a[k] == b[k], f"witness {k} mismatch q0={a['q0']}: {a[k]} vs {b[k]}"
    ea = sorted([tuple(sorted(e.items())) for e in a['optE']])
    eb = sorted([tuple(sorted(e.items())) for e in b['optE']])
    assert ea == eb, f"optE mismatch q0={a['q0']}"
    assert sorted(a['optNdiagMin']) == sorted(b['optNdiagMin']), f"optNdiagMin q0={a['q0']}"
checks.append(('witnesses-49-deep-equal', True))

# 2. counterexample
ca, cb = py['counterexample650'], nd['counterexample650']
pa = sorted([tuple(sorted(p.items())) for p in ca['pairs']])
pb = sorted([tuple(sorted(p.items())) for p in cb['pairs']])
assert pa == pb, 'counterexample pairs mismatch'
assert ca['violations'] == cb['violations'] == 4
assert ca['anchor325'] == cb['anchor325']
checks.append(('counterexample-650-equal', True))

# 3. restricted scan overlap (q0 3..11, M<=50000)
assert py['scan']['pairs'] == nd['scanFull']['restricted']['pairs'], \
    f"scan pairs mismatch: {py['scan']['pairs']} vs {nd['scanFull']['restricted']['pairs']}"
assert py['scan']['pubTwoViolationsLocal'] == nd['scanFull']['restricted']['pubTwoViolations']
assert py['scan']['identityFails'] == 0 and nd['scanFull']['identityFails'] == 0
checks.append(('restricted-scan-equal', True))

# 4. global aggregates
assert py['pairs'] - py['scan']['pairs'] - 4 == \
       nd['pairs'] - nd['scanFull']['pairs'] - 4, 'witness-pair totals differ'
# Python witness E-pairs = py pairs - scan - ce
pw = py['pairs'] - py['scan']['pairs'] - ca['violations']
nw = nd['pairs'] - nd['scanFull']['pairs'] - cb['violations']
assert pw == nw, f'witness pair count {pw} vs {nw}'
checks.append(('witness-pair-count-equal', pw))

# 5. published anchor cross-checks (both sides did it internally; re-verify here)
pub = json.load(open(os.path.join(HERE, '..', 'data', 'outputs-verify-ref.json')))
pubByQ = {w['q0']: w for w in pub['witnesses']}
for a in py['witnesses']:
    p = pubByQ[a['q0']]
    assert p['witnessM'] == a['witnessM'] and p['first'] == a['first']
    derived = min(nd_ // 2 + 1 for nd_ in a['optNdiagMin'])
    assert derived == p['ncut5D_min'], f"ncut5D_min q0={a['q0']}"
checks.append(('published-ncut5D_min-49', True))

# 6. odd-class scan count anchor (published small scan: 1124 classes)
assert nd['oddScan']['classes'] == 1124, 'odd scan class count'
checks.append(('odd-scan-1124-anchor', True))

# 7. the headline: every single pair violates the published TWO line
assert py['pubTwoViolations'] == py['pairs'], 'python: some pair satisfies published TWO'
assert nd['pubTwoViolations'] == nd['pairs'], 'node: some pair satisfies published TWO'
checks.append(('published-TWO-violated-by-all-pairs', py['pairs']))

print(json.dumps({'allPass': True, 'checks': [[c[0], c[1]] for c in checks],
                  'totalPairs': nd['pairs'],
                  'pubTwoViolations': nd['pubTwoViolations']}, sort_keys=True))
