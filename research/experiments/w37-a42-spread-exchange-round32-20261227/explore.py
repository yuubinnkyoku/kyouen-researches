import json, itertools
from collections import Counter, defaultdict
D0=json.load(open('research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json'))
S=D0['spreads']; S0=set(S[8]); print('S0 len',len(S0),sorted(S0))
part=[]
for i,T in enumerate(S):
    t=set(T); inter=S0&t
    if len(inter)==8: part.append((i,inter))
print('partners',len(part),'hist size',Counter(len(S0&set(T)) for T in S))
byD=defaultdict(list)
for i,inter in part: byD[frozenset(inter)].append(i)
print('distinct D',len(byD),'mult hist partners per D',Counter(len(v) for v in byD.values()))
print('sum partners',sum(len(v) for v in byD.values()))
# count all spreads containing D incl S0
allbyD=defaultdict(list)
for i,T in enumerate(S):
    t=set(T)
    for D in byD:
        if D<=t: allbyD[D].append(i)
print('spreads containingD incl S0 hist',Counter(len(v) for v in allbyD.values()))
print('check each byD equals allbyD minus S0', all(sorted(allbyD[D])==sorted(byD[D]+[8]) for D in byD))
# R subset S0 from witness; D=S0\R
w=json.load(open('research/experiments/w37-a42-restricted-trade-round31-20261227/witness_lines.json'))
R=set(w['R']); print('R subset S0',R<=S0,'S0-R',sorted(S0-R),'R size',len(R))
print('partners for D=S0-R',byD.get(frozenset(S0-R)))
for D,v in byD.items():
    if D==frozenset(S0-R): print('all containing',allbyD[D])
