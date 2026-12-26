import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
W = wplane.build(7)
lines = [list(L) for L in W['iso_lines']]
ptr = W['lines_through']
D = json.load(open(os.path.join(HERE, 'setup_data.json')))
A = set(D['A']); R = set(D['R'])

def loads(C):
    L = [0]*400
    for li in C:
        for p in lines[li]:
            L[p] += 1
    return L

for name, target, forbid in [('C0_A', A, R), ('C0_R', set(D['C0_R']), A)]:
    C0 = D[name]
    L = loads(C0)
    lo = sorted(p for p in range(400) if L[p] < 4)
    hi = sorted(p for p in range(400) if L[p] > 4)
    print('===', name, 'size', len(C0), 'E', sum((x-4)**2 for x in L), 'lo', len(lo), 'hi', len(hi))
    # for each high point, selected movable lines through it and their high-point coverage
    oldlines = [li for li in C0 if li not in target]
    print(' movable selected', len(oldlines), 'movable unselected allowed', 400 - len(set(C0) | forbid))
    # selected line coverage of hi points
    covhi = {li: [p for p in lines[li] if p in hi] for li in oldlines}
    covhi = {k:v for k,v in covhi.items() if v}
    print(' selected movable lines touching hi:', len(covhi), 'multiplicity histogram', {k: sum(1 for v in covhi.values() if len(v)==k) for k in range(1,9)})
    # how many target lines touch hi (they are fixed, cannot remove)
    targ_hi = sum(1 for li in target if any(p in hi for p in lines[li]))
    print(' target lines touching hi:', targ_hi, ' target lines through hi total incidences', sum(1 for li in target for p in lines[li] if p in hi))
    # hi points coverage by fixed target lines
    fixedcov = {p: sum(1 for li in target if p in lines[li]) for p in hi}
    print(' hi points fixed target coverage hist', {k: sum(1 for v in fixedcov.values() if v==k) for k in range(0,4)})
    # unselected allowed lines touching lo
    unsel = [li for li in range(400) if li not in set(C0) and li not in forbid]
    covlo = {li: [p for p in lines[li] if p in lo] for li in unsel}
    covlo = {k:v for k,v in covlo.items() if v}
    print(' unselected allowed lines touching lo:', len(covlo), 'multiplicity histogram', {k: sum(1 for v in covlo.values() if len(v)==k) for k in range(1,9)})
    # greedy coverage: union of selected lines touching hi vs all hi
    likely = set()
    for li,v in covhi.items(): likely.update(v)
    print(' hi covered by movable selected:', len(likely), '/', len(hi))
    likely2 = set()
    for li,v in covlo.items(): likely2.update(v)
    print(' lo covered by unselected allowed:', len(likely2), '/', len(lo))
    # Number of lines touching hi (any selected) that are movable, per hi point
    for p in hi[:5]:
        print('  hi point', p, 'load', L[p], 'movsel through', [li for li in ptr[p] if li in set(oldlines)], 'target through', [li for li in ptr[p] if li in target])
    for p in lo[:5]:
        print('  lo point', p, 'load', L[p], 'unsel allowed through', [li for li in ptr[p] if li in set(unsel)])
