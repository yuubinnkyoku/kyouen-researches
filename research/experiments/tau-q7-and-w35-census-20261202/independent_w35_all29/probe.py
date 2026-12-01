import json, itertools
from pathlib import Path
P=5
def canon(v):
    for x in v:
        if x%P:
            inv=pow(int(x),-1,P); return tuple((inv*y)%P for y in v)
    raise ValueError
POINTS=sorted({canon(v) for v in itertools.product(range(P),repeat=4) if any(v)})
IDX={q:i for i,q in enumerate(POINTS)}
toks=Path("../../w35-close-k1-tau-20261201/independent_tau/board.txt").read_text().split()
vals=list(map(int,toks[2:])); LINES=[vals[i*6:(i+1)*6] for i in range(156)]
# greedy spread as in C
used=[False]*156; spread=[]
for p in range(156):
    if used[p]: continue
    for l in [l for l in range(156) if p in LINES[l]]:
        if all(not used[q] for q in LINES[l]):
            spread.append(l)
            for q in LINES[l]: used[q]=True
            break
print("spread size",len(spread))
assert len(spread)==26
classOf={}
for i,li in enumerate(spread):
    for q in LINES[li]: classOf[q]=i
s=json.load(open("../../w35-tau28-20261202/independent_pencil_census/census_sets.json"))
print(type(s), (list(s)[:3] if isinstance(s,dict) else len(s)))
