import sys,itertools,time
sys.path.insert(0, r"research/experiments/w37-quotient-exact-20261206")
import quotient as Q
pts,raw=Q.geometry(7); lines=[tuple(sorted(L)) for L in raw]; through=[[] for _ in range(400)]; [through[p].append(li) for li,L in enumerate(lines) for p in L]; print(len(pts),len(lines))
print(len(pts),len(lines),len(through),through[0],lines[0])
L=lines
def meets(a,b): return len(set(L[a])&set(L[b]))>0
for l in [0,1,13,19,22,29,36,43,50]:
    print('line',l,sorted(L[l]))
cross=[1,13,19,22,29,36,43,50]
skew0=[l for l in range(400) if l!=0 and not (set(L[l])&set(L[0]))]
print('skew0',len(skew0))
Z0=set()
for c in cross: Z0|=set(L[c])
Z0-=set(L[0]); print('Z0',len(Z0))
C12=[l for l in skew0 if all(not(set(L[l])&set(L[c])) for c in cross)]
print('C12',len(C12))
pos=[l for l in skew0 if set(L[l])&Z0]
print('positive candidates',len(pos))
from collections import Counter
print('r distribution',Counter(len(set(L[l])&Z0) for l in pos))
for p in sorted(Z0)[:10]:
    cols=[l for l in pos if p in L[l]]
    print('Z0 point',p,'cands',cols)
# outside counts
outside=[p for p in range(400) if p not in Z0 and p not in set(L[0])]
print('outside',len(outside))
cnt_x=Counter(); cnt_y=Counter()
for p in outside:
    xs=[l for l in skew0 if p in L[l]]
    ys=[l for l in C12 if p in L[l]]
    cnt_x[len(xs)]+=1; cnt_y[len(ys)]+=1
print('x through outside',cnt_x,'y through outside',cnt_y)
# for positive lines: how many Z0 hit and coverage outside
print('z0 union size pos', len(Z0))
# C12 point union
uc=Counter()
for l in C12:
    for p in L[l]: uc[p]+=1
print('C12 point coverage hist',Counter(uc.values()),'union',len(uc),'overlap Z0',len(set(uc)&Z0))
