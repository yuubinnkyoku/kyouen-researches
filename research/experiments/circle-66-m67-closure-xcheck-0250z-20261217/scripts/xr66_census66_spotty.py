#!/usr/bin/env python3
# xr66_census66_spotty.py — census66on66 (m=66 on 66-board, K2556 groundwork)
# independent spot check of the published compact table, 0250z xcheck session.
#
# Independence axes (reuses xr66_third.py primitives/P/B66/t_structures/
# assignments_for/xr2_count, all written independently of the Node engine):
#   - own primitive list (rmax=15), own PLO prefix sums, own B66 budgets
#   - own t-structure enumeration (per-class sub-multisets)
#   - own case/assignment generation (set-canonical)
#   - own XR2 counting (suffix-min class-count recursion)
# The Node engine rerun (/tmp/c66full.jsonl, itself byte-matched to the
# published compact table on all 89,797 rows) is used ONLY to supply the
# idx->case mapping and the reference counts to compare against.
#
# Spot-check layers:
#   S1: domain constants (416 elements, l2<=205, boundary clean, inverse closed)
#   S2: windows W66[k] = B66[k] - PLO[66]
#   S3: t-structure counts per k (556/385/274)
#   S4: case-set equality with the engine's 89,797 cases (as sets)
#   S5: count recomputation for: all-t=1 (3), giants e>=1e12 (15),
#       zeros (504), smallest nonzero, seeded random sample (100)
#   S6: totals over the spot layers + published grand total consistency

import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xr66_third as T  # noqa: E402

# Reference: full census66on66 rerun of the published Node engine
# (node scripts/n66_closure.js census66on66 --out <file>, ~12 s, 20 MB).
# Usage: python3 xr66_census66_spotty.py <full-census-json>
REF = sys.argv[1] if len(sys.argv) > 1 else 'census66on66-full.json'

checks = []


def chk(name, ok, data):
    checks.append({'name': name, 'pass': bool(ok), 'data': data})
    print((' PASS ' if ok else ' FAIL ') + name + ' ' + json.dumps(data),
          file=sys.stderr)



# ---------------- S1: domain ----------------
DOM66B = [v for v in T.PRIM if v[2] <= 205]
inv_closed = sum(v[0] for v in DOM66B) == 0 and sum(v[1] for v in DOM66B) == 0
cut = DOM66B[-1][2]
nxt = min(v[2] for v in T.PRIM if v[2] > cut)
chk('S1-DOMAIN', len(DOM66B) == 416 and inv_closed and cut == 205 and nxt == 218
    and T.flo12(cut) <= T.B66[2] - T.PLO[65] < T.flo12(nxt),
    {'size': len(DOM66B), 'cut': cut, 'next': nxt, 'invClosed': inv_closed})

# ---------------- S2: windows ----------------
W66 = {k: T.B66[k] - T.PLO[66] for k in (2, 3, 4)}
chk('S2-WINDOWS', W66 == {2: 8620178457583, 3: 8034394143857, 4: 7448609830132},
    {str(k): W66[k] for k in (2, 3, 4)})

# ---------------- S3/S4: structures + case set ----------------
my_cases = set()
st_counts = {}
for k in (4, 3, 2):
    sts = T.t_structures(W66[k], DOM66B)
    st_counts[k] = len(sts)
    cases = T.assignments_for(DOM66B, k, [()] + [tuple(s) for s in sts])
    my_cases.update(cases)
chk('S3-TSTRUCT', st_counts == {2: 556, 3: 385, 4: 274}, st_counts)

rows = json.load(open(REF))
eng_by_key = {}
for r in rows:
    key = (r['k'], tuple(sorted((tuple(e) for e in r['extras']))))
    assert key not in eng_by_key, ('duplicate engine case', key)
    eng_by_key[key] = (r['idx'], int(r['xr2_enumerated']))
byk_eng = {2: 0, 3: 0, 4: 0}
for key in eng_by_key:
    byk_eng[key[0]] += 1
set_eq = my_cases == set(eng_by_key)
chk('S4-CASESET', set_eq and len(my_cases) == 89797,
    {'mine': len(my_cases), 'engine': len(eng_by_key),
     'byK': byk_eng, 'setEqual': set_eq})

# ---------------- S5: spot count recomputation ----------------


def my_count(key):
    k, extras = key
    pinned = {(a, b) for (c, a, b) in extras}
    domF = [v for v in DOM66B if (v[0], v[1]) not in pinned]
    eff = T.case_eff_bound(k, extras)
    need = 66 - len(extras)
    return T.xr2_count(domF, need, eff)


targets = {}
targets['all-t=1'] = [key for key in eng_by_key if key[1] == ()]
giants = sorted(((e, key) for key, (i, e) in eng_by_key.items() if e >= 10 ** 12),
                reverse=True)
targets['giants15'] = [key for (e, key) in giants]
zeros = [key for key, (i, e) in eng_by_key.items() if e == 0]
targets['zeros504'] = zeros
nonzero = [(e, key) for key, (i, e) in eng_by_key.items() if e > 0]
nonzero.sort()
targets['smallest-nonzero'] = [nonzero[0][1]]
rng = random.Random(20261217)
sample = rng.sample(sorted(eng_by_key, key=lambda kk: eng_by_key[kk][0]), 100)
targets['random100'] = sample

spot = {}
for layer, keys in targets.items():
    ok = True
    bad = []
    for key in keys:
        mine = my_count(key)
        eng = eng_by_key[key][1]
        if mine != eng:
            ok = False
            if len(bad) < 3:
                bad.append({'key': [key[0], [list(x) for x in key[1]]],
                           'mine': mine, 'engine': eng})
    spot[layer] = {'n': len(keys), 'ok': ok, 'bad': bad[:3]}
    chk('S5-' + layer, ok and len(keys) == ({'zeros504': 504, 'giants15': 15,
                                              'random100': 100, 'all-t=1': 3,
                                              'smallest-nonzero': 1}
                                             [layer]),
        {'n': len(keys), 'ok': ok, 'bad': bad[:1]})

# ---------------- S6: layer totals ----------------
tot = 0
for r in rows:
    tot += int(r['xr2_enumerated'])
chk('S6-TOTALS', tot == 146093494473324
    and {2: 106556895736892, 3: 30960274986684, 4: 8576323749748} ==
    {k: sum(int(r['xr2_enumerated']) for r in rows if r['k'] == k) for k in (2, 3, 4)},
    {'total': tot})

n_pass = sum(1 for c in checks if c['pass'])
print(json.dumps({'mode': 'xr66_census66_spotty', 'pass': n_pass,
                  'fail': len(checks) - n_pass, 'checks': checks},
                 indent=1, sort_keys=True))
