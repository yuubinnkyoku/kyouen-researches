import sys, itertools
from pathlib import Path

def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return np_, [vals[i*6:(i+1)*6] for i in range(nl)]

np_, lines = read_board("research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt")
lines_through = [[] for _ in range(np_)]
for i, L in enumerate(lines):
    for p in L:
        lines_through[p].append(i)
# spread: exact cover of points by lines, 26 lines
sols = []
chosen = []
covered = [False]*np_

def dfs(start):
    if len(sols) >= 5: return
    # find lowest uncovered point
    p = -1
    for i in range(np_):
        if not covered[i]:
            p = i; break
    if p == -1:
        sols.append(list(chosen)); return
    for li in lines_through[p]:
        L = lines[li]
        if any(covered[x] for x in L): continue
        for x in L: covered[x] = True
        chosen.append(li)
        dfs(0)
        chosen.pop()
        for x in L: covered[x] = False

dfs(0)
print("found", len(sols), "spreads (first 5)")
for s in sols: print(len(s), s[:6], "...")
