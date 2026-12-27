import json, collections, itertools, pickle
R=r"research/experiments/w37-c4-sat-enum-round40-20261227"
m=json.load(open(R+"/cnf_meta.json"))
lines=m["lines"]; cand=m["cand"]; dem=m["dem"]
vp=[[int(p) for p in lines[cand[v]]] for v in range(372)]
var_inc=collections.defaultdict(list)
for v,pts in enumerate(vp):
    for p in pts: var_inc[p].append(v)
D1=[p for p in range(400) if dem[p]==1]; D2=[p for p in range(400) if dem[p]==2]
def hD1(v): return [p for p in vp[v] if dem[p]==1]
pairvars=[v for v in range(372) if len(hD1(v))==2]
blocks=[]
for v in pairvars:
    h=hD1(v); blocks.append((h[0],h[1],v))
blocks.sort()
b_of_D1={}
for b,(u,w,pv) in enumerate(blocks):
    b_of_D1[u]=b; b_of_D1[w]=b
neutral=[]; singles=[]
for v in range(372):
    k=len(hD1(v))
    if k==0: neutral.append(v)
    elif k==1: singles.append(v)
def footprint(p):
    A=set(); B=set()
    for v in var_inc[p]:
        for d in hD1(v):
            b=b_of_D1[d]
            (A if b<6 else B).add(b)
    return frozenset(A),frozenset(B)
fp={p:footprint(p) for p in D2}
# neutral var footprint distribution: multiset of (A,B) for its 8 D2 points
neutral_sig=collections.Counter()
for v in neutral:
    sig=tuple(sorted((tuple(sorted(fp[p][0])),tuple(sorted(fp[p][1]))) for p in vp[v]))
    neutral_sig[sig]+=1
print("neutral signature types:",len(neutral_sig))
for sig,c in neutral_sig.items(): print(c,sig)
# singles footprint
print("--- sample single signatures ---")
for d1 in [blocks[0][0], blocks[6][0]]:
    print("D1",d1,"block",b_of_D1[d1])
    for v in var_inc[d1]:
        if len(hD1(v))==1:
            sig=sorted((tuple(sorted(fp[p][0])),tuple(sorted(fp[p][1]))) for p in vp[v] if dem[p]==2)
            print("  var",v,"sig",sig)
# D2 points per footprint detailed: count per (A,B)
print("--- footprints detailed ---")
by=collections.defaultdict(list)
for p in D2:
    A,B=fp[p]; by[(tuple(sorted(A)),tuple(sorted(B)))].append(p)
for k in sorted(by, key=lambda k:(len(k[0]),len(k[1]),k)):
    print(k,len(by[k]),by[k])
