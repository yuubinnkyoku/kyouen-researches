"""Build W(3,7) and compute the minimum blocking set inside unions of j pencils."""
import itertools, json, time
from pathlib import Path
Q = 7
def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q); return tuple((inv*y) % Q for y in v)
    raise ValueError
t0 = time.time()
POINTS = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(POINTS)}
np_ = len(POINTS); print("points:", np_, round(time.time()-t0, 1))
def bform(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % Q
lines = set()
for i in range(np_):
    pi = POINTS[i]
    for j in range(i+1, np_):
        if bform(pi, POINTS[j]) != 0: continue
        span = set()
        for a in range(Q):
            for b in range(Q):
                if (a, b) == (0, 0): continue
                w = tuple((a*pi[k] + b*POINTS[j][k]) % Q for k in range(4))
                span.add(IDX[canon(w)])
        if len(span) == Q+1: lines.add(tuple(sorted(span)))
LINES = sorted(lines); print("lines:", len(LINES), round(time.time()-t0, 1))
adj = [set() for _ in range(np_)]
for L in LINES:
    for a in L:
        for b in L:
            if a != b: adj[a].add(b)
print("degrees:", sorted(set(len(a) for a in adj)))
Path("research/experiments/tau-q7-and-w35-census-20261202").mkdir(parents=True, exist_ok=True)
out = Path("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")
with open(out, "w") as f:
    f.write(f"{np_} {len(LINES)}\n")
    for L in LINES: f.write(" ".join(map(str, L)) + "\n")
print("wrote", out, round(time.time()-t0, 1))
