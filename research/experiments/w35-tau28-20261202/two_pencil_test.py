"""Sample 29-point blocking sets (min-conflicts) and test two-pencil containment."""
import itertools, json, random, sys
from pathlib import Path

def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]

NP, LINES = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
lines_through = [[] for _ in range(NP)]
for i, L in enumerate(LINES):
    for p in L: lines_through[p].append(i)
# collinearity
coll = [set() for _ in range(NP)]
for L in LINES:
    for a in L:
        for b in L:
            if a != b: coll[a].add(b)

def uncovered(C):
    S = set(C)
    return [i for i, L in enumerate(LINES) if not (S & set(L))]

def minconflicts(n, iters=200000, seed=0):
    rng = random.Random(seed)
    C = set(rng.sample(range(NP), n))
    unc = set(uncovered(C))
    best = len(unc)
    for it in range(iters):
        if not unc: return sorted(C)
        # pick a random uncovered line, add one of its points, remove a random point (keeping size)
        L = LINES[rng.choice(sorted(unc))]
        add = rng.choice(L)
        # choose a point to remove: one whose lines have many other C-points
        rem = rng.choice(sorted(C - {add}))
        C2 = (C - {rem}) | {add}
        unc2 = set(uncovered(C2))
        if len(unc2) <= len(unc) or rng.random() < 0.02:
            C = C2; unc = unc2
        if len(unc) < best:
            best = len(unc)
        if not unc:
            return sorted(C)
    return None

def in_two_pencil(C, coll):
    """C subset of perp(x) u perp(y), x,y collinear."""
    S = set(C)
    for x in range(NP):
        outside = S - coll[x] - {x}
        if not outside: return (x, None)
        c = next(iter(outside))
        for y in coll[c]:
            if y == x: continue
            if y not in coll[x]: continue
            if outside <= coll[y] | {y}: return (x, y)
    return None

found = {}
t0 = __import__("time").time()
for seed in range(40):
    C = minconflicts(29, iters=60000, seed=seed)
    if C:
        found[tuple(C)] = C
print("distinct 29-sets:", len(found), "in", round(__import__("time").time()-t0,1), "s")
res = []
for C in found.values():
    tp = in_two_pencil(C, coll)
    hist = {}
    for L in LINES:
        k = len(set(L) & set(C)); hist[k] = hist.get(k,0)+1
    E = sum(c*(c-1)//2 for c in hist.values())
    res.append({"points": C, "two_pencil": tp, "hist": hist, "E": E})
non = [r for r in res if r["two_pencil"] is None]
print("contained in a two-pencil:", len(res)-len(non), "/", len(res))
print("E distribution:", sorted(set(r["E"] for r in res)))
print("hist distribution:", sorted(set(tuple(sorted(r["hist"].items())) for r in res)))
if non:
    print("COUNTEREXAMPLE (not two-pencil):", non[0]["points"], non[0]["hist"])
Path("research/experiments/w35-tau28-20261202/two_pencil_conjecture.json").write_text(
    json.dumps({"n29_sampled": len(res), "in_two_pencil": len(res)-len(non),
                "examples": res[:5]}, indent=1), encoding="utf-8")
