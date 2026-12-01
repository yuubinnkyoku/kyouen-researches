"""Construct explicit automorphisms of the board (via coordinate model), verify they are
genuine automorphisms and preserve the fixed spread, then recompute the 7 pair orbits."""
import json, os, random, time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.abspath(os.path.join(HERE, '..', '..', 'w35-close-k1-tau-20261201', 'independent_tau', 'board.txt'))
with open(os.path.join(HERE, 'isomorphism.json')) as f:
    ISO = json.load(f)
with open(os.path.join(HERE, 'structural.json')) as f:
    STRUCT = json.load(f)
phi = ISO['phi']; psi = ISO['psi']
MP = [tuple(v) for v in ISO['model_points']]
ML = set(tuple(L) for L in ISO['model_lines'])
mpt_lines = [[] for _ in range(156)]
for li, L in enumerate(ML):
    for p in L:
        mpt_lines[p].append(li)

def parse_board(path):
    with open(path) as f:
        rows = [list(map(int, l.split())) for l in f if l.strip()]
    n, m = rows[0]
    return n, m, [tuple(sorted(r)) for r in rows[1:]]
N, M, BL = parse_board(BOARD)
BLset = set(BL)

def form(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % 5

def nrm(v):
    for x in v:
        if x:
            inv = pow(x, -1, 5)
            return tuple((y*inv) % 5 for y in v)
    raise ValueError
MPIDX = {v: i for i, v in enumerate(MP)}

# fixed spread (board line ids), first spread from structural enumeration
SPREAD_B = [tuple(STRUCT['first_spread'])] if False else None
SPREAD_B = [tuple(BL[li]) for li in STRUCT['first_spread']]
assert len(SPREAD_B) == 26
SPREAD_M = [tuple(sorted(phi[p] for p in L)) for L in SPREAD_B]
assert all(L in ML for L in SPREAD_M)
assert len(set(SPREAD_M)) == 26
# partition check
cov = set()
for L in SPREAD_B:
    assert not (cov & set(L)); cov |= set(L)
assert len(cov) == 156
SPREAD_M_SET = set(SPREAD_M)

# all transvections in the model (c=1 and c=2 variants)
def transvection(v, c):
    v = tuple(v)
    perm = [0]*156
    for i, x in enumerate(MP):
        b = form(x, v)
        y = nrm(tuple((x[t] + c*b*v[t]) % 5 for t in range(4)))
        perm[i] = MPIDX[y]
    return tuple(perm)

TR = []
for v in MP:
    for c in (1, 2):
        TR.append(transvection(v, c))
print('transvections:', len(TR), 'distinct:', len(set(TR)))

def apply(p, perm):
    return tuple(perm[x] for x in p)

def perm_mul(g, h):
    return tuple(g[h[i]] for i in range(156))

def is_genuine_auto(perm):
    for L in ML:
        if tuple(sorted(perm[p] for p in L)) not in ML:
            return False
    return True

def preserves_spread(perm):
    imgs = set()
    for L in SPREAD_M:
        im = tuple(sorted(perm[p] for p in L))
        if im not in ML:
            return False
        imgs.add(im)
    return imgs == SPREAD_M_SET

# random search inside the spread stabiliser
random.seed(20261202)
gens = []
t0 = time.time()
trials = 0
while len(gens) < 10 and trials < 20000:
    trials += 1
    k = random.choice((2, 2, 3))
    g = (1,) * 0
    g = list(range(156))
    for _ in range(k):
        t = random.choice(TR)
        g = [t[g[i]] for i in range(156)]
    g = tuple(g)
    if preserves_spread(g):
        if g not in gens:
            gens.append(g)
print('random trials:', trials, 'spread-preserving generators:', len(gens), 'time %.2fs' % (time.time()-t0))
assert gens

# verify every generator is a genuine automorphism of the board too (conjugated to board)
for g in gens:
    assert is_genuine_auto(g), 'model automorphism check failed'
    bperm = tuple(psi[g[phi[p]]] for p in range(N))
    for L in BL:
        assert tuple(sorted(bperm[p] for p in L)) in BLset
    assert {tuple(sorted(bperm[p] for p in L)) for L in SPREAD_B} == set(SPREAD_B)
print('all generators verified as genuine automorphisms of board and spread-preserving')

# group closure on model point permutations
t0 = time.time()
ident = tuple(range(156))
seen = {ident: 0}
frontier = [ident]
while frontier:
    nf = []
    for g in frontier:
        for h in gens:
            k = tuple(h[g[i]] for i in range(156))
            if k not in seen:
                seen[k] = len(seen)
                nf.append(k)
    frontier = nf
print('group order (projective, on 156 points):', len(seen), 'closure time %.2fs' % (time.time()-t0))

# ---- pair orbits ----
pairs = [(a, b) for a in range(N) for b in range(a+1, N)]
assert len(pairs) == 12090
pidx = {p: i for i, p in enumerate(pairs)}
# generator action on pairs (board side)
gens_b = [tuple(psi[g[phi[p]]] for p in range(N)) for g in gens]

parent = list(range(len(pairs)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
def union(x, y):
    rx, ry = find(x), find(y)
    if rx != ry:
        parent[rx] = ry

for i, (a, b) in enumerate(pairs):
    for g in gens_b:
        x, y = g[a], g[b]
        if x > y:
            x, y = y, x
        j = pidx[(x, y)]
        union(i, j)
orbits = defaultdict(list)
for i, p in enumerate(pairs):
    orbits[find(i)].append(p)
ob = sorted(orbits.values(), key=lambda v: (len(v), v[0]))
print('orbit sizes:', [len(o) for o in ob], 'sum', sum(len(o) for o in ob))
print('orbit representatives:', [o[0] for o in ob])
expected = [78, 156, 156, 1950, 1950, 3900, 3900]
print('sizes match claim:', [len(o) for o in ob] == expected)
print('reps match claim:', [list(o[0]) for o in ob] == [[0,1],[0,6],[0,7],[0,9],[0,31],[0,36],[0,51]])

out = {
    'num_generators': len(gens),
    'group_order': len(seen),
    'random_trials': trials,
    'orbit_sizes': [len(o) for o in ob],
    'orbit_representatives': [list(o[0]) for o in ob],
    'orbit_members': [[list(p) for p in o] for o in ob],
    'generators_board': [list(g) for g in gens_b],
    'generators_model': [list(g) for g in gens],
}
with open(os.path.join(HERE, 'orbits.json'), 'w') as f:
    json.dump(out, f)
print('wrote orbits.json')
