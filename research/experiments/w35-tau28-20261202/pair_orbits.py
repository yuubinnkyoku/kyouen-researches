"""Orbit reduction for the extra-pair sweep: subgroup of the spread stabiliser acting on point pairs."""
import itertools, json, random, sys
from pathlib import Path
P = 5

def canon(v):
    for x in v:
        if x % P:
            inv = pow(int(x), -1, P); return tuple((inv*y) % P for y in v)
    raise ValueError

POINTS = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
IDX = {q: i for i, q in enumerate(POINTS)}
assert len(POINTS) == 156

def bform(x, y):
    return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % P

def transvection(v):
    M = []
    for i in range(4):
        e = tuple(1 if j == i else 0 for j in range(4))
        b = bform(e, v)
        M.append([(e[j] + b*v[j]) % P for j in range(4)])
    return M

def apply_mat(M, x):
    y = [sum(M[i][j]*x[i] for i in range(4)) % P for j in range(4)]
    return canon(tuple(y))

GENS = [transvection(v) for v in POINTS]
print("generators:", len(GENS))

# sanity: a transvection preserves B
M = GENS[0]; v = POINTS[0]
bad = 0
for x in POINTS[:40]:
    for y in POINTS[:40]:
        if bform(x, y) != bform(apply_mat(M, x), apply_mat(M, y)) % P: bad += 1
print("B preserved by first transvection (40x40 sample):", bad == 0)

def perm_of(M):
    return tuple(IDX[apply_mat(M, POINTS[i])] for i in range(156))

# board lines (from board.txt) to test spread preservation
def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]
NP, LINES = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
line_set = {frozenset(L) for L in LINES}
SPREAD = [0, 7, 14, 21, 28, 35, 58, 62, 66, 75, 79, 83, 87, 91, 100, 104, 108, 112, 116, 125, 129, 133, 137, 141, 150, 154]
spread_fs = frozenset(line_set.__iter__().__class__ and [frozenset(LINES[i]) for i in SPREAD])
def fixes_spread(perm):
    # lines of the spread must map to lines of the spread
    for i in SPREAD:
        img = frozenset(perm[p] for p in LINES[i])
        if img not in spread_fs: return False
    return True

rng = random.Random(20261202)
stab = []
tries = 0
while len(stab) < 12 and tries < 40000:
    tries += 1
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(14):
        t = GENS[rng.randrange(156)]
        M = [[sum(t[i][k]*M[k][j] for k in range(4)) % P for j in range(4)] for i in range(4)]
    perm = perm_of(M)
    if fixes_spread(perm):
        if perm not in stab: stab.append(perm)
print("stabiliser elements found:", len(stab), "tries:", tries)

# orbits of unordered pairs under <stab>
pairs = set(itertools.combinations(range(156), 2))
orbits = []
seen = set()
for pr in sorted(pairs):
    if pr in seen: continue
    orb = {pr}; frontier = [pr]; seen.add(pr)
    while frontier:
        nf = []
        for (a, b) in frontier:
            for g in stab:
                q = (g[a], g[b])
                q2 = (q[0], q[1]) if q[0] < q[1] else (q[1], q[0])
                if q2 not in orb:
                    orb.add(q2); nf.append(q2); seen.add(q2)
        frontier = nf
    orbits.append(sorted(orb))
print("pair orbits under found subgroup:", len(orbits))
sizes = sorted(len(o) for o in orbits)
print("orbit sizes:", sizes[:10], "...", sizes[-5:])
json.dump({"n_orbits": len(orbits), "orbit_sizes": sizes,
           "representatives": [o[0] for o in orbits]},
          open("research/experiments/w35-tau28-20261202/pair_orbits.json","w"), indent=1)
