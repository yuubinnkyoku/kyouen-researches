"""Final independent checks: search result validation, orbit details, double pencil."""
import json, os
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.abspath(os.path.join(HERE, '..', '..', 'w35-close-k1-tau-20261201', 'independent_tau', 'board.txt'))

def parse_board(path):
    with open(path) as f:
        rows = [list(map(int, l.split())) for l in f if l.strip()]
    n, m = rows[0]
    return n, m, [tuple(sorted(r)) for r in rows[1:]]
N, M, BL = parse_board(BOARD)
nbr = [0]*N
for L in BL:
    mask = sum(1 << p for p in L)
    for p in L:
        nbr[p] |= mask
for p in range(N):
    nbr[p] &= ~(1 << p)

with open(os.path.join(HERE, 'structural.json')) as f: S = json.load(f)
with open(os.path.join(HERE, 'orbits.json')) as f: O = json.load(f)
with open(os.path.join(HERE, 'w29_checks.json')) as f: W = json.load(f)
with open(os.path.join(HERE, 'search_results.json')) as f: R = json.load(f)
SP = S['first_spread']
SP_LINES = [BL[li] for li in SP]
cls_of = {}
for ci, L in enumerate(SP_LINES):
    for p in L: cls_of[p] = ci
nonspread = [li for li in range(M) if li not in set(SP)]
W29 = set(W['W29']); E29 = set(W['extras_w29'])

# ---------- search result validation ----------
print('=== search results ===')
total_nodes = 0
for case in R['cases']:
    total_nodes += case['nodes']
    if case['verdict'] == 'SAT':
        sol = case['solution']
        assert len(sol) == 26 and len(set(sol)) == 26
        assert all(p not in E29 for p in sol)
        assert [cls_of[p] for p in sol] == list(range(26)), 'not a transversal'
        C = set(sol) | set(case_extras) if False else None
        extras = set()
        # extras were exactly the case's fixed extras; recover from name via E29 for w29_3
        if case['name'] == 'w29_3': extras = E29
        C = set(sol) | extras
        assert len(C) == 26 + case['k']
        bad = [li for li in range(M) if not (C & set(BL[li]))]
        assert not bad, bad
        print(case['name'], 'SAT nodes', case['nodes'], 'size', len(C),
              'blocking yes', 'equals W29:', C == W29,
              'intersection with W29:', len(C & W29))
        # verify W29 itself is a completion for these extras
        T29 = W29 - E29
        assert len(T29) == 26 and len(set(T29)) == 26
        assert sorted(cls_of[p] for p in T29) == list(range(26))
        assert all(any(p in set(BL[li]) for p in T29) for li in nonspread if not (E29 & set(BL[li])))
        print('  W29 itself is a valid transversal completion for the same extras: yes')
    else:
        print(case['name'], 'UNSAT nodes', case['nodes'])
print('total UNSAT-7 nodes:', sum(c['nodes'] for c in R['cases'] if c['name'].startswith('rep_')))
print('zero case:', [c for c in R['cases'] if c['name'] == 'zero_0'])

# ---------- orbits ----------
print('\n=== pair orbits ===')
sz = {}
for s, reps in zip(O['orbit_sizes'], O['orbit_representatives']):
    sz[tuple(reps)] = s
for rep in ([0,1],[0,6],[0,7],[0,9],[0,31],[0,36],[0,51]):
    print('orbit of', rep, 'size', sz.get(tuple(rep)))
print('orbit size multiset:', sorted(O['orbit_sizes']), 'sum', sum(O['orbit_sizes']))
print('group order:', O['group_order'], 'generators:', O['num_generators'])
print('reps as a set match claim:', set(map(tuple, O['orbit_representatives'])) == {tuple(x) for x in ([0,1],[0,6],[0,7],[0,9],[0,31],[0,36],[0,51])})

# ---------- cap identity on random sets / every spread ----------
print('\n=== cap identity ===')
import random
random.seed(1)
for trial in range(200):
    k = random.choice([26, 27, 28, 29])
    Cset = set(random.sample(range(N), k))
    for sp in S['spreads']:
        tot = sum(len(Cset & set(BL[li])) - 1 for li in sp)
        assert tot == k - 26, (k, tot)
print('for 200 random sets of size 26..29 and all 300 spreads: sum(|C cap L|-1)=|C|-26')

# ---------- double pencil ----------
print('\n=== double pencil ===')
x, y = 77, 146
assert (nbr[x] >> y) & 1, 'x,y not collinear'
perp = lambda p: (nbr[p] | (1 << p))
Px, Py = perp(x), perp(y)
D = Px | Py
Dpts = [p for p in range(N) if (D >> p) & 1]
Dset = set(Dpts)
print('|perp(x)|=%d |perp(y)|=%d |intersection|=%d |D|=%d' % (bin(Px).count('1'), bin(Py).count('1'), bin(Px & Py).count('1'), len(Dpts)))
assert len(Dpts) == 56
Lxy = [li for li in range(M) if x in BL[li] and y in BL[li]]
assert len(Lxy) == 1
L = set(BL[Lxy[0]])
forced = sorted(L - {x, y})
print('line xy =', sorted(L), 'forced points =', forced, 'count', len(forced))
assert len(forced) == 4
# forced: every other line through z meets D only in z
for z in forced:
    for li in range(M):
        Lz = set(BL[li])
        if z in Lz and li != Lxy[0]:
            inter = Lz & Dset
            assert inter == {z}, (z, li, inter)
print('forced check: every non-xy line through each forced point meets D only at that point')
U = sorted({p for p in range(N) if (Px >> p) & 1} - L)
W = sorted({p for p in range(N) if (Py >> p) & 1} - L)
print('|U|=%d |W|=%d' % (len(U), len(W)))
assert len(U) == len(W) == 25
adj = {u: [w for w in W if (nbr[u] >> w) & 1] for u in U}
assert all(len(v) == 5 for v in adj.values())
degW = Counter(w for u in U for w in adj[u])
assert all(degW[w] == 5 for w in W)
print('U-W collinearity graph: 5-regular bipartite on 25+25')

# Hopcroft-Karp / simple augmenting path maximum matching
matchW = {}
def try_aug(u, seen):
    for w in adj[u]:
        if w in seen: continue
        seen.add(w)
        if w not in matchW or try_aug(matchW[w], seen):
            matchW[w] = u
            return True
    return False
mm = 0
for u in U:
    if try_aug(u, set()): mm += 1
print('maximum matching size:', mm)
assert mm == 25

W29inD = W29 <= Dset
print('W29 subset of D:', W29inD, '|W29|=', len(W29))
assert W29inD
assert set(forced) <= W29
cover = (W29 & set(U)) | (W29 & set(W))
print('|W29 cap (U union W)| =', len(cover), '(should be 25); vertex cover of U-W graph:',
      all((u in cover) or (w in cover) for u in U for w in adj[u]))
assert len(cover) == 25
assert all((u in cover) or (w in cover) for u in U for w in adj[u])
print('double pencil min by theorem (4 forced + min vertex cover 25) =', 4 + mm)

data = {
    'D_size': len(Dpts), 'perp_size': 31, 'intersection': 6,
    'forced': forced, 'U': U, 'W': W, 'matching': mm,
    'W29_in_D': W29inD, 'W29_cover_size': len(cover),
    'min_double_pencil': 4 + mm,
}
with open(os.path.join(HERE, 'pencil_checks.json'), 'w') as f:
    json.dump(data, f)
print('wrote pencil_checks.json')
