import itertools, json
from pathlib import Path

def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]

np_, lines = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
w29 = [1,7,14,19,20,24,35,39,44,47,49,57,62,67,69,72,73,85,90,95,99,103,108,112,113,123,125,131,141]
assert len(w29) == 29
hist = {}
for L in lines:
    k = len(set(L) & set(w29))
    hist[k] = hist.get(k,0)+1
print("hist", hist)
lines_through = {p: [] for p in w29}
for i,L in enumerate(lines):
    for p in L:
        if p in lines_through:
            lines_through[p].append(i)
print("lines per witness point", sorted(set(len(v) for v in lines_through.values())))
blocking = all(len(v)==6 for v in lines_through.values())
print("each on 6 lines:", blocking)
removable = []
for p in w29:
    S = set(w29) - {p}
    bad = [i for i,L in enumerate(lines) if not (set(L) & S)]
    if not bad:
        removable.append(p)
    print(f"remove {p:3d}: uncovered={len(bad):2d} {bad[:6]}")
print("REMOVABLE:", removable)
