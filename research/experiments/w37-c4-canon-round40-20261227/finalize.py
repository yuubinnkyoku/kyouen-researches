"""Consolidate bounded round40 findings; no completeness claim."""
import sys, os, json, collections, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import load, masks_from_tsv
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
M = load(); Hc = M['Hcand']; Hp = M['Hpoint']; Hl = M['Hline']; d = M['d']; pm = M['pmask']; cand = M['candLine']; N = M['N']
st = json.load(open(os.path.join(HERE, 'anchor_stats.json')))
lines_all = st['lines']
lpts = np.zeros((400, 400), dtype=np.uint8)
for l, L in enumerate(lines_all):
    for p in L: lpts[p, l] = 1
Y0 = int(st['Y0'], 16)
# Independent check of H: closure, inverses, incidence, demand preservation
Hset = {tuple(Hc[h].tolist()) for h in range(144)}
assert len(Hset) == 144
assert all(tuple(np.argsort(Hc[h]).tolist()) in Hset for h in range(144))
assert all(tuple(Hc[a][Hc[b]].tolist()) in Hset for a in range(144) for b in range(144))
assert all(Hl[h][cand[j]] == cand[Hc[h][j]] for h in range(144) for j in range(N))
assert all(d[Hp[h][p]] == d[p] for h in range(144) for p in range(400))
# base validation + H-orbit canonicalization
base = masks_from_tsv(os.path.join(HERE, 'base_out.tsv'))
def residual_from_full(m): return np.array([(m >> cand[j]) & 1 for j in range(N)], dtype=np.uint8)
def orbit_info(x):
    seen = {}
    for h in range(144):
        y = x[Hc[h]]
        seen[y.tobytes()] = y
    ck = min(seen.keys())
    stab = 144 // len(seen)
    return ck, len(seen), stab, seen
base_orbs = collections.defaultdict(list)
base_weights = {}; base_valid = 0
for idx, m, r in base:
    assert m.bit_count() == 100 and all((m >> c) & 1 for c in M['C4'])
    load = lpts[:, [l for l in range(400) if (m >> l) & 1]].sum(axis=1)
    assert (load == 2).all()
    base_valid += 1
    x = residual_from_full(m); ck, osz, sb, _ = orbit_info(x)
    base_orbs[ck].append(idx); base_weights[ck] = osz
base_stats = dict(solutions=len(base), valid=base_valid,
                  emitted_orbit_sizes=dict(collections.Counter(base_weights[ck] for ck in base_orbs for _ in base_orbs[ck])),
                  distinct_orbits=len(base_orbs), orbit_multiplicity=dict(collections.Counter(len(v) for v in base_orbs.values())),
                  distinct_orbit_size_hist=dict(collections.Counter(base_weights.values())),
                  raw_union_size=sum(base_weights.values()))
# emitted SAT orbit records
recs = [json.loads(l) for l in open(os.path.join(HERE, 'orbit_solutions.jsonl')) if l.strip()]
emitted = []
for r in recs:
    full = int(r['hex'], 16)
    load = lpts[:, [l for l in range(400) if (full >> l) & 1]].sum(axis=1)
    assert (load == 2).all() and full.bit_count() == 100 and all((full >> c) & 1 for c in M['C4'])
    x = residual_from_full(full); ck, osz, sb, seen = orbit_info(x)
    in_base = ck in base_orbs
    inter = (full & Y0).bit_count()
    emitted.append(dict(idx=r['idx'], hex=r['hex'], orbit_size=osz, stab=sb, valid=True,
                        in_baseline_orbits=in_base, baseline_orbit_indices=base_orbs.get(ck, []),
                        overlapY0=inter, distinct_orbit_members=len(seen)))
# ensure emitted orbits distinct
cks = []
for r in recs:
    full = int(r['hex'], 16); x = residual_from_full(full); ck, *_ = orbit_info(x); cks.append(ck)
assert len(set(cks)) == len(cks)
out = dict(
    task='task-192', status='bounded_incomplete_no_exact_total',
    baseline=base_stats,
    H_checks=dict(order=144, closure='exact (all 144x144 products in listed set)', inverse_closed=True,
                  incidence_compatible=True, demand_preserving=True),
    orbit_allsat=dict(method='PySAT CaDiCaL195, exact residual CNF 372 vars/20712 clauses; phase hint baseline last mask; each model validated residual demands exactly; block complete H-orbit by <=144 full-assignment clauses',
                      emitted_H_orbits=len(emitted), emitted_raw_weight=sum(e['orbit_size'] for e in emitted),
                      emitted=emitted, emitted_new_H_orbits_relative_to_baseline=sum(1 for e in emitted if not e['in_baseline_orbits']),
                      known_H_orbits_after_emission=len(base_orbs) + sum(1 for e in emitted if not e['in_baseline_orbits']),
                      per_orbit_solve_seconds=[r['solve_s'] for r in recs],
                      status='stopped after third emitted orbit; solver did not return fourth model in >15 min, no UNSAT/completeness claim'),
    limits=['No exhaustive count obtained.', '37296 remains conditional six-orbit target only; neither confirmed nor exceeded.', 'orbit-blocking ALLSAT correctness is sound/complete as an algorithm, but plain phase-seeded CaDiCaL stalled after 3 orbits; not a decisive run.', 'No outside-six-orbit witness observed among 3 emitted orbits (1 new H-orbit relative to the 87 baseline H-orbits: emitted idx1), but PSp classification of that new H-orbit is not certified here.'],
    files=dict(H_144x400='copied tracked round39', Hcand_144x372='copied tracked round39', base_out118='copied tracked round38', anchor_stats='copied tracked round38', enum_input='copied tracked round38'))
json.dump(out, open(os.path.join(HERE, 'summary.json'), 'w'), indent=2)
print(json.dumps(out, indent=2))
