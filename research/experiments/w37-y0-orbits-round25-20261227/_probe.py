raw=open(r"research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt").read().splitlines()
pts=[tuple(map(int,raw[1+i].split())) for i in range(400)]
from collections import Counter
print(Counter(next(i for i,x in enumerate(p) if x) for p in pts))
print(Counter(next(i for i,x in reversed(list(enumerate(p))) if x) for p in pts))
# print examples with first nonzero idx
for p in pts:
    if next(i for i,x in enumerate(p) if x)>0:
        print(p)
        if p[0]==0 and p[1]!=0: pass
