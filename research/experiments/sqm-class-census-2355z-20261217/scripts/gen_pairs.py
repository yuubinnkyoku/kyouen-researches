#!/usr/bin/env python3
# gen_pairs.py â build the (q0,m) sample pair list for dump_classes.js / verify_winners.py
# 1. all per-q0 census winner pairs (from census.json)
# 2. 300 uniform random pairs (q0 in [1,200], m in [2,50000]), fixed seed
# 3. zerohit pairs: q0 in {168,176} x m in [2,20000]  (M <= 4e8, the published
#    nPrimGe5=0 range for the open 4|Q targets)
import json, random, sys

census = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/census.json'))
pairs = set()
for q, r in census['perQ0'].items():
    for w in r['winners']:
        pairs.add((int(q), w['m']))
n_winners = len(pairs)
rng = random.Random(20261217)
for _ in range(300):
    pairs.add((rng.randint(1, 200), rng.randint(2, 50000)))
n_rand = len(pairs) - n_winners
for q0 in (168, 176):
    for m in range(2, 20001):
        pairs.add((q0, m))
pairs = sorted(pairs)
json.dump(pairs, open('outputs/pairs.json', 'w'))
print(json.dumps({'total': len(pairs), 'winners': n_winners, 'random': n_rand, 'zerohit': 2 * 19999}))
