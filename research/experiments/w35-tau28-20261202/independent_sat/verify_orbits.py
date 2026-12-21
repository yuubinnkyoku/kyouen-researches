"""Independently verify the 7 pair-orbits under the spread stabiliser.

Rebuilds W(3,5) from F_5^4 (same order as board.txt), finds spread-preserving
symplectic permutations by random products of transvections (seed 20261202), then
(a) fully verifies each generator: bijection, maps every board line to a board line,
    maps every spread line to a spread line;
(b) recomputes the orbits of unordered pairs and checks they partition 12090 pairs
    with the sizes / representatives of ../../../pair_orbits.json.
Writes my_orbits.json in this directory.
"""
import itertools
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P = 5


def canon(v):
    for x in v:
        if x % P:
            inv = pow(int(x), -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


POINTS = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
IDX = {q: i for i, q in enumerate(POINTS)}
assert len(POINTS) == 156


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


def transvection(v):
    M = []
    for i in range(4):
        e = tuple(1 if j == i else 0 for j in range(4))
        b = bform(e, v)
        M.append([(e[j] + b * v[j]) % P for j in range(4)])
    return M


def matmul(A, B):  # A after B  (A @ B)
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % P for j in range(4)] for i in range(4)]


def apply_mat(M, x):
    return canon(tuple(sum(M[i][j] * x[i] for i in range(4)) % P for j in range(4)))


def perm_of(M):
    return tuple(IDX[apply_mat(M, POINTS[i])] for i in range(156))


def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return np_, [vals[i * 6:(i + 1) * 6] for i in range(nl)]


NP, LINES = read_board(ROOT / "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
LINE_FS = {frozenset(L) for L in LINES}
SPREAD = [0, 7, 14, 21, 28, 35, 58, 62, 66, 75, 79, 83, 87, 91, 100, 104, 108,
          112, 116, 125, 129, 133, 137, 141, 150, 154]
SPREAD_FS = {frozenset(LINES[i]) for i in SPREAD}
assert len(SPREAD_FS) == 26

GENS = [transvection(v) for v in POINTS]

# --- (0) the board really is the F_5^4 symplectic model -------------------
# check: B(p,q)==0  <=>  p,q collinear  (full check over all pairs)
col = set()
for L in LINES:
    for a, b in itertools.combinations(L, 2):
        col.add((min(a, b), max(a, b)))
bad_B = 0
for (a, b) in itertools.combinations(range(NP), 2):
    zero = (bform(POINTS[a], POINTS[b]) == 0)
    if zero != ((a, b) in col):
        bad_B += 1
print("B==0 <-> collinear mismatches:", bad_B)
assert bad_B == 0


def fixes_spread(perm):
    return all(frozenset(perm[p] for p in LINES[i]) in SPREAD_FS for i in SPREAD)


def is_automorphism(perm):
    assert sorted(perm) == list(range(NP))
    return all(frozenset(perm[p] for p in L) in LINE_FS for L in LINES)


rng = random.Random(20261202)
stab = []
tries = 0
while len(stab) < 12 and tries < 40000:
    tries += 1
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(14):
        t = GENS[rng.randrange(156)]
        M = matmul(t, M)
    perm = perm_of(M)
    if fixes_spread(perm) and perm not in stab:
        stab.append(perm)
print("stabiliser generators:", len(stab), "tries:", tries)

ok_auto = [is_automorphism(g) for g in stab]
ok_spread = [fixes_spread(g) for g in stab]
print("all generators are automorphisms:", all(ok_auto), "all preserve the spread:", all(ok_spread))
assert all(ok_auto) and all(ok_spread)

# --- orbits of unordered pairs -------------------------------------------
pairs = list(itertools.combinations(range(NP), 2))
seen = set()
orbits = []
for pr in pairs:
    if pr in seen:
        continue
    orb = {pr}
    seen.add(pr)
    frontier = [pr]
    while frontier:
        nf = []
        for (a, b) in frontier:
            for g in stab:
                q = (g[a], g[b])
                q = (q[0], q[1]) if q[0] < q[1] else (q[1], q[0])
                if q not in orb:
                    orb.add(q)
                    nf.append(q)
                    seen.add(q)
        frontier = nf
    orbits.append(sorted(orb))

sizes = sorted(len(o) for o in orbits)
reps = [o[0] for o in orbits]
covered = sum(sizes)
print("n_orbits:", len(orbits), "sizes:", sizes, "sum:", covered, "of", len(pairs))
assert covered == len(pairs) == 12090
assert len(set().union(*orbits)) == 12090

ref = json.loads((HERE.parent / "pair_orbits.json").read_text(encoding="utf-8"))
same = (ref["n_orbits"] == len(orbits) and sorted(ref["orbit_sizes"]) == sizes
        and [tuple(r) for r in ref["representatives"]] == [tuple(r) for r in reps])
print("matches ../../../pair_orbits.json:", same)
print("reps:", reps)
json.dump({"n_orbits": len(orbits), "orbit_sizes": sizes,
           "representatives": [list(r) for r in reps],
           "n_generators": len(stab),
           "generators_are_automorphisms": all(ok_auto),
           "generators_preserve_spread": all(ok_spread),
           "B_zero_iff_collinear_mismatches": bad_B,
           "pairs_covered": covered,
           "matches_parent_pair_orbits_json": same},
          open(HERE / "my_orbits.json", "w", encoding="utf-8"), indent=1)
print("wrote my_orbits.json")
