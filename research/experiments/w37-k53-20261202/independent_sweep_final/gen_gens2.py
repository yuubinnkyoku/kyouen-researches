import itertools, json, random
from pathlib import Path
P = 7
def canon(v):
    for x in v:
        if x % P:
            inv = pow(int(x), -1, P); return tuple((inv*y) % P for y in v)
    raise ValueError
POINTS = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
IDX = {q: i for i, q in enumerate(POINTS)}
def bf(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % P
def transvection(v):
    M = []
    for i in range(4):
        e = tuple(1 if j == i else 0 for j in range(4))
        b = bf(e, v); M.append([(e[j] + b*v[j]) % P for j in range(4)])
    return M
def apply_mat(M, x):
    return canon(tuple(sum(M[i][j]*x[i] for i in range(4)) % P for j in range(4)))
GENS = [transvection(v) for v in POINTS]
def perm_of(M): return tuple(IDX[apply_mat(M, POINTS[i])] for i in range(400))
toks = Path("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt").read_text().split()
np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
LINES = [vals[i*per:(i+1)*per] for i in range(nl)]
sp = Path("research/experiments/w37-k53-20261202/independent_dfs/spread_w37.txt").read_text().split()
SPREAD = [int(x) for x in sp if x.strip().lstrip("-").isdigit()][:50]
spread_fs = frozenset(frozenset(LINES[i]) for i in SPREAD)
def fixes_spread(perm):
    return all(frozenset(perm[p] for p in LINES[i]) in spread_fs for i in SPREAD)
rng = random.Random(7); stab = []; tries = 0
while len(stab) < 8 and tries < 400000:
    tries += 1
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(14):
        t = GENS[rng.randrange(400)]
        M = [[sum(t[i][k]*M[k][j] for k in range(4)) % P for j in range(4)] for i in range(4)]
    perm = perm_of(M)
    if fixes_spread(perm) and perm not in stab: stab.append(perm)
reps_path = Path("research/experiments/tau-q7-and-w35-census-20261202/independent_q7_machinery/reps_m3.txt")
reps = [tuple(map(int, l.split())) for l in reps_path.read_text().split("\n") if l.strip()]
out = Path("research/experiments/w37-k53-20261202/independent_sweep_final")
(out/"gens_q7.txt").write_text("\n".join(" ".join(map(str, g)) for g in stab), encoding="utf-8")
(out/"reps_q7.txt").write_text("\n".join(" ".join(map(str, r)) for r in reps), encoding="utf-8")
(out/"spread_q7.txt").write_text(" ".join(map(str, SPREAD)), encoding="utf-8")
print("gens:", len(stab), "tries:", tries, "| reps:", len(reps), "| spread:", len(SPREAD))
# sanity: identity/orbit sizes of pairs?
g = stab[0]
print("first gen fixes points:", sum(1 for i in range(400) if g[i] == i))
