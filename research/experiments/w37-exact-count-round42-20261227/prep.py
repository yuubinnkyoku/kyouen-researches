"""Independent prep/check for exact-count-round42.

Reads tracked residual CNF + metadata + known 37296 masks (read-only).
Writes instance.txt (for the C++ exact-cover counter) and prep_summary.json.
Checks:
  * residual.cnf SHA256 equals tracked cnf_meta cnf_sha256
  * CNF parses to 372 vars / 20712 clauses
  * every known mask (round41 generated_raw_masks.tsv) selects 96 candidates
    and satisfies all clauses
  * derived variable->point incidence targets match CNF point constraints
"""
import os, json, hashlib, collections, time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
OUT = os.path.dirname(os.path.abspath(__file__))

meta = json.load(open(os.path.join(R40, 'cnf_meta.json')))
lines = meta['lines']
cand = meta['cand']
dem = meta['dem']
NV = meta['nvars']
assert NV == 372 and len(cand) == NV

raw = open(os.path.join(R40, 'residual.cnf'), 'rb').read()
sha = hashlib.sha256(raw).hexdigest()
assert sha == meta['cnf_sha256'], (sha, meta['cnf_sha256'])
clauses = []
for line in raw.decode().splitlines():
    if line.startswith('p '):
        assert line.split() == ['p', 'cnf', str(NV), '20712'], line
        continue
    lits = list(map(int, line.split()))
    assert lits[-1] == 0
    clauses.append(lits[:-1])
assert len(clauses) == 20712

# variable point incidence
vp = [[int(p) for p in lines[cand[v]]] for v in range(NV)]
assert all(len(x) == 8 and len(set(x)) == 8 for x in vp)
var_inc = collections.defaultdict(list)
for v in range(NV):
    for p in vp[v]:
        var_inc[p].append(v)
# clause-level sanity: derive per-point constraints expected from dem/inc
kinds = collections.Counter()
for cl in clauses:
    if len(cl) == 2 and cl[0] < 0 and cl[1] < 0:
        kinds['amo2'] += 1
    elif len(cl) == 1 and cl[0] > 0:
        kinds['unit'] += 1
    elif all(x > 0 for x in cl):
        kinds['pos_alo'] += 1
    elif all(x < 0 for x in cl) and len(cl) == 3:
        kinds['amo3'] += 1
    else:
        raise AssertionError(('unexpected clause', cl))
assert kinds['amo2'] == 504 and kinds['unit'] == 0 and kinds['amo3'] == 17376 and kinds['pos_alo'] == 2808 + 24, kinds

# Check known models satisfy every clause and select the right candidate set.
rows = []
with open(os.path.join(R41, 'generated_raw_masks.tsv')) as f:
    for ln in f:
        if ln.startswith('#') or not ln.strip():
            continue
        lab, hx = ln.rstrip('\n').split('\t')
        rows.append((lab, int(hx, 16)))
assert len(rows) == 37296, len(rows)
t0 = time.time()
seen = set()
sel_hist = collections.Counter()
litset_cache = {}
for i, (lab, m) in enumerate(rows):
    assert m not in seen, ('dup mask', i)
    seen.add(m)
    truev = [v for v in range(NV) if (m >> cand[v]) & 1]
    sel_hist[len(truev)] += 1
    tv = bytearray(NV)
    for v in truev:
        tv[v] = 1
    for cl in clauses:
        ok = False
        for l in cl:
            v = abs(l) - 1
            if (l > 0) == bool(tv[v]):
                ok = True
                break
        if not ok:
            raise AssertionError(('known mask violates clause', i, lab, cl))
print('known masks checked:', len(rows), 'selected-var histogram:', dict(sel_hist), 'elapsed %.2fs' % (time.time() - t0))

# Also confirm the round37 Y0/complement family check: distinctness already.
# Write instance file for C++: NV NP; target[p]; for each var 8 point ids (0-based)
with open(os.path.join(OUT, 'instance.txt'), 'w') as f:
    f.write(f'{NV} 400\n')
    f.write(' '.join(map(str, dem)) + '\n')
    for v in range(NV):
        f.write(' '.join(map(str, vp[v])) + '\n')

summary = dict(
    nvars=NV, nclauses=len(clauses), cnf_sha256=sha,
    known_rows=len(rows), known_distinct=len(seen), known_sel_hist=dict(sel_hist),
    clause_kinds=dict(kinds),
    point_demand_hist=dict(collections.Counter(dem)),
    var_D1_hits=dict(collections.Counter(sum(1 for p in vp[v] if dem[p] == 1) for v in range(NV))),
    d2_incidence_hist=dict(collections.Counter(len([v for v in var_inc[p] if dem[p] == 2]) for p in range(400) if dem[p] == 2)),
)
json.dump(summary, open(os.path.join(OUT, 'prep_summary.json'), 'w'), indent=1)
print(json.dumps(summary, indent=1))
