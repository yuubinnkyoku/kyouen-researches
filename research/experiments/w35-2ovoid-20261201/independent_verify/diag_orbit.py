"""Diagnostic: are the transvection permutations genuine symplectic maps, and is
the orbit BFS producing genuine 52-subsets?  Resolves the conflict between
|Stab| = 8 (=> orbit 585000) and the BFS count 900001."""
import itertools
import json
import os
import random
import time
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
Q, N = 5, 4


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def norm(v):
    for c in v:
        if c:
            inv = pow(c, Q - 2, Q)
            return tuple((d * inv) % Q for d in v)
    raise ValueError


pts = sorted({norm(v) for v in itertools.product(range(Q), repeat=N) if any(v)})
IDX = {p: i for i, p in enumerate(pts)}
orth = [[(B(pts[i], pts[j]) == 0) for j in range(156)] for i in range(156)]
lines = set()
for i, j in itertools.combinations(range(156), 2):
    if orth[i][j]:
        lines.add(frozenset(IDX[norm(tuple((a * pts[i][k] + b * pts[j][k]) % Q
                                        for k in range(N)))]
                            for a in range(Q) for b in range(Q) if a or b))
lines = sorted(tuple(sorted(L)) for L in lines)
with open(os.path.join(HERE, "..", "..", "cis-constant-intersection-20261201",
                       "output", "w35_ovoid.json")) as fh:
    S = frozenset(json.load(fh)["points"])
S0 = tuple(sorted(S))


def transvection(v):
    return [IDX[norm(tuple((p[k] + B(p, v) * v[k]) % Q for k in range(N)))]
            for p in pts]


gens = [transvection(v) for v in pts]
bad_bijection = sum(1 for g in gens if sorted(g) != list(range(156)))
bad_orth = 0
for g in gens:
    for _ in range(30):
        a, b = random.randrange(156), random.randrange(156)
        if orth[a][b] != orth[g[a]][g[b]]:
            bad_orth += 1
print(f"[{time.time()-T0:4.1f}s] generators: {len(gens)}, non-bijections "
      f"{bad_bijection}, orthogonality violations {bad_orth}")

rng = random.Random(5)
bad_prod = 0
for _ in range(20):
    g = list(range(156))
    for _ in range(rng.randrange(2, 8)):
        t = gens[rng.randrange(156)]
        g = [t[x] for x in g]
    if sorted(g) != list(range(156)):
        bad_prod += 1
    for _ in range(60):
        a, b = rng.randrange(156), rng.randrange(156)
        if orth[a][b] != orth[g[a]][g[b]]:
            bad_prod += 1
print(f"    random products: orthogonality violations {bad_prod}")

# BFS with validation, capped small
seen = {S0}
dq = deque([S0])
bad_img = []
level = {S0: 0}
while dq and len(seen) < 20000:
    cur = dq.popleft()
    for g in gens:
        img = tuple(sorted(g[p] for p in cur))
        if len(set(img)) != 52:
            bad_img.append(img)
            continue
        if img not in seen:
            seen.add(img)
            dq.append(img)
print(f"[{time.time()-T0:4.1f}s] BFS to {len(seen)} images: images with "
      f"repeated points = {len(bad_img)}")
if bad_img:
    print("    example bad image:", bad_img[0][:10], "...")

# validate a sample of orbit elements really are 2-ovoids
ok = 0
for img in list(seen)[:200]:
    Si = set(img)
    if all(len(Si & set(L)) == 2 for L in lines):
        ok += 1
print(f"    sampled 200 orbit elements: {ok} are genuine 2-ovoids")

# is the orbit under a single generator small? (sanity of structure)
g = gens[0]
cur, n = S0, 1
while True:
    cur = tuple(sorted(g[p] for p in cur))
    n += 1
    if cur == S0 or n > 100:
        break
print(f"    cyclic closure under one generator: order {n-1 if cur == S0 else '>100'}")
