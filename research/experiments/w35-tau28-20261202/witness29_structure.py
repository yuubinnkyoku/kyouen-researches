import itertools, json
from pathlib import Path

def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]

np_, lines = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
W = [1,7,14,19,20,24,35,39,44,47,49,57,62,67,69,72,73,85,90,95,99,103,108,112,113,123,125,131,141]
S = set(W)
multi = [(i,len(S & set(L))) for i,L in enumerate(lines) if len(S & set(L)) >= 2]
print("multi lines (line idx, k, points):")
for i,k in multi:
    print(" ", i, k, lines[i], "  C-points:", sorted(S & set(lines[i])))
# degree of each witness point in collinear graph
deg = {p:0 for p in W}
coll = {}
for p in W:
    coll[p] = sorted({q for q in W if q != p and any(q in L and p in L for L in lines)})
    deg[p] = len(coll[p])
print("deg distribution:", {d: sorted([p for p in W if deg[p]==d]) for d in sorted(set(deg.values()))})
# lines through each point
print()
print("point : k-profile of its 6 lines")
for p in W:
    ks = sorted([len(S & set(lines[i])) for i in range(len(lines)) if p in lines[i]])
    print(f"  {p:3d}: {ks}")
