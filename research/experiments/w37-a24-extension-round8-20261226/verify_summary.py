import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
W = wplane.build(7)
lines = [sorted(L) for L in W['iso_lines']]
D = json.load(open(os.path.join(HERE, 'setup_data.json')))
A, R = set(D['A']), set(D['R'])

def loads(C):
    L = [0]*400
    for li in C:
        for p in lines[li]: L[p] += 1
    return L
def hist(L):
    h = {}
    for x in L: h[x] = h.get(x, 0) + 1
    return h
def summary(C, target, forbid):
    return dict(size=len(set(C)), hist=hist(loads(C)), E=sum((x-4)**2 for x in loads(C)),
                target_included=len(target & set(C)), forbid_present=len(forbid & set(C)), distinct=len(set(C)))

print('C0_A', summary(D['C0_A'], A, R))
print('C0_R', summary(D['C0_R'], R, A))
print('C0_R200', summary(D['C0_R200'], R, A), 'removed', D['C0_R200_removed'])
for fn, target, forbid in [('ls_A_sa1.out', A, R), ('ls_A_tabu1.out', A, R), ('ls_A_tabu11.out', A, R), ('ls_A_tabu12.out', A, R),
                            ('ls_R_tabu21.out', R, A), ('ls_R_sa31.out', R, A)]:
    p = os.path.join(HERE, fn)
    if not os.path.exists(p): continue
    C = []
    for ln in open(p):
        ln = ln.strip()
        if ln and not ln.startswith('#'):
            C += [int(x) for x in ln.split()]
    print(fn, summary(C, target, forbid))
print('--- LNS logs')
for fn in ['lns_A_full.log', 'lns_A_98_85.log', 'lns_A_full352.log']:
    p = os.path.join(HERE, fn)
    if os.path.exists(p):
        print('##', fn)
        for ln in open(p):
            if 'orient' in ln or 'touching' in ln or 'trial' in ln or 'done' in ln or 'SOLUTION' in ln:
                print('  ', ln.strip())
