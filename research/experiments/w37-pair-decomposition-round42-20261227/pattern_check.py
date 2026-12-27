import sys, os, collections, json
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze, load_masks

A = analyze()
pvs = [j for j, l in A['pair_vars']]
linesA = {0, 3, 5}; linesB = {6, 8, 11}  # X_A, X_B
# blocks
A_block = set(range(0, 6)); B_block = set(range(6, 12))
# O6 matched pairs
O6 = {(0, 1), (2, 5), (3, 4), (6, 9), (7, 8), (10, 11)}
# E cross pairs within a block = X-Y within block
E = set()
for grp, X in [(A_block, {0, 3, 5}), (B_block, {6, 8, 11})]:
    Y = grp - X
    for a in X:
        for b in Y:
            E.add(tuple(sorted((a, b))))
E = frozenset(E)
print('E size', len(E), 'O6 subset E?', O6 <= E)
M = set()
for grp, X in [(A_block, {0, 3, 5}), (B_block, {6, 8, 11})]:
    Y = grp - X
    for S in (X, Y):
        S = sorted(S)
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                M.add((S[i], S[j]))
M = frozenset(M)
print('M size', len(M), 'M disjoint E?', not (M & E), 'E|M', len(E | M), 'all within-block pairs', len(E | M))

def predict(P):
    """Return predicted count from empirical structural pattern, or 0."""
    P = set(P)
    k = len(P)
    if k == 0:
        return 15552
    if k == 1:
        return 1344
    if k == 2:
        (a, b) = sorted(P)
        if (a in A_block) != (b in A_block):
            return 80
        if (a, b) in O6:
            return 132
        if (a, b) in M:
            return 72
        return 0
    if k == 3:
        # M pair in one block + single in the other; no other pattern.
        inA = sorted(x for x in P if x in A_block)
        inB = sorted(x for x in P if x in B_block)
        if len(inA) == 2 and len(inB) == 1 and tuple(inA) in M:
            return 14
        if len(inB) == 2 and len(inA) == 1 and tuple(inB) in M:
            return 14
        return 0
    if k == 4:
        inA = tuple(sorted(x for x in P if x in A_block))
        inB = tuple(sorted(x for x in P if x in B_block))
        if len(inA) == 2 and len(inB) == 2 and inA in O6 and inB in O6:
            return 8
        return 0
    return 0

masks = load_masks()
byP = collections.Counter()
for lab, m in masks:
    P = tuple(i for i, j in enumerate(pvs) if (m >> A['cand'][j]) & 1)
    byP[P] += 1
print('known distinct', len(byP))
allP = [tuple(i for i in range(12) if (mask >> i) & 1) for mask in range(4096)]
pred = {P: predict(P) for P in allP}
bad = [(P, byP.get(P, 0), pred[P]) for P in allP if pred[P] != byP.get(P, 0)]
print('mismatch predicted vs known over all4096:', len(bad), bad[:10])
print('pred nonzero', sum(1 for v in pred.values() if v), 'sum predicted', sum(pred.values()), 'sum known', sum(byP.values()))
# count by k predicted
print('pred by k', dict(sorted(collections.Counter(len(P) for P, v in pred.items() if v).items())))
# verify predicted fits within census masks: for every predicted nonzero P there are known exact count; yes via mismatch.

# save structure.json
cand = A['cand']
lines = A['lines']
pair_info = []
for i, q in enumerate(pvs):
    pair_info.append(dict(pair_idx=i, var0=q, var1=q + 1, line=cand[q],
                          d1_endpoints=[A['d1idx'][p] for p in A['line_hits_D1'][q]],
                          d1_points=A['line_hits_D1'][q], d2_points=A['line_hits_D2'][q]))
X_A = sorted({0, 3, 5}); Y_A = sorted(A_block - set(X_A)); X_B = sorted({6, 8, 11}); Y_B = sorted(B_block - set(X_B))
# neutral meet patterns
neutral_patterns = collections.Counter()
for j, l in A['neut_vars']:
    pts = set(lines[l]) & set(A['D2'])
    met = tuple(i for i, q in enumerate(pvs) if pts & set(A['line_hits_D2'][q]))
    neutral_patterns[met] += 1
# summarize counts
summary_patterns = dict(
    none=neutral_patterns[()],
    same_block_E_pairs=sum(v for k, v in neutral_patterns.items() if len(k) == 2),
    cross_Mpairs_size4=sum(v for k, v in neutral_patterns.items() if len(k) == 4),
)
# singleton target map stats
targets = collections.defaultdict(collections.Counter)
for j, l in A['sing_vars']:
    u = A['line_hits_D1'][j][0]
    own = [i for i, q in enumerate(pvs) if u in A['line_hits_D1'][q]][0]
    pts = set(lines[l]) & set(A['D2'])
    met = [i for i, q in enumerate(pvs) if pts & set(A['line_hits_D2'][q])]
    assert len(met) == 1
    targets[own][met[0]] += 1
# verify each own q maps to all 6 opposite block with count2, and by endpoint one each
by_endpoint_target = collections.defaultdict(collections.Counter)
for j, l in A['sing_vars']:
    u = A['line_hits_D1'][j][0]
    pts = set(lines[l]) & set(A['D2'])
    met = [i for i, q in enumerate(pvs) if pts & set(A['line_hits_D2'][q])][0]
    by_endpoint_target[u][met] += 1

structure = dict(
    task='task-201 pair-decomposition residual',
    sources=dict(cnf_meta='research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json',
                 census='research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv',
                 orbits='scratch/pair-decomp-round42/root_pair_orbits.tsv'),
    counts=dict(nvars=372, ndem1=24, ndem2=372, neutral=216, singleton=144, pair=12,
                neutral_meet=summary_patterns,
                singleton_each_meets_own_at_D1_and_one_opposite_block_at_D2=True),
    pair_lines=pair_info,
    blocks=dict(A=list(range(6)), B=list(range(6, 12)),
                note='A pair-lines connect D1 points on anchor lines 0 and 329; B connect anchor 7 and 16; opposite pairs are disjoint.',
                anchor_cycle=[0, 7, 329, 16], D0_intersections=[0, 104, 360, 2],
                color=dict(X_A=X_A, Y_A=Y_A, X_B=X_B, Y_B=Y_B,
                           note='E=within-block cross-color pairs; M=within-block same-color pairs.')),
    pair_types=dict(O6=sorted(O6), E_cross_color=sorted(E), E_cross_color_nonO6_neutral_only=sorted(E - O6), M_same_color=sorted(M), cross_block_count=36),
    neutral_meet_sets_by_line=dict(sorted((','.join(map(str, k)), v) for k, v in neutral_patterns.items())),
    singleton_targets_by_own=dict((str(q), dict(v)) for q, v in targets.items()),
    singleton_by_endpoint_target=dict((str(u), dict(v)) for u, v in by_endpoint_target.items()),
    known_census=dict(models=len(masks), distinct_P=len(byP),
                      per_P_frequency_hist=dict(sorted(collections.Counter(byP.values()).items())),
                      predicted_pattern=dict(k0='15552', k1='all12 x1344', k2='cross-block x80; within-block O6 x132; within-block M same-color x72; E\\O6 cross-color x0',
                                             k3='M pair in one block + single in other x14', k4='O6 pair in each block x8', k5plus='0'),
                      pattern_matches_all_4096_exactly=(len(bad) == 0), predicted_total=sum(pred.values())),
    LP_relaxation=dict(total_orbit_reps=112, infeasible_orbit_indices=[56, 105],
                       infeasible_detail='idx56 k=8 mask383; idx105 k=8 mask1751; all other110 incl102 excluded are LP feasible'),
    CPSAT_probe_single_worker_10s={'idx11_k5': 'INFEASIBLE 0.970s', 'idx111_k12': 'INFEASIBLE 0.685s',
                                   'idx57_k4_known': 'OPTIMAL/FEASIBLE 0.331s',
                                   'idx3,5,6,0,1,2,13,16,18': 'UNKNOWN at10s'},
    solver_notes=dict(cadical195_no_phases='idx0,idx3,idx11 no result at20k conflicts (~1.2-1.8s); idx0 with known-mask phases solves 0 conflicts',
                      caveat='CP-SAT/LP statuses are bounded probes, not proofs for UNKNOWN. Pattern classification is empirical on known37296 only.'),
)
with open(os.path.join(os.path.dirname(__file__), 'structure.json'), 'w') as f:
    json.dump(structure, f, indent=1)
print('wrote structure.json')
