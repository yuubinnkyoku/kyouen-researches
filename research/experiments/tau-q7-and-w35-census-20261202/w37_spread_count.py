import json, time
from pathlib import Path
toks = Path("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt").read_text().split()
np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
LINES = [vals[i*per:(i+1)*per] for i in range(nl)]
print("points", np_, "lines", nl, "per line", per)
through = [[] for _ in range(np_)]
for i, L in enumerate(LINES):
    for p in L: through[p].append(i)
t0 = time.time(); count = 0; per_line = [0]*nl
covered = [False]*np_; chosen = []
def dfs():
    global count
    p = next((i for i in range(np_) if not covered[i]), -1)
    if p == -1:
        count += 1
        for li in chosen: per_line[li] += 1
        return
    for li in through[p]:
        L = LINES[li]
        if any(covered[x] for x in L): continue
        for x in L: covered[x] = True
        chosen.append(li)
        dfs()
        chosen.pop()
        for x in L: covered[x] = False
dfs()
print("spreads:", count, "time", round(time.time()-t0,2))
print("per-line spread counts:", sorted(set(per_line)), "sum:", sum(per_line), "check:", count*50)
Path("research/experiments/tau-q7-and-w35-census-20261202/w37_spread_count.json").write_text(json.dumps(
  {"spreads": count, "per_line_values": sorted(set(per_line)), "sum_per_line": sum(per_line), "lines": nl}, indent=1), encoding="utf-8")
